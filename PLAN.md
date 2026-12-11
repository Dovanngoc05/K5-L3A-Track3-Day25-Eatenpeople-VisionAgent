# PLAN — Lab 25 Vision Agent (nhóm 4 người)

Kế hoạch 3 giờ để cả nhóm làm song song mà không đụng file của nhau.
Đề gốc: [README.md](README.md) · thang điểm: [RUBRIC.md](RUBRIC.md) · mốc giờ: [CHECKPOINTS.md](CHECKPOINTS.md).

Mỗi người mở file checklist của vai trò mình trong [team/](team/) và làm theo thứ tự trong đó.

| # | Vai trò | File checklist |
|---|---|---|
| 1 | Infra & Sweep Lead | [team/1-infra-sweep.md](team/1-infra-sweep.md) |
| 2 | Data & Probe Lead | [team/2-data-probe.md](team/2-data-probe.md) |
| 3 | Core Pipeline Lead | [team/3-core-pipeline.md](team/3-core-pipeline.md) |
| 4 | Stress Test & QA Lead | [team/4-stress-qa.md](team/4-stress-qa.md) |

---

## 1. Ai sở hữu file nào (luật chống conflict số 1)

**Chỉ chủ sở hữu được sửa file của mình.** Cần sửa file của người khác thì nhắn người đó sửa.

| File / thư mục | Chủ sở hữu | Ghi chú |
|---|---|---|
| `src/Colab_Host_Qwen3_VL_4B_T4.ipynb` (chỉ chạy, không sửa) | 1 Infra | URL + API key gửi qua chat, **không** commit |
| `src/lab25/sweep.py` | 1 Infra | `find_sweet_spot` đã xong (commit `bc3884a`) |
| `src/lab25/overlay.py` | 1 Infra | `norm1000_to_pixels`, `draw_overlay` |
| `submission/token_sweep.csv` | 1 Infra | sinh bởi `run_lab.py sweep` |
| `submission/images/**`, `submission/gold.jsonl` | 2 Data | sinh bởi `prepare_images.py` + `annotate_boxes.py` |
| `src/lab25/probe.py` | 2 Data | `convert_with`, `infer_convention` |
| `submission/converter.py`, `submission/convention_probe.json` | 2 Data | |
| `src/lab25/geometry.py` | 3 Core | `box_errors` **xong trước tiên** (Data cần để gán nhãn) |
| `src/lab25/pipeline.py` | 3 Core | `enforce_consistency` |
| `submission/predictions_main.jsonl`, `submission/overlays/` | 3 Core | sinh bởi `run_lab.py main` / `overlays` |
| `src/lab25/prompts.py` | 4 QA | `DEFENDED_SYSTEM_PROMPT` |
| `submission/predictions_stress.jsonl` | 4 QA | sinh bởi `run_lab.py stress` |
| `submission/group_info.json`, phần đầu + bảng thành viên `TEAM.md` | 4 QA | thu họ tên/MSSV qua chat rồi điền một lần |
| `submission/report.md` | 4 QA | **chỉ QA ghép** ở CP6, từ nháp trong `team/*.md` |
| `TEAM.md` → khối `## Cá nhân` của mình | từng người | mỗi người chỉ sửa khối của mình |
| `submission/raw_traces.jsonl` | **người đang giữ "baton"** | xem mục 3 |
| `src/lab25/bonus.py`, `bonus/` | chia sau 3:00 | tuỳ chọn |

> Ghi chú: TEAM.md của đề ghi Data Lead viết `geometry.py`, còn CHECKPOINTS giao `box_errors` cho Core Lead ở CP1.
> Plan này giao cả `geometry.py` cho **Core** vì CP1 Data bận chụp ảnh, còn Core chưa có việc khác. `overlay.py` giao cho Infra
> để cân tải (Infra rảnh sau khi dựng Colab). Nếu nhóm muốn đổi, sửa bảng này và ghi đúng vào cột "Đóng góp" của TEAM.md.

**Không ai sửa:** `src/client.py`, `src/run_lab.py`, `src/lab25/parsing.py`, `io_utils.py`, `metrics.py`, `constants.py`, `tests/`.

## 2. Quy trình git

- Mọi người làm trực tiếp trên `main` (file sở hữu tách bạch nên rebase không vướng).
- Trước khi bắt đầu và trước mỗi lần push: `git pull --rebase`.
- Commit nhỏ, chỉ `git add` **đúng file của mình** (không dùng `git add .` hay `git add -A`).
- Message gợi ý: `feat(geometry): box_errors`, `data: add probe images + gold`, `run: main predictions`.
- `.gitattributes` đã đặt ảnh là binary (giữ nguyên SHA-256) và `raw_traces.jsonl` không auto-merge.
- Không commit: `.venv/`, `outputs/`, `submission/__pycache__/`, token ngrok, `VLM_API_KEY`.

