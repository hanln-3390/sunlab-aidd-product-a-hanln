# Estimate — SWP và giờ cho backlog LAB-5

**Báo cáo HTML của skill chấm SWP:** [reports/swp-report.html](reports/swp-report.html) · xem trực tiếp (GitHub Pages): {{var:SWP_REPORT_PAGES_URL}}

Skill `tkm:estimate-swp` (Takumi kit, bản 2.1.0-beta.1, nền Sun Estimate v1.7.0) chấm **{{var:SWP_ISSUES}} task lá**:
- Mỗi task lá có Scope × Complexity → SWP (bảng ma trận cố định của skill).
- Issue cha và epic **không chấm riêng**: SWP của chúng là tổng các task con.
- Kết quả: **{{var:SWP_TOTAL}} SWP**, trạng thái hiệu chỉnh `{{var:CALIBRATION_STATUS}}`.
- Điểm đã ghi vào field `SWP` và `Giờ ước lượng` của mọi issue trên [Project](https://github.com/users/hanln-3390/projects/1).

## 1. Issue mẫu skill chọn để kiểm

Skill chọn 5 issue đại diện theo luật cố định trong code của skill (thấp nhất, trung vị, cao nhất, xa trung vị nhất, độ tin cậy thấp nhất), không do người hay AI tự chọn.

{{table:representatives}}

**Không sửa issue nào. Vì sao giữ nguyên:**
- PL chọn **giữ nguyên điểm skill cho cả 5 issue (accept-all)**. Quyết định đưa ra ngày 01/12/2026, trong lần hỏi duy nhất trước khi chạy chấm điểm (người làm phải rời máy, nên không review từng issue).
- Bù lại, điểm được kiểm chéo theo 2 cách:
  - Đối chiếu từng issue mẫu với spec LAB-4, ghi ở cột "Lý do" (do AI soạn; PL đã đọc và xác nhận cả 5 ngày 02/12/2026).
  - Đối chiếu với giờ LAB-1 của 9 dòng tương ứng 1-1 (§2). Tỷ lệ giờ / SWP nằm trong khoảng {{var:RATIO_RANGE}}: 8/9 dòng ở mức 0,7–1,7 lần trung vị.
  - Riêng [[F07-05]] (chuyển giao hàng dở dang sang kỳ sau) lệch 2,2 lần. Lý do: sau quyết định PREMISE S-02, phần việc mà dòng LAB-1 gộp chung nay chia sang [[F07-01b]] và [[F09A-04]]. Đây không phải lỗi chấm của skill, nhưng nên xem lại F07-05 khi sprint planning Sprint 6. Bỏ dòng này thì k = 3,6 thay vì 3,8 (chênh khoảng 5%), nên giữ trung vị của 9 dòng.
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

{{table:hours-calibration}}

**Kết quả: k = {{var:K_HOURS}} giờ / SWP.**
- Task lá ước 4–24 giờ (nguyên tắc ở [task-breakdown.md](task-breakdown.md) §1) tương ứng khoảng {{var:SWP_RANGE_FOR_4_24H}} SWP.
- {{var:LEAVES_OVER_24H}}

## 3. Tổng theo epic

{{table:epic-totals}}

## 4. So với estimate LAB-1

Baseline LAB-1 là **WBS 61,25 MM** (1.225 người-ngày, chưa gồm buffer 30% của file Estimation). Số được tính lại từ công thức WBS bằng [_work/extract-lab1-wbs-baseline.py](_work/extract-lab1-wbs-baseline.py). Đơn vị so là giờ (1 người-ngày = 7 giờ, 1 MM = 140 giờ):
- **Phần phát triển:** LAB-5 lấy từ backlog.
- **Phần không break thành issue** (kiểm thử hệ thống, UAT, đào tạo, hypercare, quản lý): giữ nguyên số LAB-1 (xem [task-breakdown.md](task-breakdown.md) §2).

{{table:lab1-compare}}

**Tổng: LAB-1 {{var:LAB1_TOTAL_MM}} MM → LAB-5 {{var:LAB5_TOTAL_MM}} MM ({{var:DIFF_MM}} MM).** {{var:COMPARE_SUMMARY}}
