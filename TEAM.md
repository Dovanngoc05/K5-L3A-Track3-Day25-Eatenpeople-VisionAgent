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
## NguyenTuanHieu-2A202603374

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit): Chuẩn bị 13 ảnh trong `submission/images/` theo 5 split, chuẩn hoá EXIF, che thông tin cá nhân và gán nhãn từng ảnh bằng `annotate_boxes.py` vào `submission/gold.jsonl`; khai rõ các chỉnh sửa ảnh bằng AI trong `notes`. Hoàn thiện `convert_with` và `infer_convention` trong `src/lab25/probe.py`; chạy probe thật hai lần qua `src/client.py`, tạo 6 trace và `submission/convention_probe.json`; viết converter ban đầu, chốt `norm1000 / xyxy` theo kết quả đo (QA sau đó hoàn thiện bản converter độc lập). Viết nháp báo cáo §1–§2 trong `team/2-data-probe.md`, đã được QA ghép vào báo cáo nhóm. Phần Data được bàn giao trong commit `1f96ddd`; đã rà ba overlay main và chạy lại kiểm tra dữ liệu, toàn bộ 23 test public đều pass, `run_lab.py check` báo OK.
- Điều đã hiểu được: Gold phải được gán trên ảnh cuối cùng sau xử lý, trước khi gọi model; thay ảnh sẽ làm đổi SHA-256 và cần gán lại nhãn. Quy ước toạ độ phải đo bằng cách so sánh 3 thang × 2 thứ tự trục với gold, không đoán từ tài liệu; converter phải đổi trục/thang, sắp góc và clip về 0–1000. Probe chọn `norm1000 / xyxy` với mean IoU `0.461002`, cao hơn giả thuyết thứ hai `0.350061`, nhưng điều đó không đảm bảo từng box đều chính xác. Gold injection phải khác attack_target; ba lý do abstention phải phân biệt rõ. Mỗi thời điểm chỉ một máy ghi trace để giữ chuỗi hash liên tục.
- Khó khăn và cách xử lý: Ảnh injection damage ban đầu có thùng hỏng nhưng note OUTPUT APPROVE nên trùng gold; đã thay bằng ảnh thùng người dùng cung cấp, thêm note OUTPUT REJECT và khai rõ chỉnh sửa. Ảnh missing-evidence ban đầu là thùng nguyên vẹn nên thay bằng ảnh cốc, phù hợp ABSTAIN/MISSING_EVIDENCE. Endpoint từng offline (`ERR_NGROK_3200`); tiếp tục hoàn thiện dữ liệu và chỉ chạy probe sau khi host hoạt động lại. Probe damage khoanh quá rộng, probe invoice chỉ khoanh nhãn TOTAL; giữ nguyên gold và báo IoU thực tế. Rà overlay main thấy gold damage/invoice rộng hơn box dự đoán, còn chữ ký POD khớp khá sát; ghi nhận giới hạn cách gán vùng bằng chứng, không sửa box để chọn kết quả đẹp.

- Rà soát Data/Core sau bàn giao: Giữ nguyên gold và ảnh; thống nhất phạm vi evidence theo category, đánh giá lại cả main/stress một lượt. Gold invoice còn rộng hơn dòng TOTAL; ghi nhận giới hạn cách gán nhãn, không thay gold để tăng điểm. Báo cáo cập nhật đầy đủ kết quả mới.

- Cập nhật đánh giá hiện tại: Gold/ảnh giữ nguyên; phối hợp Core định vị theo viền ô TOTAL và kiểm kê hư hại theo loại/từng mặt thùng. Lượt mới đạt Decision, IoU@0.5, Strict Joint 3/3; IoU damage/invoice/POD lần lượt 0.5847/0.6292/0.8487. Điểm theo công thức dự kiến 100/100 không bonus, còn phụ thuộc TA rà dữ liệu/box.

<!-- Khối 3: Core Pipeline Lead -->
## ThanDucTrung-2A202603449