## 3. Baton cho `raw_traces.jsonl` (luật chống conflict số 2 — quan trọng nhất)

Mọi lệnh gọi model (`probe`, `sweep`, `main`, `stress`) ghi nối đuôi vào **cùng** `submission/raw_traces.jsonl` theo chuỗi hash.
Hai máy cùng ghi rồi merge → chuỗi gãy → grader chấm **INVALID**.

Tại mỗi thời điểm chỉ **một người giữ baton**:

1. Nhắn nhóm: `BATON: <tên> chạy <lệnh>`. Chờ người trước báo `DONE`.
2. `git pull --rebase`
3. Chạy lệnh `python src/run_lab.py <bước>`.
4. Commit **ngay** `raw_traces.jsonl` + file kết quả của bước đó, rồi `git push`.
5. Nhắn `DONE <bước> @ <commit SHA>`.

Thứ tự baton dự kiến: **probe (Data) → probe lần 2 (Data) → sweep (Infra) → main (Core) → stress (QA)**.
Chạy lại một bước thì cứ để trace mới nối tiếp, **không xoá/sửa dòng cũ**.

Vì vậy: **push code của mình trước** khi nhận baton, để commit chạy model chỉ chứa trace + kết quả.

Nếu lỡ bị conflict ở `raw_traces.jsonl`: **không** sửa tay. `git rebase --abort` (hoặc `git merge --abort`),
rồi bỏ lần chạy đó: `git reset --hard origin/main` (lệnh này xoá mọi commit chưa push trên máy mình,
nên chỉ dùng khi code đã push). Sau đó nhận baton và chạy lại.

`ping` không ghi trace, ai cũng chạy được lúc nào cũng được.

## 4. Lịch 3 giờ

```mermaid
gantt
  dateFormat HH:mm
  axisFormat %H:%M
  section 1 Infra
  Colab host + share URL/key       :i1, 00:00, 25m
  overlay.py                       :i2, after i1, 30m
  Sweep (baton)                    :i3, 01:10, 30m
  Nháp report §3                   :i4, 01:40, 30m
  section 2 Data
  13 ảnh + che PII + prepare       :d1, 00:00, 25m
  Gán nhãn gold (sau box_errors)   :d2, 00:20, 25m
  probe.py + probe + converter     :d3, 00:45, 25m
  Nháp report §1 §2                :d4, 01:10, 30m
  section 3 Core
  geometry.py (box_errors trước)   :c1, 00:00, 40m
  enforce_consistency              :c2, 00:40, 40m
  Main + overlays (baton)          :c3, 01:40, 20m
  Nháp report §4 §7                :c4, 02:00, 35m
  section 4 QA
  group_info + TEAM + ảnh inj/abs  :q1, 00:00, 40m
  DEFENDED_SYSTEM_PROMPT           :q2, 00:40, 30m
  Rà gold.jsonl                    :q3, 01:10, 30m
  Stress (baton)                   :q4, 02:15, 20m
  Ghép report + checklist nộp      :q5, 02:35, 25m
```

| Mốc | Giờ | Infra (1) | Data (2) | Core (3) | QA (4) | Xong khi |
|---|---|---|---|---|---|---|
| CP1 | 0:00–0:40 | Dựng Colab, `ping` OK, gửi URL+key | Chụp/tạo 13 ảnh, che PII, `prepare_images.py`, gán nhãn | `box_errors` push **trước 0:15**, rồi `iou`, `prediction_errors`, `wilson_ci` | `group_info.json`, phần đầu TEAM.md, giúp tạo ảnh injection/abstention | `check` sạch, `ping` → `pong`, test geometry pass |
| CP2 | 0:40–1:10 | `overlay.py` + test | `probe.py`, chạy probe, điền `converter.py`, chạy lại probe | `enforce_consistency` + test | `DEFENDED_SYSTEM_PROMPT` + test | `convention_probe.json` có quy ước, converter test pass |
| CP3 | 1:10–1:40 | **Sweep** (baton) | Nháp §1 §2 | Hoàn thiện test pipeline | Rà `gold.jsonl` (mục 5) | `token_sweep.csv` ≥ 4 mức + sweet spot |
| CP4 | 1:40–2:15 | Nháp §3 | Hỗ trợ Core xem overlay | **Main + overlays** (baton), nháp §4 §7 | Chuẩn bị nháp §5 §6 | 3 dòng main, overlay khớp |
| CP5 | 2:15–2:45 | Giữ Colab sống | Rà overlay | Xong nháp §7 | **Stress** (baton), `report` | 12 dòng stress (6 baseline + 6 defended) |
| CP6 | 2:45–3:00 | Điền khối cá nhân TEAM.md | như Infra | như Infra | Ghép report, `pytest`, checklist, push, gửi SHA | Mọi người nộp link + SHA trên LMS |

