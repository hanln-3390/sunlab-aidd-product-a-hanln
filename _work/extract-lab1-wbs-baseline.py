"""Tính lại Total (Time + UT + Fix bug) từng dòng WBS LAB-1 và gom theo feature.

Công thức gốc của WBS: UT = MROUND(Time*0.5, 0.25) nếu ô UT là công thức, Fix = MROUND(Time*0.3, 0.25).
openpyxl không có giá trị cache cho các ô này nên tính lại ở đây. Xuất JSON để estimate.md dùng.
"""
import json, re, sys, warnings
from pathlib import Path
import openpyxl

warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "LAB1_ProductA" / "07_WBS_Schedule_ProductA.xlsx"
OUT = Path(__file__).resolve().parent / "lab1-wbs-baseline.json"


def mround(x, step=0.25):
    return round(round(x / step) * step, 2)


def part(cell, time, coef):
    if cell is None or time is None:
        return 0.0
    if isinstance(cell, str) and cell.startswith("="):
        return mround(time * coef)
    return float(cell or 0)


wb = openpyxl.load_workbook(SRC)
ws = wb["WBS Schedule"]
ut_coef, fix_coef = ws["I12"].value, ws["J12"].value
rows, story = [], None
for i in range(15, 95):
    if ws.cell(i, 2).value:
        story = ws.cell(i, 2).value
    task = ws.cell(i, 3).value or ""
    sub = ws.cell(i, 4).value or ""
    time = ws.cell(i, 8).value
    if not isinstance(time, (int, float)):
        continue
    ut = part(ws.cell(i, 9).value, time, ut_coef)
    fix = part(ws.cell(i, 10).value, time, fix_coef)
    label = sub or task
    m = re.search(r"\bF(\d{2})\b", label)
    feat = f"F{m.group(1)}" if m and ("BE –" in label or "FE –" in label) else None
    rows.append({"row": i, "story": story, "task": task, "subtask": sub, "role": ws.cell(i, 16).value,
                 "time": time, "ut": ut, "fix": fix, "total": round(time + ut + fix, 2), "feature": feat})

total = sum(r["total"] for r in rows)
by_feat = {}
for r in rows:
    key = r["feature"] or r["story"]
    by_feat[key] = round(by_feat.get(key, 0) + r["total"], 2)
json.dump({"total_man_days": total, "total_mm": total / 20, "rows": rows, "by_group": by_feat},
          OUT.open("w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("TOTAL md", total, "MM", total / 20)
for k, v in by_feat.items():
    print(f"{k:40s} {v:8.2f} md  {v*7:8.1f} h")
