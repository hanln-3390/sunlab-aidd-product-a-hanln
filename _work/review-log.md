# Review log LAB-5 — bằng chứng cho AI-report.md

Mỗi dòng: bước · AI làm gì · người / đối chiếu phát hiện gì · xử lý.

| # | Ngày | Bước | Phát hiện | Cách phát hiện | Xử lý |
|---|---|---|---|---|---|
| R-01 | 01/12/2026 | Baseline LAB-1 | Hai con số tổng effort: 71,2 MM (00_Summary Estimation, có buffer 30%) và 61,25 MM (WBS / Cost sheet) | Đọc 2 file LAB-1 | PL chốt so với 61,25 MM; ô UT / Fix bug của WBS là công thức chưa có giá trị cache → viết `_work/extract-lab1-wbs-baseline.py` tính lại, ra đúng 1.225 người-ngày |
| R-02 | 01/12/2026 | Break task | Q&A No.3 (phương án B) mâu thuẫn DT-06: thưởng theo ngày hoàn tất giao hàng vs theo ngày giao dịch | Đối chiếu bảng Q&A mô phỏng với SQL `calculate_incentives` của prototype | PL chốt theo Q&A No.3 → PREMISE S-02 |
| R-03 | 01/12/2026 | Break task | 完納 (trả đủ) không được kiểm: `payment_state_of` chỉ so ngày | Đọc SQL prototype + cột `payments` | Giả định AS-L5-01 + làm rõ trong workshop Q-L4-03 |
| R-04 | 01/12/2026 | Break task | Vòng 前期調整 lặp mọi kỳ 確定 → sẽ tính lại kỳ migrate | Khi break F14-07 (wave 3) | PL chốt S-03 |
| R-05 | 01/12/2026 | Break task | Q&A No.12 (import CSV gia hạn) có trong LAB-1 nhưng không có API ở LAB-4 | Đối chiếu dòng Estimation LAB-1 với API List 82 API | PREMISE S-01, thêm F02-07 |
| R-07 | 01/12/2026 | Độ phủ spec | Script `build-spec-coverage.py` báo COM-06 chưa có issue; AUTH-02, TRD-08, A001 chỉ được nhắc ở mô tả epic, chưa có issue thật | Đối chiếu tự động tập mã LAB-4 (82 API, 54 màn, 8 DT, 26 GAP, 10 JOB, 10 ADR, 7 Q-L4) với backlog | Gắn vào F15-05, F01-03, F05-01b, F01-01 → độ phủ 100% ở cấp issue |
| R-06 | 01/12/2026 | Review backlog AI viết | AI viết F09A-05 / F09B-02 chuyển biểu suất tiền thưởng sang bảng tham số mới — trái ADR-004 (phương án D giữ là cột) | Người đọc lại ADR-004 trước khi đẩy issue | Sửa F09A-05 thành As-built (rà soát + test), bỏ biểu suất khỏi F09B-02 |
| R-08 | 01/12/2026 | Chấm SWP | Script con của skill đọc stdin theo bảng mã Windows → chữ Nhật / Việt thành ký tự surrogate | Kiểm round-trip tiêu đề F09A-04 | Ép `PYTHONUTF8=1` cho tiến trình con |
| R-09 | 01/12/2026 | Đẩy GitHub | Project tự thêm sub-issue khi gắn vào cha → "Content already exists"; request gộp lớn → HTTP 502 | Script dừng với lỗi | Tra item có sẵn; tự thử lại 5xx; giảm cỡ lô |
| R-10 | 01/12/2026 | Chấm SWP | API liệt kê item của Project trả 213/214 (thiếu #48) dù item tồn tại; xóa + thêm lại vẫn vậy | So số đếm với file trạng thái | Tra bù theo mã backlog (`items(query: …)`) |
| R-11 | 01/12/2026 | Chấm SWP | 8 task Clarify: discipline Unknown nhưng confidence medium | Validator của skill | Hạ confidence = low theo contract, giữ trục / SWP, caveat trong báo cáo |
| R-12 | 01/12/2026 | Chấm SWP | 35/35 rationale của batch-004 mơ hồ ở trục Complexity (validator không bắt) | Lọc theo mẫu câu trước khi gộp | 1 lần yêu cầu sửa, chỉ viết lại rationale; script xác nhận 0 trường khác đổi |
| R-13 | 01/12/2026 | Quy giờ | Dòng tham chiếu F07-05 lệch 2,2 lần trung vị; bản nháp estimate.md viết sai là "không lệch quá 2 lần" | Đối chiếu câu chữ với bảng số | Sửa câu chữ + giải thích (S-02) + độ nhạy k (3,6 nếu bỏ dòng) |
| R-14 | 01/12/2026 | Quy giờ | 10 task lá > 24 giờ, trái nguyên tắc độ hạt | Đối chiếu giờ với nguyên tắc | Liệt kê công khai trong estimate.md, kế hoạch tách ở sprint planning |
| R-16 | 02/12/2026 | Xác nhận trước khi nộp | Còn 4 mục chờ người: kiểm truy cập bằng cửa sổ ẩn danh, cột "Lý do" của 5 issue mẫu (AI soạn), 4 câu neo (nháp từ LAB-5), mã học viên | Nhãn [CẦN BẠN XÁC NHẬN] trong tài liệu | PL trả lời 1 lần: mở ẩn danh xem được cả 3 link; đồng ý cả 5 lý do; câu neo: chưa có kinh nghiệm ở dự án thật; mã học viên B123390. Bỏ hết nhãn |
| R-15 | 01/12/2026 | So LAB-1 | Migration (−131 giờ) và báo cáo (−214 giờ) thấp hơn LAB-1 nhiều; skill không thấy khối lượng dữ liệu | Bảng so sánh | Gắn cờ rủi ro ước thiếu; đề xuất giữ 61,25 MM, phần chênh làm dự phòng |
