"""Đọc backlog/*.yaml thành danh sách epic + item, kiểm tính nhất quán, và dựng nội dung issue.

Dùng chung cho validate-backlog.py và push-backlog-to-github.py.
"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[1]
BACKLOG_DIR = REPO / "backlog"
LAYERS = {"BE", "FE", "QA", "Infra", "Doc", "Clarify"}
PROTOS = {"As-built", "Modify", "New"}
SPRINTS = [f"S{i}" for i in range(1, 10)] + ["SIT", "UAT"]
ROLES = {"PM-01", "BrSE-01", "BE-01", "BE-02", "BE-03", "BE-04", "FE-01", "FE-02", "QA-01", "QA-02", "INF-01"}
CONSTRAINT_LABEL = "constraint:完納奨励金"


def load_backlog():
    """Trả về (epics, items). Item giữ thứ tự khai báo; mỗi item có thêm khóa 'epic'."""
    epics, items = [], []
    for path in sorted(BACKLOG_DIR.glob("*.yaml")):
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        groups = doc["epics"] if "epics" in doc else [doc]
        for group in groups:
            epic = dict(group["epic"], source=path.name)
            epics.append(epic)
            for raw in group["items"]:
                items.append(dict(raw, epic=epic["key"]))
    return epics, items


def is_leaf(item, items):
    return item.get("kind") != "story" and not any(i.get("parent") == item["key"] for i in items)


def validate(epics, items):
    errors = []
    keys = [i["key"] for i in items]
    dupes = {k for k in keys if keys.count(k) > 1}
    if dupes:
        errors.append(f"key trùng: {sorted(dupes)}")
    by_key = {i["key"]: i for i in items}
    for it in items:
        k = it["key"]
        if it.get("parent") and it["parent"] not in by_key:
            errors.append(f"{k}: parent {it['parent']} không tồn tại")
        if it.get("parent") and by_key.get(it["parent"], {}).get("kind") != "story":
            errors.append(f"{k}: parent {it['parent']} không phải story")
        for d in it.get("deps", []):
            if d not in by_key:
                errors.append(f"{k}: deps {d} không tồn tại")
        if it.get("kind") == "story":
            if not any(c.get("parent") == k for c in items):
                errors.append(f"{k}: story không có sub-issue")
            continue
        if it.get("layer") not in LAYERS:
            errors.append(f"{k}: layer sai {it.get('layer')}")
        if it.get("proto") not in PROTOS:
            errors.append(f"{k}: proto sai {it.get('proto')}")
        if it.get("role") not in ROLES:
            errors.append(f"{k}: role sai {it.get('role')}")
        if it.get("sprint") not in SPRINTS:
            errors.append(f"{k}: sprint sai {it.get('sprint')}")
        if not it.get("scope") or not it.get("done"):
            errors.append(f"{k}: thiếu scope / done")
    return errors


def labels_for(item, epic):
    if item.get("kind") == "story":
        labels = ["type:story"]
    else:
        labels = ["type:task", f"layer:{item['layer']}", f"proto:{item['proto']}"]
        if item["layer"] == "Clarify":
            labels.append("type:clarify")
    if item.get("constraint") or epic.get("constraint"):
        labels.append(CONSTRAINT_LABEL)
    return labels


def _bullets(lines):
    return "\n".join(f"- {x}" for x in lines)


def render_epic_body(epic, child_keys):
    parts = [
        f"**Epic {epic['key']}** · tương ứng LAB-1: `{epic['lab1']}`",
        "",
        "## Mục tiêu",
        epic["summary"],
        "",
        "## Spec LAB-4 tham chiếu",
        ", ".join(str(s) for s in epic["specs"]),
        "",
        f"Số issue con trực tiếp: {len(child_keys)}. Danh sách đầy đủ ở tab Sub-issues.",
    ]
    if epic.get("constraint"):
        parts += ["", "> Ràng buộc đặc thù của đề: mỗi biến của 完納奨励金 là một issue riêng (xem task-breakdown.md §3)."]
    return "\n".join(parts)


def render_item_body(item, epic, ref_of):
    """ref_of(key) -> chuỗi tham chiếu (vd '#12 F00-04' hoặc 'F00-04' khi chưa có số)."""
    head = [f"**Mã backlog:** `{item['key']}` · **Epic:** {ref_of(epic['key'])}"]
    if item.get("parent"):
        head.append(f"**Issue cha:** {ref_of(item['parent'])}")
    if item.get("kind") == "story":
        body = head + ["", "## Phạm vi", _bullets(item.get("scope", ["Gom các sub-issue bên dưới thành 1 luồng nghiệp vụ hoàn chỉnh"])),
                       "", "## Spec LAB-4", ", ".join(str(s) for s in item["specs"]),
                       "", "Xong khi mọi sub-issue xong và luồng chạy được end-to-end trên STG."]
        return "\n".join(body)
    head.append(f"**Loại:** {item['layer']} · **So với prototype LAB-2:** {item['proto']} · **Phụ trách (giả định):** {item['role']}")
    body = head + [
        "",
        "## Việc cần làm",
        _bullets(item["scope"]),
        "",
        "## Spec tham chiếu",
        ", ".join(str(s) for s in item["specs"]),
    ]
    if item.get("deps"):
        body += ["", "## Phụ thuộc", ", ".join(ref_of(d) for d in item["deps"])]
    body += [
        "",
        "## Tiêu chí xong (riêng)",
        _bullets(item["done"]),
        "",
        "Định nghĩa xong chung: xem `task-breakdown.md` §1.",
    ]
    if item.get("constraint") or epic.get("constraint"):
        body += ["", "> Thuộc ràng buộc đặc thù 完納奨励金 — tách riêng, không gộp vào task lớn."]
    return "\n".join(body)


def title_for(item):
    return f"{item['key']} · {item['title']}"


def epic_title(epic):
    return f"[Epic] {epic['key']} · {epic['title']}"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    e, i = load_backlog()
    print(len(e), "epics,", len(i), "items")
