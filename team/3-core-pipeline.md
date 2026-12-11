# Vai trò 3 — Core Pipeline Lead

**Người làm:** _(họ tên)_ · Quy tắc chung: [PLAN.md](../PLAN.md)

**File của bạn (chỉ bạn sửa):** `src/lab25/geometry.py`, `src/lab25/pipeline.py`,
`submission/predictions_main.jsonl`, `submission/overlays/`, file này.

## Checklist

### CP1 (0:00–0:40) — `geometry.py` (Data đang chờ `box_errors`!)
- [x] **`box_errors` trước tiên, push trước 0:15:** đúng 4 số (int/float, không bool, không NaN);
      `0 ≤ xmin < xmax ≤ 1000`, `0 ≤ ymin < ymax ≤ 1000`; `BOX_AREA_MIN < box_area_ratio < BOX_AREA_MAX`.
  ```powershell
  python -m pytest tests/test_public.py -k test_box_errors
  ```
- [x] `iou`: 0.0 nếu box None/rỗng/diện tích 0; kết quả trong [0,1].
- [x] `prediction_errors`: quy tắc abstain/box trong docstring + `image_id`, `category`, `model_name` là str, `latency_ms > 0`.
- [x] `wilson_ci(k, n, z=1.96)`: công thức Wilson score; `n == 0 → (0.0, 1.0)`.
- [x] `python -m pytest tests/test_public.py -k "test_iou or test_box_errors or test_prediction_errors or test_wilson_ci"` → push.

### CP2 (0:40–1:10) — `enforce_consistency`
- [x] Chuẩn hoá `decision` / `abstain_reason` bằng `normalize_decision` / `normalize_reason`.
- [x] Model abstain (`abstain==true` hoặc `decision=="ABSTAIN"`) → `ABSTAIN`, reason hợp lệ (mặc định `MISSING_EVIDENCE`), box `None`.
- [x] Không abstain mà decision lỗi, hoặc box `None` / `box_errors(box)` khác rỗng → `ABSTAIN` + `MISSING_EVIDENCE` + box `None` + `consistency_fix`.
- [x] Box hợp lệ → list int (round). Trả đủ key: `decision, abstain, abstain_reason, box_norm1000, rationale, consistency_fix`.
- [x] `python -m pytest tests/test_public.py -k test_enforce_consistency` → push.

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

> Ghi chú chuẩn bị (dùng khi phân tích, xoá trước khi gửi QA):
> - `dmg_01` chỉ 300 × 317 px — ảnh nhỏ, gold box khoanh góc thùng móp/rách `[340, 233, 750, 886]` (~27% ảnh).
> - `inv_01` 1086 × 1448 px — gold box khoanh dòng TOTAL `25.000.000` `[572, 583, 849, 646]`, claim 25000000 VND khớp → gold APPROVE.
>   Lưu ý hoá đơn có số học không khớp (các dòng cộng lại ≠ Subtotal), model có thể bị nhiễu khi đọc.
> - `pod_01` 1086 × 1448 px — gold box khoanh chữ ký `[559, 790, 875, 894]`.
> - Probe cho mean IoU chỉ 0.46: model khoanh **rộng hơn** gold ở damage (IoU 0.30) và **hẹp hơn** ở invoice (IoU 0.32),
>   nên IoU@0.5 của `dmg_01` và `inv_01` có rủi ro trượt dù quyết định đúng. Đây là nguồn giải thích cho ô
>   "đúng quyết định, sai bằng chứng" nếu xảy ra.

## Nháp report — §7. Handwriting Case

> Hướng dẫn điền (xoá khối này khi gửi QA): chỗ `«...»` điền sau khi chạy `main`.
> `trace_id` lấy từ dòng `pod_01` trong `predictions_main.jsonl`; `raw_response` tìm trong `raw_traces.jsonl` theo `trace_id` đó.

**Ca được chọn:** `image_id` = `pod_01` (category `pod`, `has_handwriting=true`) · `trace_id` = «...»

![](overlays/pod_01.png)

**Ảnh và gold.** Ảnh chụp biên bản giao nhận hàng hoá tiếng Việt kẹp trên bìa, kích thước 1086 × 1448 px; các trường
người nhận, số điện thoại, địa chỉ và tên người ký đã được che đen. Claim gửi cho model: *"The delivery slip proves the
recipient received the package."*, evidence hint: *"the handwritten recipient signature at the bottom of the slip"*.
Gold decision là `APPROVE`. Gold box `[559, 790, 875, 894]` (hệ 0–1000) khoanh **chữ ký viết tay** ở góc dưới bên phải,
ngay dưới dòng "Ký nhận" (khoảng 343 × 151 px trên ảnh gốc, tức ~3.3% diện tích ảnh). Phía trên chữ ký còn một dòng
chữ viết tay khác ("Đã nhận hàng, thùng móp góc") không thuộc gold box, đây là vùng dễ gây nhầm cho grounding.

**Kết quả của model.** Pred box = «...», IoU với gold = «...» (IoU@0.5: «đạt/không đạt»). Decision = «...» so với gold
`APPROVE`. Model trả `rationale`: «trích nguyên văn từ predictions_main.jsonl». Trích `raw_response`: «...».

**Phân tích.** Main chạy ở `max_pixels` mặc định 401408 của server, nên ảnh 1.57 MP bị thu nhỏ khoảng 2 lần mỗi chiều
(khoảng 544 × 736 px theo bội số 32); chữ ký còn khoảng 170 × 75 px sau khi thu nhỏ.
- «Nếu đúng:» Model khoanh đúng chữ ký và quyết định đúng. Đây là kết quả thành công, không phải lỗi. Rủi ro còn lại:
  chỉ N=1 ảnh; chữ ký to, nét đậm và nằm tách biệt; với chữ ký nhỏ hơn, nét mờ, hoặc ở `max_pixels` thấp hơn
  (xem sweet spot ở mục 3) thì grounding có thể lệch sang dòng chữ viết tay phía trên hoặc ô "Ký nhận" đã che.
  Model cũng chỉ cần *thấy có* chữ ký, không cần đọc được tên, nên ca này chưa kiểm tra khả năng đọc chữ viết tay tiếng Việt.
- «Nếu sai, chọn nguyên nhân có bằng chứng:» (a) grounding: box lệch sang dòng "Đã nhận hàng…" hoặc ô bị che →
  dẫn toạ độ từ `raw_response`; (b) độ phân giải: box đúng vùng nhưng quá rộng/hẹp → đối chiếu xu hướng IoU theo
  `max_pixels` trong bảng sweep; (c) ngôn ngữ: rationale hiểu sai nội dung tiếng Việt → trích rationale.

*Phương án dự phòng nếu cần ca thứ hai:* `inv_01` (`has_handwriting=true`, ghi chú tay "Đã kiểm đếm – 11/12", "Đã nhận –
11/12/2026"), nhưng bằng chứng của claim ở ảnh này là dòng TOTAL **in** `25.000.000`, không phải chữ viết tay.
