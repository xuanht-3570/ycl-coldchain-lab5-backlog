# Task breakdown — YCL ColdChain (LAB-5)

Nguồn: bản spec LAB-4 (phát hành 2026-11-30; bổ sung MF-05 lập tuyến & giờ lái ngày 2026-12-21; sửa 3 chỗ mâu thuẫn ngày 2026-12-22, mục 4) + [`PREMISE.md`](PREMISE.md). Dữ liệu gốc: [`data/backlog.json`](data/backlog.json); các bảng dưới đây sinh từ file đó.
Mã `E6-07d` = tiền tố tiêu đề issue (`[E6-07d] …`) — tìm trên Project bằng mã này.

## 1. Nguyên tắc chia task

Theo chuẩn WBS Sun\* (Epic → Story → Task). Trên GitHub: **epic → issue → sub-issue**.

| Tầng | Là gì | Độ hạt | Mang gì trên Project |
|---|---|---|---|
| Epic | 1 mảng chức năng (nền tảng, MF-00..05; MF-05 = giờ lái) — **không chia theo phase** | — | Status, Priority |
| Issue cha (container) | Gom các story của 1 chức năng detail design lớn (vd API-05 kiểm nhập) | — | Status tổng hợp từ con |
| Story | 1 việc tạo ra kết quả kiểm được, có tiêu chí xong | **≤ 8 SWP**, gọn trong 1 sprint | **Story Point** (SWP đã review), **Estimate (h)** = SWP × 7 = tổng giờ task, Spent time (h) |
| Task | Việc 1 người làm | **1–3 ngày công = ≤ 21h**, 1 người phụ trách | **Story Point** (SWP skill chấm, cùng ma trận), **Estimate (h)**, Spent time (h) |

**Chia tới đâu thì dừng**
- Story cắt theo spec LAB-4: 1 API, 1 màn hình, hoặc cặp API + màn hình nếu nhỏ; quy tắc nghiệp vụ có test biên riêng thì là story riêng. Skill chấm ra 13 SWP → bắt buộc tách story.
- Story **≤ 3 SWP** (≤ 21h) đã đúng cỡ task → giữ 1 issue, ghi cả Story Point và Estimate.
- Story **> 3 SWP** → tách task con theo bước kỹ thuật (vd: logic chính / xử lý lỗi / test ca biên; API / màn hình). Tổng giờ task = SWP × 7h; skill `swp-scoring` dừng nếu có task > 21h hoặc tổng không khớp.
- Point chấm và review ở tầng story, nên tách task không làm đổi kết quả review. Task cũng có SWP (cùng ma trận) để mọi issue có point, nhưng **tổng SWP và tổng giờ chỉ cộng ở story** (quy tắc ở `estimate.md` mục 2) — cộng trên Project thì bỏ task, nếu không sẽ đếm trùng.

**Khi nào dùng issue cha:** 1 chức năng detail design có ≥ 3 story khác nhau về quy tắc hoặc người làm. Có 5 issue cha: E2-04 kiểm nhập, E4-04 phân bổ, E6-06 tạo tuyến, E6-07 engine giờ lái, E6-09 công bố tuyến.

**Định nghĩa xong (DoD), áp cho mọi story**
1. Đạt mọi ô "Tiêu chí xong" trong issue; mọi task con đã Done.
2. Có unit test cho từng quy tắc; ca biên ghi trong tiêu chí có test.
3. CI xanh (lint, typecheck, test); 1 người khác review và approve PR.
4. API đúng request/response của API Design LAB-4; màn hình đúng số mục của wireframe.
5. Đã ghi **Spent time** cho story/task.
6. Issue làm rõ (`clarification`): xong khi có câu trả lời bằng văn bản và đã cập nhật PREMISE / issue liên quan.

**Field và nhãn trên Project** — đối chiếu thủ công theo checklist GitHub Project A1–A10 của KPI Insight (A1–A8 cấu hình Project, A9–A10 nhãn); Project không nối KPI Insight nên chưa chấm tự động
- Field: `Status` (Todo · In Progress · In Review · Blocked · Done · Cancelled · Closed — 2 option đóng cuối thêm ngày 22/12 để việc huỷ không bị tính là issue mở), `Sprint` (Iteration), `Story Point (SWP đã review)`, `Estimate (h)`, `Spent time (h)`, `Priority` (P0/P1 — lấy từ độ ưu tiên FT ở LAB-1), `Start date` / `Due date` (theo sprint), `Phụ trách (giả định)`.
- Assignee GitHub = tài khoản học viên (tài khoản thật duy nhất); người phụ trách giả định nằm ở field riêng.
- Nhãn: 1 nhãn phase (`requirements` · `development` · `testing`) + 1 nhãn tracker theo tầng cho mọi issue: story = `feature` (story làm rõ / kiểm thử = `task`), task con = `task`; thêm `epic`, `driver-2024` (ràng buộc đặc thù), `clarification`.
- Việc kiểm thử nằm trong epic chức năng của nó (nhãn `testing`), không gom thành epic "kiểm thử".

