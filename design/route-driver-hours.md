# Lập tuyến & giới hạn giờ lái xe tải 2024 — thiết kế ở spec LAB-4

Thiết kế nằm trong bản spec LAB-4 ngày 2026-12-21 (thư mục `Lab 4 - output/specs`, không nằm trong repo này). Backlog chỉ break ra issue epic E6.

| Phần thiết kế | Ở đâu trong spec LAB-4 |
|---|---|
| Màn hình SC-031 lập tuyến, SC-032 phiên bản tuyến, SC-033 sự kiện bất khả kháng | Screen Specification + `03_Design (UI&UX)/wireframes/SC-031..033` |
| API-20..26 | API Design |
| FT-037..041 | Function specifications |
| Engine kiểm giờ lái, công bố | Detail Design sheet `RouteCheck`, `RoutePublish` |
| Engine = hàm TypeScript thuần, giới hạn đọc từ bản quy tắc có phiên bản | ADR-006 |
| Bảng `route`, `route_version`, `route_stop`, `route_break`, `route_violation`, `driver_duty_day`, `unforeseen_event`, `driver_rule_version` | Database Design |
| Giả định AS-L4-50..58, câu hỏi Q-L4-50..58 | `PREMISE.md` của LAB-4 §4 |

## API → issue

| API | Việc | Issue |
|---|---|---|
| API-20 `POST /api/routes` | Lưu tuyến nháp, gán đơn, trả đơn chưa gán + lý do | E6-06a |
| API-21 `POST /api/routes/{routeId}/check` | Bản đồ (cache khi timeout) → timeline → kiểm từng quy tắc → `route_violation` | E6-06b, E6-07a..g |
| API-22 `POST /api/routes/{routeId}/breaks:suggest` | Chèn nghỉ trước khi lái liên tục vượt giới hạn | E6-08 |
| API-23 `POST /api/routes/{routeId}/publish` | Công bố: gắn bản quy tắc, chặn khi vi phạm / ước lượng cũ hơn 24h | E6-09a |
| API-24 `GET /api/routes/{routeId}/versions` | Phiên bản + chi tiết 1 bản (SC-032) | E6-09b |
| API-25 `POST /api/routes/{routeId}/unforeseen-events` | Sự kiện bất khả kháng + bằng chứng SHA-256 | E6-10 |
| API-26 `GET /api/driver-rule-versions` | Bản quy tắc active; tạo/duyệt bản quy tắc theo luồng master (ràng buộc `verified_at` ở DB) | E6-02 |
