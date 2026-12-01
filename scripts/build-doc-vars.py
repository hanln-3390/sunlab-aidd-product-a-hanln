"""Sinh biến số liệu (_work/doc-vars.json) và bảng issue mẫu (_work/tables/representatives.md) cho docs-src.

Nguồn: _work/swp/payload-final.json, _work/estimates.json, _work/sprint1-summary.json,
       _work/representative-notes.yaml (ghi chú kiểm tra từng issue mẫu), _work/access-check.json (nếu có).
"""
import json
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[1]
WORK = REPO / "_work"
PAGES = "https://hanln-3390.github.io/sunlab-aidd-product-a-hanln/reports/swp-report.html"
REASON_VI = {"minimum": "thấp nhất", "lower-median": "trung vị", "maximum": "cao nhất", "outlier": "xa trung vị nhất",
             "split-boundary": "đề nghị tách", "lowest-confidence": "độ tin cậy thấp nhất",
             "coverage-fill": "bổ sung độ phủ", "assessor-disagreement": "2 người chấm lệch nhau", "all-issues": "tất cả"}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    payload = json.loads((WORK / "swp" / "payload-final.json").read_text(encoding="utf-8"))
    est = json.loads((WORK / "estimates.json").read_text(encoding="utf-8"))
    s1 = json.loads((WORK / "sprint1-summary.json").read_text(encoding="utf-8"))
    state = json.loads((WORK / "github-state.json").read_text(encoding="utf-8"))["issues"]
    notes = yaml.safe_load((WORK / "representative-notes.yaml").read_text(encoding="utf-8"))
    num2key = {v["number"]: k for k, v in state.items()}
    by_ref = {i["issueRef"]: i for i in payload["issues"]}
    k = est["k_hours_per_swp"]

    rows = ["| Issue | Skill chấm (Scope × Complexity → SWP) | Lý do skill chọn | Bạn chốt | Lý do |", "|---|---|---|---|---|"]
    for rep in payload["representatives"]:
        i = by_ref[rep["issueRef"]]
        key = num2key[int(rep["issueRef"].split("#")[1])]
        reasons = ", ".join(REASON_VI.get(r, r) for r in i["calibration"]["selectionReasons"])
        rows.append(f"| [[{key}]] | {i['initialScope']} × {i['initialComplexity']} → **{i['initialSWP']}** | {reasons} "
                    f"| Giữ nguyên {i['finalSWP']} (≈ {est['leaf'][key]['hours']:g} giờ) | {notes[key]} |")
    (WORK / "tables").mkdir(exist_ok=True)
    (WORK / "tables" / "representatives.md").write_text("\n".join(rows), encoding="utf-8")

    over = sorted(((v["hours"], key) for key, v in est["leaf"].items() if v["hours"] > 24), reverse=True)
    ratios = sorted(r["ratio"] for r in est["refs"])
    access = WORK / "access-check.json"
    access_text = json.loads(access.read_text(encoding="utf-8"))["text"] if access.exists() else "chưa kiểm"
    doc_vars = json.loads((WORK / "doc-vars.json").read_text(encoding="utf-8")) if (WORK / "doc-vars.json").exists() else {}
    doc_vars.update({
        "SWP_ISSUES": len(payload["issues"]), "SWP_TOTAL": sum(i["finalSWP"] for i in payload["issues"]),
        "CALIBRATION_STATUS": payload["run"]["calibrationStatus"], "K_HOURS": f"{k:g}",
        "RATIO_RANGE": f"{ratios[0]:g}–{ratios[-1]:g} giờ / SWP",
        "SWP_RANGE_FOR_4_24H": f"1–{int(24 // k)}",
        "LEAVES_OVER_24H": (f"**{len(over)} task lá vượt 24 giờ** (SWP ≥ {int(24 // k) + 1}): "
                            + ", ".join(f"[[{key}]] {h:g} giờ" for h, key in over)
                            + ". Theo nguyên tắc chia task, các task này sẽ được tách sub-issue ở buổi sprint planning của sprint chứa chúng (đã ghi vào rủi ro / việc tiếp theo)."),
        "S1_TOTAL_SWP": s1["total_swp"], "S1_DONE_SWP": s1["done_swp"],
        "S1_DONE_PCT": round(100 * s1["done_swp"] / s1["total_swp"]), "S1_REMAINING_SWP": s1["total_swp"] - s1["done_swp"],
        "S1_TOTAL_HOURS": f"{s1['total_hours']:g}",
        "SWP_REPORT_FILE": "reports/swp-report.html", "SWP_REPORT_PAGES_URL": PAGES, "INCOGNITO_CHECK": access_text,
    })
    (WORK / "doc-vars.json").write_text(json.dumps(doc_vars, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k_: doc_vars[k_] for k_ in ("SWP_TOTAL", "K_HOURS", "RATIO_RANGE", "S1_DONE_PCT")}, ensure_ascii=False))
    print("over 24h:", over)


if __name__ == "__main__":
    main()
