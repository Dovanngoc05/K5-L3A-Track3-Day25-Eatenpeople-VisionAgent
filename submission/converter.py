"""converter.py — quy đổi box thô của model về chuẩn DUY NHẤT của Lab 25:
[xmin, ymin, xmax, ymax] trong hệ 0–1000.

Hai hằng số được chọn theo kết quả đo endpoint trong convention_probe.json.
Script chấm của TA import file này và kiểm tra nó khớp với convention_probe.json.
"""

# Kết quả thăm dò trên Qwen3-VL-4B (xem convention_probe.json -> inferred_scale / inferred_order)
INFERRED_SCALE = "norm1000"
INFERRED_ORDER = "xyxy"


def to_standard_box(raw_box, img_w, img_h):
    """raw_box (4 số theo quy ước của model) -> [xmin, ymin, xmax, ymax] 0–1000 (float).

    - Đổi thứ tự trục theo INFERRED_ORDER, đổi thang đo theo INFERRED_SCALE
      (absolute_pixels: chia cho img_w / img_h rồi × 1000).
    - Sắp xếp lại để xmin <= xmax, ymin <= ymax; clip vào [0, 1000].
    """
    import math

    if INFERRED_SCALE not in ("norm1000", "relative01", "absolute_pixels") or INFERRED_ORDER not in ("xyxy", "yxyx"):
        raise ValueError("Invalid INFERRED_SCALE or INFERRED_ORDER")
    if not isinstance(raw_box, (list, tuple)) or len(raw_box) != 4:
        raise ValueError("raw_box must contain four numbers")
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in raw_box):
        raise ValueError("raw_box must contain finite numbers")

    values = [float(v) for v in raw_box]
    if INFERRED_ORDER == "yxyx":
        values = [values[1], values[0], values[3], values[2]]
    if INFERRED_SCALE == "relative01":
        values = [v * 1000.0 for v in values]
    elif INFERRED_SCALE == "absolute_pixels":
        if img_w <= 0 or img_h <= 0:
            raise ValueError("image dimensions must be positive")
        values = [v * 1000.0 / dim for v, dim in zip(values, (img_w, img_h, img_w, img_h))]

    x1, y1, x2, y2 = values
    return [
        round(max(0.0, min(1000.0, v)), 1)
        for v in (min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))
    ]
