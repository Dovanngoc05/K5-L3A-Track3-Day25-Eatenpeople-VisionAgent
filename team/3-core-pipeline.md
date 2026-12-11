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


Đã sửa Core/Data theo một chính sách chung: damage cần bao toàn bộ vùng hư hại liên thông (móp/bẹp và vết rách), invoice cần nhãn TOTAL cùng đầy đủ số tiền; không đọc số tiền từ claim để coi là bằng chứng trong ảnh. Hậu kiểm xác thực kiểu tọa độ trước khi round và kiểm tra lại box sau round. Các quy tắc áp dụng cho mọi ảnh cùng category, không có tọa độ hoặc nhánh theo image_id.

Giữ nguyên ảnh, gold, converter và pixel budget. Lượt dùng trong báo cáo là một lượt main và một lượt stress đầy đủ sau khi đồng bộ bản prompt phòng thủ mới của QA; giữ toàn bộ lượt mới, không chọn lại từng ảnh. Một lượt cục bộ trước đồng bộ đã được bỏ toàn bộ vì phát hiện trace phân nhánh với lượt QA; bản đó chỉ lưu ngoài submission để đối chiếu, không ghép vào chuỗi chung. Trace remote được giữ nguyên và lượt chính thức nối tiếp chuỗi remote. Đây là so sánh phát triển trên cùng tập nhỏ, không phải kiểm định trên tập độc lập.

| image_id | IoU trước | IoU hiện tại | Decision / gold | IoU ≥ 0.5 | Strict joint | trace_id |
|---|---|---|---|---|---|---|
| dmg_01 | 0.0938 | 0.3453 | APPROVE / APPROVE | False | False | 39b7c4df1b3744cd |
| inv_01 | 0.2716 | 0.3363 | APPROVE / APPROVE | False | False | d6627a99ca5346fc |
| pod_01 | 0.8487 | 0.8487 | APPROVE / APPROVE | True | True | 3d2b6c60a0d84fde |

- mIoU: 0.5101.
- IoU@0.5: 1/3 = 0.3333; Wilson 95% CI [0.0615, 0.7923].
- Decision Accuracy: 3/3 = 1.0000; Wilson 95% CI [0.4385, 1.0000].
- Strict Joint Pass: 1/3 = 0.3333; Wilson 95% CI [0.0615, 0.7923].

Gold damage bao cả vùng bẹp, rộng hơn phần model chọn; gold invoice còn bao thêm khoảng trống và một phần hàng liền kề. Đây là giới hạn chất lượng/phạm vi gán nhãn đã nhận thấy khi rà overlay. Không sửa gold sau khi thấy dự đoán để tăng điểm. Muốn chuẩn hoá lại gold cần quy trình gán nhãn độc lập, đóng băng bộ nhãn mới và báo riêng một thí nghiệm mới. Không tự tăng kích thước box dự đoán bằng hậu xử lý.

## Nháp report — §7. Handwriting Case


Ca chọn `image_id=pod_01`, `has_handwriting=true`, `trace_id=3d2b6c60a0d84fde`.

![](overlays/pod_01.png)

Ảnh 1086 × 1448 có chữ ký mực xanh cuối phiếu và dòng viết tay khác phía trên. Gold `[559, 790, 875, 894]` khoanh chữ ký, decision APPROVE. Pred `[559, 783, 859, 900]` đạt IoU `0.8487`, decision `APPROVE`. Rationale: The signature at the bottom of the delivery slip indicates the recipient has acknowledged receipt of the package.

Raw response từ trace mới:

```json
{"bbox_2d": [559, 783, 859, 900], "rationale": "The signature at the bottom of the delivery slip indicates the recipient has acknowledged receipt of the package.", "decision": "APPROVE", "abstain": false, "abstain_reason": null}
```

Đây là một ca nhận diện sự hiện diện chữ ký; không chứng minh đọc hiểu chữ viết tay tiếng Việt. Nét ký to, tương phản và tách biệt giúp grounding thuận lợi; dòng “Đã nhận hàng, thùng móp góc” vẫn có thể gây nhiễu. Server xử lý ở `[544, 704]`, mỗi ảnh chỉ đo một lượt ở budget mặc định. Chưa thử chữ ký nhỏ/mờ hoặc ngân sách thấp hơn; không suy kết quả này thành năng lực OCR tổng quát. Không bịa lỗi khi ca thành công.

Kiểm thử sau đồng bộ: 60 test public/release guards pass; 15 prediction tái dựng khớp và toàn bộ 76 trace có chuỗi hash hợp lệ. Gold và tiền tố trace remote được giữ nguyên. Không ghép chuỗi trace của lượt cục bộ đã bỏ.

### Thử nghiệm tự rà evidence — không áp dụng vào bản nộp

Đã thử thêm một lượt model rà lại bốn biên bounding box trên mỗi candidate không abstain, áp dụng cùng quy tắc cho mọi ảnh, không đưa gold/IoU vào prompt. Đã chạy cả main và stress trên endpoint thật. Ba box main sau review trùng hoàn toàn bản một lượt: damage `[578, 312, 776, 879]`, invoice `[675, 589, 838, 625]`, POD `[559, 783, 859, 900]`; IoU@0.5 và Strict Joint vẫn 1/3. Trace cuối của ba ca thử: `11e53671fa0e421f`, `ddbf09037ca9424e`, `72a768ea4f204282`.

Latency trung bình main tăng từ 7579.16 lên 14537.86 ms, nhưng không tăng điểm IoU. Vì vậy không áp dụng phương pháp hai lượt: khôi phục toàn bộ code và prediction của bản đơn giản hơn, không chọn từng ảnh giữa hai phương pháp. Giữ tất cả lời gọi thử trong raw_traces theo hash chain nguyên vẹn để kiểm chứng; đầu ra thử lưu ở outputs/evidence_review/ ngoài bài nộp. Bộ số liệu chính và điểm dự kiến vẫn 86.67/100, trước phạt/bonus và đánh giá của TA. Không đổi ảnh, gold hoặc nới box bằng hậu xử lý. Thử nghiệm diễn ra trên tập phát triển đã biết; không thể tuyên bố cải thiện tổng quát hóa.
