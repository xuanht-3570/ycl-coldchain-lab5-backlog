# PREMISE — Backlog LAB-5 khác bản LAB-4 ở đâu

Gốc: bộ spec LAB-4 nộp 07/12/2026 (13 màn hình, 19 API, DB Design 42 bảng, giả định `AS-L4-xx`).
Phần không nhắc ở đây giữ nguyên LAB-4. Mã dòng trong file này (`P-xx`, `P-Ax`, `P-Dx`) được các file khác và issue trỏ tới.

## 1. Spec thêm / bỏ / sửa so với LAB-4

| ID | Spec (mã / file) | Thêm/Bỏ/Sửa | Trước → sau | Vì sao | Issue bị ảnh hưởng |
|---|---|---|---|---|---|
| P-01 | SC-031..033, FT-037..041, nhóm bảng `route` + `driver_rule_version` | Thêm | LAB-4: có bảng (nhãn "Chỉ thiết kế"), hoãn màn hình/API → sau: thêm API-20..26, luồng engine, mô tả SC-031..033 ở [`design/route-driver-hours.md`](design/route-driver-hours.md) | Đề LAB-5 bắt phản ánh giới hạn giờ lái 2024 khi detail design có module lập lịch giao; DB Design LAB-4 đã có module này nhưng không có gì để break thành task | Toàn bộ epic E6 |
| P-02 | Bảng `vehicle`, `driver`; FT-029 | Sửa | LAB-4: 2 bảng thuộc nhóm route "Chỉ thiết kế", prototype bỏ kiểm vùng nhiệt xe (AS-L4-38) → sau: 2 bảng vào migration master E0-02; E5-02 kiểm vùng nhiệt xe | Khi xếp phụ thuộc, E5-02 (Sprint 3) cần bảng `vehicle` nhưng nhóm route tới Sprint 6 mới làm. AS-L4-38 chỉ là giới hạn prototype, bản production phải kiểm | E0-02, E5-02, E6-01 |

## 2. Giả định bổ sung

Chỉ lấp chỗ spec/RFP để ngỏ. Không giả định nào đổi giá trị giới hạn RFP đã ghi (13h/15h, 11h/9h, 9h, 44h, 4h, 284h, 3.300h, 960h).

| ID | Giả định | Chỗ spec/RFP để ngỏ | Ảnh hưởng tới issue/estimate |
|---|---|---|---|
| P-A1 | Đội giả định: 1 PL, 1 BrSE, 2 BE, 2 FE, 1 QA; sprint 2 tuần; mỗi người 9 SWP/sprint, Sprint 2 (nghỉ Tết) 6 SWP | LAB-1 lập resource plan theo tháng, không theo sprint | Xếp 10 sprint, kết thúc 23/04/2027 |
| P-A2 | Sau tối đa 4h lái liên tục phải nghỉ đủ 30 phút; được chia nhiều lần, mỗi lần ≥ 10 phút (theo quy định 2024, cần khách xác nhận) | `break_min_minutes` — RFP không ghi (AS-L4-01, Q-L4-01) | E6-07d nâng 5 → 8 SWP; E6-08 |
| P-A3 | Lái TB 2 ngày: tính trung bình (hôm trước + hôm nay) và (hôm nay + hôm sau); vi phạm khi **cả hai** > 9h | RFP chỉ ghi "9h/ngày (2 ngày)" | E6-07e 8 SWP |
| P-A4 | Năm để tính 3.300h và 960h bắt đầu 01/04 (năm tài chính) | RFP không ghi mốc năm | E6-07f |
| P-A5 | Chỉ kiểm theo kế hoạch (PLAN); giờ thực tế (ACTUAL) chưa có nguồn vì app tài xế ngoài phạm vi | AS-L4-02 tách PLAN/ACTUAL nhưng không nói ACTUAL lấy từ đâu | E6-07c, E6-07f; ACTUAL chưa thành issue |

## 3. Hướng đã chốt

| ID | Vấn đề | Các phương án ở LAB-4 | Phương án chốt | Vì sao |
|---|---|---|---|---|
| P-D1 | Lập tuyến | AS-12: người lập kế hoạch tự gán; tối ưu tự động là câu hỏi QB-04 chưa đóng | Gán bằng form, timeline chỉ hiển thị (không kéo thả), không tối ưu tự động | Đủ cho FR-SCH-01; kéo thả và tối ưu làm SC-031 to gấp đôi mà RFP không yêu cầu |
| P-D2 | Đăng nhập | Prototype: Supabase Auth email; production: OIDC + MFA (ADR-005) | Backlog làm email/mật khẩu; OIDC tách thành issue làm rõ E1-02, chưa estimate | Chưa có IdP của khách thì không ước được phần tích hợp |
| P-D3 | Thời điểm ghi `delivery_history` | Thiết kế: khi POD hoàn tất; prototype: khi xác nhận xuất (AS-L4-39) | Ghi khi xác nhận xuất (E5-04); đổi sang POD khi làm app tài xế | POD/app tài xế ngoài phạm vi backlog này |
| P-D4 | Engine giờ lái viết ở đâu | LAB-4 chưa nêu (ADR-004 chỉ chọn hàm Postgres cho phân bổ) | TypeScript phía server, ghi kết quả vào `route_violation` | Logic timeline nhiều nhánh, cần nhiều unit test ca biên; không cần khóa dòng như phân bổ |
| P-D5 | Thiếu trường truy xuất gạo/bò lúc nhập | BR-TRACE-01 (chặn) vs FR-REC-05 (cách ly) — Q-L4-04, LAB-4 tạm chọn chặn | Giữ chặn 422 (E2-04d), mở issue làm rõ E2-05 | Đổi sang cách ly chỉ ảnh hưởng 1 sub-issue 2 SWP |
