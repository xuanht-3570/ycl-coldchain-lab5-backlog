# Báo cáo tiến độ — YCL ColdChain

**Iteration trên Project:** `Sprint 1` · **Thời gian (giả lập):** 07/12/2026 – 18/12/2026 (10 ngày làm việc) · Ngày báo cáo: 18/12/2026
Số liệu lấy từ field `Status`, `Sprint`, `Story Point`, `Estimate (h)`, `Spent time (h)` trên [GitHub Project](https://github.com/users/xuanht-3570/projects/1) — lọc `Sprint = Sprint 1`, **chỉ cộng story** (task cũng có Story Point/Estimate riêng nhưng không cộng thêm, để không đếm trùng — quy tắc ở [`estimate.md`](estimate.md) mục 2). Đây là sprint giả lập: ngày xong trong [`data/backlog.json`](data/backlog.json) là dữ liệu giả lập.

**Tóm tắt:** cam kết 42 SWP, thêm 1 SWP giữa sprint, **xong 30 SWP (70%)**. 13 SWP chuyển sang Sprint 2, trong đó 2 SWP đang chờ khách trả lời. Mốc gần nhất (MF-01 xong cuối Sprint 3, 15/01/2027) vẫn giữ được; mốc lập tuyến & giờ lái (23/04/2027) có rủi ro, cần khách trả lời câu hỏi Q-L4-01 trước 08/01/2027.

## 1. Trạng thái

<!-- AUTO:sprint1-status -->
| Trạng thái | Số issue (story) | Tổng SWP | Ghi chú | Giờ ước lượng | Giờ thực tế | Issue |
|---|---|---|---|---|---|---|
| Done | 12 | 30 | Gồm E6-05 thêm giữa sprint (09/12); giờ thực tế vượt ước lượng 8% | 210 | 227 | [#9](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/9) E0-01, [#10](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/10) E0-02, [#11](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/11) E0-03, [#12](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/12) E0-04, [#13](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/13) E0-05, [#15](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/15) E0-07, [#16](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/16) E0-08, [#18](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/18) E1-01, [#20](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/20) E1-03, [#22](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/22) E2-01, [#23](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/23) E2-02, [#62](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/62) E6-05 |
| In Review | 1 | 5 | Review yêu cầu bổ sung test theo ma trận quyền | 35 | 36 | [#14](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/14) E0-06 |
| In Progress | 3 | 6 | Mang sang Sprint 2; E6-04 đang so sánh nhà cung cấp bản đồ | 42 | 25 | [#21](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/21) E1-04, [#24](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/24) E2-03, [#61](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/61) E6-04 |
| Blocked | 2 | 2 | Chờ khách trả lời (R1, R3) | 14 | 5 | [#19](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/19) E1-02, [#60](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/60) E6-03 |
| **Tổng Sprint 1** | 18 | 43 | 13 SWP mang sang Sprint 2 | 301 | 293 | — |
<!-- /AUTO:sprint1-status -->

### Ước lượng và thực tế (field `Estimate (h)` / `Spent time (h)`)

<!-- AUTO:sprint1-effort -->
| Phạm vi | Giờ ước lượng | Giờ thực tế | Thực tế / ước lượng |
|---|---|---|---|
| 12 story Done | 210 | 227 | 108% |
<!-- /AUTO:sprint1-effort -->

12 story đã xong tốn hơn ước lượng 8%. Vượt nhiều nhất: E0-04 sự kiện bất biến (+6h, trigger chặn sửa/xóa phải viết lại khi review), E0-05 master có phiên bản (+6h), E1-03 hàng đợi trang chủ (+4h). Việc làm rõ, seed dữ liệu thì dưới ước lượng. Nếu Sprint 2 vẫn vượt ~8%, kế hoạch các sprint sau cộng thêm đệm tương ứng (rủi ro R6).

## 2. Burndown

![Burndown Sprint 1](progress/burndown-sprint-1.png)

<!-- AUTO:burndown -->
| Ngày | Phạm vi (SWP) | Đã xong | Còn lại | Lý tưởng |
|---|---|---|---|---|
| 07/12 | 42 | 0 | 42 | 42.0 |
| 08/12 | 42 | 3 | 39 | 37.3 |
| 09/12 | 43 | 5 | 38 | 32.7 |
| 10/12 | 43 | 8 | 35 | 28.0 |
| 11/12 | 43 | 12 | 31 | 23.3 |
| 14/12 | 43 | 15 | 28 | 18.7 |
| 15/12 | 43 | 22 | 21 | 14.0 |
| 16/12 | 43 | 25 | 18 | 9.3 |
| 17/12 | 43 | 29 | 14 | 4.7 |
| 18/12 | 43 | 30 | 13 | 0.0 |
<!-- /AUTO:burndown -->

**Lệch kế hoạch ở đâu**
- **Đầu sprint chậm (07–11/12):** 3 ngày đầu chỉ xong khởi tạo repo/CI và seed dữ liệu; còn lại cao hơn đường lý tưởng 5–8 SWP. Các việc nền (migration, sự kiện bất biến) xong vào 10–15/12, từ đó tốc độ bắt kịp (riêng 15/12 xong 7 SWP).
- **Phạm vi tăng 1 SWP (09/12):** thêm E6-05 kiểm lại nguồn quy định giờ lái — cần làm trước khi gửi câu hỏi Q-L4-01 cho khách, nếu không câu hỏi có thể sai giá trị.
- **13 SWP chưa xong:** RLS phân quyền E0-06 (5 SWP) đang review, review yêu cầu bổ sung test theo ma trận quyền; E2-03, E1-04 (5 SWP) đang làm; E6-04 (1 SWP) đang so sánh nhà cung cấp bản đồ; E1-02, E6-03 (2 SWP) **chờ khách**.
- **Nguyên nhân gốc:** sprint đầu xếp cho 1 BE 13 SWP phần nền tảng trong khi capacity 9 SWP/người/sprint (PREMISE P-A1). Sprint 2 lấy velocity 30 SWP làm trần, ưu tiên 13 SWP mang sang.

## 3. Rủi ro trễ

| # | Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|---|
| R1 | Khách chưa trả lời cách tính nghỉ sau 4h lái và TB 2 ngày; nếu khác giả định P-A2/P-A3 thì engine phải làm lại | E6-03 → E6-07d, E6-07e, E6-08 | Lập tuyến & giờ lái — 23/04/2027 | Gửi lại câu hỏi kèm 2 phương án để khách chọn, xin trả lời trước 08/01/2027 (trước khi lập kế hoạch Sprint 3) | BrSE, 22/12/2026 |
| R2 | Chỉ 2 BE, E6 (89 SWP) dồn vào Sprint 6–10; trễ 1 sprint là mất hết đệm trước UAT 05/2027 | E6-06a..E6-09a | Lập tuyến & giờ lái — 23/04/2027; UAT 05/2027 | Phương án A: thêm 1 BE từ Sprint 4; B: FE fullstack nhận E6-07g, E6-10. Đưa ra họp với khách | PL, quyết trước 04/01/2027 |
| R3 | Chưa có IdP của khách, OIDC + MFA chưa estimate | E1-02 | Nghiệm thu bảo mật trước UAT | Làm tiếp với Supabase Auth; xin thông tin IdP ở họp định kỳ, estimate khi có | PL, 25/12/2026 |
| R4 | Chưa chốt nhà cung cấp bản đồ; quota/timeout ảnh hưởng adapter 8 SWP | E6-04 → E6-06b | Lập tuyến — Sprint 7 (01/03/2027) | So sánh 2 nhà cung cấp, đề xuất cho khách chọn trước 12/02/2027 | BrSE, 15/01/2027 |
| R5 | Sprint 2 trùng nghỉ cuối năm (capacity 6 SWP/người) mà nhận 13 SWP mang sang + 13 SWP mới | E0-06, E2-03, E1-04, E0-09 | MF-01 — 15/01/2027 | Không nhận việc mới ngoài kế hoạch; xong việc mang sang trước | PL, họp lập kế hoạch 21/12/2026 |
| R6 | Velocity thực 30 SWP thấp hơn tải kế hoạch Sprint 5 (34 SWP) | Issue Sprint 5 | MF-02..04 — 26/02/2027 | Đo lại velocity sau Sprint 2; nếu vẫn ≤ 30 thì tách lại kế hoạch Sprint 5 | PL, 01/01/2027 |

## 4. Cần khách hàng quyết định

1. Trả lời Q-L4-01 (R1) — hạn 08/01/2027.
2. Thông tin IdP cho OIDC + MFA (R3).
3. Chọn phương án tăng lực cho lập tuyến (R2) nếu muốn giữ đệm 1 tuần trước UAT.
