# Estimate — SWP và giờ cho backlog LAB-5

**Báo cáo HTML của skill chấm SWP:** [reports/swp-report.html](reports/swp-report.html) · xem trực tiếp (GitHub Pages): https://hanln-3390.github.io/sunlab-aidd-product-a-hanln/reports/swp-report.html

Skill `tkm:estimate-swp` (Takumi kit, bản 2.1.0-beta.1, nền Sun Estimate v1.7.0) chấm **177 task lá**:
- Mỗi task lá có Scope × Complexity → SWP (bảng ma trận cố định của skill).
- Issue cha và epic **không chấm riêng**: SWP của chúng là tổng các task con.
- Kết quả: **769 SWP**, trạng thái hiệu chỉnh `accepted`.
- Điểm đã ghi vào field `SWP` và `Giờ ước lượng` của mọi issue trên [Project](https://github.com/users/hanln-3390/projects/1).

## 1. Issue mẫu skill chọn để kiểm

Skill chọn 5 issue đại diện theo luật cố định trong code của skill (thấp nhất, trung vị, cao nhất, xa trung vị nhất, độ tin cậy thấp nhất), không do người hay AI tự chọn.

| Issue | Skill chấm (Scope × Complexity → SWP) | Lý do skill chọn | Bạn chốt | Lý do |
|---|---|---|---|---|
| [#51 F01-10](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/51) | 1 × 0 → **1** | thấp nhất | Giữ nguyên 1 (≈ 4 giờ) | Giữ: 1 câu hỏi cho 1 buổi họp, ghi Q&A, cập nhật ADR-009 nếu đổi; không code. 1 SWP ≈ 4 giờ đủ cho soạn câu hỏi + họp + ghi lại |
| [#178 F11-08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/178) | 3 × 1 → **4** | trung vị | Giữ nguyên 4 (≈ 15 giờ) | Giữ: 1 màn mới (K003) + 1 thao tác ghi (gửi lại có audit), trạng thái đơn giản (lọc failed). Tương đương mức 1 màn danh sách có 1 thao tác của LAB-1 |
| [#212 F15-10](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/212) | 5 × 3 → **10** | cao nhất | Giữ nguyên 10 (≈ 38 giờ) | Giữ mức khó (dựng dữ liệu giả quy mô 3 năm + kịch bản cao điểm + đo JOB-04 trước 11:00). Nhưng ≈ 38 giờ vượt ngưỡng 24 giờ → tách 'dựng dữ liệu' / 'chạy đo + báo cáo' khi lập kế hoạch Sprint 9 |
| [#28 F00-07](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/28) | 5 × 3 → **10** | xa trung vị nhất | Giữ nguyên 10 (≈ 38 giờ) | Giữ: hàng đợi + retry 1 / 5 / 15 phút + không mất việc khi tắt worker giữa chừng là việc có rủi ro vận hành (ADR-008). ≈ 38 giờ vượt 24 giờ → tách 'khung hàng đợi' / 'retry + health' khi vào Sprint 2 |
| [#66 F02-08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/66) | 1 × 0 → **1** | độ tin cậy thấp nhất | Giữ nguyên 1 (≈ 4 giờ) | Giữ: soạn checklist nháp từ prototype rồi hỏi KH. Độ tin cậy thấp chỉ vì không có discipline phù hợp cho việc làm rõ (Unknown theo contract), không phải do thiếu thông tin |

**Không sửa issue nào. Vì sao giữ nguyên:**
- PL chọn **giữ nguyên điểm skill cho cả 5 issue (accept-all)**. Quyết định đưa ra ngày 01/12/2026, trong lần hỏi duy nhất trước khi chạy chấm điểm (người làm phải rời máy, nên không review từng issue).
- Bù lại, điểm được kiểm chéo theo 2 cách:
  - Đối chiếu từng issue mẫu với spec LAB-4, ghi ở cột "Lý do" (do AI soạn; PL đã đọc và xác nhận cả 5 ngày 02/12/2026).
  - Đối chiếu với giờ LAB-1 của 9 dòng tương ứng 1-1 (§2). Tỷ lệ giờ / SWP nằm trong khoảng 2.8–8.4 giờ / SWP: 8/9 dòng ở mức 0,7–1,7 lần trung vị.
  - Riêng [#111 F07-05](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/111) (chuyển giao hàng dở dang sang kỳ sau) lệch 2,2 lần. Lý do: sau quyết định PREMISE S-02, phần việc mà dòng LAB-1 gộp chung nay chia sang [#104 F07-01b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/104) và [#134 F09A-04](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/134). Đây không phải lỗi chấm của skill, nhưng nên xem lại F07-05 khi sprint planning Sprint 6. Bỏ dòng này thì k = 3,6 thay vì 3,8 (chênh khoảng 5%), nên giữ trung vị của 9 dòng.
- Vì không có hiệu chỉnh, không phát sinh luật lan truyền nào. Các issue khác giữ nguyên điểm ban đầu.

## 2. Cách quy ra giờ

**Cách đã chọn:** quy ước đổi SWP ra giờ bằng **một hệ số k duy nhất cho mọi issue**, không ước giờ trực tiếp từng issue.

**Vì sao:**
- SWP đã là kết quả có rubric, có review và có audit trong báo cáo HTML. Ước giờ thêm một lần nữa cho từng issue là phán đoán thứ hai không có căn cứ chung, dễ lệch giữa người ước.
- Một hệ số duy nhất cho phép kiểm ngược: tổng giờ đổi theo đúng tỷ lệ với tổng SWP.
- k được neo vào dữ liệu đã cam kết với khách ở LAB-1, nên so sánh với LAB-1 (§4) là so cùng đơn vị.

**Quy tắc:**
1. Chọn các dòng estimate LAB-1 (sheet 01_BE) có issue LAB-5 tương ứng 1-1 **và** là việc làm mới (`proto:New`), để không bị lệch do tái dùng prototype. Có 9 dòng, danh sách ở [_work/hours-calibration-refs.yaml](_work/hours-calibration-refs.yaml).
2. Giờ LAB-1 của mỗi dòng = ngày × (1 + UT 0,5 + fix bug 0,3) × 7 giờ. Đây là đúng hệ số mà WBS 61,25 MM dùng.
3. **k = trung vị (giờ LAB-1 / SWP LAB-5)** của 9 dòng. Dùng trung vị để 1 dòng bất thường không kéo lệch.
4. Giờ của task lá = SWP × k, làm tròn 0,5 giờ. Giờ của story và epic = tổng task con, không làm tròn lại.
5. Áp dụng bằng script cho cả 214 issue ([scripts/write-estimates-to-project.py](scripts/write-estimates-to-project.py)), không có ngoại lệ sửa tay. Khi SWP đổi, chạy lại script là giờ đổi theo.

| Dòng LAB-1 (01_BE) | Ngày LAB-1 | Giờ LAB-1 (× 12,6) | Issue LAB-5 | SWP LAB-5 | Giờ / SWP |
|---|---|---|---|---|---|
| F02 · Job cảnh báo hết hạn 60/30 ngày | 1.5 | 18.9 | [#62 F02-06](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/62) | 6 | 3.15 |
| F02 · Import CSV gia hạn hằng năm (Q&A 12) | 1.5 | 18.9 | [#64 F02-07a](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/64) | 5 | 3.78 |
| F07 · Job phát hiện giao hàng chậm > 2 giờ | 1.5 | 18.9 | [#110 F07-04](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/110) | 6 | 3.15 |
| F07 · Chuyển giao hàng dở dang sang kỳ sau khi khóa kỳ | 2 | 25.2 | [#111 F07-05](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/111) | 3 | 8.4 |
| F08 · Xuất CSV Shift_JIS + đẩy SFTP + retry + lịch sử | 4 | 50.4 | [#126 F08-05a](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/126), [#127 F08-05b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/127) | 11 | 4.58 |
| F08 · Mở lại chốt sổ + duyệt | 2 | 25.2 | [#117 F08-03a](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/117), [#118 F08-03b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/118) | 9 | 2.8 |
| F08 · Tranh chấp: CRUD, SLA 5 ngày, nhắc quá hạn | 3 | 37.8 | [#122 F08-04a](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/122), [#123 F08-04b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/123) | 6 | 6.3 |
| F06 · Phê duyệt 2 cấp có điều kiện, ngưỡng cấu hình | 4 | 50.4 | [#95 F06-03a](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/95), [#97 F06-03c](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/97) | 10 | 5.04 |
| F00 · Dịch vụ đính kèm file (upload, giới hạn dung lượng) | 3 | 37.8 | [#184 F13-01a](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/184), [#185 F13-01b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/185), [#186 F13-01c](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/186) | 11 | 3.44 |
| **Trung vị → k** | | | | | **3.8** |

**Kết quả: k = 3.8 giờ / SWP.**
- Task lá ước 4–24 giờ (nguyên tắc ở [task-breakdown.md](task-breakdown.md) §1) tương ứng khoảng 1–6 SWP.
- **10 task lá vượt 24 giờ** (SWP ≥ 7): [#212 F15-10](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/212) 38 giờ, [#200 F14-08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/200) 38 giờ, [#50 F01-09](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/50) 38 giờ, [#28 F00-07](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/28) 38 giờ, [#198 F14-06b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/198) 34 giờ, [#213 F15-11](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/213) 30.5 giờ, [#211 F15-09](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/211) 30.5 giờ, [#210 F15-08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/210) 30.5 giờ, [#204 F15-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/204) 30.5 giờ, [#148 F09A-15](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/148) 30.5 giờ. Theo nguyên tắc chia task, các task này sẽ được tách sub-issue ở buổi sprint planning của sprint chứa chúng (đã ghi vào rủi ro / việc tiếp theo).

## 3. Tổng theo epic

| Epic | Số issue (task lá) | Tổng SWP | Tổng giờ | Ghi chú |
|---|---|---|---|---|
| [#1 E00](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/1) F00 Nền tảng chung | 17 | 86 | 326.5 |  |
| [#2 E01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/2) F01 Xác thực, phân quyền & quản trị tài khoản | 13 | 60 | 228 |  |
| [#3 E02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/3) F02 Người tham gia chợ (許可 / 承認) | 14 | 53 | 202.5 |  |
| [#4 E03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/4) F03 Tiếp nhận lot & thẩm định | 8 | 32 | 122 |  |
| [#5 E04](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/5) F04 Giao dịch thỏa thuận (相対取引) | 7 | 22 | 83.5 |  |
| [#6 E05](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/6) F05 Ghi nhận kết quả せり | 5 | 22 | 84 |  |
| [#7 E06](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/7) F06 Đính chính giao dịch (duyệt 2 cấp) | 9 | 34 | 130 |  |
| [#8 E07](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/8) F07 Giao hàng | 8 | 32 | 122 |  |
| [#9 E08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/9) F08 Đối chiếu, chốt sổ & liên kết kế toán | 15 | 60 | 228.5 |  |
| [#10 E09A](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/10) F09a 完納奨励金 — tiền thưởng thanh toán đủ và đúng hạn (ràng buộc đặc thù) | 19 | 75 | 286 | Ràng buộc đặc thù 完納奨励金 |
| [#11 E09B](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/11) F09b Phiên bản 業務規程 và tham số vận hành | 10 | 37 | 141.5 |  |
| [#12 E10](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/12) F10 Báo cáo (RPT-01〜12) | 10 | 38 | 145 |  |
| [#13 E11](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/13) F11 Thông báo | 8 | 32 | 122 |  |
| [#14 E12](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/14) F12 Audit trail | 4 | 13 | 49 |  |
| [#15 E13](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/15) F13 Chứng từ & lưu trữ | 7 | 32 | 122.5 |  |
| [#16 E14](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/16) F14 Chuyển đổi dữ liệu (migration 3 wave) | 11 | 64 | 243.5 |  |
| [#17 E15](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/17) Hạ tầng, bảo mật & NFR | 12 | 77 | 294 |  |
| **Tổng** | **177** | **769** | **2930.5** | k = 3.8 giờ / SWP |

## 4. So với estimate LAB-1

Baseline LAB-1 là **WBS 61,25 MM** (1.225 người-ngày, chưa gồm buffer 30% của file Estimation). Số được tính lại từ công thức WBS bằng [_work/extract-lab1-wbs-baseline.py](_work/extract-lab1-wbs-baseline.py). Đơn vị so là giờ (1 người-ngày = 7 giờ, 1 MM = 140 giờ):
- **Phần phát triển:** LAB-5 lấy từ backlog.
- **Phần không break thành issue** (kiểm thử hệ thống, UAT, đào tạo, hypercare, quản lý): giữ nguyên số LAB-1 (xem [task-breakdown.md](task-breakdown.md) §2).

| Phần | LAB-1 (giờ) | LAB-5 (giờ) | Chênh (giờ) | Vì sao |
|---|---|---|---|---|
| F00 Nền tảng chung → [#1 E00](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/1) | 616.0 | 326.5 | -289.5 | Khung API, audit, xác thực đã có trong prototype nên LAB-5 chỉ chuẩn hóa / bổ sung (PREMISE AS-L5-04). Dịch vụ đính kèm (LAB-1 tính ở F00) chuyển sang E13. Tăng lại một phần vì khung offline PWA tách 4 sub-issue và có khung worker ngoài Vercel (ADR-007, ADR-008) |
| F01 Xác thực & tài khoản → [#2 E01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/2) | 164.5 | 228.0 | +63.5 | Thêm MFA, khóa tạm, timeout chi tiết theo ADR-009; thêm API + màn M004 quản lý master (PREMISE S-04); thêm task test phân quyền 7 vai trò × 82 API |
| F02 Người tham gia → [#3 E02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/3) | 196.0 | 202.5 | +6.5 | Gần bằng. CRUD đã có trong prototype, nhưng thêm DT-08 rẽ nhánh theo căn cứ (ADR-006) và import CSV gia hạn (PREMISE S-01) được tách task rõ |
| F03 Lot & thẩm định → [#4 E03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/4) | 290.5 | 122.0 | -168.5 | Tiếp nhận lot, thẩm định, state machine lot đã có trong prototype (AS-L5-04); LAB-5 chỉ sửa GAP-19 / GAP-25 và làm màn tablet. Phần offline tính ở E00, ảnh ở E13 |
| F04 Giao dịch 相対 → [#5 E04](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/5) | 178.5 | 83.5 | -95.0 | confirm_trade và các API nhập / sửa / hủy là As-built, chỉ rà soát + test đồng thời (AS-L5-04) |
| F05 Kết quả せり → [#6 E05](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/6) | 92.8 | 84.0 | -8.8 | Gần bằng: ghi 1 kết quả đã có, nhưng thêm nhập gộp TRD-09 có idempotency (GAP-08) và cảnh báo hạn nhập (GAP-17) |
| F06 Đính chính → [#7 E06](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/7) | 183.8 | 130.0 | -53.8 | request_correction đã có; phần mới là duyệt cấp 2 + 赤伝 / 黒伝 (DT-03), đã tách 5 sub-issue |
| F07 Giao hàng → [#8 E07](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/8) | 232.8 | 122.0 | -110.8 | record_delivery và ngoại lệ đã có (AS-L5-04). Thêm 2 task ràng buộc 完納奨励金: ngày hoàn tất giao hàng và chuyển kỳ (PREMISE S-02) |
| F08 Đối chiếu & chốt sổ → [#9 E08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/9) | 274.8 | 228.5 | -46.2 | Khóa ngày, đối chiếu đã có; phần mới là mở lại chốt sổ (GAP-15), worker SFTP Shift_JIS (GAP-03), SLA ngày nghiệp vụ |
| F09 Tiền thưởng & quy định → [#10 E09A](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/10) + [#11 E09B](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/11) | 273.0 | 427.5 | +154.5 | Tăng: LAB-1 có 1 dòng 'engine tiền thưởng'; LAB-5 tách 完納奨励金 thành 19 task theo từng biến, thêm nhập file thanh toán (JOB-07), bộ dữ liệu vàng, đổi căn cứ kỳ (PREMISE S-02), bỏ kỳ migrate (S-03), kiểm trả đủ (AS-L5-01); E09B thêm tham số hóa 業務規程 (A-1 của LAB-4, chưa có ở LAB-1) |
| F10 Báo cáo → [#12 E10](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/12) | 358.8 | 145.0 | -213.8 | Khung báo cáo đã có; skill chấm mỗi issue 2 báo cáo thấp hơn mức 1,5 ngày / báo cáo của LAB-1. **Rủi ro ước thiếu**: 12 báo cáo chưa có thiết kế chi tiết (PREMISE AS-L5-02) nên SWP chỉ dựa trên tiêu đề / phạm vi — xem lại sau F10-01 |
| F11 Thông báo → [#13 E11](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/13) | 92.8 | 122.0 | +29.2 | Tăng: thêm outbox email có retry (GAP-04), màn K002 / K003 và API cấu hình thông báo chưa có trong thiết kế (PREMISE S-04) |
| F12 Audit → [#14 E12](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/14) | 73.5 | 49.0 | -24.5 | L001 / L002 đã có; chỉ thêm audit xem thông tin cá nhân (GAP-24), test hiệu năng và L003 |
| F13 Chứng từ → [#15 E13](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/15) | 33.2 | 122.5 | +89.2 | Tăng vì dịch vụ đính kèm chuyển từ F00 sang đây, cộng sao lưu 15 phút và lưu trữ lạnh 3 năm (JOB-08 / 09, ADR-010) mà LAB-1 chưa tách |
| F14 Migration + 2 rehearsal → [#16 E14](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/16) | 374.5 | 243.5 | -131.0 | Giảm, nhưng là **phần có rủi ro ước thiếu**: skill chấm theo cấu trúc issue, không thấy khối lượng dữ liệu bẩn của 6 nguồn Excel và 525.000 giao dịch mà LAB-1 ước theo kinh nghiệm. Giữ dự phòng trong phần chênh tổng (xem dưới) |
| Hạ tầng + NFR → [#17 E15](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/17) | 358.8 | 294.0 | -64.8 | LAB-1 dựng AWS (VPC, ECS, RDS Multi-AZ, Terraform, DR Osaka); LAB-4 đổi sang Vercel + Supabase managed (DD-05, ADR-001 / 002) nên bớt việc dựng hạ tầng; thêm worker có IP tĩnh và test hiệu năng / bảo mật tách task |
| Detail design (9 dòng 'Detail design' trong WBS sprint) | 591.5 | 0.0 | -591.5 | Đã làm ở LAB-4 (bộ spec nộp 01/12/2026). Phần thiết kế còn thiếu đã thành task Doc trong epic: F10-01, F11-04, F14-01 |
| Khởi động + basic design | 224.0 | 224.0 | +0.0 | Không break thành issue (không xuất phát từ spec LAB-4) — giữ nguyên LAB-1 |
| Kiểm thử hệ thống (test design, test theo sprint, SIT) | 693.0 | 693.0 | +0.0 | Giữ nguyên LAB-1; 2 rehearsal migration đã chuyển vào E14 |
| UAT | 1,233.8 | 1,233.8 | +0.0 | Giữ nguyên LAB-1 |
| Đào tạo & go-live (gồm cutover) | 112.0 | 112.0 | +0.0 | Giữ nguyên LAB-1; kịch bản cutover (F14-10) là tài liệu, phần chạy cutover vẫn ở đây |
| Hypercare | 266.0 | 266.0 | +0.0 | Giữ nguyên LAB-1 |
| Quản lý dự án | 1,660.8 | 1,660.8 | +0.0 | Giữ nguyên LAB-1 |
| **Tổng** | **8,575.0** (61.25 MM) | **7,120.0** (50.86 MM) | **-1,455.0** (-10.39 MM) | |

**Tổng: LAB-1 61.25 MM → LAB-5 50.86 MM (-10.39 MM).** Phần giảm chủ yếu do detail design đã làm ở LAB-4 (−591,5 giờ ≈ −4,2 MM) và tái dùng code prototype (PREMISE AS-L5-04: F03, F04, F07, F10). Phần tăng nằm đúng ở chỗ có ràng buộc đặc thù: 完納奨励金 + 業務規程 (+154,5 giờ), đính kèm / lưu trữ, thông báo và bảo mật đăng nhập. **Đề xuất của PL:** giữ cam kết 61,25 MM với khách; dùng khoảng 10,4 MM chênh làm dự phòng cho 3 rủi ro ước thiếu đã nêu (migration, 12 báo cáo chưa có thiết kế, chất lượng thật của code prototype) cho tới khi có velocity của 2–3 sprint đầu (Sprint 1 đạt 45/68 SWP).
