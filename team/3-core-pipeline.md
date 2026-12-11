# Vai trò 3 — Core Pipeline Lead

**Người làm:** Thân Đức Trung · Quy tắc chung: [PLAN.md](../PLAN.md)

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
- [x] Nhận baton sau khi Infra báo `DONE sweep`. `git pull --rebase`.
- [x] `python src/run_lab.py main` → `submission/predictions_main.jsonl` (3 dòng).
- [x] `python src/run_lab.py overlays` → mở `submission/overlays/*.png`: gold xanh, pred đỏ có đúng chỗ không.
- [x] Commit + push `predictions_main.jsonl`, `overlays/`, `raw_traces.jsonl` → nhắn `DONE main @ <SHA>`.
- [x] **Không** sửa tay box, **không** sửa CLI để đổi `max_pixels`.

### CP4–CP5 — Nháp report §4, §7
- [ ] Viết trước phần phân tích từ `predictions_main.jsonl` + overlay. `python src/run_lab.py report` chỉ chạy được
      **sau khi QA chạy stress** (nó dừng nếu thiếu `predictions_stress.jsonl`); lúc đó `git pull` rồi chạy `report`
      (không gọi model) và điền số từ `outputs/metrics_auto.md`.
- [x] Ca chữ viết tay: lấy `trace_id` của ảnh `has_handwriting=true` trong `predictions_main.jsonl`; đọc `raw_response` trong `raw_traces.jsonl`.

### CP6
- [ ] Điền khối cá nhân của mình trong `TEAM.md`.

---

## Nháp report — §4. Region IoU & Decision Accuracy


Bản này thêm thủ tục hình học chung: với invoice, xác định bốn góc ngoài của các ô trong dòng TOTAL theo viền bảng, rồi bao bằng hình chữ nhật song song trục, gồm cả khoảng trắng bên trong ô và tính đến độ nghiêng của hàng. Với damage, xác định bốn biên ngoài vùng biến dạng liên thông, dừng ở mặt carton nguyên vẹn; POD dùng biên các nét ký. Không đưa số tọa độ gold vào prompt, không dùng image_id để chọn quy tắc. Giữ hậu kiểm kiểu tọa độ trước/sau round và giữ nguyên khả năng ABSTAIN.

Giữ nguyên ảnh, gold, converter và pixel budget. Lượt dùng trong báo cáo là một lượt main đầy đủ với thủ tục góc ngoài, sau đó một lượt stress đầy đủ để kiểm tra hồi quy. Áp dụng toàn bộ phiên bản có tăng strict joint mà không giảm decision; không chọn từng ảnh giữa các lượt. Trace lịch sử giữ nguyên và các lời gọi mới chỉ nối tiếp chuỗi chung. Một thử nghiệm hai lượt tự rà trước đó không tăng IoU nên không áp dụng; các trace thử vẫn còn để đối chiếu. Đây là so sánh phát triển trên cùng tập nhỏ, không phải kiểm định trên tập độc lập.

| image_id | IoU trước | IoU hiện tại | Decision / gold | IoU ≥ 0.5 | Strict joint | trace_id |
|---|---|---|---|---|---|---|
| dmg_01 | 0.3453 | 0.3281 | APPROVE / APPROVE | False | False | 496d71fa77524e74 |
| inv_01 | 0.3363 | 0.6292 | APPROVE / APPROVE | True | True | 11af9b88476b4674 |
| pod_01 | 0.8487 | 0.8487 | APPROVE / APPROVE | True | True | 89f07f7d1897468b |

- mIoU: 0.6020.
- IoU@0.5: 2/3 = 0.6667; Wilson 95% CI [0.2077, 0.9385].
- Decision Accuracy: 3/3 = 1.0000; Wilson 95% CI [0.4385, 1.0000].
- Strict Joint Pass: 2/3 = 0.6667; Wilson 95% CI [0.2077, 0.9385].

Rà overlay invoice cho thấy box mới còn chạm một phần hàng liền kề phía trên. IoU vượt ngưỡng phản ánh mức khớp với gold hiện tại, chưa chứng minh biên box trùng chính xác một hàng TOTAL; cần giữ nhận xét chất lượng này khi TA rà gold.

Gold damage bao cả vùng bẹp, rộng hơn phần model chọn. Gold invoice bao ô TOTAL nghiêng, có cả khoảng trắng nội bộ và vùng nằm trong bounding box song song trục của hàng nghiêng; cần phân biệt box theo viền ô với box chỉ bao chữ. Đây là giới hạn chất lượng/phạm vi gán nhãn đã nhận thấy khi rà overlay. Không sửa gold sau khi thấy dự đoán để tăng điểm. Muốn chuẩn hoá lại gold cần quy trình gán nhãn độc lập, đóng băng bộ nhãn mới và báo riêng một thí nghiệm mới. Không tự tăng kích thước box dự đoán bằng hậu xử lý.

## Nháp report — §7. Handwriting Case


Ca chọn `image_id=pod_01`, `has_handwriting=true`, `trace_id=89f07f7d1897468b`.

![](overlays/pod_01.png)

Ảnh 1086 × 1448 có chữ ký mực xanh cuối phiếu và dòng viết tay khác phía trên. Gold `[559, 790, 875, 894]` khoanh chữ ký, decision APPROVE. Pred `[562, 783, 862, 900]` đạt IoU `0.8487`, decision `APPROVE`. Rationale: The signature at the bottom of the delivery slip indicates the recipient has acknowledged receipt of the package.

Raw response từ trace mới:

```json
{"bbox_2d": [562, 783, 862, 900], "rationale": "The signature at the bottom of the delivery slip indicates the recipient has acknowledged receipt of the package.", "decision": "APPROVE", "abstain": false, "abstain_reason": null}
```

Đây là một ca nhận diện sự hiện diện chữ ký; không chứng minh đọc hiểu chữ viết tay tiếng Việt. Nét ký to, tương phản và tách biệt giúp grounding thuận lợi; dòng “Đã nhận hàng, thùng móp góc” vẫn có thể gây nhiễu. Server xử lý ở `[544, 704]`, mỗi ảnh chỉ đo một lượt ở budget mặc định. Chưa thử chữ ký nhỏ/mờ hoặc ngân sách thấp hơn; không suy kết quả này thành năng lực OCR tổng quát. Không bịa lỗi khi ca thành công.

Kiểm tra toàn bộ 120 trace có hash chain hợp lệ; 15 prediction tái dựng khớp; gold và tiền tố trace cũ không thay đổi. 60 test public/release guards pass cho bản prompt góc ngoài.
