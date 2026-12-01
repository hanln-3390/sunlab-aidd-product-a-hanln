"""Đối chiếu mã spec LAB-4 (màn, API, DT, GAP, JOB, ADR, Q-L4) với backlog: mã nào nằm ở issue nào, mã nào chưa có issue.

Nguồn tập mã đầy đủ: _work/spec-universe.json (sinh 1 lần từ LAB-4 bằng --refresh-universe khi có thư mục LAB4_ProductA cạnh repo).
Kết quả: _work/spec-coverage.json + in bảng tóm tắt.
"""
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from backlog_loader import load_backlog  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
UNIVERSE = REPO / "_work" / "spec-universe.json"
OUT = REPO / "_work" / "spec-coverage.json"
LAB4 = REPO.parent / "LAB4_ProductA"
API_PREFIX = "AUTH|COM|ATT|PTY|LOT|TRD|COR|DEL|STL|DSP|INC|RUL|RPT|AUD|ADM"
RANGE = re.compile(rf"\b({API_PREFIX}|DT|GAP|JOB|ADR|Q-L4)-(\d+)\s*[~〜–-]\s*(?:\1-)?(\d+)\b")
SCREEN_RANGE = re.compile(r"\b([A-N])(\d{3})\s*[–~〜-]\s*([A-N])?(\d{3})\b")
SINGLE = re.compile(rf"\b(?:{API_PREFIX})-\d{{2}}\b|\bDT-0\d\b|\bGAP-\d{{2}}\b|\bJOB-\d{{2}}\b|\bADR-\d{{3}}\b|\bQ-L4-\d{{2}}\b|\b[A-N]\d{{3}}\b")


def refresh_universe():
    apis = yaml.safe_load((LAB4 / "_work/screen-spec/api-list.yaml").read_text(encoding="utf-8"))["apis"]
    gap = (LAB4 / "specs/02_For Internal/02_Spec&Design/02_System Architecture/prototype-gap.md").read_text(encoding="utf-8")
    screens = [l.split("|")[0].strip() for l in (REPO / "_work" / "screen-ids.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    uni = {
        "API": [a[0] for a in apis],
        "Screen": screens,
        "DT": [f"DT-0{i}" for i in range(1, 9)],
        "GAP": sorted(set(re.findall(r"\bGAP-\d{2}\b", gap))),
        "JOB": [f"JOB-{i:02d}" for i in range(1, 11)],
        "ADR": [f"ADR-{i:03d}" for i in range(1, 11)],
        "Q-L4": [f"Q-L4-{i:02d}" for i in range(1, 8)],
    }
    UNIVERSE.write_text(json.dumps(uni, ensure_ascii=False, indent=1), encoding="utf-8")
    return uni


def expand(text):
    found = set()
    for m in RANGE.finditer(text):
        pre, a, b = m.group(1), int(m.group(2)), int(m.group(3))
        width = len(m.group(2))
        found.update(f"{pre}-{i:0{width}d}" for i in range(a, b + 1))
    for m in SCREEN_RANGE.finditer(text):
        l1, a, l2, b = m.group(1), int(m.group(2)), m.group(3) or m.group(1), int(m.group(4))
        if l1 == l2:
            found.update(f"{l1}{i:03d}" for i in range(a, b + 1))
    found.update(SINGLE.findall(text))
    return found


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    uni = refresh_universe() if "--refresh-universe" in sys.argv else json.loads(UNIVERSE.read_text(encoding="utf-8"))
    epics, items = load_backlog()
    where = {}
    for it in items:
        text = " ".join(str(s) for s in it.get("specs", [])) + " " + it["title"] + " " + " ".join(it.get("scope", []))
        for code in expand(text):
            where.setdefault(code, []).append(it["key"])
    for ep in epics:
        for code in expand(" ".join(str(s) for s in ep["specs"])):
            where.setdefault(code, []).append(ep["key"])
    report = {}
    for group, codes in uni.items():
        covered = {c: sorted(set(where[c])) for c in codes if c in where}
        missing = [c for c in codes if c not in where]
        report[group] = {"total": len(codes), "covered": len(covered), "missing": missing, "map": covered}
        print(f"{group:7s} {len(covered):3d}/{len(codes):3d}  chưa có issue: {missing}")
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    write_appendix(report, items)


def write_appendix(report, items):
    """docs-src/appendix/spec-to-issue.md — chỉ liệt kê issue (bỏ epic) cho từng mã spec."""
    names = {i["key"]: i["title"] for i in items}
    lines = ["# Phụ lục — mã spec LAB-4 → issue", "",
             "Sinh tự động bởi `scripts/build-spec-coverage.py`. Chỉ tính issue, không tính mô tả epic.", ""]
    for group, v in report.items():
        lines += [f"## {group} ({v['covered']}/{v['total']})", "", "| Mã | Issue |", "|---|---|"]
        for code, keys in v["map"].items():
            refs = ", ".join(f"[[{k}]]" for k in keys if k in names)
            lines.append(f"| {code} | {refs} |")
        lines.append("")
    path = REPO / "docs-src" / "appendix" / "spec-to-issue.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
