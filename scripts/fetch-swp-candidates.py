"""Bước 1 của skill tkm:estimate-swp cho GitHub Project: đọc issue (chỉ đọc) và chuẩn hóa thành candidates.

- Mọi truy vấn GraphQL đi qua cổng tool_policy.py của skill trước khi chạy (chỉ query, không mutation).
- Chỉ đọc Project của user cá nhân hanln-3390 (không chạm organization).
- Không truy vấn KPI Insight → existingEstimateCheck = unavailable (fail-open, có caveat).
Kết quả: _work/swp/candidates.json, selection.json, dispatch-plan.json, batch-00N.json
"""
import json
import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKILL = REPO.parent / ".claude/skills/tkm/skills/estimate-swp/scripts"
OUT = REPO / "_work" / "swp"
OWNER, REPO_NAME, PROJECT_NO = "hanln-3390", "sunlab-aidd-product-a-hanln", 1
PY = sys.executable
# Script con của skill phải đọc / ghi UTF-8 (Windows mặc định dùng bảng mã hệ thống)
CHILD_ENV = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
# Fact dùng chung cho mọi batch (contract: có trích nguồn, giống hệt nhau giữa các worker)
CONTEXT_FACTS = [
    {"fact": "Dòng 'So với prototype LAB-2: As-built' nghĩa là code đã có trong prototype, task chỉ gồm rà soát và bổ sung test; "
             "'Modify' là sửa code có sẵn; 'New' là làm mới.",
     "citation": "PREMISE.md AS-L5-04; task-breakdown.md §1"},
    {"fact": "Task có 'Loại: Clarify' là việc BrSE làm rõ câu hỏi mở với khách hàng (soạn câu hỏi, họp, ghi Q&A List), không viết code. "
             "'Loại: Doc' là viết tài liệu thiết kế.",
     "citation": "task-breakdown.md §1"},
]

QUERY = """query($o:String!,$n:Int!,$after:String){user(login:$o){projectV2(number:$n){url items(first:100,after:$after){
 pageInfo{hasNextPage endCursor}
 nodes{ iteration:fieldValueByName(name:"Iteration"){... on ProjectV2ItemFieldIterationValue{title}}
        status:fieldValueByName(name:"Status"){... on ProjectV2ItemFieldSingleSelectValue{name}}
        layer:fieldValueByName(name:"Loại"){... on ProjectV2ItemFieldSingleSelectValue{name}}
        key:fieldValueByName(name:"Mã backlog"){... on ProjectV2ItemFieldTextValue{text}}
        content{... on Issue{number title body url state labels(first:20){nodes{name}} parent{number}
          repository{nameWithOwner owner{__typename login}}}}}}}}}"""


def preflight(descriptor):
    res = subprocess.run([PY, str(SKILL / "tool_policy.py"), "--stdin"], input=json.dumps(descriptor),
                         capture_output=True, text=True, encoding="utf-8", env=CHILD_ENV)
    if res.returncode != 0:
        sys.exit(f"tool_policy từ chối: {res.stdout.strip()}")


def gql_read(query, **variables):
    preflight({"family": "github-graphql", "document": query})
    res = subprocess.run(["gh", "api", "graphql", "--input", "-"], capture_output=True, text=True, encoding="utf-8",
                         input=json.dumps({"query": query, "variables": variables}, ensure_ascii=False))
    if res.returncode != 0:
        sys.exit(f"GraphQL lỗi: {res.stderr[:400]}")
    return json.loads(res.stdout)["data"]


def activity_for(layer, title):
    if layer in ("BE", "FE", "Infra"):
        return "implement"
    if layer == "QA":
        return "performance-test" if "hiệu năng" in title.lower() else "unit-test"
    if layer in ("Doc", "Clarify"):
        return "document"
    return None


