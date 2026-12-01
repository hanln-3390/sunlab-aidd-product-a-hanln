# Báo cáo tiến độ — Sprint 1

**Iteration trên Project:** `Sprint 1` · **Khoảng thời gian giả lập:** 11/01/2027 (thứ Hai) – 22/01/2027 (thứ Sáu), 10 ngày làm việc · **Ngày báo cáo:** 22/01/2027 · **Người lập:** PL (giả định PM-01)

> Đây là sprint giả lập. Trạng thái, ngày Done và diễn biến lấy từ kịch bản [_work/sprint1-scenario.yaml](_work/sprint1-scenario.yaml), được áp lên Project bằng [scripts/simulate-sprint1.py](scripts/simulate-sprint1.py): set Status, đóng issue Done, ghi comment diễn biến vào issue chưa xong. Các thao tác trên GitHub mang ngày làm bài thật (12/2026). Mốc ngày trong báo cáo là ngày giả lập theo lịch WBS.

**Tóm tắt cho khách hàng:**
- Sprint 1 hoàn thành **45/68 SWP (66%)**. Nền tảng chính đã xong: khung API, câu lỗi tiếng Nhật, lịch ngày nghiệp vụ, bảng tham số 業務規程, môi trường Tokyo.
- 4/7 câu hỏi mở đã được trả lời.
- Việc chưa xong được chuyển sang Sprint 2. Không ảnh hưởng mốc **duyệt basic design 22/01** và **code complete 28/05/2027**, với điều kiện workshop interface kế toán diễn ra đúng ngày **04/02/2027** (rủi ro R-01).

## 1. Trạng thái

Tính trên 21 task lá thuộc Iteration Sprint 1. Epic và story không tính để tránh đếm trùng.