## 2. Spec → issue

<!-- AUTO:spec-issue -->
| Spec | Epic | Story / sub-issue (* = issue cha; (n task) = số task con) | Phần spec chưa thành issue và vì sao |
|---|---|---|---|
| system-architecture.md, ADR-001..005, Database Design | [#1](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/1) | [#9](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/9), [#10](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/10), [#11](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/11), [#12](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/12) (2 task), [#13](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/13), [#14](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/14) (2 task), [#15](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/15), [#16](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/16), [#17](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/17), [#84](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/84) | Read model đầy đủ cho kho sự kiện, IaC, giám sát, backup (LAB-1 sheet 03_Infrastructure): LAB-4 không có detail design, tính riêng ở phần hạ tầng |
| SC-001, SC-002, API-01, FT-055, FT-061 | [#2](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/2) | [#18](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/18), [#19](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/19), [#20](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/20), [#21](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/21) | OIDC + MFA cho production: chưa có IdP của khách nên chưa estimate, chờ E1-02 (PREMISE P-D2) |
| SC-013..015, API-02..05, FT-010..014, FT-049, DD inbound-confirm | [#3](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/3) | [#22](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/22), [#23](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/23), [#24](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/24), [#25](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/25)*, [#26](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/26) (2 task), [#27](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/27), [#28](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/28), [#29](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/29), [#30](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/30), [#31](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/31), [#32](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/32), [#33](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/33) | SC-016 duyệt vùng nhiệt tạm: LAB-4 hoãn (PREMISE LAB-4 §3), chưa có bảng |
| SC-019, SC-020, API-06..08, FT-019, FT-020, DD lot-status | [#4](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/4) | [#34](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/34), [#35](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/35), [#36](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/36), [#37](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/37) (2 task), [#38](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/38) | Di chuyển vị trí, kiểm kê (FT-015..018): ngoài luồng chính MF-00..05 của LAB-4 |
| SC-024..026, API-09..13, FT-021..023, FT-025..027, ADR-004, DD allocation | [#5](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/5) | [#39](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/39), [#40](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/40), [#41](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/41) (2 task), [#42](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/42)*, [#43](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/43) (3 task), [#44](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/44), [#45](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/45), [#46](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/46), [#47](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/47), [#48](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/48) (2 task), [#49](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/49), [#50](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/50) (2 task), [#51](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/51), [#83](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/83) (2 task) | — |
| SC-027, SC-029, SC-030, API-14..19, FT-024, FT-029, FT-030, DD dispatch | [#6](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/6) | [#52](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/52), [#53](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/53) (2 task), [#54](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/54) (2 task), [#55](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/55) (2 task), [#56](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/56), [#57](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/57), [#82](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/82) (2 task) | POD, app tài xế, khiếu nại (SC-034..038): LAB-4 hoãn tới khi chốt thiết bị tài xế |
| SC-031..033, API-20..26, FT-037..041, DD route-check, DD route-publish, ADR-006, DB Design nhóm route + driver_rule_version | [#7](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/7) | [#58](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/58), [#59](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/59), [#60](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/60), [#61](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/61), [#62](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/62), [#63](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/63)*, [#64](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/64) (2 task), [#65](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/65) (3 task), [#66](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/66) (2 task), [#67](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/67)*, [#68](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/68), [#69](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/69), [#70](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/70) (2 task), [#71](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/71) (3 task), [#72](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/72) (3 task), [#73](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/73) (2 task), [#74](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/74), [#75](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/75) (3 task), [#76](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/76) (2 task), [#77](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/77)*, [#78](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/78) (2 task), [#79](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/79), [#80](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/80), [#81](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/81) (2 task) | Tối ưu tuyến tự động (AS-12, P-D1); giờ lái thực tế ACTUAL (P-A5) |
<!-- /AUTO:spec-issue -->

Phần **chưa thành issue ở cấp hệ thống**: các FG ngoài 6 luồng chính MF-00..05 mà LAB-4 không có detail design — duyệt master (SC-006..012), thu hồi/truy xuất (SC-044..047), báo cáo, tích hợp ERP. Sẽ break khi có detail design. UAT và kiểm dữ liệu migration (LAB-1 06_QA TS-09, TS-10) nằm ngoài các sprint phát triển.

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

Tác động lên estimate: epic E6 chiếm **89 / 244 SWP (36%)** dù chỉ là 1 trong 7 epic; riêng engine (E6-07a..h) 42 SWP, tách thành 13 task.

## 4. Chỗ hở / mâu thuẫn của spec LAB-4 phát hiện khi break

| # | Spec | Chỗ hở / mâu thuẫn | Xử lý |
|---|---|---|---|
| 1 | `vehicle`, `driver` | Nằm trong nhóm "Chỉ thiết kế" nhưng FT-029 (Sprint 3) cần kiểm vùng nhiệt xe | Đã sửa thiết kế — PREMISE P-02 |
| 2 | `driver_rule_version.break_min_minutes`, `break_split_min_minutes` | RFP không ghi thời gian nghỉ, không nói có được chia nhỏ không; LAB-4 giả định AS-L4-01, AS-L4-52 chưa được khách xác nhận | Tạo issue làm rõ #60 (chờ trả lời, estimate theo PREMISE P-A2) |
| 3 | FR-SCH-02 "TB 9h/ngày (2 ngày)" | Cửa sổ 2 ngày LAB-4 giả định AS-L4-53, chưa xác nhận | Tạo issue làm rõ #60 (chờ trả lời, estimate theo PREMISE P-A3) |
| 4 | Giới hạn năm 3.300h / 960h | Mốc đầu năm LAB-4 giả định AS-L4-54 (01/04), chưa xác nhận | Giả định — PREMISE P-A4 |
| 5 | `driver_duty_day` basis ACTUAL | Không có nguồn giờ thực tế (app tài xế ngoài phạm vi, LAB-4 AS-L4-55) | Giả định — PREMISE P-A5: chỉ làm PLAN, ACTUAL chưa thành issue |
| 6 | IF-MAP-01 | Chưa chọn nhà cung cấp bản đồ, quota (AS-11); nghĩa của "estimate quá 24h" LAB-4 giả định AS-L4-51 | Tạo issue làm rõ #61 |
| 7 | FR-SCH-02 so với quy định 2024 bản đầy đủ | Quy định có thêm điều kiện (vd ngày ràng buộc trên 14h chỉ vài lần/tuần, ngoại lệ tháng theo thỏa ước lao động) mà RFP không nêu; LAB-4 AS-L4-57 không kiểm các điều kiện này | Để mở: giả định không được thêm giới hạn RFP không ghi; hỏi trong #60, kiểm nguồn ở #62 |
| 8 | BR-TRACE-01 vs FR-REC-05 | 2 quy tắc chồng nhau khi thiếu trường truy xuất (Q-L4-04) | Tạo issue làm rõ #32 (tạm giữ hướng PREMISE P-D5) |
| 9 | SC-026 / API-11 | Chốt phân bổ một phần, dữ liệu lịch sử thiếu hạn (Q-L4-13, Q-L4-26) | Tạo issue làm rõ #49 |
| 10 | ADR-005 / FT-055 | OIDC + MFA cho production chưa có IdP | Tạo issue làm rõ #19 (tạm giữ hướng PREMISE P-D2) |
| 11 | AS-L4-35, FT-019, DD `LotStatus` | Lot đã phân bổ chuyển cách ly: AS-L4-35 + FT-019 chặn 409, Detail Design cho phép kèm cảnh báo (phát hiện 22/12 khi soạn phiếu review task mẫu) | LAB-4 đã sửa 22/12 theo RFP D1 "逸脱は即座に隔離": cho cách ly ngay, trả `qtyAllocated` cảnh báo; API-13/16/18 chặn lot cách ly (API-18 thêm 422 `LOT_NOT_PICKABLE`). Sửa nội dung #37, #92, #55; giờ, SWP không đổi |
| 12 | API-08, FT-019 | Chuyển trạng thái sai luồng: API-08 + Detail Design trả 422, FT-019 trả 409 | LAB-4 đã sửa 22/12 về 409 `INVALID_TRANSITION` (quy ước API Design: 409 = xung đột trạng thái). #91 vốn ghi 409, không đổi |
| 13 | ADR-004, DD `Allocation` | Khóa dòng `lot_stock`: ADR-004 đặt ở API-11, Detail Design đặt ở API-13; #96 ghi "gọi từ API-11" trong khi #98 cũng làm API-13 → dễ làm 2 lần | LAB-4 đã sửa ADR-004 theo Detail Design (API-11 chỉ đề xuất, API-13 khóa + giữ tồn). Tách phạm vi: hàm giữ tồn + khóa dòng + rollback = #43 (#95, #96, gọi từ API-13); #98 = API-12 + route API-13 gọi hàm đó. Sửa tiêu đề #42, #43, #96, #98; giờ không đổi |
