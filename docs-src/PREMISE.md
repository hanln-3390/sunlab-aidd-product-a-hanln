# PREMISE — Backlog LAB-5 khác bộ thiết kế LAB-4 ở đâu

Product A (桜水産市場, khách hàng hư cấu) · bản LAB-4 nộp ngày 01/12/2026 · PL: HanLN · cập nhật 01/12/2026

Có thay đổi so với LAB-4. Không phải nộp lại bộ spec. Các thay đổi đều nhỏ (sửa logic một function, thêm API), nên không đặt bản spec sửa trong repo. Cột "Trước → sau" ghi trực tiếp nội dung thay đổi. Mã S-xx và AS-L5-xx được trích trong issue và trong [task-breakdown.md](task-breakdown.md).

## 1. Spec thêm / bỏ / sửa so với LAB-4

Không bỏ spec nào.

| ID | Spec (mã / file LAB-4) | Thêm / Bỏ / Sửa | Trước → sau | Vì sao | Issue bị ảnh hưởng |
|---|---|---|---|---|---|
| S-01 | API Design › API List (nhóm PTY), Screen Spec B001 | Thêm | Trước: 82 API, không có API import CSV gia hạn tư cách → Sau: thêm API PTY-06 (kiểm tra, xem trước, áp dụng, audit) và thao tác import trên B001 | Q&A No.12 (phương án B, chốt ở LAB-1) yêu cầu import CSV hàng loạt khi gia hạn hằng năm. Estimate LAB-1 có dòng "Import CSV gia hạn hằng năm" (1,5 ngày), nhưng API List LAB-4 bỏ sót. Phát hiện khi đối chiếu từng dòng estimate LAB-1 với spec để map epic E02 | [[F02-07]], [[F02-07a]], [[F02-07b]] |
| S-02 | Detail Design DT-06 bước 3 (`_period_eligible`), DT-04 (`record_delivery`), DT-05 (khóa kỳ) | Sửa | Trước: số tiền đủ điều kiện của 完納奨励金 cộng theo ngày nghiệp vụ gốc của giao dịch đã xác nhận → Sau: cộng theo **ngày hoàn tất giao hàng** (`delivery_completed_on`). Giao dịch chưa giao xong khi khóa kỳ được tính sang kỳ sau | Q&A No.3 phương án B (chốt ở LAB-1): phản ánh vào thanh quyết toán và tiền thưởng khi giao hàng hoàn tất, phần dở dang khi khóa kỳ chuyển sang kỳ sau. DT-06 của LAB-4 giữ nguyên SQL prototype, nên mâu thuẫn với câu trả lời này. Phát hiện khi đọc SQL `calculate_incentives` của prototype để tách issue epic E09A. PL chốt 01/12/2026 | [[F07-01b]], [[F07-05]], [[F09A-04]], [[F09A-15]], [[F14-06a]] |
| S-03 | Detail Design DT-06 bước 4 (dòng 前期調整), F14 wave 3 | Sửa | Trước: vòng điều chỉnh lặp **mọi** kỳ đã 確定 trước kỳ đang tính → Sau: chỉ lặp các kỳ được tính trên hệ thống mới. Kỳ nạp từ migration được đánh dấu `source = migrated` và chỉ dùng để tham chiếu | Khi break [[F14-07]] (wave 3 nạp 3 năm thanh quyết toán) thấy vòng lặp sẽ tính lại khoảng 36 kỳ lịch sử. Các kỳ này không có phiên bản 業務規程 tương ứng, nên sẽ lỗi NO_RULE hoặc sinh delta sai vào kỳ đầu tiên sau go-live. PL chốt 01/12/2026 | [[F09A-08]], [[F09A-17]], [[F14-07]] |
| S-04 | API Design › API List; Screen List M004, K002 | Thêm | Trước: Screen List có M004 マスタ管理 và K002 通知設定, nhưng API List không có API cho 2 màn này → Sau: thêm API CRUD master và ngày nghỉ chợ, API cấu hình thông báo (đặc tả ở [[F11-04]]) | Phát hiện khi tạo issue FE: màn không có API để gọi. traceability.md của LAB-4 cũng ghi FR-NOTIFY-03 "thiết kế K001/K003 ở LAB 5" | [[F01-08a]], [[F01-08b]], [[F11-04]], [[F11-05]], [[F11-07]] |

## 2. Giả định bổ sung

