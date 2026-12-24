# Estimate — YCL ColdChain (LAB-5)

**Báo cáo HTML của skill chấm SWP:** [`swp-report/swp-report.html`](swp-report/swp-report.html) — xem dạng trang: <https://xuanht-3570.github.io/ycl-coldchain-lab5-backlog/swp-report/swp-report.html>
Skill: [`skills/swp-scoring`](skills/swp-scoring/SKILL.md) (tự viết) — ma trận Scope (S1–S4) × Complexity (C1–C4) → SWP 1/2/3/5/8/13.
Thang này là thang nội bộ của lab (đề cho tự viết skill chấm SWP), **không phải `swp-v2` của Sun Estimate** (Scope {1..13} × Complexity {0..8}, giờ lấy từ rate card); 7h/SWP lấy từ hệ số template estimate LAB-1, không phải rate card.

## 1. Issue mẫu skill chọn để kiểm

SWP chấm ở tầng story (71 story). Skill chọn mẫu theo 4 quy tắc: R1 SWP ≥ 8 · R2 nhãn `driver-2024` và SWP ≥ 5 · R3 từ khóa khó nhưng Complexity ≤ C2 · R4 epic chưa có mẫu.
Lần review đầu skill chọn 18 mẫu; người review sửa 2, giữ 16. Sau khi giải tán epic E7 theo chuẩn Sun\* (epic không chia theo phase), mẫu R4 của E7 (E7-01, nay là E5-07, giữ 5 SWP) không còn được chọn, nên bảng dưới còn 17 dòng — kết quả review của E5-07 vẫn giữ trong `data/swp-review.json`. Tổng: skill 242 SWP → chốt **244 SWP**.

