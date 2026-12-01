"""Bước 2 của skill tkm:estimate-swp: gộp output các worker (_work/swp/out-batch-00N.json) thành payload chuẩn,
kiểm bằng validator của skill và chọn issue đại diện (deterministic).

Kết quả: _work/swp/payload.json (đã có representatives), in danh sách đại diện để người review.
"""
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKILL = REPO.parent / ".claude/skills/tkm/skills/estimate-swp/scripts"
SWP = REPO / "_work" / "swp"
PY = sys.executable
# Script con của skill phải đọc / ghi UTF-8 (Windows mặc định dùng bảng mã hệ thống)
CHILD_ENV = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
ASSESS_FIELDS = ("primaryDiscipline", "workType", "scopeSignature", "complexitySignature", "initialScope",
                 "initialComplexity", "initialSWP", "confidence", "evidenceStatus", "rationale", "assumptions",
                 "gaps", "supportingEvidence", "splitRecommended", "splitReason")


def cli(*args):
    res = subprocess.run([PY, str(SKILL / "estimate_swp.py"), *args], capture_output=True, text=True, encoding="utf-8", env=CHILD_ENV)
    if res.returncode != 0:
        sys.exit(f"estimate_swp {args[0]} lỗi:\n{res.stdout}\n{res.stderr}")
    return res.stdout


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    selection = json.loads((SWP / "selection.json").read_text(encoding="utf-8"))
    by_ref = {}
    for out in sorted(SWP.glob("out-batch-*.json")):
        data = json.loads(out.read_text(encoding="utf-8"))
        for a in data["assessments"]:
            if a["issueRef"] in by_ref:
                sys.exit(f"trùng đánh giá {a['issueRef']}")
            by_ref[a["issueRef"]] = a
    issues = []
    for row in selection["selectedIssues"]:
        a = by_ref.get(row["issueRef"])
        if a is None:
            sys.exit(f"thiếu đánh giá cho {row['issueRef']}")
        item = dict(row)
        item.update({k: a[k] for k in ASSESS_FIELDS})
        item.update(finalScope=a["initialScope"], finalComplexity=a["initialComplexity"], finalSWP=a["initialSWP"],
                    calibration={"isRepresentative": False, "selectionReasons": [], "approvedScope": None,
                                 "approvedComplexity": None, "issueSpecific": False, "matchedRuleId": None,
                                 "scopeBandDelta": 0, "complexityBandDelta": 0, "saturated": False,
                                 "status": "unchanged"})
        issues.append(item)
    extra = set(by_ref) - {r["issueRef"] for r in selection["selectedIssues"]}
    if extra:
        sys.exit(f"đánh giá thừa: {sorted(extra)}")
    payload = {
        "schemaVersion": "2.0", "scoringModel": "standard-work-point", "scoringModelVersion": "swp-matrix-v2",
        "run": {"sourceFamily": "github", "sourceLabel": "hanln-3390 project 1 (Product A LAB-5)",
                "sourceUrl": "https://github.com/users/hanln-3390/projects/1", "project": "1", "period": None,
                "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "calibrationStatus": "pending", "processingLevel": "medium",
                "assessors": {"primary": {"aiModel": "sonnet", "mode": "worker"}},
                "selection": selection["selection"]},
        "issues": issues, "parents": selection["selectedParents"], "representatives": [], "corrections": [],
        "calibrationRules": [],
        "caveats": [
            "Takumi composition: confidence=fallback; ask-expert=not-needed",
            "Không truy vấn KPI Insight (người dùng chỉ cho thao tác trên tài khoản GitHub cá nhân) → existingEstimateCheck = unavailable, không push KPI.",
            "8 task Clarify được worker chấm discipline Unknown nhưng confidence medium; main agent sửa confidence = low theo contract (Unknown ⇒ low), không đổi Scope / Complexity / SWP.",
            "Worker là agent đọc file batch / ghi file kết quả thay cho worker không tool, để không dán ~200KB dữ liệu qua prompt; mọi output đi qua validator của skill.",
        ],
    }
    path = SWP / "payload.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    cli("validate", str(path))
    selected = json.loads(cli("select", str(path)))
    path.write_text(json.dumps(selected, ensure_ascii=False, indent=1), encoding="utf-8")
    total = sum(i["initialSWP"] for i in selected["issues"])
    print(f"issues={len(selected['issues'])} parents={len(selected['parents'])} tổng SWP ban đầu={total}")
    for rep in selected["representatives"]:
        issue = next(i for i in selected["issues"] if i["issueRef"] == rep["issueRef"])
        print(json.dumps({"ref": rep["issueRef"], "title": issue["title"], "swp": issue["initialSWP"],
                          "S": issue["initialScope"], "C": issue["initialComplexity"],
                          "reasons": rep.get("selectionReasons") or issue["calibration"]["selectionReasons"],
                          "rationale": issue["rationale"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