def fetch_missing_by_key(nodes):
    """API liệt kê item không lọc của GitHub có lúc bỏ sót item (đếm 213/214 dù item tồn tại).
    Issue nào trong _work/github-state.json chưa thấy thì tra bù bằng items(query: <mã backlog>)."""
    state = json.loads((REPO / "_work" / "github-state.json").read_text(encoding="utf-8"))["issues"]
    seen = {(n.get("content") or {}).get("number") for n in nodes}
    extra = []
    for key, st in state.items():
        if st["number"] in seen:
            continue
        q = QUERY.replace("items(first:100,after:$after)", "items(first:5,after:$after,query:$q)").replace(
            "$after:String)", "$after:String,$q:String!)")
        found = [n for n in gql_read(q, o=OWNER, n=PROJECT_NO, after=None, q=key)["user"]["projectV2"]["items"]["nodes"]
                 if (n.get("content") or {}).get("number") == st["number"]]
        if not found:
            sys.exit(f"Không tìm thấy item của {key} (#{st['number']}) trong Project")
        extra += found
        print(f"tra bù {key} #{st['number']}")
    return extra


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    OUT.mkdir(parents=True, exist_ok=True)
    nodes, after, url = [], None, None
    while True:
        p = gql_read(QUERY, o=OWNER, n=PROJECT_NO, after=after)["user"]["projectV2"]
        url = p["url"]
        nodes += p["items"]["nodes"]
        if not p["items"]["pageInfo"]["hasNextPage"]:
            break
        after = p["items"]["pageInfo"]["endCursor"]
    nodes += fetch_missing_by_key(nodes)
    ref = lambda n: f"{OWNER}/{REPO_NAME}#{n}"  # noqa: E731
    key_of_number = {}
    candidates, skipped = [], 0
    for node in nodes:
        c = node.get("content") or {}
        if "number" not in c:
            skipped += 1
            continue
        owner = c["repository"]["owner"]
        if owner["__typename"] != "User" or owner["login"] != OWNER:
            sys.exit("Dừng: item không thuộc user cá nhân")
        labels = sorted({lb["name"] for lb in c["labels"]["nodes"]})
        issue_type = "epic" if "type:epic" in labels else ("user-story" if "type:story" in labels else "task")
        layer = (node.get("layer") or {}).get("name")
        key = (node.get("key") or {}).get("text")
        key_of_number[c["number"]] = key
        candidates.append({
            "sourceType": "github", "issueRef": ref(c["number"]), "url": c["url"], "title": c["title"],
            "body": c["body"], "labels": labels, "issueType": issue_type, "state": c["state"].lower(),
            "status": (node.get("status") or {}).get("name"),
            "sprints": [node["iteration"]["title"]] if node.get("iteration") else [],
            "milestones": [], "parentRef": ref(c["parent"]["number"]) if c.get("parent") else None,
            "functionRef": key, "activityType": activity_for(layer, c["title"]) if issue_type == "task" else None,
            "existingEstimate": None, "project": url, "period": None,
            "provenance": {"retrievedVia": "gh", "detailStatus": "full",
                           "fields": ["body", "labels", "parent", "status", "title", "url"], "notes": []},
        })
    payload = {"candidates": candidates, "options": {"existingEstimateCheck": "unavailable"}}
    (OUT / "candidates.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    sel = subprocess.run([PY, str(SKILL / "selection.py"), "--stdin"], input=json.dumps(payload, ensure_ascii=False),
                         capture_output=True, text=True, encoding="utf-8", env=CHILD_ENV)
    if sel.returncode != 0:
        sys.exit(f"selection lỗi: {sel.stdout}{sel.stderr}")
    selection = json.loads(sel.stdout)
    (OUT / "selection.json").write_text(json.dumps(selection, ensure_ascii=False, indent=1), encoding="utf-8")
    plan_in = {"sourceFamily": "github", "level": "medium", "contextFacts": CONTEXT_FACTS, "records": selection["selectedIssues"]}
    plan = subprocess.run([PY, str(SKILL / "orchestration.py"), "--stdin"], input=json.dumps(plan_in, ensure_ascii=False),
                          capture_output=True, text=True, encoding="utf-8", env=CHILD_ENV)
    if plan.returncode != 0:
        sys.exit(f"orchestration lỗi: {plan.stdout}{plan.stderr}")
    plan_obj = json.loads(plan.stdout)
    (OUT / "dispatch-plan.json").write_text(json.dumps(plan_obj, ensure_ascii=False, indent=1), encoding="utf-8")
    for i, batch in enumerate(plan_obj["batches"], start=1):
        worker_in = {"schemaVersion": "2.0", "scoringModel": "standard-work-point", "scoringModelVersion": "swp-matrix-v2",
                     "batchId": f"batch-{i:03d}", "contextFacts": CONTEXT_FACTS,
                     "issues": [{k: r[k] for k in ("sourceType", "issueRef", "url", "title", "body", "labels",
                                                   "issueType", "project", "period", "provenance")} for r in batch]}
        (OUT / f"batch-{i:03d}.json").write_text(json.dumps(worker_in, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"items={len(nodes)} non-issue={skipped} candidates={len(candidates)} "
          f"selected={len(selection['selectedIssues'])} parents={len(selection['selectedParents'])} "
          f"missingParents={selection['parentRefsToFetch']} mode={plan_obj['mode']} batches={[len(b) for b in plan_obj['batches']]}")


if __name__ == "__main__":
    main()
