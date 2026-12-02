# Product A · LAB-5 — Break task, GitHub Project và báo cáo tiến độ

**Dự án:** Hệ thống hỗ trợ giao dịch và giao hàng chợ thủy sản (khách hàng hư cấu: 桜水産市場) · **Mã học viên:** B123390 · **Đề:** Product A — sàn đấu giá thủy sản

> Mọi dữ liệu trong repo là dữ liệu giả lập của bài tập. Không có dữ liệu thật, dữ liệu cá nhân hay khóa bí mật. Repo không chép nội dung RFP: chỉ trích mã yêu cầu (FR-…, BR-…, Q&A No.…) và tóm tắt bằng lời của người làm.

## Tổng quan

- **Nguồn:** backlog được break từ bộ thiết kế **LAB-4 nộp ngày 01/12/2026** (wireframe 12 màn cốt lõi, Architecture + 10 ADR, Screen / API / Database / Detail Design, prototype-gap). Bộ spec không được nộp lại.
- **PREMISE.md:** có thay đổi so với LAB-4. Gồm 4 sửa / thêm spec (S-01〜S-04), 6 giả định và 5 hướng chốt. Thay đổi lớn nhất: số tiền tính 完納奨励金 đổi căn cứ theo ngày hoàn tất giao hàng, cho khớp Q&A No.3.
- **Backlog:** **17 epic**, 20 issue cha và 177 task lá, tổng 214 issue. Mỗi task lá có SWP (skill chấm, người đã review) và giờ ước lượng. Riêng 完納奨励金 là 1 epic với 19 task, mỗi biến của công thức là 1 issue.
- **Sprint giả lập đã chạy:** **Sprint 1 (11/01–22/01/2027)**, báo cáo ở [progress-report.md](progress-report.md).

## Link

| Mục | Link |
|---|---|
| Repo | https://github.com/hanln-3390/sunlab-aidd-product-a-hanln |
| GitHub Project | https://github.com/users/hanln-3390/projects/1 |
| Báo cáo HTML của skill chấm SWP | [reports/](reports/) (reports/swp-report.html) |

Báo cáo HTML xem trực tiếp (GitHub Pages): https://hanln-3390.github.io/sunlab-aidd-product-a-hanln/reports/swp-report.html

**Kiểm truy cập không đăng nhập:** PL đã mở thử bằng **cửa sổ ẩn danh** (không đăng nhập) ngày 02/12/2026: repo, Project và trang báo cáo HTML (GitHub Pages) đều xem được. Trước đó, ngày 01/12/2026, Claude cũng kiểm bằng request không kèm token (curl): repo, Project, file báo cáo trong repo, trang Pages và ảnh burndown đều trả HTTP 200.

## Cấu trúc repo

| File / thư mục | Nội dung |
|---|---|
| README.md | File này |
| PREMISE.md | Backlog khác bản LAB-4 ở đâu: spec thêm / sửa, giả định, hướng chốt |
| task-breakdown.md | Nguyên tắc chia task, Spec → issue, hạng mục 完納奨励金, chỗ hở của spec |
| estimate.md | Issue mẫu skill chọn, cách quy SWP ra giờ, tổng theo epic, so với LAB-1 |
| progress-report.md | Báo cáo Sprint 1: trạng thái, burndown, rủi ro trễ |
| AI-report.md | Skill / prompt đã dùng, cách review output AI, đánh giá |
| reports/ | Báo cáo HTML của skill `tkm:estimate-swp` và ảnh burndown |
| appendix/ | Bảng mã spec LAB-4 → issue (sinh tự động) |
| backlog/ | Nguồn backlog dạng YAML (17 epic), là đầu vào sinh issue |
| scripts/ | Script: kiểm backlog, đẩy GitHub, đối chiếu độ phủ spec, lấy dữ liệu chấm SWP, ghi SWP / giờ, giả lập sprint, render tài liệu |
| docs-src/ | Bản nguồn của các file .md ở gốc (token `[[mã]]` được đổi thành link issue) |
| _work/ | Dữ liệu trung gian: trạng thái đẩy GitHub, baseline LAB-1 tính lại, dữ liệu chấm SWP, review log |
| .gitignore | Bỏ qua cache Python và log chạy script |
| .nojekyll | Cho GitHub Pages phục vụ file nguyên trạng (để mở báo cáo HTML) |

