# AI-report — LAB-5

Công cụ: Claude Code (agent chạy trong VS Code) có quyền đọc file, chạy script và lệnh `gh`. Người học ra quyết định ở các điểm chốt (mục 2).

## 1. Skill và prompt cho từng việc

| Việc | Skill / công cụ | Prompt / cách giao việc |
|---|---|---|
| Đọc đầu vào | Agent đọc thẳng module dữ liệu sinh ra bộ xlsx LAB-4 (`lab4_data_*.py`: lúc đó 19 FT, 19 API, 42 bảng; sau khi LAB-4 bổ sung MF-05 ngày 21/12 là 24 FT, 26 API) + PREMISE LAB-4 + mục D5 của RFP | "Lưu đề LAB-5, đọc bộ LAB-4 rồi break" — agent tự chọn đọc dữ liệu nguồn thay vì mở xlsx (ít token, không sót ô) |
| Chốt phạm vi | — | Agent hỏi 4 câu có phương án + đề xuất: skill SWP (tự viết), phạm vi (4 luồng + giờ lái), repo (public mới), mã học viên |
| Break task | Agent viết `data/backlog.json` | Quy tắc đưa vào prompt/làm việc: cắt theo spec LAB-4 (1 API / 1 màn hình / 1 quy tắc có test biên riêng), mỗi issue ≤ 8 SWP, có mã spec và tiêu chí xong; ràng buộc giờ lái **tách theo từng quy tắc của `driver_rule_version`**, không gộp |
| Chấm SWP | Skill tự viết [`skills/swp-scoring`](skills/swp-scoring/SKILL.md) | AI chỉ chọn Scope (S1–S4) và Complexity (C1–C4) cho từng issue; script tra ma trận ra SWP, chọn mẫu theo R1–R4, xuất HTML. Người review chỉ xem 17 mẫu thay vì 71 story |
| Quy giờ | Script skill (`hours_per_swp`) | "Quy đổi SWP ra giờ" → AI đề xuất 4,5h; khi so LAB-1 thì đề xuất lại 7h theo hệ số template Sun*, người học chọn |
| Xếp sprint | `tools/plan-sprints.py` | Capacity 9 SWP/người/sprint, chọn người cùng vai trò đang ít việc, lên lịch phụ thuộc trước |
| Ghi lên GitHub / ghi SWP lên Project | Agent chạy `tools/create-github-issues.py`, `tools/setup-github-project.py` (gh REST + GraphQL) | Agent không gõ tay từng ô: script đọc `swp-scores.json` (SWP đã review + giờ) rồi ghi vào field chuẩn Sun\* `Story Point (SWP đã review)`, `Estimate (h)`, `Spent time (h)`, `Priority`, `Start date`, `Due date`, cùng `Status`, `Sprint`, `Phụ trách (giả định)`. Chạy lại = cập nhật, không tạo trùng (`github-map.json`) |
| Báo cáo tiến độ | Skill `dataviz` (quy tắc màu, nhãn) + `tools/render-burndown.py`, `tools/render-doc-tables.py` | Dữ liệu giả lập = ngày xong/ngày thêm từng issue Sprint 1; burndown và bảng trạng thái **tính** từ đó, không nhập tay số |

## 2. Review output của AI

**Người học review ở 4 điểm chốt:** (1) phạm vi backlog, repo, skill; (2) 18 issue mẫu SWP lần chạy đầu — đồng ý nâng E6-07d 5→8, hạ E1-01 3→2; (3) hệ số giờ (chọn 7h/SWP); (4) mở repo, Project, báo cáo HTML bằng cửa sổ ẩn danh.

**Agent tự kiểm** sau mỗi bước: chạy lại script và đọc số, xem ảnh burndown, đối chiếu số trong md với dữ liệu.

