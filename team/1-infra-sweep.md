# Vai trò 1 — Infra & Sweep Lead

**Người làm:** _(họ tên)_ · Quy tắc chung: [PLAN.md](../PLAN.md)

**File của bạn (chỉ bạn sửa):** `src/lab25/overlay.py`, `src/lab25/sweep.py`, `submission/token_sweep.csv`, file này.
**Không commit:** ngrok authtoken, `VLM_BASE_URL`, `VLM_API_KEY`.

## Checklist

### CP1 (0:00–0:40) — Dựng endpoint
- [ ] Mở `src/Colab_Host_Qwen3_VL_4B_T4.ipynb` trên Colab → Runtime → **T4 GPU**.
- [ ] Lưu `NGROK_AUTH_TOKEN` vào Colab Secrets (🔑), bật *Notebook access*.
- [ ] Chạy hết các cell; cell cuối in `VLM_BASE_URL` (đuôi `/v1`) + `VLM_API_KEY` → gửi vào chat nhóm.
- [ ] Trên máy mình:
  ```powershell
  $env:VLM_BASE_URL="https://<sub>.ngrok-free.app/v1"; $env:VLM_API_KEY="<key>"
  python src/run_lab.py ping     # phải in OK ... 'pong'
  ```
- [ ] Ghi lại cấu hình để viết report: model, 4-bit NF4, T4, ngrok.
- [ ] Giữ tab Colab mở cả buổi. Restart runtime → URL **và** key đổi → báo lại nhóm.

### CP2 (0:40–1:10) — `overlay.py`
- [ ] `norm1000_to_pixels(box, w, h)`: `[x1*w/1000, y1*h/1000, x2*w/1000, y2*h/1000]` làm tròn int.
- [ ] `draw_overlay(...)`: mở ảnh (nhớ `ImageOps.exif_transpose`), vẽ gold xanh (`GOLD_COLOR`), pred đỏ (`PRED_COLOR`),
      nét ≥ 3 px tỉ lệ kích thước ảnh, nhãn "GOLD"/"PRED", caption nền đen góc trên trái, bỏ qua box `None`, tạo thư mục cha, lưu PNG.
- [ ] `python -m pytest tests/test_public.py -k "test_draw_overlay or test_find_sweet_spot"`
- [ ] Push sớm — Core cần file này ở CP4.

### CP3 (1:10–1:40) — Sweep (cần baton + `converter.py` đã xong)
- [ ] Nhận baton (PLAN mục 3), `git pull --rebase`.
- [ ] `python src/run_lab.py sweep`
      — OOM thì restart runtime rồi `python src/run_lab.py sweep --levels 50176 100352 200704 401408`.
- [ ] Kiểm tra `submission/token_sweep.csv`: ≥ 4 mức khác nhau, có `visual_tokens`, `latency_ms`, `peak_memory_mb`, `trace_id`.
- [ ] Commit + push `submission/token_sweep.csv` và `submission/raw_traces.jsonl` → nhắn `DONE sweep @ <SHA>`.

### CP4–CP5 — Nháp report §3, hỗ trợ
- [ ] Viết nháp §3 ở dưới. Giữ Colab sống trong lúc Core chạy main và QA chạy stress.

### CP6
- [ ] Điền khối cá nhân của mình trong `TEAM.md`.

---

## Nháp report — §3. Token-Budget Sweep

> QA sẽ chép nguyên phần dưới vào `submission/report.md`. Viết số thật từ `token_sweep.csv`, không để chữ TODO.

| max_pixels | visual_tokens | latency_ms | peak_memory_mb | IoU damage | box survived |
|---|---|---|---|---|---|
| 100352 | 91 | 3990.6 | 2875.4 | 0.367 | False |
| 200704 | 180 | 3506.5 | 2900.0 | 0.0649 | False |
| 401408 | 364 | 3888.2 | 2949.1 | 0.172 | False |
| 802816 | 777 | 4335.1 | 3078.5 | 0.1262 | False |

- Nhận xét max_pixels → visual_tokens / latency / memory (tăng tuyến tính? bão hoà?): `visual_tokens` tăng gần tuyến tính theo `max_pixels` (91 → 180 → 364 → 777). `peak_memory_mb` tăng đều từ 2875.4 MB lên 3078.5 MB. `latency_ms` dao động quanh 3.5s–4.3s (giảm nhẹ ở 200704 rồi tăng ở 802816).
- **Sweet spot** (max_pixels thấp nhất mà box còn sống, IoU ≥ 0.5): `None` (không có mức nào đạt `IoU >= 0.5`; mức IoU cao nhất là `0.367` tại `100352`).
- Vì sao chọn mức đó làm khuyến nghị; lưu ý main/stress chạy ở mặc định 401408, sweet spot không áp vào predictions: Vì không có mức nào đạt ngưỡng `IoU >= 0.5`, nếu cần tối ưu chi phí/tài nguyên có thể cân nhắc `100352` (ít visual tokens nhất, IoU cao nhất trong 4 mức). Lưu ý `main` và `stress` vẫn chạy ở mặc định `401408` của server, kết quả sweet spot không áp dụng vào `predictions_main.jsonl` hay `predictions_stress.jsonl`.
- Giới hạn (1 ảnh, 1 lần chạy mỗi mức): Chỉ thử nghiệm trên 1 ảnh (`sweep_damage.jpg`) và chạy 1 lần mỗi mức nên kết quả IoU và latency có thể bị nhiễu bởi tính ngẫu nhiên của model hoặc tải mạng/GPU tại thời điểm chạy.
