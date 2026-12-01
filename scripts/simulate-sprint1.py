"""Áp kịch bản giả lập Sprint 1 (_work/sprint1-scenario.yaml) lên Project và dựng burndown.

- Set Status cho task Sprint 1; epic / story có task Sprint 1 chưa xong hết → In Progress.
- Đóng issue Done (completed); thêm 1 comment diễn biến cho issue không Done.
- Burndown theo SWP còn lại cuối mỗi ngày (lý tưởng vs thực tế) → reports/burndown-sprint1.svg + bảng Markdown.
Ngày trong kịch bản là ngày giả lập; thao tác trên GitHub mang ngày làm bài thật.
Chạy: python scripts/simulate-sprint1.py [--dry-run]
"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[1]
WORK = REPO / "_work"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from backlog_loader import load_backlog  # noqa: E402

_spec = importlib.util.spec_from_file_location("push", Path(__file__).resolve().parent / "push-backlog-to-github.py")
push = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(push)
STATUS_ORDER = ["Done", "In Review", "In Progress", "Blocked", "Todo"]


def burndown(scn, est):
    keys = list(scn["issues"])
    total = sum(est[k]["swp"] for k in keys)
    total_h = sum(est[k]["hours"] for k in keys)
    n = len(scn["days"])
    rows = []
    for d in range(0, n + 1):
        done = [k for k in keys if scn["issues"][k].get("done_day") and scn["issues"][k]["done_day"] <= d]
        rows.append({"day": d, "date": scn["days"][d - 1] if d else "start",
                     "ideal": round(total * (1 - d / n), 1), "remaining": total - sum(est[k]["swp"] for k in done),
                     "remaining_h": total_h - sum(est[k]["hours"] for k in done), "done_issues": len(done)})
    return total, total_h, rows


def svg(rows, total, title):
    w, h, l, r, t, b = 760, 380, 60, 30, 40, 60
    pw, ph = w - l - r, h - t - b
    n = len(rows) - 1
    x = lambda d: l + pw * d / n  # noqa: E731
    y = lambda v: t + ph * (1 - v / total)  # noqa: E731
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="sans-serif" font-size="12">',
             f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
             f'<text x="{l}" y="24" font-size="15" font-weight="bold" fill="#1f2328">{title}</text>']
    for i in range(0, 5):
        v = total * i / 4
        parts.append(f'<line x1="{l}" y1="{y(v):.1f}" x2="{w - r}" y2="{y(v):.1f}" stroke="#e5e7eb"/>')
        parts.append(f'<text x="{l - 8}" y="{y(v) + 4:.1f}" text-anchor="end" fill="#57606a">{v:.0f}</text>')
    for row in rows:
        label = "Bắt đầu" if row["day"] == 0 else row["date"][8:10] + "/" + row["date"][5:7]
        parts.append(f'<text x="{x(row["day"]):.1f}" y="{h - b + 18}" text-anchor="middle" fill="#57606a">{label}</text>')
    parts.append(f'<line x1="{l}" y1="{t + ph}" x2="{w - r}" y2="{t + ph}" stroke="#57606a"/>')
    parts.append(f'<line x1="{l}" y1="{t}" x2="{l}" y2="{t + ph}" stroke="#57606a"/>')
    ideal = " ".join(f"{x(r_['day']):.1f},{y(r_['ideal']):.1f}" for r_ in rows)
    actual = " ".join(f"{x(r_['day']):.1f},{y(r_['remaining']):.1f}" for r_ in rows)
    parts.append(f'<polyline points="{ideal}" fill="none" stroke="#8c959f" stroke-width="2" stroke-dasharray="6 4"/>')
    parts.append(f'<polyline points="{actual}" fill="none" stroke="#cf222e" stroke-width="2.5"/>')
    for r_ in rows:
        parts.append(f'<circle cx="{x(r_["day"]):.1f}" cy="{y(r_["remaining"]):.1f}" r="3.5" fill="#cf222e"/>')
    last = rows[-1]
    parts.append(f'<text x="{x(last["day"]) - 6:.1f}" y="{y(last["remaining"]) - 10:.1f}" text-anchor="end" fill="#cf222e">còn {last["remaining"]} SWP</text>')
    parts.append(f'<text x="{l}" y="{h - 14}" fill="#57606a">— — lý tưởng   ━━ thực tế (SWP còn lại cuối ngày) · trục Y: SWP</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def apply_to_github(scn, epics, items):
    state = push.load_state()
    push.cache_field_ids(state)
    push.assert_personal_owner(state)
    f = state["fields"]["Status"]
    by_key = {i["key"]: i for i in items}
    touched = {}
    for key, s in scn["issues"].items():
        touched[key] = s["status"]
        it = by_key[key]
        for anc in filter(None, (it.get("parent"), it["epic"])):
            touched.setdefault(anc, "In Progress")
    for key, status in touched.items():
        st = state["issues"][key]
        push.gql("mutation{" + push.field_mutation("a", state, st["item_id"], "Status",
                 f'{{singleSelectOptionId:"{f["options"][status]}"}}') + "}")
        s = scn["issues"].get(key)
        if s and s["status"] == "Done":
            push.gql('mutation($i:ID!){closeIssue(input:{issueId:$i,stateReason:COMPLETED}){issue{number}}}', i=st["id"])
        elif s and s.get("note") and not st.get("sim_comment"):
            body = f"**[Giả lập Sprint 1 · {scn['report_date']}] {s['status']}** — {s['note']}"
            push.gql('mutation($i:ID!,$b:String!){addComment(input:{subjectId:$i,body:$b}){clientMutationId}}', i=st["id"], b=body)
            st["sim_comment"] = True
        print(key, status)
    push.save_state(state)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    scn = yaml.safe_load((WORK / "sprint1-scenario.yaml").read_text(encoding="utf-8"))
    est_all = json.loads((WORK / "estimates.json").read_text(encoding="utf-8"))
    est = est_all["leaf"]
    epics, items = load_backlog()
    s1 = {i["key"] for i in items if i.get("sprint") == "S1"}
    if s1 != set(scn["issues"]):
        sys.exit(f"Kịch bản lệch backlog Sprint 1: thiếu {sorted(s1 - set(scn['issues']))}, thừa {sorted(set(scn['issues']) - s1)}")
    total, total_h, rows = burndown(scn, est)
    (REPO / "reports").mkdir(exist_ok=True)
    (REPO / "reports" / "burndown-sprint1.svg").write_text(svg(rows, total, f"Burndown Sprint 1 (11/01–22/01/2027) · cam kết {total} SWP"), encoding="utf-8")
    tables = WORK / "tables"
    tables.mkdir(exist_ok=True)
    bd = ["| Ngày | SWP còn lại (lý tưởng) | SWP còn lại (thực tế) | Giờ còn lại (thực tế) | Số issue đã Done |", "|---|---|---|---|---|"]
    for r_ in rows:
        bd.append(f"| {'Bắt đầu' if r_['day'] == 0 else r_['date']} | {r_['ideal']:g} | {r_['remaining']} | {r_['remaining_h']:g} | {r_['done_issues']} |")
    (tables / "burndown.md").write_text("\n".join(bd), encoding="utf-8")
    cnt, swp_by = Counter(), Counter()
    for k, s in scn["issues"].items():
        cnt[s["status"]] += 1
        swp_by[s["status"]] += est[k]["swp"]
    notes = {"Done": "Hoàn thành và đã đóng issue", "In Review": "Xong code, chờ review / chờ nhập giá trị từ KH",
             "In Progress": "Đang làm, chuyển phần còn lại sang Sprint 2", "Blocked": "Chờ workshop interface kế toán 04/02/2027",
             "Todo": "Chưa bắt đầu, chuyển sang Sprint 2"}
    st = ["| Trạng thái | Số issue | Tổng SWP | Issue | Ghi chú |", "|---|---|---|---|---|"]
    for s in STATUS_ORDER:
        keys = [k for k, v in scn["issues"].items() if v["status"] == s]
        st.append(f"| {s} | {cnt[s]} | {swp_by[s]} | {', '.join(f'[[{k}]]' for k in keys)} | {notes[s]} |")
    st.append(f"| **Tổng Sprint 1** | **{sum(cnt.values())}** | **{sum(swp_by.values())}** | | Hoàn thành {swp_by['Done']}/{total} SWP = {100 * swp_by['Done'] / total:.0f}% |")
    (tables / "sprint1-status.md").write_text("\n".join(st), encoding="utf-8")
    summary = {"total_swp": total, "total_hours": total_h, "done_swp": swp_by["Done"], "rows": rows,
               "by_status": {s: {"issues": cnt[s], "swp": swp_by[s]} for s in STATUS_ORDER}}
    (WORK / "sprint1-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: summary[k] for k in ("total_swp", "total_hours", "done_swp", "by_status")}, ensure_ascii=False))
    if "--dry-run" not in sys.argv:
        apply_to_github(scn, epics, items)


if __name__ == "__main__":
    main()
