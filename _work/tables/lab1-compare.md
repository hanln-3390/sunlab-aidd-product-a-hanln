| Phần | LAB-1 (giờ) | LAB-5 (giờ) | Chênh (giờ) | Vì sao |
|---|---|---|---|---|
| F00 Nền tảng chung → [[E00]] | 616.0 | 326.5 | -289.5 | Khung API, audit, xác thực đã có trong prototype nên LAB-5 chỉ chuẩn hóa / bổ sung (PREMISE AS-L5-04). Dịch vụ đính kèm (LAB-1 tính ở F00) chuyển sang E13. Tăng lại một phần vì khung offline PWA tách 4 sub-issue và có khung worker ngoài Vercel (ADR-007, ADR-008) |
| F01 Xác thực & tài khoản → [[E01]] | 164.5 | 228.0 | +63.5 | Thêm MFA, khóa tạm, timeout chi tiết theo ADR-009; thêm API + màn M004 quản lý master (PREMISE S-04); thêm task test phân quyền 7 vai trò × 82 API |
| F02 Người tham gia → [[E02]] | 196.0 | 202.5 | +6.5 | Gần bằng. CRUD đã có trong prototype, nhưng thêm DT-08 rẽ nhánh theo căn cứ (ADR-006) và import CSV gia hạn (PREMISE S-01) được tách task rõ |
| F03 Lot & thẩm định → [[E03]] | 290.5 | 122.0 | -168.5 | Tiếp nhận lot, thẩm định, state machine lot đã có trong prototype (AS-L5-04); LAB-5 chỉ sửa GAP-19 / GAP-25 và làm màn tablet. Phần offline tính ở E00, ảnh ở E13 |
| F04 Giao dịch 相対 → [[E04]] | 178.5 | 83.5 | -95.0 | confirm_trade và các API nhập / sửa / hủy là As-built, chỉ rà soát + test đồng thời (AS-L5-04) |
| F05 Kết quả せり → [[E05]] | 92.8 | 84.0 | -8.8 | Gần bằng: ghi 1 kết quả đã có, nhưng thêm nhập gộp TRD-09 có idempotency (GAP-08) và cảnh báo hạn nhập (GAP-17) |
| F06 Đính chính → [[E06]] | 183.8 | 130.0 | -53.8 | request_correction đã có; phần mới là duyệt cấp 2 + 赤伝 / 黒伝 (DT-03), đã tách 5 sub-issue |
| F07 Giao hàng → [[E07]] | 232.8 | 122.0 | -110.8 | record_delivery và ngoại lệ đã có (AS-L5-04). Thêm 2 task ràng buộc 完納奨励金: ngày hoàn tất giao hàng và chuyển kỳ (PREMISE S-02) |
| F08 Đối chiếu & chốt sổ → [[E08]] | 274.8 | 228.5 | -46.2 | Khóa ngày, đối chiếu đã có; phần mới là mở lại chốt sổ (GAP-15), worker SFTP Shift_JIS (GAP-03), SLA ngày nghiệp vụ |
| F09 Tiền thưởng & quy định → [[E09A]] + [[E09B]] | 273.0 | 427.5 | +154.5 | Tăng: LAB-1 có 1 dòng 'engine tiền thưởng'; LAB-5 tách 完納奨励金 thành 19 task theo từng biến, thêm nhập file thanh toán (JOB-07), bộ dữ liệu vàng, đổi căn cứ kỳ (PREMISE S-02), bỏ kỳ migrate (S-03), kiểm trả đủ (AS-L5-01); E09B thêm tham số hóa 業務規程 (A-1 của LAB-4, chưa có ở LAB-1) |
| F10 Báo cáo → [[E10]] | 358.8 | 145.0 | -213.8 | Khung báo cáo đã có; skill chấm mỗi issue 2 báo cáo thấp hơn mức 1,5 ngày / báo cáo của LAB-1. **Rủi ro ước thiếu**: 12 báo cáo chưa có thiết kế chi tiết (PREMISE AS-L5-02) nên SWP chỉ dựa trên tiêu đề / phạm vi — xem lại sau F10-01 |
| F11 Thông báo → [[E11]] | 92.8 | 122.0 | +29.2 | Tăng: thêm outbox email có retry (GAP-04), màn K002 / K003 và API cấu hình thông báo chưa có trong thiết kế (PREMISE S-04) |
| F12 Audit → [[E12]] | 73.5 | 49.0 | -24.5 | L001 / L002 đã có; chỉ thêm audit xem thông tin cá nhân (GAP-24), test hiệu năng và L003 |
| F13 Chứng từ → [[E13]] | 33.2 | 122.5 | +89.2 | Tăng vì dịch vụ đính kèm chuyển từ F00 sang đây, cộng sao lưu 15 phút và lưu trữ lạnh 3 năm (JOB-08 / 09, ADR-010) mà LAB-1 chưa tách |
| F14 Migration + 2 rehearsal → [[E14]] | 374.5 | 243.5 | -131.0 | Giảm, nhưng là **phần có rủi ro ước thiếu**: skill chấm theo cấu trúc issue, không thấy khối lượng dữ liệu bẩn của 6 nguồn Excel và 525.000 giao dịch mà LAB-1 ước theo kinh nghiệm. Giữ dự phòng trong phần chênh tổng (xem dưới) |
| Hạ tầng + NFR → [[E15]] | 358.8 | 294.0 | -64.8 | LAB-1 dựng AWS (VPC, ECS, RDS Multi-AZ, Terraform, DR Osaka); LAB-4 đổi sang Vercel + Supabase managed (DD-05, ADR-001 / 002) nên bớt việc dựng hạ tầng; thêm worker có IP tĩnh và test hiệu năng / bảo mật tách task |
| Detail design (9 dòng 'Detail design' trong WBS sprint) | 591.5 | 0.0 | -591.5 | Đã làm ở LAB-4 (bộ spec nộp 01/12/2026). Phần thiết kế còn thiếu đã thành task Doc trong epic: F10-01, F11-04, F14-01 |
| Khởi động + basic design | 224.0 | 224.0 | +0.0 | Không break thành issue (không xuất phát từ spec LAB-4) — giữ nguyên LAB-1 |
| Kiểm thử hệ thống (test design, test theo sprint, SIT) | 693.0 | 693.0 | +0.0 | Giữ nguyên LAB-1; 2 rehearsal migration đã chuyển vào E14 |
| UAT | 1,233.8 | 1,233.8 | +0.0 | Giữ nguyên LAB-1 |
| Đào tạo & go-live (gồm cutover) | 112.0 | 112.0 | +0.0 | Giữ nguyên LAB-1; kịch bản cutover (F14-10) là tài liệu, phần chạy cutover vẫn ở đây |
| Hypercare | 266.0 | 266.0 | +0.0 | Giữ nguyên LAB-1 |
| Quản lý dự án | 1,660.8 | 1,660.8 | +0.0 | Giữ nguyên LAB-1 |
| **Tổng** | **8,575.0** (61.25 MM) | **7,120.0** (50.86 MM) | **-1,455.0** (-10.39 MM) | |