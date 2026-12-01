"""Quy SWP (đã review / hiệu chỉnh) ra giờ và ghi 2 field 'SWP', 'Giờ ước lượng' cho mọi issue trên Project.

Quy ước (estimate.md §3):
  k = trung vị( giờ LAB-1 / SWP LAB-5 ) trên các dòng tham chiếu ở _work/hours-calibration-refs.yaml
  giờ task lá = làm tròn 0,5 giờ của SWP × k; story / epic = tổng task con (không làm tròn lại).
Đầu vào: _work/swp/payload-final.json (output calibrate của skill), _work/github-state.json.
Đầu ra: _work/estimates.json, _work/tables/*.md; ghi field lên Project (trừ khi --dry-run).
"""
import importlib.util
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[1]
WORK = REPO / "_work"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from backlog_loader import load_backlog  # noqa: E402

_spec = importlib.util.spec_from_file_location("push", Path(__file__).resolve().parent / "push-backlog-to-github.py")
push = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(push)


def round_half(x):
    return round(x * 2) / 2


def compute(payload, state):
    num_to_key = {v["number"]: k for k, v in state["issues"].items()}
    swp = {num_to_key[int(i["issueRef"].split("#")[1])]: i["finalSWP"] for i in payload["issues"]}
    refs = yaml.safe_load((WORK / "hours-calibration-refs.yaml").read_text(encoding="utf-8"))
    rows = []
    for r in refs["refs"]:
        lab1_h = r["days"] * refs["factor_per_day"]
        s = sum(swp[k] for k in r["issues"])
        rows.append({"lab1": r["lab1"], "days": r["days"], "lab1_hours": round(lab1_h, 1), "issues": r["issues"],
                     "swp": s, "ratio": round(lab1_h / s, 2)})
    k = round(statistics.median(r["ratio"] for r in rows), 1)
    hours = {key: round_half(v * k) for key, v in swp.items()}
    return swp, hours, k, rows


def rollup(epics, items, swp, hours):
    """Tổng cho story và epic từ task lá."""
    tot_s, tot_h, count = defaultdict(int), defaultdict(float), defaultdict(int)
    for it in items:
        if it["key"] not in swp:
            continue
        for anc in filter(None, (it.get("parent"), it["epic"])):
            tot_s[anc] += swp[it["key"]]
            tot_h[anc] += hours[it["key"]]
            count[anc] += 1
    return tot_s, tot_h, count


def write_tables(epics, items, swp, hours, k, rows, tot_s, tot_h, count):
    tables = WORK / "tables"
    tables.mkdir(exist_ok=True)
    lines = ["| Dòng LAB-1 (01_BE) | Ngày LAB-1 | Giờ LAB-1 (× 12,6) | Issue LAB-5 | SWP LAB-5 | Giờ / SWP |", "|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['lab1']} | {r['days']} | {r['lab1_hours']} | {', '.join(f'[[{x}]]' for x in r['issues'])} | {r['swp']} | {r['ratio']} |")
    lines.append(f"| **Trung vị → k** | | | | | **{k}** |")
    (tables / "hours-calibration.md").write_text("\n".join(lines), encoding="utf-8")
    ep_lines = ["| Epic | Số issue (task lá) | Tổng SWP | Tổng giờ | Ghi chú |", "|---|---|---|---|---|"]
    for e in epics:
        note = "Ràng buộc đặc thù 完納奨励金" if e.get("constraint") else ""
        ep_lines.append(f"| [[{e['key']}]] {e['title']} | {count[e['key']]} | {tot_s[e['key']]} | {tot_h[e['key']]:g} | {note} |")
    ep_lines.append(f"| **Tổng** | **{len(swp)}** | **{sum(swp.values())}** | **{sum(hours.values()):g}** | k = {k} giờ / SWP |")
    (tables / "epic-totals.md").write_text("\n".join(ep_lines), encoding="utf-8")


def _run(batch):
    """Gửi 1 lô mutation; gql_partial tự thử lại khi gặp 502/503/504 hoặc rate limit."""
    _, errors = push.gql_partial("mutation{" + " ".join(batch) + "}")
    if errors:
        raise RuntimeError(f"ghi field lỗi: {errors[:2]}")


def write_fields(state, epics, items, swp, hours, tot_s, tot_h):
    push.assert_personal_owner(state)
    values = {}
    for key in swp:
        values[key] = (swp[key], hours[key])
    for key in tot_s:
        values[key] = (tot_s[key], round(tot_h[key], 1))
    f_swp, f_h = state["fields"]["SWP"]["id"], state["fields"]["Giờ ước lượng"]["id"]
    batch, n = [], 0
    for key, (s, h) in values.items():
        item = state["issues"][key]["item_id"]
        for fid, val in ((f_swp, s), (f_h, h)):
            batch.append(f'm{n}:updateProjectV2ItemFieldValue(input:{{projectId:"{state["project_id"]}",itemId:"{item}",'
                         f'fieldId:"{fid}",value:{{number:{val}}}}}){{projectV2Item{{id}}}}')
            n += 1
        if len(batch) >= 10:
            _run(batch)
            batch = []
    if batch:
        _run(batch)
    print(f"đã ghi SWP + giờ cho {len(values)} issue")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    payload = json.loads((WORK / "swp" / "payload-final.json").read_text(encoding="utf-8"))
    if payload["run"]["calibrationStatus"] not in ("accepted", "calibrated", "skipped"):
        sys.exit("payload chưa qua bước review / hiệu chỉnh")
    state = push.load_state()
    push.cache_field_ids(state)
    epics, items = load_backlog()
    swp, hours, k, rows = compute(payload, state)
    tot_s, tot_h, count = rollup(epics, items, swp, hours)
    write_tables(epics, items, swp, hours, k, rows, tot_s, tot_h, count)
    out = {"k_hours_per_swp": k, "refs": rows, "leaf": {key: {"swp": swp[key], "hours": hours[key]} for key in swp},
           "parent": {key: {"swp": tot_s[key], "hours": round(tot_h[key], 1), "leaves": count[key]} for key in tot_s},
           "total_swp": sum(swp.values()), "total_hours": sum(hours.values())}
    (WORK / "estimates.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"k = {k} giờ/SWP · tổng {out['total_swp']} SWP · {out['total_hours']:g} giờ")
    if "--dry-run" not in sys.argv:
        write_fields(state, epics, items, swp, hours, tot_s, tot_h)


if __name__ == "__main__":
    main()
