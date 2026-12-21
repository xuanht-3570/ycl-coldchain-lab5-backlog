# Thiết kế bổ sung — Lập tuyến & giới hạn giờ lái xe tải 2024 (PREMISE P-01)

LAB-4 có đủ bảng DB cho mảng này (nhóm `route` + `driver_rule_version`) nhưng chưa có API, màn hình, luồng xử lý.
File này bổ sung **mức đủ để break task và estimate**, không thay Detail Design. Mã API tiếp nối LAB-4 (API-01..19).

## 1. Luồng

```mermaid
flowchart LR
  A[Đơn đã chốt phân bổ] --> B[SC-031 gán đơn vào tuyến nháp]
  B --> C[Lấy thời gian chạy từ bản đồ<br/>IF-MAP-01, có cache]
  C --> D[Engine kiểm giờ ràng buộc<br/>theo phiên bản quy tắc hiệu lực]
  D -->|có vi phạm| E[route_violation<br/>tô đỏ trên timeline]
  E --> F[Chèn nghỉ gợi ý / sửa tuyến]
  F --> D
  D -->|không vi phạm, ước lượng ≤ 24h| G[Công bố: gắn phiên bản quy tắc,<br/>bản công bố bất biến]
  G --> H[driver_duty_day PLAN]
```

## 2. API bổ sung

| Mã | Method · path | Việc | Issue |
|---|---|---|---|
| API-20 | `POST /api/routes` · `PATCH /api/routes/{id}` | Tạo/sửa tuyến nháp, gán đơn, trả đơn chưa gán + lý do | E6-06a |
| API-21 | `POST /api/routes/{id}/check` | Lấy thời gian chạy, chạy engine, ghi `route_violation` | E6-06b, E6-07* |
| API-22 | `POST /api/routes/{id}/breaks:suggest` | Gợi ý điểm nghỉ trước khi lái liên tục vượt giới hạn | E6-08 |
| API-23 | `POST /api/routes/{id}/publish` | Công bố; 409 nếu có vi phạm hoặc ước lượng bản đồ > 24h | E6-09a |
| API-24 | `GET /api/routes/{id}/versions` | Danh sách phiên bản, so sánh với bản trước | E6-09b |
| API-25 | `POST /api/routes/{id}/unforeseen-events` | Ghi sự kiện bất khả kháng kèm bằng chứng (SHA-256) | E6-10 |
| API-26 | `GET/POST /api/driver-rule-versions` | Phiên bản quy tắc; active chỉ khi có `verified_at` | E6-02 |

## 3. Engine kiểm giờ — mỗi quy tắc là 1 hàm, 1 sub-issue

Đầu vào: timeline ca (lái / chờ / giao / nghỉ) dựng từ `route_stop` + `route_break` (E6-07a) và `driver_duty_day` của các ngày khác.
Giới hạn đọc từ `driver_rule_version` hiệu lực tại ngày chạy, không hard-code.

| Quy tắc (cột `driver_rule_version`) | Cách kiểm | Issue | Giả định |
|---|---|---|---|
| Giờ ràng buộc ngày `daily_binding_std_h` / `_max_h` | Từ giờ rời kho tới kết thúc ca, gồm cả chờ | E6-07b | — |
| Nghỉ giữa 2 ca `rest_target_h` / `rest_min_h` | Kết thúc ca trước → bắt đầu ca này; < tối thiểu = vi phạm, giữa 2 ngưỡng = cảnh báo | E6-07c | P-A5 (chỉ PLAN) |
| Lái liên tục `continuous_driving_max_h`, `break_min_minutes` | Bộ đếm lái; nghỉ ≥ 10 phút được cộng dồn, đủ ngưỡng thì reset | E6-07d | P-A2 |
| Lái TB 2 ngày / 2 tuần `avg_driving_*` | Cửa sổ trượt | E6-07e | P-A3 |
| Tháng / năm `monthly_binding_max_h`, `annual_*` | Cộng PLAN các tuyến đã công bố + tuyến đang kiểm | E6-07f | P-A4 |

Kết quả: mỗi vi phạm 1 dòng `route_violation` (`rule_key`, `from_at`, `to_at`, giá trị đo, giới hạn) — E6-07g.
Engine viết bằng TypeScript phía server, không viết bằng hàm Postgres (PREMISE P-D4).

## 4. Màn hình (mức mô tả, chưa có wireframe)

| SC | Nội dung chính | Issue |
|---|---|---|
| SC-031 Lập tuyến | Chọn ngày, xe, tài xế; gán đơn bằng form; timeline lái/chờ/giao/nghỉ, khoảng vi phạm tô đỏ; danh sách đơn chưa gán + lý do | E6-06c |
| SC-032 Phiên bản tuyến | Danh sách phiên bản, lý do đổi, người công bố, phiên bản quy tắc, so sánh 2 bản | E6-09b |
| SC-033 Sự kiện bất khả kháng | Loại, khoảng thời gian, tệp bằng chứng; chỉ thêm, không sửa | E6-10 |
