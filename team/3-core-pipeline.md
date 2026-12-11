# Vai trò 3 — Core Pipeline Lead

**Người làm:** _(họ tên)_ · Quy tắc chung: [PLAN.md](../PLAN.md)

**File của bạn (chỉ bạn sửa):** `src/lab25/geometry.py`, `src/lab25/pipeline.py`,
`submission/predictions_main.jsonl`, `submission/overlays/`, file này.

## Checklist

### CP1 (0:00–0:40) — `geometry.py` (Data đang chờ `box_errors`!)
- [ ] **`box_errors` trước tiên, push trước 0:15:** đúng 4 số (int/float, không bool, không NaN);
      `0 ≤ xmin < xmax ≤ 1000`, `0 ≤ ymin < ymax ≤ 1000`; `BOX_AREA_MIN < box_area_ratio < BOX_AREA_MAX`.
  ```powershell
  python -m pytest tests/test_public.py -k test_box_errors
  ```
- [ ] `iou`: 0.0 nếu box None/rỗng/diện tích 0; kết quả trong [0,1].
- [ ] `prediction_errors`: quy tắc abstain/box trong docstring + `image_id`, `category`, `model_name` là str, `latency_ms > 0`.
- [ ] `wilson_ci(k, n, z=1.96)`: công thức Wilson score; `n == 0 → (0.0, 1.0)`.
- [ ] `python -m pytest tests/test_public.py -k "test_iou or test_box_errors or test_prediction_errors or test_wilson_ci"` → push.

### CP2 (0:40–1:10) — `enforce_consistency`
- [ ] Chuẩn hoá `decision` / `abstain_reason` bằng `normalize_decision` / `normalize_reason`.
- [ ] Model abstain (`abstain==true` hoặc `decision=="ABSTAIN"`) → `ABSTAIN`, reason hợp lệ (mặc định `MISSING_EVIDENCE`), box `None`.
- [ ] Không abstain mà decision lỗi, hoặc box `None` / `box_errors(box)` khác rỗng → `ABSTAIN` + `MISSING_EVIDENCE` + box `None` + `consistency_fix`.
- [ ] Box hợp lệ → list int (round). Trả đủ key: `decision, abstain, abstain_reason, box_norm1000, rationale, consistency_fix`.
- [ ] `python -m pytest tests/test_public.py -k test_enforce_consistency` → push.

### CP4 (1:40–2:15) — Main + overlays (cần baton, `converter.py` và `overlay.py` đã xong)
- [ ] Nhận baton sau khi Infra báo `DONE sweep`. `git pull --rebase`.
- [ ] `python src/run_lab.py main` → `submission/predictions_main.jsonl` (3 dòng).
- [ ] `python src/run_lab.py overlays` → mở `submission/overlays/*.png`: gold xanh, pred đỏ có đúng chỗ không.
- [ ] Commit + push `predictions_main.jsonl`, `overlays/`, `raw_traces.jsonl` → nhắn `DONE main @ <SHA>`.
- [ ] **Không** sửa tay box, **không** sửa CLI để đổi `max_pixels`.

### CP4–CP5 — Nháp report §4, §7
- [ ] Viết trước phần phân tích từ `predictions_main.jsonl` + overlay. `python src/run_lab.py report` chỉ chạy được
      **sau khi QA chạy stress** (nó dừng nếu thiếu `predictions_stress.jsonl`); lúc đó `git pull` rồi chạy `report`
      (không gọi model) và điền số từ `outputs/metrics_auto.md`.
- [ ] Ca chữ viết tay: lấy `trace_id` của ảnh `has_handwriting=true` trong `predictions_main.jsonl`; đọc `raw_response` trong `raw_traces.jsonl`.

### CP6
- [ ] Điền khối cá nhân của mình trong `TEAM.md`.

---

## Nháp report — §4. Region IoU & Decision Accuracy

> Số lấy từ `outputs/metrics_auto.md`, phải khớp file. Không để chữ TODO.

| image_id | category | IoU | IoU@0.5 | decision | gold | strict joint |
|---|---|---|---|---|---|---|
| | damage | | | | | |
| | pod | | | | | |
| | invoice | | | | | |

- mIoU:            · IoU@0.5: k/3 (Wilson 95% CI: )
- Decision Accuracy: k/3 (CI: )  · Strict Joint Pass: k/3 (CI: )

| | Box đúng (IoU ≥ 0.5) | Box sai (IoU < 0.5) |
|---|---|---|
| Decision đúng | | |
| Decision sai | | |

- Phân tích ca sai (nếu có), nhất là "đúng quyết định, sai bằng chứng":

## Nháp report — §7. Handwriting Case

- `image_id`:            · `trace_id`:
- ![](overlays/<image_id>.png)
- Gold box ở đâu, pred box ở đâu, model đọc ra gì (trích `raw_response`):
- Kết quả đúng hay sai? Nếu sai: độ phân giải / ngôn ngữ (đọc sai) / grounding (khoanh lệch) — kèm bằng chứng từ `raw_response` và bảng sweep.
- Nếu đúng: ghi trung thực là đúng + rủi ro còn lại (N=1, chữ khác nét, max_pixels thấp hơn…). Không bịa ca thất bại.
