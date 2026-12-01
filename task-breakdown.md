# Task breakdown — từ thiết kế LAB-4 tới backlog trên GitHub Project

Product A (桜水産市場, khách hàng hư cấu) · nguồn backlog: [backlog/](backlog/) (YAML, mỗi file 1–4 epic) · sinh issue bằng [scripts/push-backlog-to-github.py](scripts/push-backlog-to-github.py)

Tổng: **17 epic · 20 issue cha (story) · 177 task lá = 214 issue.**

## 1. Nguyên tắc chia task

### Độ hạt: chia tới đâu thì dừng

Dừng chia khi task thỏa đủ 4 điều:
1. Do **1 người** làm, ở **1 layer** (BE / FE / QA / Infra / Doc / Clarify).
2. Ước lượng **4–24 giờ**, tức xong trong tối đa 3 ngày, không vắt qua 2 sprint.
3. Có **tiêu chí xong kiểm được** (test, ảnh màn so với wireframe, biên bản).
4. Trỏ được tới **mã spec cụ thể** của LAB-4 hoặc dòng PREMISE.

Khi nào tách thành story + sub-issue:
- Một luồng nghiệp vụ cần đủ DB function + API + màn + test do nhiều người làm. Ví dụ: 8 function của Detail Design DT-01〜08, các màn cốt lõi có wireframe.
- Hoặc một task vượt 24 giờ. Story không được chấm điểm; SWP của story là tổng SWP các sub-issue.

Không tách:
- Task As-built chỉ cần rà soát và bổ sung test.
- Màn đơn giản do 1 FE làm trọn (danh sách, chi tiết).

### Định nghĩa xong (chung cho mọi task lá)

- Code đã được người thứ hai review. CI xanh (lint, typecheck, unit test, test DB function).
- Khớp spec LAB-4 hoặc dòng PREMISE được trích trong issue. Câu hiển thị lấy từ Common_Message_List.
- Thao tác ghi có audit. Lỗi trả đúng mã của bảng mã lỗi.
- Đã deploy lên STG. QA đã kiểm theo "Tiêu chí xong (riêng)" của issue.
- Riêng issue **Clarify**: câu trả lời của KH đã ghi vào Q&A List và tài liệu bị ảnh hưởng đã cập nhật.
- Riêng issue **Doc**: tài liệu đã được review và gửi KH khi cần.

### Cách dùng epic → issue → sub-issue trên Project

| Cấp | Là gì | Trên GitHub |
|---|---|---|
| Epic | 1 feature của Feature List LAB-1 (F01–F14), cộng F00 Nền tảng và Hạ tầng / NFR. F09 tách 2 epic: **E09A 完納奨励金** và E09B 業務規程, để ràng buộc đặc thù đứng riêng | Issue label `type:epic`, field `Loại = Epic` |
| Issue | 1 chức năng / màn / function. Là story khi có sub-issue, là task lá khi không | Sub-issue của epic. Label `type:story` hoặc `type:task` |
| Sub-issue | 1 layer, 1 người | Sub-issue của story, label `type:task` |

Field trên Project:
- **Status:** Todo / In Progress / In Review / Blocked / Done.
- **Iteration:** Sprint 1〜9, SIT, UAT.
- **Phụ trách (giả định):** vai trò như WBS LAB-1, không phải tài khoản thật.
- **SWP:** do skill chấm, người đã review.
- **Giờ ước lượng**, **Loại**, **Epic**, **Mã backlog**.

Label:
- `layer:*`
- `proto:As-built | Modify | New` (so với prototype LAB-2)
- `type:clarify`
- `constraint:完納奨励金`

## 2. Spec → issue

Script [build-spec-coverage.py](scripts/build-spec-coverage.py) đối chiếu mọi mã spec của LAB-4 với backlog. Ở cấp issue (không tính lần nhắc trong mô tả epic), độ phủ là:

| Nhóm mã | Phủ |
|---|---|
| API | 82/82 |
| Màn hình | 54/54 |
| Detail Design (DT) | 8/8 |
| GAP | 26/26 |
| JOB | 10/10 |
| ADR | 10/10 |
| Q-L4 | 7/7 |