<!-- AUTO:samples -->
| Issue | Lý do skill chọn | Skill chấm (Scope × Complexity → SWP) | Bạn chốt | Lý do |
|---|---|---|---|---|
| [#43](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/43) Hàm Postgres giữ tồn nguyên tử khi xác nhận (API-13), khóa dòng tồn | R1 | S3 × C4 → 8 | 8 | Giữ: khóa dòng + rollback, phải test 2 phiên song song; ADR-004 đã chốt cách làm nên không lên 13 |
| [#64](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/64) API tạo/sửa tuyến nháp: gán đơn, kiểm vùng nhiệt xe, cửa sổ giao, giờ rời kho | R2 | S3 × C3 → 5 | 5 | Giữ: kiểm vùng nhiệt xe, cửa sổ giao, 1 tài xế 1 tuyến/ngày — 3 quy tắc trên 3 bảng |
| [#65](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/65) Adapter bản đồ IF-MAP-01: timeout, cache, chặn công bố khi ước lượng quá 24h | R1, R2 | S3 × C4 → 8 | 8 | Giữ: chưa chốt nhà cung cấp (E6-04), phải làm timeout + cache + cờ 24h; rủi ro ghi ở progress-report |
| [#66](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/66) SC-031 màn hình lập tuyến: timeline lái/chờ/giao/nghỉ, đơn chưa gán | R2 | S3 × C3 → 5 | 5 | Giữ: timeline chỉ hiển thị, người lập kế hoạch gán bằng form (PREMISE P-D1), không kéo thả |
| [#70](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/70) Kiểm nghỉ giữa 2 ca (mục tiêu 11h, tối thiểu 9h) dùng ca trước | R2 | S3 × C3 → 5 | 5 | Giữ: cần đọc ca trước từ driver_duty_day, có 2 ngưỡng (vi phạm / cảnh báo) |
| [#71](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/71) Kiểm lái liên tục ≤ 4h và điều kiện nghỉ ngắt quãng | R2 | S2 × C4 → 5 | 8 | Nâng 5→8: nghỉ chia nhỏ ≥10 phút cộng dồn đủ 30 phút rồi mới reset bộ đếm 4h (P-A2) — nhiều ca biên; ma trận chấm S2 vì chỉ 1 hàm nên đánh giá thấp độ khó |
| [#72](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/72) Kiểm lái trung bình: 2 ngày ≤ 9h/ngày, 2 tuần ≤ 44h/tuần | R1, R2 | S3 × C4 → 8 | 8 | Giữ: cửa sổ trượt 2 ngày và 2 tuần, cách hiểu TB 2 ngày theo P-A3 |
| [#73](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/73) Tích lũy tháng 284h, năm 3.300h ràng buộc và 960h tăng ca | R2 | S3 × C3 → 5 | 5 | Giữ: cộng dồn PLAN; mốc đầu năm tính 3.300h theo P-A4 |
| [#75](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/75) Bộ test quy tắc giờ lái theo fixture (biên, qua nửa đêm, đổi phiên bản quy tắc) | R1, R2 | S3 × C4 → 8 | 8 | Giữ: ≥3 ca biên × 7 quy tắc + ca đổi phiên bản quy tắc |
| [#76](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/76) Chèn điểm nghỉ gợi ý trước khi lái liên tục vượt 4h | R2 | S3 × C3 → 5 | 5 | Giữ: dùng lại bộ đếm của E6-07d, chỉ thêm vị trí chèn |
| [#78](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/78) API công bố: gắn phiên bản quy tắc hiệu lực, cấm khi vi phạm, sửa sau công bố bắt buộc lý do | R2 | S3 × C3 → 5 | 5 | Giữ: chặn công bố + phiên bản bất biến, dùng lại cơ chế ADR-002/003 |
| [#81](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/81) E2E lập tuyến: hợp lệ, vi phạm, chèn nghỉ, sự kiện bất khả kháng | R2 | S3 × C3 → 5 | 5 | Giữ: 4 kịch bản E2E |
| [#12](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/12) Sự kiện nghiệp vụ bất biến: bảng append-only, chặn UPDATE/DELETE, correlation ID | R4 | S3 × C3 → 5 | 5 | Giữ: trigger chặn UPDATE/DELETE + correlation ID là nền cho mọi luồng |
| [#18](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/18) SC-001 đăng nhập email/mật khẩu, chặn user không active | R4 | S3 × C2 → 3 | 2 | Hạ 3→2: dùng sẵn Supabase Auth, chỉ thêm kiểm status ≠ active (AS-L4-10) |
| [#26](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/26) API-05 nhận kết quả kiểm từng dòng, idempotent, cập nhật trạng thái hẹn | R4 | S3 × C3 → 5 | 5 | Giữ: idempotent + chuyển trạng thái hẹn theo từng dòng |
| [#37](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/37) API-08 chuyển trạng thái lot (state machine, lý do, cách ly cả lot đã phân bổ) | R4 | S3 × C3 → 5 | 5 | Giữ: state machine 4 trạng thái (4 cặp chuyển) + cách ly lot đã phân bổ kèm cảnh báo |
| [#53](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/53) API-16 + SC-029 kiểm pick/xếp xe từng dòng (lot, SL, vùng nhiệt lot và xe) | R4 | S3 × C3 → 5 | 5 | Giữ: thêm kiểm vùng nhiệt xe mà prototype chưa có (AS-L4-38) |
<!-- /AUTO:samples -->

Các issue giữ nguyên vì lý do chốt ở cột cuối khớp đúng ô ma trận. Ngoài mẫu, các story còn lại lấy SWP của skill.

**SWP của task (thêm ngày 22/12/2026).** Đề yêu cầu mọi issue có point, nên 53 task cũng được chấm bằng đúng ma trận trên (AI chọn Scope/Complexity; Scope/Complexity của task không được vượt story, script kiểm). Skill áp lại R1–R4 trên task và chọn 9 mẫu dưới đây. Người học review ngày 23/12/2026: giữ 6, hạ 3 task từ 5 xuống 3 SWP (giờ không đổi); field `Story Point (SWP đã review)` trên Project mang SWP đã chốt.

<!-- AUTO:task-samples -->
| Task | Lý do skill chọn | Skill chấm (Scope × Complexity → SWP) | Bạn chốt | Lý do |
|---|---|---|---|---|
| [#110](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/110) Client bản đồ + timeout (story E6-06b) | R2 | S2 × C4 → 5 | 5 | Giữ: nhà cung cấp bản đồ chưa chốt (#61), phải viết interface + client cho API chưa biết; hạ còn 3 nếu #61 trả lời API đơn giản |
| [#125](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/125) Fixture ca biên: ràng buộc ngày, nghỉ giữa ca (story E6-07h) | R2 | S2 × C4 → 5 | 3 | Hạ 5→3 (S2×C3): 2 quy tắc so ngưỡng đơn, code của chúng (E6-07b, E6-07c) chỉ C3; test không khó hơn code nó kiểm |
| [#126](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/126) Fixture ca biên: lái liên tục, trung bình (story E6-07h) | R2 | S2 × C4 → 5 | 3 | Hạ 5→3 (S1×C4): C4 đúng vì có cửa sổ trượt, nhưng chỉ là dữ liệu test + assert; cùng ô với E6-07d-T3, E6-07e-T3 |
| [#133](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/133) Kịch bản chèn nghỉ + sự kiện bất khả kháng (story E6-11) | R2 | S3 × C3 → 5 | 3 | Hạ 5→3 (S3×C2): E2E chỉ thao tác và so kết quả, cùng dạng T1 (3 SWP); 5 SWP thì bằng cả story |
| [#87](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/87) Policy RLS bảng master/giao dịch theo ma trận vai trò (story E0-06) | R4 | S3 × C2 → 3 | 3 | Giữ: policy lặp theo mẫu, ít nhánh; thực tế 24h ≈ 3,4 SWP xác nhận điểm |
| [#89](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/89) Ghi kết quả kiểm từng dòng, idempotent (story E2-04a) | R4 | S2 × C3 → 3 | 3 | Giữ: ~17 trường, 1 khóa idempotent, 2×409, 2×422; song song cùng key xử lý bằng UQ là mẫu quen |
| [#91](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/91) State machine trạng thái lot + lý do, 409 khi sai luồng (story E3-04) | R4 | S2 × C3 → 3 | 3 | Giữ: 1 API, state machine 4 trạng thái + transaction 4 bảng = C3 |
| [#95](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/95) Hàm Postgres phân bổ + khóa dòng tồn (story E4-04a) | R4 | S2 × C4 → 5 | 5 | Giữ: khóa dòng theo thứ tự lot_id, kiểm lại tồn sau khóa — lõi đồng thời khó nhất của story |
| [#106](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/106) Trừ tồn + ghi sự kiện trong 1 transaction (story E5-04) | R4 | S3 × C3 → 5 | 5 | Giữ: ghi 6 bảng trong 1 transaction; khóa có thứ tự nhưng không có ca tranh chấp riêng nên chưa tới C4 |
<!-- /AUTO:task-samples -->

## 2. Cách quy ra giờ

- **Cách chọn:** quy ước đổi SWP ra giờ, không ước giờ trực tiếp từng issue.
- **Quy tắc:** `giờ = SWP đã review × 7`. 1 SWP = 0,5 ngày công code × (1 + FixBug 0,3 + UT 0,7) = 1 ngày công = 7h — đúng hệ số và giờ/ngày của template estimate Sun* mà LAB-1 dùng.
- **Vì sao:** (1) Giờ suy từ point nên không có 2 con số mâu thuẫn trên cùng issue; review chỉ cần sửa 1 chỗ. (2) Cùng hệ số với LAB-1 nên so sánh được ở mục 4. (3) Lần đầu dùng 4,5h/SWP (chỉ tính code) thì tổng chỉ bằng 37% LAB-1 — đã bỏ vì thiếu UT và sửa lỗi (xem AI-report).
- **Áp dụng nhất quán:** hệ số khai ở 1 chỗ (`data/backlog.json › meta.hours_per_swp`); script skill tính giờ cho mọi story; script đẩy lên Project ghi field `Estimate (h)` từ kết quả đó. Issue làm rõ (BrSE) cũng theo quy tắc này (1 SWP = 7h: soạn câu hỏi, theo dõi, cập nhật spec).
- **Chia xuống task:** story > 3 SWP chia task ≤ 21h (3 ngày công, chuẩn WBS Sun\*), tổng giờ task = giờ story (skill kiểm). Giờ task là phần chia của giờ story theo bước kỹ thuật, không tính lại từ SWP task.
- **Story và task đều có point + giờ trên Project:** task mang SWP (ma trận) + giờ của nó; story mang SWP đã review + giờ = SWP × 7 = tổng giờ task (Spent time của story = tổng Spent time task).
- **Quy tắc cộng tổng (một quy tắc, dùng ở mọi bảng):** SWP, giờ ước lượng và giờ thực tế **chỉ cộng ở tầng story**. SWP task chỉ là point của từng task, không cộng vào tổng: ma trận không cộng dồn được (24 story có task = 135 SWP, nhưng 53 task cộng lại = 144 SWP). Cộng trên Project thì bỏ các task (mã `-T1`, `-T2`… trong tiêu đề), nếu không sẽ đếm trùng.
- **Lệch với Sun Estimate:** Sun Estimate chấm và tính velocity ở issue lá (Task/Bug); lab này chấm và review ở story. Nếu đo trên KPI Insight thì phải dùng SWP task (sau khi người review chốt) hoặc chia SWP story xuống task theo tỷ lệ giờ.
- **Giờ chưa tính:** hệ số **Buffer 0,3** và **Management 0,2** của template Sun\* (sheet Appendix), PM, họp, BrSE dịch spec, hạ tầng, test hệ thống cả dự án — LAB-1 tính ở sheet riêng (07_Spec・PM・Non-dev, 03_Infrastructure, 06_QA). Muốn ra giá gửi khách thì phải cộng các phần này.

## 3. Tổng theo epic

<!-- AUTO:epic-totals -->
| Epic | Số story | Số task | Tổng SWP (story) | Tổng giờ (story) | SWP task (tham khảo, không cộng) | Ghi chú |
|---|---|---|---|---|---|---|
| [#1](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/1) Nền tảng kỹ thuật | 10 | 4 | 33 | 231 | 9 | RLS (E0-06) trượt sang Sprint 2; E0-10 kiểm bảo mật |
| [#2](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/2) MF-00 Đăng nhập & trang chủ | 4 | 0 | 8 | 56 | 0 | OIDC chờ khách (E1-02) |
| [#3](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/3) MF-01 Hẹn nhập, kiểm nhập & tạo lot | 11 | 2 | 28 | 196 | 6 | Issue cha E2-04 có 6 sub-issue |
| [#4](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/4) MF-02 Tồn kho & trạng thái lot | 5 | 2 | 12 | 84 | 5 | — |
| [#5](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/5) MF-03 Đơn hàng & phân bổ | 13 | 11 | 46 | 322 | 31 | E4-04a SWP 8 (đồng thời); E4-09 test hiệu năng |
| [#6](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/6) MF-04 Xuất hàng & lịch sử giao | 7 | 8 | 28 | 196 | 21 | Phụ thuộc bảng vehicle (E0-02); E5-07 E2E xuyên luồng MF-01 → MF-04 |
| [#7](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/7) Lập tuyến & giới hạn giờ lái xe tải 2024 | 21 | 26 | 89 | 623 | 72 | Ràng buộc giờ lái 2024; đường găng tới Sprint 10 |
| **Tổng** | 71 | 53 | 244 | 1.708 | 144 | Cộng ở story; không tính epic, issue cha, SWP task |
<!-- /AUTO:epic-totals -->

Kế hoạch sprint (capacity theo PREMISE P-A1, có xét phụ thuộc trong [`data/dependencies.json`](data/dependencies.json)):

<!-- AUTO:sprint-plan -->
| Sprint | Bắt đầu | SWP | Giờ | Số story |
|---|---|---|---|---|
| Sprint 1 | 2026-12-07 | 43 | 301 | 18 |
| Sprint 2 | 2026-12-21 | 13 | 91 | 7 |
| Sprint 3 | 2027-01-04 | 27 | 189 | 10 |
| Sprint 4 | 2027-01-18 | 18 | 126 | 5 |
| Sprint 5 | 2027-02-01 | 34 | 238 | 7 |
| Sprint 6 | 2027-02-15 | 24 | 168 | 7 |
| Sprint 7 | 2027-03-01 | 26 | 182 | 5 |
| Sprint 8 | 2027-03-15 | 15 | 105 | 4 |
| Sprint 9 | 2027-03-29 | 24 | 168 | 3 |
| Sprint 10 | 2027-04-12 | 20 | 140 | 5 |
<!-- /AUTO:sprint-plan -->

## 4. So với estimate LAB-1

LAB-1 (giờ) = (BE + FE Implement MD) × 2 + Design MD, × 7h — lấy từ sheet 01_Server của file LAB-1 (số đã chép ở [`data/lab1-effort.json`](data/lab1-effort.json)).
LAB-5 (giờ, dev) = story của epic **trừ** việc QA (`test`) và làm rõ (`clarification`), để cùng phạm vi với 01_Server.

<!-- AUTO:lab1-compare -->
| Phần (epic, FT LAB-1) | LAB-1 (giờ) | LAB-5 (giờ, dev) | Chênh | Vì sao |
|---|---|---|---|---|
| Nền tảng kỹ thuật (CM-01, CM-02) | 497 | 210 | -58% | LAB-1 ước theo stack React + NestJS + AWS/Terraform (CM-01 25 MD gồm cả read model kho sự kiện, CM-02 13 MD design system). LAB-4 đổi sang Next.js + Supabase (ADR-001): Auth, RLS, migration có sẵn; LAB-5 chỉ lấy phần ADR-002/003 cần cho 4 luồng |
| MF-00 Đăng nhập & trang chủ (FT-055, FT-061) | 161 | 49 | -70% | LAB-1 FT-055 là OIDC + MFA (AS-13). LAB-5 làm Supabase Auth email/mật khẩu, OIDC chưa estimate (P-D2) |
| MF-01 Hẹn nhập, kiểm nhập & tạo lot (FT-010, FT-011, FT-012, FT-013, FT-014, FT-049) | 550 | 168 | -69% | LAB-1 FT-011 (Implement 11 MD + Design 1,5 MD) tính UI thiết bị cầm tay + ảnh; wireframe SC-015 LAB-4 là web thường. Chia nhỏ theo detail design thấy nhiều phần dùng lại E0-04 (sự kiện), E0-09 (idempotency) |
| MF-02 Tồn kho & trạng thái lot (FT-019, FT-020) | 206 | 70 | -66% | LAB-4 chỉ còn 1 API tìm + 1 màn hình chi tiết; lịch sử lot đọc từ bảng sự kiện chung (E0-04) |
| MF-03 Đơn hàng & phân bổ (FT-021, FT-022, FT-023, FT-025, FT-026, FT-027) | 525 | 224 | -57% | LAB-1 FT-026 tính cả màn hình nhập CSV riêng (Implement 9 MD); LAB-5 gộp vào SC-025. Phân bổ nguyên tử (E4-04a) đã có cách làm trong ADR-004 nên rủi ro thấp hơn lúc LAB-1 |
| MF-04 Xuất hàng & lịch sử giao (FT-024, FT-029, FT-030) | 343 | 140 | -59% | LAB-1 FT-029 tính UI quét mã trên thiết bị (Implement 11 MD); LAB-4 SC-029 là web nhập/quét bằng bàn phím |
| Lập tuyến & giới hạn giờ lái xe tải 2024 (FT-037, FT-038, FT-039, FT-040, FT-041) | 724 | 518 | -29% | Chênh ít nhất. Engine kiểm giờ lái LAB-5 (E6-07a..g = 34 SWP ≈ 238h) **lớn hơn** LAB-1 FT-038 (Implement 13 MD + Design 0,5 MD → 185,5h sau hệ số) vì tách theo từng quy tắc và lộ độ khó của P-A2, P-A3. Bù lại màn hình lập tuyến nhỏ hơn: không kéo thả, không tối ưu tự động (P-D1) |
| **Tổng (dev)** | 3.006 | 1.379 | -54% | Xem đoạn dưới bảng |
<!-- /AUTO:lab1-compare -->

LAB-5 thấp hơn LAB-1 khoảng một nửa. Ba nguyên nhân chính: (1) đổi stack ở LAB-4 (ADR-001) bỏ được nhiều phần nền tảng tự xây; (2) LAB-1 ước theo yêu cầu RFP đầy đủ (thiết bị cầm tay, OIDC, màn hình CSV riêng), detail design LAB-4 thu nhỏ một số phần; (3) estimate từ dưới lên thường thiếu việc "ở giữa" (tích hợp, sửa sau review). Cách dùng: **giữ LAB-1 làm trần ngân sách**, theo dõi velocity thực; Sprint 1 đạt 30 SWP so với 42 cam kết (xem `progress-report.md`) — nếu tỉ lệ này kéo dài, tổng thực tế sẽ gần LAB-1 hơn.
Chỉ có E6 chênh ít nhất: break theo từng quy tắc làm lộ ra độ khó mà LAB-1 gộp chung trong 1 dòng FT-038.
