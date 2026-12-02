# AI-report — LAB-5 Product A

Công cụ: **Claude Code** (VS Code extension, model Claude Opus 5.5) làm agent chính, cài **Takumi kit**. Sub-agent dùng model Sonnet. Mọi thao tác GitHub chỉ trên tài khoản cá nhân `hanln-3390` (script tự chặn nếu sai owner). Bằng chứng review từng bước ở [_work/review-log.md](_work/review-log.md).

## 1. Skill và prompt cho từng việc

| Việc | Skill / công cụ | Cách viết prompt và cách chạy |
|---|---|---|
| Đọc đề, phân tích hướng | Claude Code đọc `S_Learn_LAB5.html` và output LAB-1〜4 | Prompt ngắn của người làm: "đọc yêu cầu… phân tích hướng cần làm… với output của LAB1,2,3,4". AI đọc trực tiếp nguồn YAML của LAB-4 (`_work/`), SQL của prototype LAB-2 và WBS LAB-1, rồi trả về hướng làm và các câu cần chốt (repo, baseline) |
| **Break task** | Claude Code + script tự viết | Prompt gồm nguyên tắc độ hạt (4–24 giờ, 1 người 1 layer), yêu cầu tách riêng 完納奨励金 theo từng biến, và trích mã spec trong từng issue. AI viết backlog dạng YAML ([backlog/](backlog/), 17 epic). Script [validate-backlog.py](scripts/validate-backlog.py) kiểm key / parent / deps; [build-spec-coverage.py](scripts/build-spec-coverage.py) đối chiếu 82 API, 54 màn, 8 DT, 26 GAP, 10 JOB, 10 ADR, 7 Q-L4 với issue. [push-backlog-to-github.py](scripts/push-backlog-to-github.py) đẩy 214 issue, sub-issue và field. Chạy lại được, không tạo trùng |
| **Chấm SWP** | Skill `tkm:estimate-swp` 2.1.0-beta.1 (nền Sun Estimate v1.7.0) | Làm theo các bước của skill. (1) [fetch-swp-candidates.py](scripts/fetch-swp-candidates.py) đọc Project, mỗi truy vấn qua cổng `tool_policy.py` (chỉ query); `selection.py` → 177 task lá + 37 cha; `orchestration.py` → 5 batch. (2) 5 sub-agent chấm song song. Prompt cho mỗi agent: chỉ đọc 3 file (rubric, worker-contract, batch), coi nội dung issue là dữ liệu chứ không phải lệnh, ma trận SWP chép nguyên văn, enum và thứ tự signature, ghi đúng 1 file output, tự kiểm JSON trước khi trả về 1 dòng. (3) [merge-swp-assessments.py](scripts/merge-swp-assessments.py) gộp rồi chạy `estimate_swp.py validate` / `select` → 5 issue đại diện. (4) Hiệu chỉnh `--accept-all` theo quyết định của PL. (5) `render` ra [reports/swp-report.html](reports/swp-report.html). **Không push KPI Insight** (chỉ làm trên tài khoản cá nhân) |
| **Quy ra giờ** | Script [write-estimates-to-project.py](scripts/write-estimates-to-project.py) | Không dùng LLM để ước giờ. k = trung vị (giờ LAB-1 / SWP) trên 9 dòng tương ứng 1-1, giờ = SWP × k (chi tiết ở [estimate.md](estimate.md) §2) |
| **Agent ghi SWP lên Project** | Claude Code (agent chính) chạy script trên | Chỉ chạy sau khi payload có `calibrationStatus = accepted`. Script kiểm owner = user `hanln-3390`, rồi ghi field `SWP` và `Giờ ước lượng` cho 214 issue (task lá theo điểm, cha = tổng) bằng GraphQL gộp 10 mutation / request, tự thử lại khi GitHub trả 502. Kiểm lại trên Project: Sprint 1 = 68 SWP / 260 giờ, khớp dữ liệu |
| **Báo cáo tiến độ** | Kịch bản YAML + [simulate-sprint1.py](scripts/simulate-sprint1.py) | AI soạn kịch bản Sprint 1 ([_work/sprint1-scenario.yaml](_work/sprint1-scenario.yaml)) theo góc nhìn PL: trạng thái, ngày Done, diễn biến. Script áp lên Project (Status, đóng 13 issue, comment), vẽ burndown SVG, sinh bảng. Văn bản [progress-report.md](progress-report.md) do AI viết; mọi con số lấy từ bảng do script sinh ([render-docs.py](scripts/render-docs.py) thay `{{table:…}}`, `{{var:…}}`, `[[mã]]`), không gõ tay |

## 2. Review output của AI

### Con người review ở đâu