Không có thư mục `skills/`: bài dùng nguyên skill `tkm:estimate-swp` của Takumi kit, không viết mới hay sửa skill. Các script riêng của bài nằm ở `scripts/`.

## Spec → epic

| Spec (mã / file LAB-4, hoặc dòng PREMISE) | Epic trên Project | Ghi chú |
|---|---|---|
| Common Conventions, Common_Spec CS-01~23, ADR-003 / 007 / 008, GAP-02 / 07 / 26 | [#1 E00](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/1) F00 Nền tảng chung | Offline PWA cho tablet hiện trường, khung job / worker |
| A001–A004, M001–M004, AUTH-01~04, ADM-01~07, ADR-009 | [#2 E01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/2) F01 Xác thực & tài khoản | MFA, khóa tạm, timeout. API master: PREMISE S-04 |
| B001–B005, PTY-01~05, DT-08, ADR-006 | [#3 E02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/3) F02 Người tham gia (許可 / 承認) | 2 cấp quyền pháp lý rẽ nhánh trạng thái. Import CSV gia hạn: PREMISE S-01 |
| C001–C006, LOT-01~07 | [#4 E03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/4) F03 Lot & thẩm định | Thẩm định do người làm (không AI chấm) |
| D001–D004, TRD-01~07, DT-01 | [#5 E04](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/5) F04 Giao dịch 相対 | Nguồn giá trị giao dịch chính của chợ |
| E001–E002, TRD-08 / 09, DT-02 | [#6 E05](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/6) F05 Kết quả せり | Chỉ ghi kết quả do người quyết định, không đấu giá online |
| F001–F003, COR-01~05, DT-03, ADR-005 | [#7 E06](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/7) F06 Đính chính (duyệt 2 cấp) | Ảnh hưởng kỳ thưởng đã 確定 |
| G001–G004, DEL-01~05, DT-04 | [#8 E07](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/8) F07 Giao hàng | **Ràng buộc đặc thù:** ngày hoàn tất giao hàng là căn cứ 完納奨励金 (PREMISE S-02) |
| H001–H006, STL-01~10, DSP-01~04, DT-05 | [#9 E08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/9) F08 Đối chiếu, chốt sổ, kế toán | SFTP Shift_JIS |
| I001–I002, INC-01~05, DT-06, JOB-07, PREMISE S-02 / S-03 / AS-L5-01 | [#10 E09A](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/10) F09a **完納奨励金** | **Ràng buộc đặc thù của đề**, tách riêng theo từng biến |
| I003–I005, RUL-01~09, DT-07, ADR-004, PREMISE LAB-4 A-1 | [#11 E09B](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/11) F09b 業務規程 & tham số | Tham số hóa quy tắc vận hành |
| J001–J002, RPT-01 / 02, PREMISE AS-L5-02 | [#12 E10](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/12) F10 Báo cáo | Thiết kế 12 báo cáo trước khi code |
| K001–K003, JOB-05, PREMISE S-04 | [#13 E11](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/13) F11 Thông báo | |
| L001–L003, AUD-01 / 02, GAP-24 | [#14 E12](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/14) F12 Audit | |
| M005, ATT-01 / 02, JOB-08 / 09, ADR-010 | [#15 E13](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/15) F13 Chứng từ & lưu trữ | |
| N001–N002, Q&A No.10 / 20 | [#16 E14](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/16) F14 Migration | Kỳ thưởng lịch sử chỉ tham chiếu (PREMISE S-03) |
| Architecture.md, ADR-001 / 002, NFR, Data Encryption Checklist | [#17 E15](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/17) Hạ tầng, bảo mật & NFR | Stack Vercel + Supabase (LAB-1 ước lượng trên AWS) |
