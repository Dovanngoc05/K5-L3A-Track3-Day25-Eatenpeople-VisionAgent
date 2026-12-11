# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** 2A202603374 (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** L3A (ghi đúng mã level/lớp do coach công bố, áp dụng cả L3 và L4)
- **Link repo nhóm:** https://github.com/Dovanngoc05/K5-L3A-Track3-Day25-Eatenpeople-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Đỗ Văn Ngọc | 2A202603391 | Infra & Sweep Lead | Dựng Colab T4 + ngrok, `overlay.py`, `sweep.py`, `token_sweep.csv`, nháp §3 report |
| 2 | Nguyễn Tuấn Hiếu | 2A202603374 | Data & Probe Lead | TODO |
| 3 | Thân Đức Trung | 2A202603449 | Stress Test & QA Lead | TODO |
| 4 | Trần Mạnh Hùng | 2A202603496 | Core Pipeline Lead | TODO |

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
## HoVaTen-MSSV

- Vai trò: Core Pipeline Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

<!-- Khối 4: Stress Test & QA Lead -->
## HoVaTen-MSSV

- Vai trò: Stress Test & QA Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
