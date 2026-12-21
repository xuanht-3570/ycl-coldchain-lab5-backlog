# Task breakdown — YCL ColdChain (LAB-5)

Nguồn: spec LAB-4 (07/12/2026) + [`PREMISE.md`](PREMISE.md). Dữ liệu gốc: [`data/backlog.json`](data/backlog.json); các bảng dưới đây sinh từ file đó.
Mã `E6-07d` = tiền tố tiêu đề issue (`[E6-07d] …`) — tìm trên Project bằng mã này.

## 1. Nguyên tắc chia task

**Độ hạt — chia tới đâu thì dừng**
- 1 issue lá = 1 việc 1 người làm xong trong ≤ 1 sprint, có tiêu chí xong kiểm được, **≤ 8 SWP** (≈ 8 ngày công).
- Đơn vị cắt theo spec LAB-4: 1 API, 1 màn hình, hoặc 1 cặp API + màn hình nếu nhỏ (≤ 3 SWP). Quy tắc nghiệp vụ có test biên riêng thì tách thành issue riêng.
- Skill chấm ra 13 SWP → bắt buộc tách. Tiêu đề chứa "và" nối 2 việc khác người làm → tách.

**Khi nào tách sub-issue**
- Một chức năng của detail design (vd API-05 kiểm nhập) có ≥ 3 phần khác nhau về quy tắc hoặc người làm → issue cha (container, không có point) + sub-issue.
- 5 issue cha: E2-04 kiểm nhập, E4-04 phân bổ, E6-06 tạo tuyến, E6-07 engine giờ lái, E6-09 công bố tuyến.

**Định nghĩa xong (DoD), áp cho mọi issue lá**
1. Đạt mọi ô "Tiêu chí xong" trong issue.
2. Có unit test cho từng quy tắc; ca biên ghi trong tiêu chí có test.
3. CI xanh (lint, typecheck, test); 1 người khác review và approve PR.
4. API đúng request/response của API Design LAB-4 (hoặc `design/route-driver-hours.md`); màn hình đúng số mục của wireframe.
5. Issue làm rõ (`clarification`): xong khi có câu trả lời bằng văn bản và đã cập nhật PREMISE / issue liên quan.

**Dùng epic → issue → sub-issue trên Project**
- Epic = issue nhãn `epic`, 1 epic / 1 luồng chính LAB-4 (MF-00..04) + nền tảng + giờ lái + kiểm thử. Quan hệ cha-con bằng **sub-issue của GitHub** (không dùng checklist).
- SWP và giờ chỉ ghi ở issue lá → cộng theo epic không đếm trùng. Trạng thái epic/issue cha = tổng hợp từ con.
- Field trên Project: `Status` (Todo · In Progress · In Review · Blocked · Done), `Sprint` (Iteration), `Phụ trách (giả định)`, `SWP (đã review)`, `Giờ ước lượng`.
- Nhãn: `driver-2024` (ràng buộc đặc thù), `clarification` (làm rõ), `test` (việc QA).

## 2. Spec → issue

