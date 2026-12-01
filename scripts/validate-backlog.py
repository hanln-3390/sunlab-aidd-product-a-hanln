"""Kiểm backlog/*.yaml và in thống kê theo epic, sprint, layer, người phụ trách.

Chạy: python scripts/validate-backlog.py
"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from backlog_loader import is_leaf, load_backlog, validate  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
epics, items = load_backlog()
errors = validate(epics, items)
leaves = [i for i in items if is_leaf(i, items)]
stories = [i for i in items if i.get("kind") == "story"]

print(f"Epic: {len(epics)} · story (issue cha): {len(stories)} · task lá: {len(leaves)} · tổng issue: {len(epics) + len(items)}")
print("\nTask lá theo epic:")
for e in epics:
    n = sum(1 for i in leaves if i["epic"] == e["key"])
    print(f"  {e['key']:5s} {n:3d}  {e['title']}")
for name, key in (("sprint", "sprint"), ("layer", "layer"), ("role", "role"), ("proto", "proto")):
    c = Counter(i[key] for i in leaves)
    print(f"\nTheo {name}: " + ", ".join(f"{k}={v}" for k, v in sorted(c.items())))
constraint = [i["key"] for i in items if i.get("constraint") or i["epic"] == "E09A"]
print(f"\nIssue mang label 完納奨励金: {len(constraint)}")
if errors:
    print("\nLỖI:")
    for err in errors:
        print("  -", err)
    sys.exit(1)
print("\nOK: không có lỗi nhất quán")
