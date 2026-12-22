---
name: swp-scoring
description: Chấm SWP (story weight point) cho backlog theo ma trận Scope × Complexity, chọn issue mẫu cần người review, xuất báo cáo HTML. Dùng khi break task xong và trước khi ghi point lên GitHub Project. Trigger: "chấm SWP", "story point", "kiểm point backlog".
---

# swp-scoring

Chấm point **bằng quy tắc**, không bằng cảm giác: mỗi story và mỗi task (không chấm epic, issue cha) có 2 thang đo,
SWP tra từ ma trận. AI/người break task chỉ chọn Scope và Complexity kèm lý do; con người review các issue mẫu rồi chốt.

## Thang đo

| Scope | Nghĩa |
|---|---|
| S1 | 1 lớp, 1 chỗ sửa (1 hàm, 1 cấu hình, 1 việc làm rõ) |
| S2 | 1 lớp, nhiều phần (1 API có truy vấn DB, hoặc 1 màn hình) |
| S3 | 2 lớp trở lên, hoặc chạm 2–3 bảng (màn hình + API, migration nhiều bảng) |
| S4 | Xuyên luồng, hạ tầng, hoặc từ 4 bảng / tích hợp ngoài trở lên |

| Complexity | Nghĩa |
|---|---|
| C1 | Hiển thị, CRUD, không có quy tắc nghiệp vụ |
| C2 | Kiểm hợp lệ, ≤ 3 quy tắc rẽ nhánh đơn giản |
| C3 | State machine, quy tắc nhiều biến, transaction nhiều bảng |
| C4 | Đồng thời (concurrency), tính toán theo cửa sổ thời gian / quy định pháp lý, tích hợp ngoài có lỗi phải xử lý |

| | C1 | C2 | C3 | C4 |
|---|---|---|---|---|
| **S1** | 1 | 1 | 2 | 3 |
| **S2** | 1 | 2 | 3 | 5 |
| **S3** | 2 | 3 | 5 | 8 |
| **S4** | 3 | 5 | 8 | **13 → phải tách** |

## Quy tắc chọn issue mẫu để người review

1. **R1** — SWP ≥ 8 (task lớn, sai số estimate lớn nhất).
2. **R2** — Gắn nhãn ràng buộc đặc thù của đề (`driver-2024`) và SWP ≥ 5.
3. **R3** — Tiêu đề có từ khóa độ khó cao (đồng thời, nguyên tử, tích lũy, trung bình, bản đồ, state machine…) nhưng Complexity ≤ C2 → nghi chấm thấp. Bỏ qua issue nhãn `clarification` (chỉ nêu tên chủ đề, không có code).
4. **R4** — Mỗi epic chưa có mẫu nào thì lấy issue nhiều SWP nhất của epic đó.

## Cách chạy

```bash
python skills/swp-scoring/score-swp.py data/backlog.json data/swp-review.json swp-report/swp-report.html
```

- Đầu vào: `backlog.json` (trường `s`, `c` của từng story và task), `swp-review.json` (người review chốt: `{"KEY": {"final": 5, "reason": "..."}}`, có thể chưa có).
- Đầu ra: báo cáo HTML (ma trận, phân bố theo epic, bảng mẫu R1–R4 có cột "Skill chấm" và "Người chốt", mục 5 SWP task) và `data/swp-scores.json` (`scores` = SWP chốt + giờ của story, `task_scores` = SWP + giờ của task — đây là số ghi lên Project).
- SWP chốt = giá trị trong `swp-review.json` nếu có, ngược lại = SWP skill chấm.

## Kiểm độ hạt task (chuẩn WBS Sun*: 1 task = 1 người, 1–3 ngày công)

SWP chấm ở tầng **story** (issue có Scope/Complexity). Story > 3 SWP phải có task con (`"task": true`, chỉ mang giờ `h`):
mỗi task ≤ 21h (3 ngày × 7h) và tổng giờ task = giờ story. Vi phạm → script dừng, không xuất báo cáo.

Task cũng chấm bằng cùng ma trận (`s`, `c`; không vượt Scope/Complexity của story — script kiểm) và cũng chọn mẫu theo R1–R4
(task thừa hưởng nhãn của story). Mẫu task chưa có trong `swp-review.json` hiện "chờ người review".
**Quy tắc cộng tổng:** SWP và giờ chỉ cộng ở story; SWP task là point của từng task, không cộng thêm (tránh đếm trùng).

## Quy đổi giờ

`giờ = SWP chốt × hours_per_swp` (khai báo ở `backlog.json › meta`). Lý do chọn hệ số ghi ở `estimate.md`.
