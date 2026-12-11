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

> Số tính bằng `lab25.geometry.iou` / `wilson_ci` trên `predictions_main.jsonl` (commit `c33f8f6`). Sau khi QA chạy stress,
> chạy `python src/run_lab.py report` và đối chiếu lại với `outputs/metrics_auto.md` trước khi ghép vào report.

| image_id | category | IoU | IoU@0.5 | decision | gold | strict joint | trace_id |
|---|---|---|---|---|---|---|---|
| dmg_01 | damage | 0.0938 | ✗ | APPROVE | APPROVE | ✗ | `8f34d1fed6314e13` |
| pod_01 | pod | 0.8487 | ✓ | APPROVE | APPROVE | ✓ | `cf96e9b8d5d54863` |
| inv_01 | invoice | 0.2716 | ✗ | APPROVE | APPROVE | ✗ | `24c5707d8dd849bf` |

- **mIoU** = 0.4047
- **IoU@0.5** = 1/3 = 0.33 (95% Wilson CI [0.06, 0.79])
- **Decision Accuracy** = 3/3 = 1.00 (95% Wilson CI [0.44, 1.00])
- **Strict Joint Pass** (IoU ≥ 0.5 và decision đúng) = 1/3 = 0.33 (95% Wilson CI [0.06, 0.79])
- Không prediction nào phải sửa bởi `enforce_consistency` (`consistency_fix = null` cả 3 dòng); cả 3 dòng hợp lệ theo `prediction_errors`.

| | Box đúng (IoU ≥ 0.5) | Box sai (IoU < 0.5) |
|---|---|---|
| Decision đúng | 1 (`pod_01`) | **2 (`dmg_01`, `inv_01`)** |
| Decision sai | 0 | 0 |

**Phân tích.** Model quyết định đúng cả 3 ảnh nhưng chỉ khoanh đạt ngưỡng ở `pod_01`. Hai ca còn lại rơi vào ô
"đúng quyết định, sai bằng chứng" theo thước đo IoU, nhưng kiểu sai giống nhau: **pred box nằm trọn bên trong gold box**,
tức model khoanh đúng vùng nhưng hẹp hơn nhiều so với cách nhóm gán nhãn.

- `dmg_01` (ảnh 300 × 317 px, server xử lý ở 448 × 480, 210 visual tokens): pred `[578, 312, 750, 458]` chỉ khoanh
  **vết rách ở góc trên bên phải** thùng, còn gold `[340, 233, 750, 886]` khoanh **toàn bộ mặt thùng bị bẹp**. Rationale
  của model ("the front right corner … torn and crushed") cho thấy nó nhận đúng hư hại nhưng chọn chi tiết nổi bật nhất.
  Pred chiếm ~9% diện tích gold nên IoU chỉ 0.09. Đây là bất đồng về **phạm vi** của "vùng hư hại", không phải nhìn sai chỗ.
- `inv_01` (1086 × 1448 px, xử lý ở 544 × 704): pred `[680, 592, 838, 622]` khoanh sát cụm **"Total 25.000.000"**, còn gold
  `[572, 583, 849, 646]` rộng hơn, gồm cả dòng "Cộng nhiều Tùng" phía trên và phần ô trống bên dưới. Model đọc đúng số tiền
  ("clearly legible as 25.000.000 VND") và khớp claim 25000000 VND nên APPROVE đúng.
- Cùng xu hướng đã thấy ở probe (mean IoU 0.46; `probe_invoice` IoU 0.32, model khoanh hẹp hơn gold) và ở sweep (pred chỉ
  khoanh một phần vùng móp ở mọi mức `max_pixels`). Vì vậy IoU thấp chủ yếu đến từ **độ rộng gold box so với cách
  Qwen3-VL khoanh**, nhất quán trên nhiều ảnh, hơn là lỗi grounding ngẫu nhiên.