| # | Vấn đề trong output của AI | Phát hiện nhờ | Xử lý |
|---|---|---|---|
| 1 | Skill chọn nhầm 2 issue làm rõ (E6-03, E6-04) vào mẫu R3 chỉ vì tiêu đề có chữ "trung bình", "bản đồ" | Đọc danh sách mẫu lần chạy đầu | Sửa R3: bỏ qua nhãn `clarification` (ghi trong SKILL.md) |
| 2 | Hệ số 4,5h/SWP AI tự đặt chỉ tính code, không có UT/sửa lỗi → tổng chỉ bằng 37% LAB-1 | So với LAB-1 khi viết `estimate.md` | Hỏi người học → 7h/SWP theo hệ số template; tải sprint tăng 55% nên lên lại toàn bộ kế hoạch sprint |
| 3 | Xếp sprint theo capacity mà **bỏ qua phụ thuộc**: test engine trước code, màn hình trước API, test bảo mật ở Sprint 2 | Đọc kết quả xếp lịch của epic E6 và epic kiểm thử cũ | Thêm `data/dependencies.json`, script lên lịch phụ thuộc trước |
| 4 | Bảng `vehicle` nằm trong migration nhóm route (Sprint 6) trong khi E5-02 (Sprint 3) cần nó | Soát phụ thuộc thủ công | Chuyển vào migration master E0-02 — PREMISE P-02 |
| 5 | Burndown: đường lý tưởng bắt đầu ở 40,5 thay vì 45, bậc phạm vi lệch ngày, chú giải đè đường | Xem ảnh PNG sau khi vẽ | Sửa công thức và vị trí, vẽ lại |
| 6 | Script sinh bảng không khớp khối rỗng → các bảng trong md trống mà script báo chạy xong | Đọc file md sau khi chạy | Sửa regex, chạy 2 lần để chắc kết quả không đổi |
| 7 | Ghi chú so LAB-1: "FT-038 13,5 MD ≈ 189h" — quên hệ số UT/FixBug (đúng là 185,5h) | Tính lại tay khi soát bảng | Sửa ghi chú cả 4 epic cho rõ Implement MD |
| 8 | Rủi ro R6 ghi "Sprint 7 (26 SWP) vượt velocity 30" — sai | Soát số trong báo cáo | Chỉ còn Sprint 5 |
| 9 | Script sinh bảng import dữ liệu LAB-1 ở ngoài repo → người khác clone về chạy lỗi | Tự kiểm trước khi push | Chép số cần dùng vào `data/lab1-effort.json` |
| 10 | Backlog bản đầu lệch chuẩn Sun\*: issue 5–8 SWP (35–56h) không chia task; có epic theo phase (E7 kiểm thử); thiếu field Spent time/Priority/ngày; issue không có assignee, nhãn không theo phase; báo cáo có tên người, chỉ có bản tiếng Việt | Người học yêu cầu review theo chuẩn Sun\* (checklist GitHub Project A1–A10, WBS Epic→Story→Task) | Story > 3 SWP chia task ≤ 21h (53 task, skill kiểm tổng giờ task = giờ story); giải tán E7 vào epic chức năng; thêm field; gán assignee + nhãn phase/tracker; bỏ tên người; thêm `progress-report.ja.md` |
| 11 | Script chuyển dữ liệu khi bỏ E7 để lại dấu phẩy thừa → JSON hỏng | Script đọc backlog báo lỗi ngay | Sửa và chạy lại skill để kiểm |
| 12 | Ghi số task của engine giờ lái là 23 (đúng là 13) | Đối chiếu với bảng sinh tự động | Sửa trong `task-breakdown.md` |
| 13 | Sau bản sửa #10: 53 task không có point, 24 story có task không có giờ; 42/53 task mang nhãn tracker `feature` của story; Status thiếu option đóng `Cancelled`/`Closed`; README ghi A1–A8, task-breakdown ghi A1–A10 mà chưa chấm bằng KPI Insight | Review theo chuẩn Sun\* ngày 21/12 (đọc Project bằng `gh`) | 22/12: chấm task bằng cùng ma trận (9 mẫu R1–R4; 23/12 người học chốt: giữ 6, hạ 3 task 5→3 SWP); giờ story = tổng giờ task; tổng chỉ cộng ở story; nhãn task = `task`; thêm 2 option Status giữ nguyên id cũ (so dump trước/sau: 0 item đổi); sửa câu checklist |

**Chống "tô hồng" báo cáo (liên hệ câu neo P2-11):** dữ liệu Sprint 1 là giả lập do AI tạo, nên báo cáo ghi rõ "giả lập"; tóm tắt nêu tỉ lệ thật (70%), 2 SWP chờ khách, và mốc nào có rủi ro — không chỉ báo "đúng tiến độ". Agent cũng tự chỉ ra nguyên nhân gốc là xếp quá tải BE ở sprint đầu thay vì đổ cho khách.

## 3. Điểm đặc biệt và chỗ cần cải thiện

**Hiệu quả**
- **Một nguồn dữ liệu duy nhất** (`data/*.json`) sinh ra issue, field Project, bảng trong 5 file md, báo cáo HTML, burndown. Sửa 1 chỗ rồi chạy lại, số không lệch nhau giữa repo và Project.
- **Skill chấm theo quy tắc + chọn mẫu**: người review chỉ đọc 17/71 story (24%), tập trung vào issue lớn và issue ràng buộc giờ lái.
- **So với LAB-1 sớm** làm lộ lỗi hệ số giờ ngay trong bài, trước khi ghi lên Project.

**Chưa tốt, cần cải thiện khi làm thật**
- Scope/Complexity vẫn do AI chọn; 54 story ngoài mẫu chưa ai review. Làm thật: dev phụ trách xác nhận point lúc planning.
- Hệ số 7h/SWP mới lấy từ template; cần hiệu chỉnh bằng velocity thực sau 2–3 sprint.
- Script xếp sprint chỉ là thuật toán tham lam đơn giản, không tối ưu đường găng (E6 dồn cuối — rủi ro R2 do người nêu, không phải do script).
- Trạng thái issue đang đặt từ file dữ liệu; làm thật nên tự đổi theo PR (vd PR merge → Done) để báo cáo không phụ thuộc người cập nhật.
- View dạng Board của Project phải tạo bằng tay trên giao diện (API chưa hỗ trợ tạo view).