| Trạng thái | Số issue | Tổng SWP | Issue | Ghi chú |
|---|---|---|---|---|
| Done | 13 | 45 | [#203 F15-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/203), [#204 F15-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/204), [#18 F00-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/18), [#19 F00-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/19), [#20 F00-03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/20), [#29 F00-08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/29), [#36 F00-12](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/36), [#151 F09B-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/151), [#153 F09B-03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/153), [#51 F01-10](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/51), [#101 F06-05](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/101), [#214 F15-12](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/214), [#67 F02-09](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/67) | Hoàn thành và đã đóng issue |
| In Review | 2 | 7 | [#32 F00-10a](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/32), [#152 F09B-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/152) | Xong code, chờ review / chờ nhập giá trị từ KH |
| In Progress | 3 | 11 | [#205 F15-03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/205), [#35 F00-11](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/35), [#66 F02-08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/66) | Đang làm, chuyển phần còn lại sang Sprint 2 |
| Blocked | 2 | 4 | [#131 F09A-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/131), [#130 F08-06](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/130) | Chờ workshop interface kế toán 04/02/2027 |
| Todo | 1 | 1 | [#150 F09A-17](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/150) | Chưa bắt đầu, chuyển sang Sprint 2 |
| **Tổng Sprint 1** | **21** | **68** | | Hoàn thành 45/68 SWP = 66% |

## 2. Burndown

![Burndown Sprint 1](reports/burndown-sprint1.svg)

| Ngày | SWP còn lại (lý tưởng) | SWP còn lại (thực tế) | Giờ còn lại (thực tế) | Số issue đã Done |
|---|---|---|---|---|
| Bắt đầu | 68 | 68 | 260 | 0 |
| 2027-01-11 | 61.2 | 68 | 260 | 0 |
| 2027-01-12 | 54.4 | 68 | 260 | 0 |
| 2027-01-13 | 47.6 | 62 | 237 | 1 |
| 2027-01-14 | 40.8 | 52 | 199 | 5 |
| 2027-01-15 | 34 | 47 | 180 | 6 |
| 2027-01-18 | 27.2 | 34 | 130 | 10 |
| 2027-01-19 | 20.4 | 29 | 111 | 11 |
| 2027-01-20 | 13.6 | 24 | 92 | 12 |
| 2027-01-21 | 6.8 | 23 | 88 | 13 |
| 2027-01-22 | 0 | 23 | 88 | 13 |

**Thực tế lệch kế hoạch ở đâu:**
- **Ngày 1–3: đường thực tế nằm trên đường lý tưởng.** Các task nền tảng (khung API, môi trường) cần vài ngày mới xong, nên SWP chưa giảm. Đây là dạng burndown bình thường của sprint đầu.
- **Ngày 4–6 giảm nhanh.** 4 câu hỏi mở được KH trả lời trong buổi họp ngày 14/01 và 18/01. Câu lỗi tiếng Nhật, dữ liệu giả và lịch ngày nghiệp vụ cùng xong.
- **Môi trường STG / PROD ([#204 F15-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/204)) trễ 2 ngày** vì chờ KH duyệt plan trả phí. Hệ quả: phần E2E của CI ([#205 F15-03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/205)) chưa chạy được trên STG.
- **Bảng tham số ([#151 F09B-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/151)) xong muộn 1 ngày** vì BE-01 làm song song khung API. Danh mục tham số ([#152 F09B-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/152)) chờ checklist từ KH tới 19/01, nên cuối sprint mới ở In Review.
- **Cuối sprint còn 23 SWP**, gồm:
  - 3 issue In Progress: 11 SWP.
  - 2 issue In Review: 7 SWP.
  - 2 issue Blocked do workshop kế toán dời sang 04/02: 4 SWP.
  - 1 issue Todo: 1 SWP.

  Tất cả chuyển sang Sprint 2. Cam kết Sprint 1 là 68 SWP / 260 giờ, thấp hơn capacity vì là sprint đầu, phải dựng môi trường và chờ câu trả lời của KH.

## 3. Rủi ro trễ tiến độ

| ID | Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|---|
| R-01 | Chưa có định dạng file thanh toán từ kế toán và chưa có định nghĩa "trả đủ" (Q-L4-03). Workshop dời sang 04/02 | [#131 F09A-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/131) (Blocked) → chặn [#133 F09A-03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/133), [#140 F09A-09a](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/140), [#141 F09A-09b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/141), [#142 F09A-09c](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/142) | Sprint 7 (12/04–23/04: epic 完納奨励金) → **code complete 28/05/2027** và SIT liên kết kế toán | Gửi KH file mẫu theo giả định AS-L5-01 để KH chuyển cho bên kế toán xác nhận trước workshop. Nếu tới 26/02 vẫn chưa có định dạng: code parser theo định dạng đề xuất, tách lớp adapter để đổi sau | BrSE-01 gửi file mẫu trước 27/01; PM-01 escalate với KH nếu 04/02 lại dời |
| R-02 | Chưa biết hệ thống kế toán có whitelist IP SFTP không (Q-L4-06) | [#130 F08-06](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/130) (Blocked), [#206 F15-04](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/206) | Sprint 2 (hạ tầng worker), Sprint 6 (JOB-06 gửi SFTP) | Vẫn cấp IP tĩnh cho worker ở Sprint 2 (chi phí nhỏ), nên đáp ứng được cả 2 khả năng | INF-01, trong Sprint 2 (trước 05/02) |
| R-03 | Sprint 2 bị dồn việc: 3 issue In Progress + 2 In Review chuyển sang, cộng 21 issue đã xếp sẵn | [#205 F15-03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/205), [#35 F00-11](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/35), [#32 F00-10a](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/32), [#152 F09B-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/152), [#66 F02-08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/66) | Sprint 2 (25/01–05/02) và Sprint 3 | Ở sprint planning 25/01: ưu tiên đóng 5 issue chuyển sang; dời [#46 F01-07](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/46) và [#61 F02-05](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/61) (màn chỉ xem, không chặn luồng khác) sang Sprint 3 nếu vượt capacity | PM-01, sprint planning 25/01 |
| R-04 | Khung kiểm thử ([#35 F00-11](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/35)) chưa xong, nên các sprint sau thiếu test DB function tự động | [#35 F00-11](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/35), [#205 F15-03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/205) | Sprint 2–3: chất lượng các DT đầu tiên (DT-08 ở Sprint 2) | QA-01 làm cặp với BE-01 2 buổi; tạm chạy test DB function bằng script cục bộ cho tới khi CI xong | QA-01 + BE-01, xong trước 29/01 |
| R-05 | Sprint 7 quá tải: 29 task, gồm toàn bộ epic 完納奨励金 và 業務規程 | [#10 E09A](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/10), [#11 E09B](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/11) | **Code complete 28/05/2027** | Kéo các task As-built chỉ cần test ([#132 F09A-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/132), [#136 F09A-06](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/136)) sang Sprint 5–6. Dời màn [#157 F09B-07](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/157) sang Sprint 8 | PM-01 chốt ở sprint planning Sprint 2 (25/01) |
