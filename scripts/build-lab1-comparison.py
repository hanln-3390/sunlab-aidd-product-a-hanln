"""So sánh estimate LAB-5 (backlog đã chấm SWP, quy giờ) với WBS LAB-1 (61,25 MM) theo từng phần.

Nguồn: _work/lab1-wbs-baseline.json (WBS LAB-1 tính lại), _work/estimates.json (giờ theo epic),
       _work/lab1-compare-notes.yaml (lý do chênh, người viết).
Đầu ra: _work/tables/lab1-compare.md và biến tổng vào _work/doc-vars.json.
1 người-ngày = 7 giờ; 1 MM = 20 người-ngày = 140 giờ (như LAB-1).
"""
import json
import sys
from pathlib import Path

import yaml

WORK = Path(__file__).resolve().parents[1] / "_work"
H_PER_MD, H_PER_MM = 7, 140


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    base = json.loads((WORK / "lab1-wbs-baseline.json").read_text(encoding="utf-8"))
    est = json.loads((WORK / "estimates.json").read_text(encoding="utf-8"))
    notes = yaml.safe_load((WORK / "lab1-compare-notes.yaml").read_text(encoding="utf-8"))
    rows_md = {r["row"]: r for r in base["rows"]}
    by = base["by_group"]

    def lab1_hours(spec):
        md = 0.0
        for g in spec.get("groups", []):
            md += by[g]
        for r in spec.get("wbs_rows", []):
            md += rows_md[r]["total"]
        for r in spec.get("minus_wbs_rows", []):
            md -= rows_md[r]["total"]
        return md * H_PER_MD

    def lab5_hours(spec):
        if "epics" in spec:
            return sum(est["parent"][e]["hours"] for e in spec["epics"])
        return lab1_hours(spec) if spec.get("unchanged") else float(spec.get("lab5_hours", 0))

    lines = ["| Phần | LAB-1 (giờ) | LAB-5 (giờ) | Chênh (giờ) | Vì sao |", "|---|---|---|---|---|"]
    t1 = t5 = 0.0
    for part in notes["parts"]:
        h1, h5 = lab1_hours(part), lab5_hours(part)
        t1, t5 = t1 + h1, t5 + h5
        diff = h5 - h1
        lines.append(f"| {part['name']} | {h1:,.1f} | {h5:,.1f} | {diff:+,.1f} | {part['why']} |")
    lines.append(f"| **Tổng** | **{t1:,.1f}** ({t1 / H_PER_MM:.2f} MM) | **{t5:,.1f}** ({t5 / H_PER_MM:.2f} MM) | **{t5 - t1:+,.1f}** ({(t5 - t1) / H_PER_MM:+.2f} MM) | |")
    (WORK / "tables").mkdir(exist_ok=True)
    (WORK / "tables" / "lab1-compare.md").write_text("\n".join(lines), encoding="utf-8")
    vars_path = WORK / "doc-vars.json"
    doc_vars = json.loads(vars_path.read_text(encoding="utf-8")) if vars_path.exists() else {}
    doc_vars.update(LAB1_TOTAL_H=f"{t1:,.1f}", LAB1_TOTAL_MM=f"{t1 / H_PER_MM:.2f}",
                    LAB5_TOTAL_H=f"{t5:,.1f}", LAB5_TOTAL_MM=f"{t5 / H_PER_MM:.2f}",
                    DIFF_MM=f"{(t5 - t1) / H_PER_MM:+.2f}")
    vars_path.write_text(json.dumps(doc_vars, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"LAB-1 {t1:,.1f} h ({t1 / H_PER_MM:.2f} MM) · LAB-5 {t5:,.1f} h ({t5 / H_PER_MM:.2f} MM)")
    if abs(t1 / H_PER_MM - 61.25) > 0.01:
        sys.exit("Tổng LAB-1 không bằng 61,25 MM — kiểm lại cách gom phần")


if __name__ == "__main__":
    main()
