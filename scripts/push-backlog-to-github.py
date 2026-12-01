"""Đẩy backlog/*.yaml lên GitHub: repo, label, Project (field + Iteration), issue, sub-issue, giá trị field.

Chạy lại được: trạng thái lưu ở _work/github-state.json (key backlog → số issue, node id, project item id).
Bước:
  python scripts/push-backlog-to-github.py setup    # repo, label, project, field
  python scripts/push-backlog-to-github.py issues   # tạo issue + sub-issue + thêm vào project + set field
  python scripts/push-backlog-to-github.py verify   # đối chiếu số issue / sub-issue / item trên GitHub
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from backlog_loader import (  # noqa: E402
    CONSTRAINT_LABEL, epic_title, labels_for, load_backlog, render_epic_body, render_item_body, title_for, validate,
)

OWNER = "hanln-3390"
REPO_NAME = "sunlab-aidd-product-a-hanln"
REPO = f"{OWNER}/{REPO_NAME}"
PROJECT_TITLE = "Product A · LAB-5 backlog (桜水産市場)"
STATE = Path(__file__).resolve().parents[1] / "_work" / "github-state.json"

ITERATIONS = [  # (key, title, start, days) — theo lịch WBS LAB-1; nghỉ Tết giữa S2 và S3
    ("S1", "Sprint 1", "2027-01-11", 14), ("S2", "Sprint 2", "2027-01-25", 14),
    ("S3", "Sprint 3", "2027-02-15", 14), ("S4", "Sprint 4", "2027-03-01", 14),
    ("S5", "Sprint 5", "2027-03-15", 14), ("S6", "Sprint 6", "2027-03-29", 14),
    ("S7", "Sprint 7", "2027-04-12", 14), ("S8", "Sprint 8 (Golden Week)", "2027-04-26", 21),
    ("S9", "Sprint 9", "2027-05-17", 14), ("SIT", "SIT", "2027-05-31", 28), ("UAT", "UAT", "2027-06-28", 42),
]
STATUS_OPTIONS = [("Todo", "GRAY"), ("In Progress", "YELLOW"), ("In Review", "BLUE"), ("Blocked", "RED"), ("Done", "GREEN")]
ROLE_OPTIONS = ["PM-01", "BrSE-01", "BE-01", "BE-02", "BE-03", "BE-04", "FE-01", "FE-02", "QA-01", "QA-02", "INF-01"]
LAYER_OPTIONS = ["Epic", "Story", "BE", "FE", "QA", "Infra", "Doc", "Clarify"]
LABEL_COLORS = {
    "type:epic": "5319e7", "type:story": "1d76db", "type:task": "c5def5", "type:clarify": "fbca04",
    CONSTRAINT_LABEL: "d93f0b", "proto:As-built": "bfd4f2", "proto:Modify": "fef2c0", "proto:New": "c2e0c6",
}
for _l in ("BE", "FE", "QA", "Infra", "Doc", "Clarify"):
    LABEL_COLORS[f"layer:{_l}"] = "ededed"


def run(args, input_text=None, check=True):
    res = subprocess.run(args, input=input_text, capture_output=True, text=True, encoding="utf-8")
    if check and res.returncode != 0:
        raise RuntimeError(f"{' '.join(args[:4])}… failed: {res.stderr.strip()[:500]}")
    return res.stdout


def gql(query, **variables):
    payload = json.dumps({"query": query, "variables": variables}, ensure_ascii=False)
    for attempt in range(5):
        out = subprocess.run(["gh", "api", "graphql", "--input", "-"], input=payload, capture_output=True,
                             text=True, encoding="utf-8")
        if out.returncode == 0:
            data = json.loads(out.stdout)
            if "errors" not in data:
                return data["data"]
            err = json.dumps(data["errors"], ensure_ascii=False)
        else:
            err = out.stderr
        if "rate limit" in err.lower() or "abuse" in err.lower() or "timeout" in err.lower():
            time.sleep(30 * (attempt + 1))
            continue
        raise RuntimeError(f"GraphQL error: {err[:800]}")
    raise RuntimeError("GraphQL: hết số lần thử lại")


def load_state():
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"issues": {}}


def save_state(state):
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")


# ---------------------------------------------------------------- owner guard
def assert_personal_owner(state):
    """Chỉ cho ghi khi token, repo và Project đều thuộc user cá nhân OWNER (không phải organization)."""
    me = gql("query{viewer{login}}")["viewer"]["login"]
    if me != OWNER:
        sys.exit(f"Dừng: token đang là {me}, không phải {OWNER}")
    try:
        repo = gql("query($o:String!,$n:String!){repository(owner:$o,name:$n){owner{__typename login}}}",
                   o=OWNER, n=REPO_NAME)["repository"]
    except RuntimeError as exc:  # repo chưa tồn tại → setup sẽ tạo dưới user cá nhân
        if "Could not resolve" not in str(exc):
            raise
        repo = None
    if repo and (repo["owner"]["__typename"] != "User" or repo["owner"]["login"] != OWNER):
        sys.exit(f"Dừng: repo không thuộc user cá nhân {OWNER}")
    if state.get("project_id"):
        p = gql("query($p:ID!){node(id:$p){... on ProjectV2{owner{__typename ... on User{login}}}}}",
                p=state["project_id"])["node"]
        if p["owner"]["__typename"] != "User" or p["owner"].get("login") != OWNER:
            sys.exit(f"Dừng: Project không thuộc user cá nhân {OWNER}")


# ---------------------------------------------------------------- setup
def setup(state):
    if run(["gh", "repo", "view", REPO, "--json", "name"], check=False).strip() == "":
        run(["gh", "repo", "create", REPO, "--public", "--description",
             "LAB-5 Product A (sàn đấu giá thủy sản, khách hàng hư cấu): break task, GitHub Project, báo cáo tiến độ"])
        print("created repo", REPO)
    repo = gql("query($o:String!,$n:String!){repository(owner:$o,name:$n){id}}", o=OWNER, n=REPO_NAME)["repository"]
    state["repo_id"] = repo["id"]

    for name, color in LABEL_COLORS.items():
        run(["gh", "label", "create", name, "--repo", REPO, "--color", color, "--force"])
    labels = gql("query($o:String!,$n:String!){repository(owner:$o,name:$n){labels(first:100){nodes{id name}}}}",
                 o=OWNER, n=REPO_NAME)["repository"]["labels"]["nodes"]
    state["labels"] = {lb["name"]: lb["id"] for lb in labels}

    if "project_id" not in state:
        owner_id = gql("query($l:String!){user(login:$l){id}}", l=OWNER)["user"]["id"]
        p = gql("mutation($o:ID!,$t:String!,$r:ID!){createProjectV2(input:{ownerId:$o,title:$t,repositoryId:$r})"
                "{projectV2{id number url}}}", o=owner_id, t=PROJECT_TITLE, r=state["repo_id"])["createProjectV2"]["projectV2"]
        state.update(project_id=p["id"], project_number=p["number"], project_url=p["url"])
        save_state(state)
        print("created project", p["url"])
    gql("mutation($p:ID!){updateProjectV2(input:{projectId:$p,public:true,shortDescription:\"Backlog break từ thiết kế LAB-4, Product A (hư cấu)\"}){projectV2{id}}}",
        p=state["project_id"])
    setup_fields(state)
    save_state(state)


def project_fields(state):
    q = """query($p:ID!){node(id:$p){... on ProjectV2{fields(first:50){nodes{
      ... on ProjectV2FieldCommon{id name dataType}
      ... on ProjectV2SingleSelectField{options{id name}}
      ... on ProjectV2IterationField{configuration{iterations{id title startDate}}}}}}}}"""
    return {f["name"]: f for f in gql(q, p=state["project_id"])["node"]["fields"]["nodes"] if f}


def setup_fields(state):
    fields = project_fields(state)
    status = fields["Status"]
    if [o["name"] for o in status["options"]] != [s for s, _ in STATUS_OPTIONS]:
        opts = [{"name": n, "color": c, "description": ""} for n, c in STATUS_OPTIONS]
        gql("mutation($f:ID!,$o:[ProjectV2SingleSelectFieldOptionInput!]){updateProjectV2Field(input:{fieldId:$f,singleSelectOptions:$o}){projectV2Field{... on ProjectV2SingleSelectField{id}}}}",
            f=status["id"], o=opts)
    create = "mutation($i:CreateProjectV2FieldInput!){createProjectV2Field(input:$i){projectV2Field{... on ProjectV2FieldCommon{id}}}}"

    def single(name, options):
        if name not in fields:
            gql(create, i={"projectId": state["project_id"], "dataType": "SINGLE_SELECT", "name": name,
                           "singleSelectOptions": [{"name": o, "color": "GRAY", "description": ""} for o in options]})

    for name, dtype in (("SWP", "NUMBER"), ("Giờ ước lượng", "NUMBER"), ("Mã backlog", "TEXT")):
        if name not in fields:
            gql(create, i={"projectId": state["project_id"], "dataType": dtype, "name": name})
    single("Phụ trách (giả định)", ROLE_OPTIONS)
    single("Loại", LAYER_OPTIONS)
    epics, _ = load_backlog()
    single("Epic", [e["key"] for e in epics])
    if "Iteration" not in fields:
        its = [{"title": t, "startDate": s, "duration": d} for _, t, s, d in ITERATIONS]
        gql(create, i={"projectId": state["project_id"], "dataType": "ITERATION", "name": "Iteration",
                       "iterationConfiguration": {"startDate": ITERATIONS[0][2], "duration": 14, "iterations": its}})
    cache_field_ids(state)


def cache_field_ids(state):
    fields = project_fields(state)
    state["fields"] = {}
    for name, f in fields.items():
        entry = {"id": f["id"]}
        if f.get("options"):
            entry["options"] = {o["name"]: o["id"] for o in f["options"]}
        if f.get("configuration"):
            entry["iterations"] = {it["title"]: it["id"] for it in f["configuration"]["iterations"]}
        state["fields"][name] = entry


# ---------------------------------------------------------------- issues
def creation_order(epics, items):
    return [("epic", e) for e in epics] + [("item", i) for i in items]


def issues(state):
    epics, items = load_backlog()
    errs = validate(epics, items)
    if errs:
        sys.exit("backlog lỗi: " + "; ".join(errs))
    by_epic = {e["key"]: e for e in epics}
    order = creation_order(epics, items)
    existing = json.loads(run(["gh", "issue", "list", "--repo", REPO, "--state", "all", "--limit", "500", "--json", "number"]))
    base = len(existing) - len(state["issues"])  # số issue không do script tạo (vd 0 với repo mới)
    predicted = {obj["key"]: base + n for n, (_, obj) in enumerate(order, start=1)}

    def ref_of(key):
        return f"#{predicted[key]}"

    create_q = "mutation($i:CreateIssueInput!){createIssue(input:$i){issue{id number}}}"
    for kind, obj in order:
        key = obj["key"]
        st = state["issues"].get(key, {})
        if "number" not in st:
            if kind == "epic":
                title, body, labels = epic_title(obj), render_epic_body(obj, [i for i in items if i["epic"] == key and not i.get("parent")]), ["type:epic"]
                if obj.get("constraint"):
                    labels.append(CONSTRAINT_LABEL)
            else:
                ep = by_epic[obj["epic"]]
                title, body, labels = title_for(obj), render_item_body(obj, ep, ref_of), labels_for(obj, ep)
            res = gql(create_q, i={"repositoryId": state["repo_id"], "title": title, "body": body,
                                   "labelIds": [state["labels"][lb] for lb in labels]})["createIssue"]["issue"]
            st = {"number": res["number"], "id": res["id"]}
            if res["number"] != predicted[key]:
                st["ref_mismatch"] = True
            state["issues"][key] = st
            save_state(state)
            print(f"#{res['number']:>3} {key}")
            time.sleep(1.0)
    link_and_add_batched(state, order)
    set_fields_batched(state, order)


def gql_partial(query):
    """Chạy 1 document nhiều alias; trả (data, errors) thay vì ném lỗi khi chỉ vài alias lỗi."""
    payload = json.dumps({"query": query}, ensure_ascii=False)
    for attempt in range(5):
        out = subprocess.run(["gh", "api", "graphql", "--input", "-"], input=payload, capture_output=True,
                             text=True, encoding="utf-8")
        try:
            data = json.loads(out.stdout) if out.stdout.strip() else None
        except json.JSONDecodeError:
            data = None
        if data is not None and ("data" in data or "errors" in data):
            errs = data.get("errors") or []
            if any("rate limit" in (e.get("message") or "").lower() for e in errs):
                time.sleep(30 * (attempt + 1))
                continue
            return data.get("data") or {}, errs
        err = out.stderr.lower()
        if any(w in err for w in ("rate limit", "abuse", "timeout", "http 502", "http 503", "http 504")):
            time.sleep(10 * (attempt + 1))
            continue
        raise RuntimeError(f"GraphQL error: {out.stderr[:800]}")
    raise RuntimeError("GraphQL: hết số lần thử lại")


def link_and_add_batched(state, order, chunk=6):
    """Gắn sub-issue (theo đúng thứ tự tạo) và thêm vào Project, gộp nhiều alias / request."""
    todo = [(kind, obj) for kind, obj in order
            if (kind == "item" and not state["issues"][obj["key"]].get("linked"))
            or "item_id" not in state["issues"][obj["key"]]]
    for start in range(0, len(todo), chunk):
        part, muts, alias = todo[start:start + chunk], [], {}
        for j, (kind, obj) in enumerate(part):
            st = state["issues"][obj["key"]]
            if kind == "item" and not st.get("linked"):
                parent = state["issues"][obj.get("parent") or obj["epic"]]["id"]
                alias[f"s{j}"] = ("link", obj["key"])
                muts.append(f's{j}:addSubIssue(input:{{issueId:"{parent}",subIssueId:"{st["id"]}"}}){{issue{{id}}}}')
            if "item_id" not in st:
                alias[f"p{j}"] = ("item", obj["key"])
                muts.append(f'p{j}:addProjectV2ItemById(input:{{projectId:"{state["project_id"]}",contentId:"{st["id"]}"}}){{item{{id}}}}')
        data, errors = gql_partial("mutation{" + " ".join(muts) + "}")
        failed = {(e.get("path") or [None])[0]: e.get("message", "") for e in errors}
        if None in failed:
            raise RuntimeError(f"GraphQL error: {failed[None]}")
        already_in_project = []
        for a, (what, key) in alias.items():
            st = state["issues"][key]
            if a in failed:
                msg = failed[a].lower()
                if what == "link" and any(w in msg for w in ("already", "duplicate", "parent")):
                    st["linked"] = True  # đã gắn ở lần chạy trước bị ngắt
                    continue
                if what == "item" and "already exists" in msg:
                    already_in_project.append(key)  # Project tự thêm sub-issue khi gắn vào cha
                    continue
                raise RuntimeError(f"{key} {what}: {failed[a]}")
            if what == "link":
                st["linked"] = True
            else:
                st["item_id"] = data[a]["item"]["id"]
        resolve_existing_items(state, already_in_project)
        save_state(state)
        print(f"link/add {min(start + chunk, len(todo))}/{len(todo)}")


def resolve_existing_items(state, keys):
    """Lấy item id của issue đã có sẵn trong Project (do workflow tự thêm sub-issue)."""
    if not keys:
        return
    parts = [f'n{j}:node(id:"{state["issues"][k]["id"]}"){{... on Issue{{projectItems(first:20){{nodes{{id project{{id}}}}}}}}}}'
             for j, k in enumerate(keys)]
    data = gql("query{" + " ".join(parts) + "}")
    for j, k in enumerate(keys):
        items = [n["id"] for n in data[f"n{j}"]["projectItems"]["nodes"] if n["project"]["id"] == state["project_id"]]
        if not items:
            raise RuntimeError(f"{k}: báo đã có trong Project nhưng không tìm thấy item")
        state["issues"][k]["item_id"] = items[0]


def set_fields_batched(state, order, chunk=10):
    todo = [(kind, obj) for kind, obj in order if not state["issues"][obj["key"]].get("fields_set")]
    for start in range(0, len(todo), chunk):
        part, muts = todo[start:start + chunk], []
        for j, (kind, obj) in enumerate(part):
            muts += static_field_mutations(state, kind, obj, state["issues"][obj["key"]], prefix=f"i{j}_")
        _, errors = gql_partial("mutation{" + " ".join(muts) + "}")
        if errors:
            raise RuntimeError(f"set field lỗi: {errors[:2]}")
        for _, obj in part:
            state["issues"][obj["key"]]["fields_set"] = True
        save_state(state)
        print(f"fields {min(start + chunk, len(todo))}/{len(todo)}")


def field_mutation(alias, state, item_id, field, value):
    fid = state["fields"][field]["id"]
    return (f'{alias}:updateProjectV2ItemFieldValue(input:{{projectId:"{state["project_id"]}",itemId:"{item_id}",'
            f'fieldId:"{fid}",value:{value}}}){{projectV2Item{{id}}}}')


def static_field_mutations(state, kind, obj, st, prefix=""):
    """Mutation set field tĩnh (mã, Status=Todo, Epic, Loại, người phụ trách, Iteration) cho 1 item."""
    f, item = state["fields"], st["item_id"]
    epic_key = obj["key"] if kind == "epic" else obj["epic"]
    layer = "Epic" if kind == "epic" else ("Story" if obj.get("kind") == "story" else obj["layer"])
    muts = [field_mutation(f"{prefix}a", state, item, "Mã backlog", "{text:" + json.dumps(obj["key"]) + "}"),
            field_mutation(f"{prefix}b", state, item, "Status", f'{{singleSelectOptionId:"{f["Status"]["options"]["Todo"]}"}}'),
            field_mutation(f"{prefix}c", state, item, "Epic", f'{{singleSelectOptionId:"{f["Epic"]["options"][epic_key]}"}}'),
            field_mutation(f"{prefix}d", state, item, "Loại", f'{{singleSelectOptionId:"{f["Loại"]["options"][layer]}"}}')]
    if kind == "item" and obj.get("kind") != "story":
        muts.append(field_mutation(f"{prefix}e", state, item, "Phụ trách (giả định)",
                                   f'{{singleSelectOptionId:"{f["Phụ trách (giả định)"]["options"][obj["role"]]}"}}'))
        title = next(t for k, t, _, _ in ITERATIONS if k == obj["sprint"])
        muts.append(field_mutation(f"{prefix}g", state, item, "Iteration", f'{{iterationId:"{f["Iteration"]["iterations"][title]}"}}'))
    return muts


# ---------------------------------------------------------------- verify
def verify(state):
    epics, items = load_backlog()
    want = len(epics) + len(items)
    have = sum(1 for k in state["issues"] if "number" in state["issues"][k])
    mism = [k for k, v in state["issues"].items() if v.get("ref_mismatch")]
    n_items = gql("query($p:ID!){node(id:$p){... on ProjectV2{items(first:1){totalCount}}}}", p=state["project_id"])["node"]["items"]["totalCount"]
    print(f"issue: {have}/{want} · project items: {n_items} · số issue lệch dự đoán: {len(mism)} {mism[:5]}")
    print("project:", state.get("project_url"))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cmd = sys.argv[1] if len(sys.argv) > 1 else "verify"
    s = load_state()
    if cmd in ("setup", "issues"):
        assert_personal_owner(s)
    if cmd == "setup":
        setup(s)
        assert_personal_owner(s)  # kiểm lại Project vừa tạo
    elif cmd == "issues":
        cache_field_ids(s)
        issues(s)
    verify(s)
    save_state(s)
