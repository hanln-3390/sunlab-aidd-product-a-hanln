"""Render docs-src/**/*.md → cùng đường dẫn ở gốc repo.

Thay thế theo thứ tự:
  {{table:NAME}} → nội dung _work/tables/NAME.md (bảng do script sinh: estimate, burndown, trạng thái sprint…)
  {{var:NAME}}   → giá trị trong _work/doc-vars.json
  [[KEY]]        → link issue '[#N KEY](url)' theo _work/github-state.json (KEY = mã backlog, vd F09A-04, E09A)
Thiếu bảng / biến / số issue → dừng với lỗi, không render nửa vời.
"""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
WORK = REPO / "_work"
URL = "https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/{}"
TOKEN = re.compile(r"\[\[([A-Z0-9]+(?:-[0-9A-Za-z]+)?)\]\]")
TABLE = re.compile(r"\{\{table:([a-z0-9-]+)\}\}")
VAR = re.compile(r"\{\{var:([A-Za-z0-9_]+)\}\}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    issues = json.loads((WORK / "github-state.json").read_text(encoding="utf-8"))["issues"]
    vars_path = WORK / "doc-vars.json"
    doc_vars = json.loads(vars_path.read_text(encoding="utf-8")) if vars_path.exists() else {}
    missing = set()

    def table(m):
        path = WORK / "tables" / f"{m.group(1)}.md"
        if not path.exists():
            missing.add(f"table:{m.group(1)}")
            return m.group(0)
        return path.read_text(encoding="utf-8")

    def var(m):
        if m.group(1) not in doc_vars:
            missing.add(f"var:{m.group(1)}")
            return m.group(0)
        return str(doc_vars[m.group(1)])

    def issue(m):
        num = issues.get(m.group(1), {}).get("number")
        if num is None:
            missing.add(m.group(1))
            return m.group(0)
        return f"[#{num} {m.group(1)}]({URL.format(num)})"

    src_root = REPO / "docs-src"
    for src in sorted(src_root.rglob("*.md")):
        text = TOKEN.sub(issue, VAR.sub(var, TABLE.sub(table, src.read_text(encoding="utf-8"))))
        rel = src.relative_to(src_root)
        dest = REPO / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")
        print("rendered", rel.as_posix())
    if missing:
        sys.exit(f"Thiếu: {sorted(missing)}")


if __name__ == "__main__":
    main()