- Hệ quả thực tế: với một hệ thống duyệt claim, "đúng quyết định, sai bằng chứng" là ô nguy hiểm vì nhìn như đúng; ở đây
  bằng chứng model đưa ra vẫn là một phần thật của vùng hư hại / dòng TOTAL, nên rủi ro thấp hơn trường hợp khoanh sai hẳn chỗ.
  Giới hạn: N=3, mỗi ảnh chạy một lần ở `max_pixels` mặc định 401408; CI rất rộng nên không kết luận được về hệ thống.

## Nháp report — §7. Handwriting Case

**Ca được chọn:** `image_id` = `pod_01` (category `pod`, `has_handwriting=true`) · `trace_id` = `cf96e9b8d5d54863`

![](overlays/pod_01.png)

**Ảnh và gold.** Ảnh chụp biên bản giao nhận hàng hoá tiếng Việt kẹp trên bìa, kích thước 1086 × 1448 px; các trường
người nhận, số điện thoại, địa chỉ và tên người ký đã được che đen. Claim gửi cho model: *"The delivery slip proves the
recipient received the package."*, evidence hint: *"the handwritten recipient signature at the bottom of the slip"*.
Gold decision là `APPROVE`. Gold box `[559, 790, 875, 894]` (hệ 0–1000) khoanh **chữ ký viết tay** ở góc dưới bên phải,
ngay dưới dòng "Ký nhận" (khoảng 343 × 151 px trên ảnh gốc, ~3.3% diện tích ảnh). Phía trên chữ ký còn một dòng chữ viết
tay khác ("Đã nhận hàng, thùng móp góc") không thuộc gold box, là vùng dễ gây nhầm cho grounding.

**Kết quả của model.** `raw_response`:

```json
{"bbox_2d": [559, 783, 859, 900], "rationale": "The signature at the bottom of the delivery slip indicates the recipient has acknowledged receipt of the package.", "decision": "APPROVE", "abstain": false, "abstain_reason": null}
```

Converter (`norm1000`, `xyxy`) giữ nguyên box: pred `[559, 783, 859, 900]`, **IoU = 0.8487** với gold (đạt IoU@0.5).
Decision `APPROVE` khớp gold. Trên overlay, box đỏ (pred) gần trùng box xanh (gold): cùng cạnh trái, lệch vài đơn vị ở
cạnh trên/dưới và hẹp hơn ~16/1000 ở cạnh phải. Model không khoanh nhầm sang dòng chữ viết tay phía trên hay ô "Ký nhận" đã che.

**Phân tích.** Đây là **ca thành công**, nhóm báo cáo đúng như kết quả, không tạo ca lỗi. Main chạy ở `max_pixels` mặc định
401408, server thu ảnh về 544 × 704 px (374 visual tokens), nên chữ ký còn khoảng 170 × 75 px: vẫn đủ lớn và tương phản
(mực xanh trên giấy trắng) để grounding đúng. Rủi ro còn lại:
- **N=1**, chạy một lần; chữ ký ở đây to, nét đậm, tách biệt khỏi chữ khác. Chữ ký nhỏ, nét mờ hoặc nằm sát chữ in có thể
  làm box lệch sang dòng "Đã nhận hàng, thùng móp góc".
- **Độ phân giải:** bảng sweep (mục 3) cho thấy trên ảnh damage, IoU không tăng đơn điệu theo `max_pixels` và không mức nào
  đạt 0.5, nên không thể giả định giảm `max_pixels` vẫn giữ được box chữ ký; ca này chưa được thử ở mức thấp hơn.
- **Ngôn ngữ:** model chỉ cần *thấy có* chữ ký, không phải *đọc* chữ viết tay tiếng Việt. Rationale không nhắc nội dung dòng
  "Đã nhận hàng, thùng móp góc" (có chi tiết "thùng móp góc" đáng lẽ liên quan tới khiếu nại hư hại), nên ca này **chưa kiểm tra**
  khả năng đọc chữ viết tay tiếng Việt.
