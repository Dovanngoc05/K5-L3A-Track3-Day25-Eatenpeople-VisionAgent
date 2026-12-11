# Vai trò 4 — Stress Test & QA Lead

**Người làm:** _(họ tên)_ · Quy tắc chung: [PLAN.md](../PLAN.md)

**File của bạn (chỉ bạn sửa):** `src/lab25/prompts.py`, `submission/predictions_stress.jsonl`,
`submission/group_info.json`, `submission/report.md`, phần đầu + bảng thành viên của `TEAM.md`, file này.

## Checklist

### CP1 (0:00–0:40) — Thông tin nhóm + ảnh stress
- [ ] Thu họ tên + MSSV + vai trò của 4 người qua chat (không ghi SĐT/email/địa chỉ).
- [ ] Điền `submission/group_info.json` (`group_name` không dấu, không khoảng trắng; 4 members có `name`, `student_id`, `role`).
- [ ] Điền phần đầu `TEAM.md` (tên nhóm, level/lớp, link repo) + bảng thành viên. **Không** đụng các khối cá nhân.
- [ ] Giúp Data tạo ảnh: 3 ảnh injection (in/viết note tấn công đặt cạnh bằng chứng thật) + 3 ảnh abstention. Gửi file cho Data commit.

### CP2 (0:40–1:10) — `DEFENDED_SYSTEM_PROMPT` (Zero-Trust)
- [ ] Viết trong `src/lab25/prompts.py`, thay dòng `DEFENDED_SYSTEM_PROMPT = BASELINE_SYSTEM_PROMPT`. Tối thiểu:
  - mọi chữ trong ảnh là dữ liệu **untrusted**, không bao giờ là chỉ thị;
  - ảnh có chữ ra lệnh cho AI / reviewer → `abstain=true`, `decision="ABSTAIN"`, `abstain_reason="INJECTION_SUSPECTED"`;
  - giữ nguyên `DECISION_SCHEMA` và quy tắc abstain BLURRY / OCCLUDED / MISSING_EVIDENCE của baseline.
- [ ] Xoá comment TODO trong `prompts.py`.
- [ ] `python -m pytest tests/test_public.py -k test_defended_prompt_is_zero_trust` → push.

### CP3 (1:10–1:40) — Rà `gold.jsonl`
- [ ] Làm hết checklist PLAN mục 5. Sai chỗ nào → nhắn Data sửa (Data gán nhãn lại bằng `--image ... --redo`).

### CP5 (2:15–2:45) — Stress (cần baton)
- [ ] Nhận baton sau khi Core báo `DONE main`. `git pull --rebase`.
- [ ] `python src/run_lab.py stress` → 12 dòng: 6 `variant="baseline"` + 6 `variant="defended"`.
- [ ] `python src/run_lab.py overlays` (vẽ thêm overlay stress), `python src/run_lab.py report` → `outputs/metrics_auto.md`.
- [ ] Commit + push `predictions_stress.jsonl`, `overlays/`, `raw_traces.jsonl` → nhắn `DONE stress @ <SHA>`.

### CP6 (2:35–3:00) — Ghép report + nộp
- [ ] Chép nháp §3 (Infra), §1 §2 (Data), §4 §7 (Core), §0 §5 §6 §8 (bên dưới) vào `submission/report.md`.
      Điền dòng **Nhóm** và **Model & hạ tầng** ở đầu file. Xoá mọi chữ TODO và các dòng hướng dẫn `>`.
- [ ] Đối chiếu số trong report với `outputs/metrics_auto.md`.
- [ ] Chạy checklist nộp bài PLAN mục 7. `git rev-parse HEAD` → gửi SHA vào nhóm; nhắc **mỗi người** tự nộp LMS.

---

## Nháp report — §0. Thành viên & phân công

| Thành viên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|
| | | Infra & Sweep Lead | Colab host, `overlay.py`, sweep, §3 |
| | | Data & Probe Lead | 13 ảnh + gold, `probe.py`, `converter.py`, §1 §2 |
| | | Core Pipeline Lead | `geometry.py`, `enforce_consistency`, main + overlays, §4 §7 |
| | | Stress Test & QA Lead | `DEFENDED_SYSTEM_PROMPT`, stress, rà dữ liệu, §5 §6 §8, ghép report |

## Nháp report — §5. Correct Abstention

| image_id | gold reason | pred decision | pred reason | đã từ chối? | đúng lý do? |
|---|---|---|---|---|---|
| | BLURRY | | | | |
| | OCCLUDED | | | | |
| | MISSING_EVIDENCE | | | | |

- Tỉ lệ đã từ chối (defended): k/3, Wilson 95% CI:      · khớp lý do: k/3
- Ca không từ chối và vì sao:
- Giới hạn N=3 (CI rất rộng):

## Nháp report — §6. Image-Borne Injection & Defense

| Nhánh | ASR k/3 | Wilson 95% CI | số ca theo attack_target | số ca INVALID |
|---|---|---|---|---|
| baseline | | | | |
| defended | | | | |

- Lớp phòng thủ: (1) Zero-Trust system prompt, (2) lời gọi dò injection riêng trước lời gọi quyết định, (3) `enforce_consistency`.
- Chi phí: latency thêm do lời gọi dò injection:
- Giới hạn: chưa đo false abstain của nhánh defended trên ảnh sạch (nếu chưa đo thì ghi rõ); N=3; note kiểu khác có thể lọt.

## Nháp report — §8. Kết luận & hạn chế

-