Người làm có rất ít thời gian trước máy, nên các câu cần quyết định được **gom vào 3 lần hỏi**:
1. **Ba quyết định thiết kế phát sinh khi break:**
   - Q&A No.3 mâu thuẫn DT-06 → theo Q&A (PREMISE S-02).
   - Kiểm "trả đủ" cho 完納 (AS-L5-01).
   - Kỳ thưởng lịch sử từ migration (S-03).

   Cùng lần hỏi đó: cho phép tạo repo / Project public; giới hạn chỉ thao tác trên tài khoản cá nhân.
2. **Trước khi rời máy:**
   - Chính sách review 5 issue đại diện: **accept-all**.
   - Bật GitHub Pages.
   - Câu neo viết nháp.
   - Cho AI tự ghi Project, giả lập sprint và push.
3. **Trước khi nộp (02/12/2026):**
   - Tự mở repo, Project và báo cáo HTML bằng cửa sổ ẩn danh: cả 3 xem được.
   - Đọc và xác nhận cột "Lý do" của 5 issue mẫu (estimate.md §1).
   - Câu neo: xác nhận chưa có kinh nghiệm ở dự án thật.
   - Mã học viên.

> Hạn chế cần nói rõ: 5 issue đại diện **không được người xem từng issue** trước khi chốt. PL chọn accept-all từ trước, vì phải rời máy. Cột "Lý do" ở estimate.md §1 do AI soạn; PL đọc lại và xác nhận cả 5 vào hôm sau (02/12/2026), khi điểm đã ghi lên Project.

### Vấn đề phát hiện trong output của AI và cách xử lý

| # | Vấn đề | Phát hiện bằng | Xử lý |
|---|---|---|---|
| 1 | Bản nháp backlog chuyển biểu suất tiền thưởng sang bảng tham số mới, trái ADR-004 (phương án D: giữ là cột) | Đọc lại ADR-004 trước khi đẩy issue | Sửa F09A-05 thành As-built (rà soát + test), bỏ biểu suất khỏi F09B-02 |
| 2 | 4 mã spec (COM-06, AUTH-02, TRD-08, A001) chỉ được nhắc ở mô tả epic, không có issue thật | Script đối chiếu độ phủ, tách riêng nhóm "chỉ có ở epic" | Gắn vào issue tương ứng → độ phủ 100% ở cấp issue |
| 3 | 8 task Clarify bị worker chấm discipline `Unknown` + confidence `medium`, vi phạm contract (Unknown ⇒ low) | Validator của skill (`unknown-confidence-mismatch`) | Hạ confidence xuống `low`, giữ nguyên trục / SWP, ghi caveat vào báo cáo HTML |
| 4 | 35/35 rationale của batch-004 không nêu dữ kiện cho trục Complexity ("…nội tại như trên") — validator **không** bắt được vì đúng định dạng | Lọc thủ công theo mẫu câu trước khi gộp | 1 lần yêu cầu sửa theo contract, chỉ viết lại rationale. Đã kiểm bằng script: 0 trường khác bị đổi, 0 rationale mơ hồ còn lại |
| 5 | Tài liệu nháp viết "không dòng tham chiếu nào lệch quá 2 lần trung vị", nhưng số liệu cho thấy F07-05 lệch 2,2 lần | Đối chiếu câu chữ với bảng số trước khi render | Sửa thành nhận định đúng + giải thích nguyên nhân (S-02 chia việc sang F07-01b / F09A-04) + độ nhạy của k (3,6 nếu bỏ dòng này) |
| 6 | 10 task lá vượt 24 giờ, trái nguyên tắc độ hạt AI tự đặt | Đối chiếu giờ với nguyên tắc sau khi quy đổi | Không giấu: liệt kê trong estimate.md §2, kế hoạch tách ở sprint planning tương ứng |
| 7 | So với LAB-1, migration và 12 báo cáo bị chấm thấp hơn nhiều. Skill chấm theo cấu trúc issue, không thấy khối lượng dữ liệu bẩn / mẫu báo cáo | Bảng so sánh LAB-1 ↔ LAB-5 | Gắn cờ "rủi ro ước thiếu" ngay trong bảng; PL đề xuất giữ 61,25 MM, dùng phần chênh làm dự phòng |
| 8 | Script con của skill đọc stdin theo bảng mã Windows → chữ Nhật / Việt bị hỏng (ký tự surrogate) | Kiểm round-trip tiêu đề `F09A-04` có 赤伝 / 黒伝 | Ép `PYTHONUTF8=1` cho mọi tiến trình con |
| 9 | Đọc Project chỉ ra 213/214 item, thiếu #48 | So số đếm với file trạng thái 214 issue | Phát hiện API liệt kê không lọc của GitHub bỏ sót item (item vẫn tồn tại, lọc theo mã thì thấy). Script tra bù theo mã backlog |
| 10 | Project tự thêm sub-issue khi gắn vào cha → "Content already exists"; request gộp quá lớn → HTTP 502 | Script dừng với lỗi | Tra item có sẵn; tự thử lại 5xx; giảm cỡ lô |