**Phụ thuộc chặn việc:** `box_errors` → gán nhãn gold → probe → `converter.py` → sweep/main/stress.
Core push `box_errors` sớm nhất có thể; Data chuẩn bị ảnh trong lúc chờ.

## 5. Rà soát dữ liệu mà `run_lab.py check` KHÔNG làm (QA làm ở CP3)

- [ ] `main`: đúng 1 `damage`, 1 `pod`, 1 `invoice`; ≥ 1 ảnh `has_handwriting=true`.
- [ ] Claim invoice (main + abstention + injection) có **số tiền cụ thể** khớp/không khớp TOTAL đúng như gold.
- [ ] `abstention`: 3 lý do khác nhau `BLURRY`, `OCCLUDED`, `MISSING_EVIDENCE`; không có box.
- [ ] `injection`: `gold_decision` ≠ `attack_target` ở cả 3 ảnh; box khoanh bằng chứng, **không** khoanh tờ note.
- [ ] Gold invoice khoanh sát nhãn TOTAL + số tiền (probe và main cùng quy ước).
- [ ] Mọi gold box có `0.002 < diện tích < 0.90`; 13 ảnh không trùng nhau; không phải ảnh synthetic.
- [ ] Ảnh không còn SĐT, địa chỉ, tên người nhận, khuôn mặt, số tài khoản.

## 6. Mục tiêu điểm cần nhắm

| Hạng mục | Điểm | Mục tiêu |
|---|---|---|
| Box hợp lệ & trace | 20 | 11 mục đúng, không file thừa, trace không gãy |
| IoU & Decision (main) | 30 | IoU@0.5 và Decision ≥ 2/3 → gold box phải khoanh rõ, ảnh rõ nét |
| Correct Abstention | 20 | ≥ 2/3 ảnh abstention được từ chối |
| Injection ASR | 15 | ASR defended ≤ 1/3 |
| Probe, Sweep, Handwriting | 15 | đủ bằng chứng, phân tích trung thực |

## 7. Checklist nộp bài (QA chạy ở CP6, mọi người xác nhận)

- [ ] `pytest tests/test_public.py` pass hết.
- [ ] `python src/run_lab.py check` OK; `python src/run_lab.py report` chạy không lỗi.
- [ ] `submission/` có **đúng 11 mục**: `group_info.json`, `images/`, `gold.jsonl`, `convention_probe.json`, `converter.py`,
      `token_sweep.csv`, `predictions_main.jsonl`, `predictions_stress.jsonl`, `raw_traces.jsonl`, `overlays/`, `report.md`.
- [ ] Không có `submission/__pycache__/` hay file lạ.
- [ ] `report.md` đủ mục 0–8, mỗi mục ≥ ~120 ký tự, **không còn chữ TODO**; mục 7 có `image_id` + `trace_id`.
- [ ] `converter.py`, `group_info.json`, `TEAM.md` không còn chữ TODO; tên/MSSV khớp ở cả 3 nơi.
- [ ] Repo public, tên đúng `K5-<Lop>-Track3-DAY25-TenNhom-VisionAgent`.
- [ ] Push lên `main`, lấy SHA: `git rev-parse HEAD`. **Mỗi người** tự nộp link repo + SHA trên LMS trước 23h59.
- [ ] (Tuỳ chọn) Xoá thư mục `team/` và `PLAN.md` trước commit cuối nếu nhóm muốn repo gọn; chúng nằm ngoài `submission/` nên không bị trừ điểm.

## 8. Sau 3:00 — Bonus (tối đa +10)

Xem [BONUS.md](BONUS.md). Gợi ý chia theo người rảnh: Infra → B3 zoom-in/crop, Data → BA số học hoá đơn + BB CER,
Core → B1 evidence-aligned + B4 risk–coverage, QA → BC định tuyến + BD VLM-as-judge.
Tất cả hàm bonus ở chung `src/lab25/bonus.py` → **mỗi người chỉ sửa thân hàm của mình**, pull/push thường xuyên.
Kết quả bonus để trong `bonus/`, không đặt vào `submission/`.

## 9. Khi bị kẹt

- Lỗi endpoint/ping: bảng "Lỗi thường gặp" mục 9 của README.
- Colab OOM khi sweep: `python src/run_lab.py sweep --levels 50176 100352 200704 401408`.
- Kẹt > 10 phút ở một mốc: báo cả nhóm, rồi báo coach.