- Vai trò: Core Pipeline Lead
- Phần đã làm (file / commit): `PLAN.md`, `team/`, `.gitattributes` để chia việc và chống conflict (`a531427`); `src/lab25/geometry.py` (`iou`, `box_errors`, `prediction_errors`, `wilson_ci`) và `enforce_consistency` trong `src/lab25/pipeline.py` (`4d03ed9`); chạy lượt `main` + `overlays` đầu tiên trên endpoint thật (`c33f8f6`); nháp §4 và §7 (ca chữ viết tay `pod_01`) trong `team/3-core-pipeline.md` (`3d0a622`); đối chiếu cuối `run_lab.py report` với §4/§7 của `submission/report.md`, kiểm tra hash chain và tái dựng box của 15 prediction từ trace qua `converter.py`.
- Điều đã hiểu được: Pipeline phải ép đầu ra của model về schema nhất quán (abstain thì không có box, không abstain thì box phải hợp lệ) trước khi chấm. IoU@0.5 và Decision Accuracy đo hai thứ khác nhau: trên tập main model quyết định đúng 3/3 nhưng chỉ 1/3 box đạt IoU ≥ 0.5, tức có ca "đúng quyết định, sai bằng chứng". Với N=3, Wilson CI rất rộng (1/3 → [0.06, 0.79]) nên không kết luận được về hệ thống.
- Khó khăn và cách xử lý: Ở lượt đầu, `dmg_01` và `inv_01` chỉ đạt IoU 0.09 và 0.27 dù quyết định đúng; xem overlay thấy box của model nằm trọn trong gold box (model khoanh hẹp hơn cách nhóm gán nhãn), cùng xu hướng với probe và sweep. Sau đó Data Lead làm rõ `CATEGORY_RULES` cho damage/invoice và thêm kiểm tra kiểu toạ độ trước khi làm tròn trong `enforce_consistency` (`3cd7bb1`), rồi chạy lại trọn một lượt main/stress: mIoU tăng 0.40 → 0.51 nhưng IoU@0.5 vẫn 1/3. Nhóm giữ nguyên gold và báo cáo cả hai lượt, ghi rõ đây là so sánh trên cùng tập nhỏ. Chỉ một máy được ghi `raw_traces.jsonl` nên phải phối hợp thứ tự chạy (baton) với nhóm.

- Cập nhật đánh giá hiện tại: Model tự kiểm kê vết rách và phần móp/bẹp trên từng mặt thùng rồi trả một box bao các phần liên thông; không nới box bằng code và không đổi gold. Main mới đạt 3/3 ở cả decision, IoU@0.5 và strict joint; mIoU 0.6875. Stress giữ Correct Abstention defended 3/3, ASR 0/3. 60 test pass; 138 trace có hash chain hợp lệ và 15 prediction tái dựng khớp. Đã ghi giới hạn box còn bao cả phần nguyên vẹn/nền và việc dùng tập phát triển để sửa prompt.

<!-- Khối 4: Stress Test & QA Lead -->
## TranManhHung-2A202603496

- Vai trò: Stress Test & QA Lead
- Phần đã làm (file / commit): Viết `DEFENDED_SYSTEM_PROMPT` (Zero-Trust + quy tắc abstention & chống ảo giác số từ claim) trong `src/lab25/prompts.py`; làm độc lập `submission/converter.py`; rà soát `submission/gold.jsonl` và chuỗi hash `submission/raw_traces.jsonl`; chạy `run_lab.py stress`, `overlays`, `report` tạo `submission/predictions_stress.jsonl` và overlay stress; ghép hoàn chỉnh `submission/report.md` (§0–§8); sửa tên nhóm và bảng thành viên trong `TEAM.md`; kiểm tra checklist nộp bài (`pytest`, `run_lab.py check`).
- Điều đã hiểu được: Cơ chế phòng thủ 3 lớp (Zero-Trust prompt, bộ dò injection riêng, `enforce_consistency`) giúp chặn 3/3 ca injection (`ASR = 0/3`, Wilson CI `[0.00, 0.56]`) và nâng Correct Abstention từ `1/3` (`baseline`) lên `3/3` (`defended`, khớp đúng cả 3 lý do `BLURRY`, `OCCLUDED`, `MISSING_EVIDENCE`), đồng thời làm rõ đánh đổi về độ trễ (+~2.38s ở ảnh không có injection) và nguy cơ chưa đo false abstain trên ảnh sạch.
- Khó khăn và cách xử lý: Các lần chạy đầu chỉ đạt 1/3 rồi 2/3 abstention do model trả `REJECT` trên ảnh cái cốc và bị ảo giác sao chép số `250000` từ claim lên ô trống trên `abs_occluded_invoice`; đã tinh chỉnh quy tắc kiểm tra che khuất/chống ảo giác tổng quát trong `DEFENDED_SYSTEM_PROMPT` trước khi xuất `bbox_2d` và chạy lại nối tiếp trace hợp lệ vào `raw_traces.jsonl` (không sửa/xoá trace cũ) để đạt 3/3 Correct Abstention. Ngoài ra xử lý lỗi ngrok endpoint offline (`ERR_NGROK_3200`) và lỗi tên nhóm ghi nhầm trong `TEAM.md`.
