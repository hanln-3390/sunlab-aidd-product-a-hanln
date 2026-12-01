# Báo cáo tiến độ — Sprint 1

**Iteration trên Project:** `Sprint 1` · **Khoảng thời gian giả lập:** 11/01/2027 (thứ Hai) – 22/01/2027 (thứ Sáu), 10 ngày làm việc · **Ngày báo cáo:** 22/01/2027 · **Người lập:** PL (giả định PM-01)

> Đây là sprint giả lập. Trạng thái, ngày Done và diễn biến lấy từ kịch bản [_work/sprint1-scenario.yaml](_work/sprint1-scenario.yaml), được áp lên Project bằng [scripts/simulate-sprint1.py](scripts/simulate-sprint1.py): set Status, đóng issue Done, ghi comment diễn biến vào issue chưa xong. Các thao tác trên GitHub mang ngày làm bài thật (12/2026). Mốc ngày trong báo cáo là ngày giả lập theo lịch WBS.

**Tóm tắt cho khách hàng:**
- Sprint 1 hoàn thành **{{var:S1_DONE_SWP}}/{{var:S1_TOTAL_SWP}} SWP ({{var:S1_DONE_PCT}}%)**. Nền tảng chính đã xong: khung API, câu lỗi tiếng Nhật, lịch ngày nghiệp vụ, bảng tham số 業務規程, môi trường Tokyo.
- 4/7 câu hỏi mở đã được trả lời.
- Việc chưa xong được chuyển sang Sprint 2. Không ảnh hưởng mốc **duyệt basic design 22/01** và **code complete 28/05/2027**, với điều kiện workshop interface kế toán diễn ra đúng ngày **04/02/2027** (rủi ro R-01).

## 1. Trạng thái

Tính trên 21 task lá thuộc Iteration Sprint 1. Epic và story không tính để tránh đếm trùng.

{{table:sprint1-status}}

## 2. Burndown

![Burndown Sprint 1](reports/burndown-sprint1.svg)

{{table:burndown}}

**Thực tế lệch kế hoạch ở đâu:**
- **Ngày 1–3: đường thực tế nằm trên đường lý tưởng.** Các task nền tảng (khung API, môi trường) cần vài ngày mới xong, nên SWP chưa giảm. Đây là dạng burndown bình thường của sprint đầu.
- **Ngày 4–6 giảm nhanh.** 4 câu hỏi mở được KH trả lời trong buổi họp ngày 14/01 và 18/01. Câu lỗi tiếng Nhật, dữ liệu giả và lịch ngày nghiệp vụ cùng xong.
- **Môi trường STG / PROD ([[F15-02]]) trễ 2 ngày** vì chờ KH duyệt plan trả phí. Hệ quả: phần E2E của CI ([[F15-03]]) chưa chạy được trên STG.
- **Bảng tham số ([[F09B-01]]) xong muộn 1 ngày** vì BE-01 làm song song khung API. Danh mục tham số ([[F09B-02]]) chờ checklist từ KH tới 19/01, nên cuối sprint mới ở In Review.
- **Cuối sprint còn {{var:S1_REMAINING_SWP}} SWP**, gồm:
  - 3 issue In Progress: 11 SWP.
  - 2 issue In Review: 7 SWP.
  - 2 issue Blocked do workshop kế toán dời sang 04/02: 4 SWP.
  - 1 issue Todo: 1 SWP.

  Tất cả chuyển sang Sprint 2. Cam kết Sprint 1 là {{var:S1_TOTAL_SWP}} SWP / {{var:S1_TOTAL_HOURS}} giờ, thấp hơn capacity vì là sprint đầu, phải dựng môi trường và chờ câu trả lời của KH.

## 3. Rủi ro trễ tiến độ

| ID | Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|---|
| R-01 | Chưa có định dạng file thanh toán từ kế toán và chưa có định nghĩa "trả đủ" (Q-L4-03). Workshop dời sang 04/02 | [[F09A-01]] (Blocked) → chặn [[F09A-03]], [[F09A-09a]], [[F09A-09b]], [[F09A-09c]] | Sprint 7 (12/04–23/04: epic 完納奨励金) → **code complete 28/05/2027** và SIT liên kết kế toán | Gửi KH file mẫu theo giả định AS-L5-01 để KH chuyển cho bên kế toán xác nhận trước workshop. Nếu tới 26/02 vẫn chưa có định dạng: code parser theo định dạng đề xuất, tách lớp adapter để đổi sau | BrSE-01 gửi file mẫu trước 27/01; PM-01 escalate với KH nếu 04/02 lại dời |
| R-02 | Chưa biết hệ thống kế toán có whitelist IP SFTP không (Q-L4-06) | [[F08-06]] (Blocked), [[F15-04]] | Sprint 2 (hạ tầng worker), Sprint 6 (JOB-06 gửi SFTP) | Vẫn cấp IP tĩnh cho worker ở Sprint 2 (chi phí nhỏ), nên đáp ứng được cả 2 khả năng | INF-01, trong Sprint 2 (trước 05/02) |
| R-03 | Sprint 2 bị dồn việc: 3 issue In Progress + 2 In Review chuyển sang, cộng 21 issue đã xếp sẵn | [[F15-03]], [[F00-11]], [[F00-10a]], [[F09B-02]], [[F02-08]] | Sprint 2 (25/01–05/02) và Sprint 3 | Ở sprint planning 25/01: ưu tiên đóng 5 issue chuyển sang; dời [[F01-07]] và [[F02-05]] (màn chỉ xem, không chặn luồng khác) sang Sprint 3 nếu vượt capacity | PM-01, sprint planning 25/01 |
| R-04 | Khung kiểm thử ([[F00-11]]) chưa xong, nên các sprint sau thiếu test DB function tự động | [[F00-11]], [[F15-03]] | Sprint 2–3: chất lượng các DT đầu tiên (DT-08 ở Sprint 2) | QA-01 làm cặp với BE-01 2 buổi; tạm chạy test DB function bằng script cục bộ cho tới khi CI xong | QA-01 + BE-01, xong trước 29/01 |
| R-05 | Sprint 7 quá tải: 29 task, gồm toàn bộ epic 完納奨励金 và 業務規程 | [[E09A]], [[E09B]] | **Code complete 28/05/2027** | Kéo các task As-built chỉ cần test ([[F09A-02]], [[F09A-06]]) sang Sprint 5–6. Dời màn [[F09B-07]] sang Sprint 8 | PM-01 chốt ở sprint planning Sprint 2 (25/01) |
