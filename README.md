# YCL ColdChain — Backlog LAB-5

**Dự án:** YCL ColdChain (hệ thống chuỗi kho lạnh thực phẩm) · **Mã học viên:** xuanht-3570 · **Đề:** Product B

## Tổng quan

- **Nguồn:** break từ spec LAB-4 **nộp ngày 23/12/2026**, bản ngày 2026-12-22 (phát hành 2026-11-30, bổ sung MF-05 lập tuyến & giờ lái 2024 ngày 2026-12-21, sửa 3 chỗ mâu thuẫn ngày 2026-12-22 — xem task-breakdown mục 4, dòng 11–13). Spec gồm 16 màn hình, 26 API, 24 FT, DB Design 42 bảng, Detail Design 6 luồng MF-00..05.
- **PREMISE.md có thay đổi:** chuyển bảng `vehicle`/`driver` sang migration master (P-02), 5 giả định (P-A2..P-A5 = giả định LAB-4 mà estimate dựa vào), 4 hướng chốt.
- **Backlog:** 7 epic · 5 issue cha · 71 story · 53 task con (≤ 21h) = 136 issue · **244 SWP ≈ 1.708 giờ** (cộng ở story; SWP của task không cộng thêm). Mọi story và task đều có Story Point + Estimate (h). Epic riêng cho ràng buộc giờ lái xe tải 2024 (E6, 89 SWP).
- **Theo chuẩn Sun\*:** Epic → Story (SWP đã review) → Task (≤ 21h, 1 assignee); field và nhãn Project đối chiếu thủ công theo checklist GitHub Project A1–A10 của KPI Insight (A1–A8 cấu hình Project, A9–A10 nhãn); Project không nối KPI Insight nên chưa chấm tự động — chi tiết ở [`task-breakdown.md`](task-breakdown.md) mục 1.
- **Sprint giả lập đã chạy:** `Sprint 1` (07/12 – 18/12/2026), gồm E0–E2 và 3 issue làm rõ của E6 (#60, #61, #62). Lịch và trạng thái là giả lập, dựng ngày 21/12 trên spec bản trên. Xong 30/43 SWP, báo cáo ở [`progress-report.md`](progress-report.md). Sprint 2–10 đã xếp lịch, trạng thái Todo.

## Link

| | |
|---|---|
| Repo | <https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog> |
| GitHub Project | <https://github.com/users/xuanht-3570/projects/1> — 136 item, field Status · Sprint · Story Point · Estimate · Spent time · Priority · Start/Due date · Phụ trách (giả định) |
| Báo cáo HTML skill chấm SWP | [`swp-report/swp-report.html`](swp-report/swp-report.html) · bản xem trực tiếp: <https://xuanht-3570.github.io/ycl-coldchain-lab5-backlog/swp-report/swp-report.html> |

**Đã mở thử bằng cửa sổ ẩn danh (không đăng nhập) ngày 21/12/2026, mở lại ngày 23/12 và 24/12/2026:** repo, Project và trang báo cáo HTML đều xem được đầy đủ (HTTP 200).

## Cấu trúc repo

| File / thư mục | Nội dung |
|---|---|
| `README.md` | File này |
| `PREMISE.md` | Backlog khác LAB-4 ở đâu: spec thêm/sửa, giả định, hướng chốt (mã P-xx) |
| `task-breakdown.md` | Nguyên tắc chia task, spec → issue, hạng mục giờ lái 2024, chỗ hở của spec LAB-4 |
| `estimate.md` | Issue mẫu skill chọn + người chốt, cách quy ra giờ, tổng theo epic, so với LAB-1 |
| `progress-report.md` | Báo cáo Sprint 1 (nội bộ): trạng thái, ước lượng/thực tế, burndown, rủi ro trễ |
| `progress-report.ja.md` | Bản tiếng Nhật gửi khách, cùng số liệu |
| `AI-report.md` | Dùng AI thế nào, review ra sao, lỗi AI và cách sửa |
| `swp-report/` | Báo cáo HTML do skill `swp-scoring` sinh |
| `skills/swp-scoring/` | Skill tự viết: ma trận Scope × Complexity → SWP, chọn issue mẫu, xuất HTML |
| `design/` | Trỏ tới thiết kế lập tuyến & giờ lái trong spec LAB-4, kèm bảng API-20..26 → issue E6 |
| `data/` | Nguồn duy nhất: `backlog.json` (issue, Scope/Complexity, sprint, trạng thái), `swp-review.json` (người chốt), `dependencies.json`, `doc-notes.json`, `lab1-effort.json`, `ft-priority.json`; file sinh: `swp-scores.json`, `github-map.json`, `burndown-sprint-1.json` |
| `tools/` | `backlog_model.py` (story/task, kế thừa field), `github_api.py`; script đẩy issue/sub-issue và field lên GitHub, xếp sprint, vẽ burndown, sinh bảng trong các file md |
| `progress/` | Ảnh burndown |
| `.gitignore` | Bỏ file biên dịch Python |

Chạy lại toàn bộ (cần `gh` có scope `repo`, `project`):

```bash
python skills/swp-scoring/score-swp.py data/backlog.json data/swp-review.json swp-report/swp-report.html
cd tools
python plan-sprints.py            # xếp Sprint 2+ theo capacity + phụ thuộc
python create-github-issues.py    # issue, sub-issue, nhãn (chạy lại = cập nhật)
python setup-github-project.py    # Project, field, giá trị
python render-burndown.py 1       # cần matplotlib
python render-doc-tables.py       # điền các bảng <!-- AUTO --> trong file md
```

## Spec → epic

<!-- AUTO:spec-epic -->
| Spec (LAB-4 / PREMISE) | Epic trên Project | Ghi chú |
|---|---|---|
| system-architecture.md, ADR-001..005, Database Design | [#1](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/1) — Nền tảng kỹ thuật | — |
| SC-001, SC-002, API-01, FT-055, FT-061 | [#2](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/2) — MF-00 Đăng nhập & trang chủ | — |
| SC-013..015, API-02..05, FT-010..014, FT-049, DD inbound-confirm | [#3](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/3) — MF-01 Hẹn nhập, kiểm nhập & tạo lot | — |
| SC-019, SC-020, API-06..08, FT-019, FT-020, DD lot-status | [#4](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/4) — MF-02 Tồn kho & trạng thái lot | — |
| SC-024..026, API-09..13, FT-021..023, FT-025..027, ADR-004, DD allocation | [#5](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/5) — MF-03 Đơn hàng & phân bổ | — |
| SC-027, SC-029, SC-030, API-14..19, FT-024, FT-029, FT-030, DD dispatch | [#6](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/6) — MF-04 Xuất hàng & lịch sử giao | — |
| SC-031..033, API-20..26, FT-037..041, DD route-check, DD route-publish, ADR-006, DB Design nhóm route + driver_rule_version | [#7](https://github.com/xuanht-3570/ycl-coldchain-lab5-backlog/issues/7) — Lập tuyến & giới hạn giờ lái xe tải 2024 | Ràng buộc đặc thù Product B: giới hạn giờ lái xe tải từ 04/2024 |
<!-- /AUTO:spec-epic -->