<!-- AUTO:spec-issue -->
| Spec | Epic | Issue / sub-issue (* = issue cha) | Phần spec chưa thành issue và vì sao |
|---|---|---|---|
| system-architecture.md, ADR-001..005, Database Design | [#1](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/1) | [#9](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/9), [#10](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/10), [#11](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/11), [#12](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/12), [#13](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/13), [#14](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/14), [#15](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/15), [#16](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/16), [#17](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/17) | Read model đầy đủ cho kho sự kiện, IaC, giám sát, backup (LAB-1 sheet 03_Infrastructure): LAB-4 không có detail design, tính riêng ở phần hạ tầng |
| SC-001, SC-002, API-01, FT-055, FT-061 | [#2](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/2) | [#18](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/18), [#19](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/19), [#20](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/20), [#21](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/21) | OIDC + MFA cho production: chưa có IdP của khách nên chưa estimate, chờ E1-02 (PREMISE P-D2) |
| SC-013..015, API-02..05, FT-010..014, FT-049, DD inbound-confirm | [#3](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/3) | [#22](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/22), [#23](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/23), [#24](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/24), [#25](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/25)*, [#26](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/26), [#27](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/27), [#28](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/28), [#29](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/29), [#30](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/30), [#31](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/31), [#32](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/32), [#33](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/33) | SC-016 duyệt vùng nhiệt tạm: LAB-4 hoãn (PREMISE LAB-4 §3), chưa có bảng |
| SC-019, SC-020, API-06..08, FT-019, FT-020, DD lot-status | [#4](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/4) | [#34](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/34), [#35](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/35), [#36](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/36), [#37](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/37), [#38](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/38) | Di chuyển vị trí, kiểm kê (FT-015..018): ngoài 4 luồng chính của LAB-4 |
| SC-024..026, API-09..13, FT-021..023, FT-025..027, ADR-004, DD allocation | [#5](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/5) | [#39](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/39), [#40](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/40), [#41](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/41), [#42](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/42)*, [#43](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/43), [#44](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/44), [#45](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/45), [#46](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/46), [#47](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/47), [#48](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/48), [#49](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/49), [#50](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/50), [#51](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/51) | — |
| SC-027, SC-029, SC-030, API-14..19, FT-024, FT-029, FT-030, DD dispatch | [#6](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/6) | [#52](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/52), [#53](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/53), [#54](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/54), [#55](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/55), [#56](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/56), [#57](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/57) | POD, app tài xế, khiếu nại (SC-034..038): LAB-4 hoãn tới khi chốt thiết bị tài xế |
| PREMISE P-01 (thêm), DB Design nhóm route + driver_rule_version, FT-037..041 | [#7](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/7) | [#58](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/58), [#59](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/59), [#60](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/60), [#61](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/61), [#62](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/62), [#63](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/63)*, [#64](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/64), [#65](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/65), [#66](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/66), [#67](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/67)*, [#68](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/68), [#69](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/69), [#70](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/70), [#71](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/71), [#72](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/72), [#73](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/73), [#74](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/74), [#75](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/75), [#76](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/76), [#77](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/77)*, [#78](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/78), [#79](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/79), [#80](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/80), [#81](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/81) | Tối ưu tuyến tự động (AS-12, P-D1); giờ lái thực tế ACTUAL (P-A5) |
| system-architecture.md §NFR, R-06 (fixture) | [#8](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/8) | [#82](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/82), [#83](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/83), [#84](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/84) | UAT, kiểm dữ liệu migration (LAB-1 06_QA TS-09, TS-10): ngoài phạm vi sprint phát triển |
<!-- /AUTO:spec-issue -->

Phần **chưa thành issue ở cấp hệ thống**: các FG ngoài 4 luồng chính mà LAB-4 không có detail design — duyệt master (SC-006..012), thu hồi/truy xuất (SC-044..047), báo cáo, tích hợp ERP. Sẽ break khi có detail design.

## 3. Hạng mục chịu ràng buộc đặc thù của đề (Product B: giới hạn giờ lái xe tải từ 2024)

Tất cả nằm ở epic E6, nhãn `driver-2024`. Không gộp thành 1 task "lập tuyến" vì mỗi quy tắc có cách tính, dữ liệu đầu vào và ca biên khác nhau, và cách hiểu một số quy tắc còn chờ khách (E6-03).

<!-- AUTO:constraint -->
| Ràng buộc | Issue | Vì sao tách riêng |
|---|---|---|
| Giờ lái xe tải 2024 | [#58](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/58) Migration schema tuyến & giờ lái + seed quy tắc 2024 | Bảng quy tắc là dữ liệu có phiên bản, không hard-code; seed bản 2024 ở trạng thái chưa active |
| Giờ lái xe tải 2024 | [#59](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/59) Master phiên bản quy tắc giờ lái: bắt buộc ngày kiểm nguồn trước khi active | Quy định có thể đổi; tuyến phải gắn đúng phiên bản hiệu lực lúc công bố, nguồn phải được kiểm lại trước khi active |
| Giờ lái xe tải 2024 | [#60](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/60) Làm rõ Q-L4-01: nghỉ tối thiểu sau 4h lái, cách chia nghỉ, cửa sổ tính TB 2 ngày | Thời gian nghỉ tối thiểu và cách tính TB 2 ngày quyết định độ khó E6-07d/e; chưa có câu trả lời thì estimate dựa giả định P-A2, P-A3 |
| Giờ lái xe tải 2024 | [#61](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/61) Làm rõ IF-MAP-01: nhà cung cấp bản đồ, quota, chính sách cache | Thời gian chạy giữa các điểm dừng lấy từ bản đồ là đầu vào của mọi phép tính giờ lái |
| Giờ lái xe tải 2024 | [#62](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/62) Tái kiểm nguồn chính thức của quy định giờ lái 2024 | RFP ghi giá trị là bản tóm tắt cần kiểm lại; sai nguồn = sai toàn bộ kết quả kiểm |
| Giờ lái xe tải 2024 | [#64](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/64) API tạo/sửa tuyến nháp: gán đơn, kiểm vùng nhiệt xe, cửa sổ giao, giờ rời kho | Gán đơn vào tuyến phải tách thời gian lái / chờ / giao ngay từ đầu vì chờ tính vào giờ ràng buộc chứ không tính vào giờ lái |
| Giờ lái xe tải 2024 | [#65](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/65) Adapter bản đồ IF-MAP-01: timeout, cache, chặn công bố khi ước lượng quá 24h | Ước lượng bản đồ quá 24h thì cấm công bố; timeout phải dùng cache để không chặn lập tuyến |
| Giờ lái xe tải 2024 | [#66](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/66) SC-031 màn hình lập tuyến: timeline lái/chờ/giao/nghỉ, đơn chưa gán | Người lập kế hoạch phải thấy đúng khoảng thời gian vi phạm để sửa tuyến |
| Giờ lái xe tải 2024 | [#68](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/68) Dựng timeline ca từ điểm dừng + nghỉ (chờ = ràng buộc, không tính lái) | Mọi quy tắc dùng chung timeline ca; tách riêng để test độc lập |
| Giờ lái xe tải 2024 | [#69](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/69) Kiểm giờ ràng buộc ngày (13h thường, tối đa 15h) | Giới hạn ngày 13h/15h — quy tắc đơn, test biên riêng |
| Giờ lái xe tải 2024 | [#70](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/70) Kiểm nghỉ giữa 2 ca (mục tiêu 11h, tối thiểu 9h) dùng ca trước | Cần dữ liệu ca trước (ngày khác) → khác loại với quy tắc trong ngày |
| Giờ lái xe tải 2024 | [#71](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/71) Kiểm lái liên tục ≤ 4h và điều kiện nghỉ ngắt quãng | Nghỉ chia nhỏ cộng dồn (P-A2) là quy tắc nhiều biến nhất; nâng 5→8 SWP khi review |
| Giờ lái xe tải 2024 | [#72](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/72) Kiểm lái trung bình: 2 ngày ≤ 9h/ngày, 2 tuần ≤ 44h/tuần | Cửa sổ trượt 2 ngày và 2 tuần, cách hiểu theo P-A3 — có thể đổi khi khách trả lời E6-03 |
| Giờ lái xe tải 2024 | [#73](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/73) Tích lũy tháng 284h, năm 3.300h ràng buộc và 960h tăng ca | Tích lũy tháng/năm đọc nhiều tuyến đã công bố, khác tầng dữ liệu với kiểm theo tuyến |
| Giờ lái xe tải 2024 | [#74](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/74) Ghi route_violation: khoảng vi phạm chính xác, giá trị đo vs giới hạn | Định dạng vi phạm dùng chung cho màn hình và chặn công bố |
| Giờ lái xe tải 2024 | [#75](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/75) Bộ test quy tắc giờ lái theo fixture (biên, qua nửa đêm, đổi phiên bản quy tắc) | Quy định pháp lý: mỗi quy tắc cần bộ ca biên riêng; tuyến cũ không bị áp phiên bản quy tắc mới |
| Giờ lái xe tải 2024 | [#76](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/76) Chèn điểm nghỉ gợi ý trước khi lái liên tục vượt 4h | Chèn nghỉ dựa vào bộ đếm lái liên tục của E6-07d, không gộp được vào tạo tuyến |
| Giờ lái xe tải 2024 | [#78](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/78) API công bố: gắn phiên bản quy tắc hiệu lực, cấm khi vi phạm, sửa sau công bố bắt buộc lý do | Công bố = điểm chốt pháp lý: gắn phiên bản quy tắc, cấm khi có vi phạm, bản đã công bố bất biến |
| Giờ lái xe tải 2024 | [#79](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/79) SC-032 danh sách phiên bản tuyến & so sánh bản cũ | Kiểm toán lại các phiên bản tuyến đã công bố |
| Giờ lái xe tải 2024 | [#80](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/80) SC-033 ghi sự kiện bất khả kháng kèm bằng chứng, tách khỏi kết quả tuân thủ | Sự kiện bất khả kháng ghi riêng, không được sửa kết quả tuân thủ đã tính |
| Giờ lái xe tải 2024 | [#81](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/81) E2E lập tuyến: hợp lệ, vi phạm, chèn nghỉ, sự kiện bất khả kháng | Nghiệm thu ACC-SCH-01 cần 4 kịch bản riêng của lập tuyến |
<!-- /AUTO:constraint -->

Tác động lên estimate: epic E6 chiếm **89 / 244 SWP (36%)** dù chỉ là 1 trong 8 epic; riêng engine (E6-07a..h) 42 SWP.

## 4. Chỗ hở / mâu thuẫn của spec LAB-4 phát hiện khi break

| # | Spec | Chỗ hở / mâu thuẫn | Xử lý |
|---|---|---|---|
| 1 | DB Design nhóm `route` | Có 7 bảng nhưng không có API, màn hình, luồng xử lý → không break được | Đã sửa thiết kế — PREMISE P-01 |
| 2 | `vehicle`, `driver` | Nằm trong nhóm "Chỉ thiết kế" nhưng FT-029 (Sprint 3) cần kiểm vùng nhiệt xe | Đã sửa thiết kế — PREMISE P-02 |
| 3 | `driver_rule_version.break_min_minutes` | RFP không ghi thời gian nghỉ, không nói có được chia nhỏ không | Giả định PREMISE P-A2 + tạo issue làm rõ E6-03 |
| 4 | FR-SCH-02 "TB 9h/ngày (2 ngày)" | Không rõ cửa sổ 2 ngày tính thế nào | Giả định PREMISE P-A3 + E6-03 |
| 5 | Giới hạn năm 3.300h / 960h | Không có mốc đầu năm | Giả định PREMISE P-A4 |
| 6 | `driver_duty_day` basis ACTUAL | Không có nguồn giờ thực tế (app tài xế ngoài phạm vi) | Giả định PREMISE P-A5 |
| 7 | IF-MAP-01 | Chưa chọn nhà cung cấp bản đồ, quota (AS-11) | Tạo issue làm rõ E6-04 |
| 8 | FR-SCH-02 so với quy định 2024 bản đầy đủ | Quy định có thêm điều kiện (vd ngày ràng buộc trên 14h chỉ vài lần/tuần, ngoại lệ tháng theo thỏa ước lao động) mà RFP không nêu | Để mở: giả định không được thêm giới hạn RFP không ghi; đưa vào câu hỏi E6-03 và việc kiểm nguồn E6-05 |
| 9 | BR-TRACE-01 vs FR-REC-05 | 2 quy tắc chồng nhau khi thiếu trường truy xuất (Q-L4-04) | Tạo issue làm rõ E2-05; tạm giữ hướng P-D5 |
| 10 | SC-026 / API-11 | Chốt phân bổ một phần, dữ liệu lịch sử thiếu hạn (Q-L4-13, Q-L4-26) | Tạo issue làm rõ E4-06 |
| 11 | ADR-005 / FT-055 | OIDC + MFA cho production chưa có IdP | Tạo issue làm rõ E1-02; hướng P-D2 |