Bảng mã → issue chi tiết ở [appendix/spec-to-issue.md](appendix/spec-to-issue.md).

| Spec (file LAB-4) | Epic | Issue / sub-issue | Phần spec chưa thành issue và vì sao |
|---|---|---|---|
| Wireframe + Screen Spec 12 màn cốt lõi (B002, B004, C001, C004, D001, D004, E001, F003, G002, H002, I001, I004) | E02–E09B | Màn: [#53 F02-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/53), [#59 F02-04d](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/59), [#70 F03-01b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/70), [#74 F03-02b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/74), [#78 F04-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/78), [#83 F04-03c](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/83), [#92 F06-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/92), [#89 F05-01c](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/89), [#98 F06-03d](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/98), [#105 F07-01c](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/105), [#108 F07-02b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/108), [#115 F08-02b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/115), [#119 F08-03c](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/119), [#145 F09A-12](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/145), [#146 F09A-13](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/146), [#158 F09B-08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/158), [#159 F09B-09](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/159) | Không có |
| Screen List — 42 màn còn lại | E01–E14 | Mỗi màn có ít nhất 1 issue FE (bảng phụ lục) | Không có. 11 màn ngoài phạm vi prototype đều là issue `proto:New` |
| API Design — API List 82 API + 52 sheet chi tiết | Mọi epic | 82/82 API nằm trong issue | API As-built không đổi (COM-03〜05, ADM-01〜05, AUD-01/02…) không có issue riêng. Chúng được rà soát trong issue màn gọi tới, vì không có việc code mới |
| Detail Design DT-01〜08 | E02, E04–E09B | Story [#80 F04-03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/80) (DT-01), [#86 F05-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/86) (DT-02), [#94 F06-03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/94) (DT-03), [#102 F07-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/102) (DT-04), [#113 F08-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/113) + [#116 F08-03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/116) (DT-05), epic [#10 E09A](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/10) (DT-06), [#154 F09B-04](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/154) + [#155 F09B-05](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/155) (DT-07), [#55 F02-04](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/55) (DT-08) | Không có |
| Function specifications (25 function) | E00 + epic của từng DT | Helper `api` / `callRpc` / `fromDbError` ở [#18 F00-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/18); function nghiệp vụ nằm trong sub-issue DT tương ứng | `write_audit`, `next_counter_no` As-built, không đổi nên không có issue riêng |
| Database Design (34 bảng: 5 mới, 11 sửa) | Theo bảng | Bảng mới: [#151 F09B-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/151) (2 bảng tham số), [#117 F08-03a](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/117), [#184 F13-01a](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/184), [#171 F11-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/171). Bảng sửa: trong issue của function ghi bảng đó | 18 bảng As-built không có issue riêng. Migration schema theo môi trường nằm ở [#204 F15-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/204) |
| ADR-001〜010 | E00, E01, E09B, E13, E15 | ADR-007 → [#22 F00-05](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/22); ADR-008 → [#27 F00-06](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/27), [#28 F00-07](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/28), [#206 F15-04](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/206); ADR-009 → [#38 F01-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/38), [#42 F01-03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/42); ADR-010 → [#183 F13-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/183); ADR-002 → [#203 F15-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/203), [#209 F15-07](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/209) | ADR-001 (giữ stack) và ADR-003 (logic trong DB function) là nguyên tắc, áp dụng qua mọi issue BE |
| prototype-gap.md GAP-01〜27 | Theo GAP | 26/26 GAP nằm trong issue (phụ lục) | Không có |
| Architecture.md — JOB-01〜10 | E00, E02, E07–E09A, E11, E13, E15 | [#62 F02-06](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/62), [#110 F07-04](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/110), [#123 F08-04b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/123), [#112 F08-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/112), [#172 F11-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/172), [#127 F08-05b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/127), [#142 F09A-09c](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/142), [#188 F13-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/188), [#189 F13-03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/189), [#207 F15-05](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/207) | Không có |
| NFR (120 hạng mục + 06_Accessibility), Data Encryption Checklist | E00, E12, E15 | [#34 F00-10c](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/34), [#179 F12-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/179), [#180 F12-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/180), [#209 F15-07](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/209)〜[#213 F15-11](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/213) | Hạng mục quy trình (SLA hỗ trợ, đào tạo, bảo trì sau go-live) không phải việc dev. Chúng thuộc phần QA / UAT / vận hành của WBS LAB-1, giữ nguyên, không break |
| PREMISE LAB-4 §6 Q-L4-01〜07 | Theo chủ đề | 8 issue Clarify (bảng §4) | Không có |
| Ngoài spec: kiểm thử hệ thống (test design, SIT), UAT, đào tạo, cutover, hypercare, quản lý dự án | — | Chỉ có rehearsal / cutover migration: [#200 F14-08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/200), [#201 F14-09](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/201), [#202 F14-10](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/202) | Không break thành issue, vì không xuất phát từ thiết kế LAB-4 mà là hoạt động theo pha. Giữ nguyên số của WBS LAB-1 (xem [estimate.md](estimate.md) §5) |

## 3. Hạng mục chịu ràng buộc đặc thù của đề: 完納奨励金

Ở LAB-1, phần này là **1 dòng "Engine tiền thưởng" 6 ngày**. Ở LAB-5 nó được tách theo từng biến của công thức. Lý do: mỗi biến có quy tắc riêng, ca biên riêng và nguồn dữ liệu riêng; một biến sai thì tiền thưởng của cả kỳ sai mà không có lỗi nào hiện ra. Tách ra thì mỗi biến có người chịu trách nhiệm, có test riêng, và nhìn ra được biến nào đang chặn tiến độ (ví dụ file thanh toán chờ KH). Tất cả mang label `constraint:完納奨励金`.

| Ràng buộc (biến / quy tắc) | Issue | Vì sao tách riêng |
|---|---|---|
| Định dạng dữ liệu thanh toán và định nghĩa "trả đủ" | [#131 F09A-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/131) | Phụ thuộc KH (Q-L4-03). Tách ra để theo dõi trạng thái Blocked mà không chặn các biến khác |
| 支払期限 = ngày 10 tháng sau, lùi qua Chủ nhật / ngày nghỉ chợ | [#132 F09A-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/132) | Logic lịch có nhiều ca biên (ngày nghỉ liên tiếp, chuyển năm). Phụ thuộc master ngày nghỉ |
| Trạng thái thanh toán on_time / late / awaiting / unpaid + điều kiện trả đủ | [#133 F09A-03](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/133) | Quyết định thưởng hay 0 yên. Phải sửa so với prototype (AS-L5-01) |
| Số tiền đủ điều kiện: theo ngày hoàn tất giao hàng, 赤伝 / 黒伝, trừ trả hàng | [#134 F09A-04](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/134), [#104 F07-01b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/104), [#111 F07-05](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/111) | Đổi căn cứ theo Q&A No.3 (S-02). Cần dữ liệu từ epic Giao hàng |
| Biểu suất 3 loại người mua, 最低対象金額 theo phiên bản 業務規程 đầu kỳ | [#135 F09A-05](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/135) | Phiên bản có thể đổi giữa các kỳ, có rollback; 卸売業者 không tính |
| Phép tính số nguyên floor(× rate × 110/100), ngưỡng | [#136 F09A-06](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/136) | Công thức cố định (DD-07). Sai làm tròn là lệch tiền thật |
| Điều phối tính / tính lại một kỳ, khóa đồng thời | [#137 F09A-07](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/137) | Tính lại nhiều lần phải cho cùng kết quả |
| 前期調整 cho kỳ đã 確定, bỏ kỳ migrate | [#138 F09A-08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/138), [#150 F09A-17](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/150), [#199 F14-07](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/199) | Kỳ cũ không được sửa (kế toán đã dùng). Có quyết định S-03 riêng |
| Nhập file thanh toán, gom nhiều lần trả, lịch chạy | [#140 F09A-09a](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/140), [#141 F09A-09b](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/141), [#142 F09A-09c](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/142) | Tích hợp hệ thống ngoài, đang chờ định dạng |
| Chốt kỳ sau hạn, API, màn, CSV | [#143 F09A-10](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/143), [#144 F09A-11](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/144), [#145 F09A-12](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/145), [#146 F09A-13](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/146), [#147 F09A-14](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/147) | Khác người làm (BE / FE) và khác sprint risk |
| Kiểm chứng: bộ dữ liệu vàng tính tay, tích hợp với đính chính | [#148 F09A-15](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/148), [#149 F09A-16](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/149) | Kết quả mong đợi phải do người tính, không lấy từ chính code |

## 4. Chỗ hở / mâu thuẫn của spec LAB-4 phát hiện khi break

| Spec | Chỗ hở / mâu thuẫn | Xử lý |
|---|---|---|
| DT-06 bước 3 ↔ Q&A No.3 | DT-06 cộng tiền thưởng theo ngày giao dịch, trong khi Q&A No.3 chốt "phản ánh khi giao hàng hoàn tất" | Đã sửa thiết kế: [PREMISE S-02](PREMISE.md#1-spec-thêm--bỏ--sửa-so-với-lab-4) |
| DT-06 `payment_state_of`, bảng `payments` | Chỉ so ngày trả với hạn, không kiểm số tiền đã trả đủ chưa. Bảng `payments` UNIQUE theo người mua × kỳ, nhưng file kế toán có thể có nhiều lần chuyển khoản | Giả định: [PREMISE AS-L5-01](PREMISE.md#2-giả-định-bổ-sung). Tạo issue làm rõ [#131 F09A-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/131) |
| DT-06 bước 4 ↔ F14 migration | Vòng 前期調整 sẽ tính lại cả kỳ lịch sử nạp từ migration | Đã sửa thiết kế: [PREMISE S-03](PREMISE.md#1-spec-thêm--bỏ--sửa-so-với-lab-4). Tạo issue làm rõ [#150 F09A-17](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/150) |
| API List ↔ Q&A No.12 | Thiếu API import CSV gia hạn hằng năm | Đã sửa thiết kế: [PREMISE S-01](PREMISE.md#1-spec-thêm--bỏ--sửa-so-với-lab-4) |
| API List ↔ Screen List (M004, K002) | Màn có trong danh sách nhưng không có API | Đã sửa thiết kế: [PREMISE S-04](PREMISE.md#1-spec-thêm--bỏ--sửa-so-với-lab-4) |
| Screen Spec J001 / J002 | 12 báo cáo chưa có thiết kế chi tiết | Giả định: [PREMISE AS-L5-02](PREMISE.md#2-giả-định-bổ-sung). Tạo issue thiết kế [#161 F10-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/161) |
| `rule_versions.payment_due_day` (CHECK 1..28) ↔ DD-07 (hạn cố định ngày 10) | Cột vẫn cho giá trị khác 10 | Để mở: ADR-004 đã ghi server luôn ghi 10 và không nhận từ client. [#132 F09A-02](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/132) chỉ thêm test, không đổi schema để tránh migration không cần thiết |
| Q-L4-01 người duyệt cấp 2 | Chờ KH | Tạo issue làm rõ [#101 F06-05](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/101) |
| Q-L4-02 checklist gỡ tạm dừng | Chờ KH | Tạo issue làm rõ [#66 F02-08](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/66) |
| Q-L4-03 file thanh toán | Chờ KH | Tạo issue làm rõ [#131 F09A-01](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/131) |
| Q-L4-04 timeout tablet | Chờ KH | Tạo issue làm rõ [#51 F01-10](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/51) |
| Q-L4-05 RTO / RPO toàn region | Chờ KH | Tạo issue làm rõ [#214 F15-12](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/214) |
| Q-L4-06 whitelist IP SFTP | Chờ KH | Tạo issue làm rõ [#130 F08-06](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/130) |
| Q-L4-07 chuyển 停止 → 失効 | Chờ KH | Tạo issue làm rõ [#67 F02-09](https://github.com/hanln-3390/sunlab-aidd-product-a-hanln/issues/67) |