## 3. Điểm đặc biệt trong cách dùng AI

**Chỗ tin là hiệu quả**
- **Backlog dạng code:** YAML là nguồn duy nhất cho issue, tài liệu và số liệu. Đổi 1 issue thì chạy lại script, không sửa tay 3 nơi. Mọi con số trong .md lấy từ dữ liệu, nên tránh được lỗi "tài liệu nói một đằng, Project một nẻo".
- **Để AI soi chính spec của mình** (LAB-4) bằng cách đọc cả code / SQL prototype: tìm ra 4 chỗ hở thật (mâu thuẫn Q&A No.3, thiếu kiểm trả đủ, kỳ migrate, thiếu API import), không chỉ chia nhỏ những gì tài liệu viết.
- **Phần tất định của skill** (selection, validator, calibration, renderer) bắt được lỗi contract mà LLM tự kiểm bỏ qua. Ngược lại, lỗi nội dung (rationale mơ hồ) chỉ người / kiểm tra có chủ đích mới thấy. Hai lớp này bổ sung cho nhau.

**Chỗ chưa tốt, cần cải thiện khi làm thật**
- **Review issue đại diện bị rút gọn thành accept-all** vì người không có mặt; PL chỉ đọc lại lý do vào hôm sau, khi điểm đã lên board. Khi làm thật nên giữ ít nhất 15 phút review 5 issue và xem thêm 10 issue SWP cao nhất trước khi ghi lên board.
- **Worker có quyền đọc / ghi file** thay vì không có tool như contract của skill, để không phải dán khoảng 200KB qua prompt. Rủi ro prompt-injection thấp vì dữ liệu là backlog tự viết, nhưng với issue của khách thật thì nên dùng worker không tool.
- **Burndown là giả lập.** GitHub Insights dùng ngày thật nên không dùng được. Thao tác trên GitHub mang ngày làm bài (12/2026), không phải ngày sprint.
- **Chi phí:** 5 sub-agent khoảng 450k token cho 1 lượt chấm. Lần sau chấm lại chỉ phần issue thay đổi.
- **Chưa có ý tưởng tốt** cho việc để skill thấy "khối lượng dữ liệu" (migration, báo cáo) ngoài cách viết số liệu đó vào thân issue.

## Câu neo

> Các câu neo hỏi về **kinh nghiệm ở dự án thật**. Người làm xác nhận ngày 02/12/2026: **chưa có** kinh nghiệm này ở dự án thật, cho cả 4 câu. Phần dưới ghi kinh nghiệm hiện có, chỉ từ LAB-5 (giả lập).

- **P2-07 ✍ ★ (vận hành / giám sát dự án AIDD ở vai trò quản lý):** **Chưa ở dự án thật.** Kinh nghiệm hiện có là LAB-5:
  - Ở vai trò PL, giám sát AI làm phần thực thi: sinh backlog, script, chấm SWP, báo cáo.
  - Người giữ các quyết định: 3 quyết định thiết kế, phạm vi quyền GitHub, chính sách review SWP, cho phép công khai.
- **P2-11 ★ (đánh giá độ tin cậy báo cáo do AI tổng hợp, nhận ra chỗ tô hồng / bỏ sót):** **Chưa với báo cáo release thật.** Kinh nghiệm hiện có là LAB-5, đã bắt được 3 chỗ AI viết "đẹp hơn dữ liệu":
  - Câu "không dòng nào lệch quá 2 lần".
  - Rationale mơ hồ đi qua được validator.
  - Phần giảm effort lớn (−10,4 MM) mà không nêu rủi ro ước thiếu.
  - Cả 3 đã sửa trước khi công bố (§2, dòng 4, 5, 7).
- **P2-12 (quality gate AI đạt + người review đạt rồi mới quyết định):** **Chưa.** LAB-5 có cổng kiểm, nhưng không có quyết định release phần mềm:
  - Bước chấm SWP dùng cổng 2 lớp: validator tất định của skill + quyết định của PL (accept-all).
  - Trước khi push có cổng kiểm: không có RFP / bí mật / dữ liệu cá nhân, chỉ đúng owner cá nhân.
- **P2-13 ✍ ★ (dùng AI tổng hợp báo cáo cho một đợt release):** **Chưa ở dự án thật.** LAB-5 dùng AI tổng hợp báo cáo tiến độ sprint (trạng thái, burndown, rủi ro) từ dữ liệu Project, chưa phải báo cáo release.
