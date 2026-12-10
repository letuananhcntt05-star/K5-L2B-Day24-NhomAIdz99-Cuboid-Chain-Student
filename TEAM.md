# TEAM · Day 24

- Mã nhóm: NhomAIdz99
- Lớp: K5-L2B

Thứ tự thành viên (dùng cho `session.py`): 1 · letuananhcntt05-star, 2 · ptt07042005, 3 · nmduc2504.
Nhóm 3 người: K1 của phần k là thành viên k+1, K2 là thành viên k−1. Vòng 2 giữ tác giả và frame, đổi chỗ K1/K2.

```sh
python scripts/session.py local/frames.txt letuananhcntt05-star ptt07042005 nmduc2504 --out ket-qua/schedule.csv
python scripts/session.py local/frames.txt letuananhcntt05-star ptt07042005 nmduc2504 --round 2 --out ket-qua/schedule_r2.csv
```

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | letuananhcntt05-star | ptt07042005 | nmduc2504 | nmduc2504 | ptt07042005 |
| L2 | ptt07042005 | nmduc2504 | letuananhcntt05-star | letuananhcntt05-star | nmduc2504 |
| L3 | nmduc2504 | letuananhcntt05-star | ptt07042005 | ptt07042005 | letuananhcntt05-star |

| Trách nhiệm | Thành viên |
| --- | --- |
| Guideline và mã lỗi | letuananhcntt05-star |
| Gom audit và snapshot | ptt07042005 |
| Sprint script | nmduc2504 |
| Nghiệm thu QC 5 | ptt07042005 |
| Điều phối lịch, trình bày, soát nộp | letuananhcntt05-star |
| Báo cáo Gold | nmduc2504 |

## Phân công chi tiết

### letuananhcntt05-star · Guideline owner, điều phối, trình bày

- T0: `session.md` (mã nhóm, SEED, SHA256 danh sách frame, bảng vai), chạy `session.py` ra `schedule.csv`; điền TEAM.
- T1: `guideline_v0.md` (≤ 1 trang, ≥ 5 Rule ID `R-AIdz99-01…05`, mỗi quy tắc có tiêu chí đo được: che khuất, thưa điểm, hướng đầu xe, đáy chạm đường, ranh giới Car/Truck); chốt bảng mã lỗi E1–E8.
- T5: `cr_form.csv` ≥ 3 đề xuất đổi quy tắc (số liệu lấy từ báo cáo audit), `guideline_v1.md` có changelog gắn mã đề xuất đã duyệt; chạy `session.py --round 2` ra `schedule_r2.csv`.
- T9: `present.pdf` đủ 5 slide, mỗi kết luận có số (chỉ dùng bảng, biểu đồ, sơ đồ).
- Cuối buổi: `python -m labkit --checkpoint submit`, soát `git diff --cached --name-only`, push.

### ptt07042005 · Audit lead, QA lead

- T3: gom `audit_log_r1.csv` từ cả nhóm (≥ 90% dòng có mã lỗi, mức, bằng chứng; `nguon_loi` nhất quán); kiểm đủ snapshot `r0`, `r1_L<n>_T/K1/K2`.
- T5: chạy `audit_report.py`, viết `member_report_v0.md` (bảng mã lỗi × tác giả, bỏ lọt × người kiểm, mỗi người một điểm yếu và một hành động đo được).
- T6: gom `audit_log_r2.csv` (thêm cột `co_bi_script_co`) và snapshot `r2_L<n>_T/K1/K2`.
- T7: QC 5 — `qc5.csv` (≥ 60 cuboid trong 50 m, đủ hạn ngạch từng phần việc), `qc5-frames.csv` (quét E5), `decision.md` khớp cả hai nhật ký.
- Cuối buổi: `member_report_v1.md` thêm kết quả vòng 2 và tỷ lệ đạt mục tiêu theo rubric.

### nmduc2504 · Script lead, báo cáo Gold

- T4: `checks.py` từ `checks_starter.py`, thêm ≥ 3 luật (ví dụ: E1 ngược đầu so với hộp lân cận, E6 hai hộp chồng IoU > 0,3, E1 lệch so với trục cụm điểm); chạy `script_eval.py` vòng 1, dùng `bev_viz.py` xem cờ không khớp; viết `script_report.md` (recall/precision theo mã lỗi và theo luật, ghi tử số/mẫu số, ví dụ cờ đúng/cờ nhầm).
- T6: chạy cổng QC (`checks.py`) cho từng phần việc trước khi chuyền; đo lại bằng `script_eval.py --round 2`.
- T8: `gold_report.md` ghi số Coach chiếu và 3 nhận xét có số.

### Việc chung của cả ba người

- Làm đủ ba vai T, K1, K2 ở cả hai vòng trên CVAT; xuất snapshot ngay sau mỗi lượt.
- Ghi audit cho lượt mình kiểm.
- Chốt một chỉ số và mục tiêu cá nhân trước vòng 2.
- Làm exit ticket cá nhân.

Mỗi người ghi một việc đã làm và một thay đổi sẽ thử ở vòng 2. Đưa phần tự đánh giá và số liệu vào báo cáo riêng của nhóm.
