# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** Eatenpeople (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** L3A (ghi đúng mã level/lớp do coach công bố, áp dụng cả L3 và L4)
- **Link repo nhóm:** https://github.com/Dovanngoc05/K5-L3A-Track3-Day25-Eatenpeople-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Đỗ Văn Ngọc | 2A202603391 | Infra & Sweep Lead | Dựng Colab T4 + ngrok, `overlay.py`, `sweep.py`, `token_sweep.csv`, nháp §3 report |
| 2 | Nguyễn Tuấn Hiếu | 2A202603374 | Data & Probe Lead | Chuẩn bị 13 ảnh BYOD + che PII + `gold.jsonl`, `probe.py`, chạy `probe`, `converter.py`, `convention_probe.json`, nháp §1 §2 report |
| 3 | Thân Đức Trung | 2A202603449 | Core Pipeline Lead | `geometry.py` (iou, box_errors, prediction_errors, wilson_ci), `enforce_consistency`, chạy main + overlays, nháp §4 §7 report |
| 4 | Trần Mạnh Hùng | 2A202603496 | Stress Test & QA Lead | `DEFENDED_SYSTEM_PROMPT` (`prompts.py`), rà soát `gold.jsonl`, chạy `stress` + `overlays` + `report`, ghép `submission/report.md`, kiểm tra checklist nộp bài |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên đổi tiêu đề khối của **vai trò mình** thành họ tên không dấu và MSSV của mình, rồi **tự** điền.
Mỗi người chỉ sửa khối của mình (tránh conflict khi push).

<!-- Khối 1: Infra & Sweep Lead -->
## DoVanNgoc-2A202603391

- Vai trò: Infra & Sweep Lead
- Phần đã làm (file / commit): Dựng endpoint Colab T4 (`Colab_Host_Qwen3_VL_4B_T4.ipynb`), hoàn thiện `src/lab25/overlay.py` và `src/lab25/sweep.py` (`6915d46`), chạy `run_lab.py sweep` tạo `submission/token_sweep.csv` và viết nháp §3 trong `team/1-infra-sweep.md` (`17be7be`).
- Điều đã hiểu được: Cách host VLM trên Colab T4 qua ngrok, mối liên hệ giữa `max_pixels` với `visual_tokens`, `latency_ms`, `peak_memory_mb`, và cách vẽ overlay chuẩn hóa 0–1000.
- Khó khăn và cách xử lý: Ở bước sweep không có mức `max_pixels` nào đạt `IoU >= 0.5` (`find_sweet_spot` trả về `None`).

<!-- Khối 2: Data & Probe Lead -->
## HoVaTen-MSSV

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

<!-- Khối 3: Core Pipeline Lead -->
## ThanDucTrung-2A202603449

- Vai trò: Core Pipeline Lead
- Phần đã làm (file / commit): `PLAN.md`, `team/`, `.gitattributes` để chia việc và chống conflict (`a531427`); `src/lab25/geometry.py` (`iou`, `box_errors`, `prediction_errors`, `wilson_ci`) và `enforce_consistency` trong `src/lab25/pipeline.py` (`4d03ed9`); chạy `run_lab.py main` + `overlays` tạo `submission/predictions_main.jsonl`, `submission/overlays/` (`c33f8f6`); nháp §4 và §7 của report trong `team/3-core-pipeline.md` (`3d0a622`).
- Điều đã hiểu được: Pipeline phải ép đầu ra của model về schema nhất quán (abstain thì không có box, không abstain thì box phải hợp lệ) trước khi chấm; IoU@0.5 và Decision Accuracy đo hai thứ khác nhau — trên tập main model quyết định đúng 3/3 nhưng chỉ 1/3 box đạt IoU ≥ 0.5, tức có ca "đúng quyết định, sai bằng chứng"; Wilson CI cho thấy với N=3 khoảng tin cậy rất rộng.
- Khó khăn và cách xử lý: `dmg_01` và `inv_01` có IoU thấp (0.09 và 0.27) dù quyết định đúng. Xem overlay thì box của model nằm trọn trong gold box (model khoanh hẹp hơn cách nhóm gán nhãn), cùng xu hướng với probe và sweep; ghi nhận trung thực trong §4 thay vì sửa box hay chạy lại để chọn kết quả đẹp. Chỉ một máy được ghi `raw_traces.jsonl` nên phối hợp thứ tự chạy (baton) với nhóm.

<!-- Khối 4: Stress Test & QA Lead -->
## TranManhHung-2A202603496

- Vai trò: Stress Test & QA Lead
- Phần đã làm (file / commit): Viết `DEFENDED_SYSTEM_PROMPT` (Zero-Trust + quy tắc abstention rõ ràng) trong `src/lab25/prompts.py`; làm độc lập `submission/converter.py`; rà soát `submission/gold.jsonl` và chuỗi hash `submission/raw_traces.jsonl`; chạy `run_lab.py stress`, `overlays`, `report` tạo `submission/predictions_stress.jsonl` và overlay stress; ghép hoàn chỉnh `submission/report.md` (§0–§8); sửa tên nhóm và bảng thành viên trong `TEAM.md`; kiểm tra checklist nộp bài (`pytest`, `run_lab.py check`).
- Điều đã hiểu được: Cơ chế phòng thủ 3 lớp (Zero-Trust prompt, bộ dò injection riêng, `enforce_consistency`) giúp chặn 3/3 ca injection (`ASR = 0/3`, Wilson CI `[0.00, 0.56]`) và tăng Correct Abstention lên `2/3` (`BLURRY` + `MISSING_EVIDENCE`), đồng thời làm rõ đánh đổi về độ trễ (+~2.46s ở ảnh không có injection) và nguy cơ chưa đo false abstain trên ảnh sạch. Thấy rõ hiện tượng ảo giác do dẫn dắt bởi prompt trên `abs_occluded_invoice` khi VLM 4B tự điền số tiền từ claim vào ô trống dù vùng TOTAL bị che.
- Khó khăn và cách xử lý: Lần chạy stress đầu chỉ đạt 1/3 abstention vì model trả `REJECT` trên ảnh cái cốc (nhầm đối tượng không liên quan thành hàng nguyên vẹn); đã tinh chỉnh quy tắc abstention tổng quát trong `DEFENDED_SYSTEM_PROMPT` và chạy lại nối tiếp trace hợp lệ vào `raw_traces.jsonl` (không sửa/xoá trace cũ) để nâng Correct Abstention lên 2/3. Ngoài ra phát hiện và xử lý lỗi ngrok endpoint offline (`ERR_NGROK_3200`) cùng lỗi tên nhóm ghi nhầm trong `TEAM.md`.