| ID | Giả định | Chỗ spec / RFP để ngỏ | Ảnh hưởng tới issue / estimate |
|---|---|---|---|
| AS-L5-01 | 完納 nghĩa là trả **đủ**: kỳ được thưởng khi ngày mà lũy kế số đã trả đạt số phải trả của kỳ không muộn hơn 支払期限. File kế toán cung cấp số phải trả, hoặc đủ dữ liệu để tính. Nhiều lần chuyển khoản được gom thành 1 dòng `payments` cho mỗi người mua mỗi kỳ | `payment_state_of` của DT-06 chỉ so ngày trả với hạn. Định dạng file thanh toán còn chờ Q-L4-03 | [[F09A-03]] chuyển từ As-built thành Modify. Thêm [[F09A-09b]] (gom các lần trả). Câu hỏi được gộp vào workshop [[F09A-01]] |
| AS-L5-02 | 12 báo cáo RPT-01〜12 giữ cột theo mẫu hiện hành của chợ (Q&A No.15). Thiết kế chi tiết làm ở Sprint 7 và KH xác nhận trước khi code | LAB-4 không có Screen Spec cho J001 / J002 | Thêm [[F10-01]] (Doc). [[F10-03]]〜[[F10-08]] phụ thuộc issue này |
| AS-L5-03 | Lịch thực hiện theo WBS LAB-1: Sprint 1 bắt đầu 11/01/2027, mỗi sprint 2 tuần, nghỉ Tết giữa Sprint 2 và Sprint 3, Sprint 8 kéo dài 3 tuần vì Golden Week, sau đó là SIT và UAT. Team giả định gồm 11 người như WBS LAB-1 (PM, BrSE, 4 BE, 2 FE, 2 QA, 1 Infra) | LAB-4 không có kế hoạch thực hiện | Field Iteration và người phụ trách của mọi issue |
| AS-L5-04 | Code prototype LAB-2 là nền của hệ thống đích (PREMISE LAB-4 §2). Issue As-built chỉ gồm rà soát và bổ sung test, không viết lại | LAB-4 gọi prototype là bản as-built để đối chiếu, nhưng không nói rõ có tái dùng code hay không | SWP / giờ của 11 issue As-built thấp. Đây là một lý do chính của phần chênh với LAB-1 (xem [estimate.md](estimate.md)) |
| AS-L5-05 | "Giao hàng hoàn tất" là ngày nghiệp vụ của lần giao làm số lượng đã giao bằng số lượng xác nhận. Đính chính làm đổi số lượng thì tính lại ngày này | Q&A No.3 không nói ngày hoàn tất lấy theo mốc nào | [[F07-01b]] |
| AS-L5-06 | Câu hỏi mở Q-L4-01〜07 dùng phương án đang có trong thiết kế cho tới khi KH trả lời. Mỗi câu là 1 issue làm rõ ở Sprint 1 | PREMISE LAB-4 §6 | 8 issue Clarify (xem [task-breakdown.md](task-breakdown.md) §4) |

## 3. Hướng đã chốt

| Vấn đề | Các phương án ở LAB-4 | Phương án chốt | Vì sao |
|---|---|---|---|
| Căn cứ kỳ tính 完納奨励金 | (a) Theo ngày nghiệp vụ gốc của giao dịch (DT-06, giống prototype). (b) Theo ngày hoàn tất giao hàng (Q&A No.3 B). LAB-4 vô tình giữ cả hai ở 2 tài liệu khác nhau | (b), xem S-02 | Đây là câu trả lời KH đã chọn. Giữ (a) thì phải hỏi lại KH và lệch với tài liệu đã gửi |
| Kỳ thưởng lịch sử trong vòng 前期調整 | LAB-4 chưa xét. Khi break nảy ra 2 hướng: (a) kỳ migrate chỉ tham chiếu; (b) migrate cả phiên bản biểu suất lịch sử để tính lại được | (a), xem S-03 | Ít rủi ro migration. KH chưa cung cấp biểu suất 3 năm. Phần đính chính giao dịch trước go-live được xác nhận với KH ở [[F09A-17]] |
| Biểu suất tiền thưởng có đưa vào bảng tham số mới không | ADR-004 xét A / B / C / D và chọn D (giữ là cột của `rule_versions`) | Giữ D | Bản nháp backlog do AI viết đã chuyển biểu suất sang bảng tham số. Khi review đã sửa lại theo ADR-004 (AI-report §2) |
| Người duyệt cấp 2 (đính chính, mở lại chốt sổ, phiên bản quy định) | Thêm vai trò 照合事務局長, hoặc dùng một ROLE-SETTLEMENT khác (DD-01) | Giữ DD-01 | Không phát sinh vai trò mới. KH xác nhận ở [[F06-05]] |
| Nơi chạy job tích hợp (SFTP, email, import thanh toán) | ADR-008: pg_cron cho job trong DB, worker ngoài Vercel cho job tích hợp | Giữ ADR-008, thêm issue hạ tầng worker có IP tĩnh | Q-L4-06 (whitelist IP) chưa có câu trả lời. IP tĩnh giữ được cả 2 khả năng ([[F15-04]], [[F08-06]]) |
