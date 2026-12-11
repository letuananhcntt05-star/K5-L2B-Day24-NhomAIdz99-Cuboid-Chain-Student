# Phiếu Quyết định Nghiệm thu QC 5 (`decision.md`) · NhomAIdz99

## 1. Thông tin lô đã khóa
- **Mã lô và nhóm:** `K5-L2B-Day24-NhomAIdz99` (3 phần việc `L1`, `L2`, `L3`, tổng **18 frame**)
- **Task / nguồn manifest:** CVAT local Task 22 (`L1`), Task 24 (`L2`), Task 13 (`L3`); danh sách frame cố định theo SHA-256 `c70e56bed87bcbc6f0644870c9f27823de7df35a0f3355c91f9b63fdf3fe39b4` (`ket-qua/schedule_r2.csv`)
- **Mốc commit khóa lô v1:** `7f73672` (`origin/main`)
- **Bộ snapshot v1 đã khóa (tổng 267 dòng; 264 cuboid duy nhất trong bán kính ≤ 50 m; 190 cuboid ≤ 30 m):**
  - `ket-qua/snapshots/r2_L1_K2.csv`: **70** cuboid (52 trong ≤ 30 m, 18 trong 30–50 m) · SHA-256: `df12e86d70698cf2`
  - `ket-qua/snapshots/r2_L2_K2.csv`: **102** cuboid (67 trong ≤ 30 m, 35 trong 30–50 m) · SHA-256: `887944f1a171a075`
  - `ket-qua/snapshots/r2_L3_K2.csv`: **95** dòng (**92** cuboid trong ≤ 50 m: 71 trong ≤ 30 m, 21 trong 30–50 m; 3 hộp > 50 m ngoài phạm vi) · SHA-256: `057b0b9ba4c881b0`
- **Phiên bản guideline áp dụng:** `ket-qua/guideline_v1.md` (áp dụng Đơn A: trọng tâm ≤ 30 m, sai số kích thước ≤ 5% xe và ≤ 10% người/xe hai bánh, khe hở đáy/đỉnh ≤ 0,1 m; cổng QC `ket-qua/checks.py` 9 luật)
- **Đã đối chiếu đúng phiên bản và phạm vi cho các phát hiện:** **Đã đối chiếu (`yes`)**
- **Người ký (QA lead) và thời điểm:** `ptt07042005` · `2026-12-11 16:50 (+07:00)`

---

## 2. Tổng hợp Mẫu cuboid (`ket-qua/qc5.csv`, `SEED = 24099`)

Phương pháp rút mẫu: phân tầng ngẫu nhiên có tái lập (`random.Random(24099)`) trong phạm vi ≤ 50 m trên cả 3 phần việc, bảo đảm đủ tối thiểu mỗi phần việc, cả dải ≤ 30 m và 30–50 m, đủ nhóm phương tiện cỡ lớn (`Truck`, `Bus`) và các frame giao lộ đông/bị che (`s01f58`, `s04f16`, `s01f23`, `s04f21`, `s01f54`, `s04f02`, `s05f42`).

| Chỉ tiêu mẫu cuboid | Yêu cầu tối thiểu (Mục 8.5) | Thực đo | Đạt |
| --- | --- | ---: | --- |
| Số cuboid duy nhất đã kiểm (`≤ 50 m`) | ≥ 60 | **66** (`L1: 22`, `L2: 22`, `L3: 22`) | Đạt |
| Số cuboid ở phần việc ít mẫu nhất | ≥ 10 | **22** | Đạt |
| Cuboid thuộc frame khó / mật độ cao | ≥ 6 | **32** | Đạt |
| Độ phủ lớp `Truck` / `Bus` và dải `30–50 m` | ≥ 1 Truck/Bus và có dải 30–50 m | **5 Truck + 1 Bus**; **48** hộp ≤ 30 m + **18** hộp 30–50 m (`Car: 51, Cyc: 7, Ped: 2`) | Đạt |
| Lỗi nặng (`nang`) trong mẫu | 0 | **0 / 66 (0,00%)** | Đạt |
| Lỗi chính (`chinh`) trong mẫu | ≤ 5% | **0 / 66 (0,00%)** *(khoảng tin cậy Wilson 95%: **0,0–5,5%**)* | Đạt |
| Lỗi nhẹ (`nhe`) trong mẫu | Ghi nhận | **0 / 66 (0,00%)** | Đạt |
| Cuboid chờ phân xử (`ambiguous_pending = yes`) | 0 | **0** | Đạt |

*Lưu ý về cờ `checks.py` trong mẫu:* 6/66 cuboid mẫu còn cờ từ `checks.py` (`s04f16 #28807` `R_NGUOC_DAU`; `s05f28 #28829`, `s01f11 #28680/#28681/#28684` `R_DAY` do bụi cây; `s03f05 #28725` `R_LOP` xe tải nhỏ thùng rời) — cả 6 đều đã được kiểm chứng trực tiếp bằng 7 ảnh camera + LiDAR là **cờ giả hợp lệ**, không phải lỗi nhãn.

---

## 3. Tổng hợp Quét frame tìm `E5` (`ket-qua/qc5-frames.csv`)

Danh sách quét chốt trước gồm **6 frame** (**2 frame mỗi phần việc**, ≥ 1 frame/phần việc), kết hợp cả frame thưa (`s02f32`, `s04f32`, `s04f45`) và frame đông (`s03f09`, `s02f15`, `s03f05`):

| Chỉ tiêu quét frame | Yêu cầu (Mục 8.5) | Thực đo | Đạt |
| --- | --- | ---: | --- |
| Số frame trong danh sách quét / đã quét | ≥ 1/phần việc, quét đủ 100% | **6 / 6 frame** (`L1: 2`, `L2: 2`, `L3: 2`) | Đạt |
| Số frame có `E5` đã xác minh | Báo cáo riêng | **1 / 6 frame** (`s04f32`) | Ghi nhận |
| Phát hiện `E5` nặng (`≤ 30 m`) | 0 (có ≥ 1 → Rework) | **0** | Đạt |
| Phát hiện `E5` chính (`> 30 đến 50 m`) | Ghi và giao xử lý trong nhật ký frame | **1** (`QF-02`: `L1 s04f32`, xe buýt trắng trên `cam09` tại `d = 49,8 m`, 162 điểm, ngoài phạm vi 30 m Đơn A — đã giao `letuananhcntt05-star` ghi nhận) | Đạt |
| Phát hiện chờ phân xử (`pendingE5`) | 0 | **0** | Đạt |

---

## 4. Áp dụng luật quyết định (Mục 8.5 / `docs/qc5.html`) và Kết luận

1. Phiên bản và phạm vi đã xác minh (`scope = yes`, commit `7f73672`, `guideline_v1.md`): **Đạt** (không Hold).
2. Lỗi nặng trong mẫu (`severeBoxes = 0`) và `E5` nặng ≤ 30 m ở lượt quét (`severeE5 = 0`): **Đạt** (không Rework).
3. Hai CSV (`qc5.csv`, `qc5-frames.csv`) khớp phạm vi, không trùng `box_id`, đủ bằng chứng theo Rule ID (`logs = yes`): **Đạt** (không Hold).
4. Hạn ngạch mẫu (`66 ≥ 60`, `min/phần việc = 22 ≥ 10`, frame khó `32 ≥ 6`, đủ Truck/Bus & dải 30–50 m): **Đạt** (không Hold).
5. Tỷ lệ lỗi chính trong mẫu cuboid: **0 / 66 = 0,00% ≤ 5%** (Wilson 95%: `0,0–5,5%`): **Đạt** (không Rework).
6. Độ phủ danh sách quét (`6 / 6` frame, ≥ 1/phần việc) và ca chờ phân xử (`pendingBoxes = 0`, `pendingE5 = 0`): **Đạt** (không Hold).

### QUYẾT ĐỊNH CHÍNH THỨC: **`Release`**

> **Căn cứ tóm tắt:** Đủ mẫu và độ phủ (66/60 cuboid, 6/6 frame trên cả 3 phần việc), **0** lỗi nặng trong mẫu và **0** `E5` nặng trong bán kính ≤ 30 m (Đơn A), **0** ca chờ phân xử, tỷ lệ lỗi chính trong mẫu **0/66 = 0,00% ≤ 5%** (khoảng tin cậy Wilson 95%: **0,0–5,5%**). Phát hiện duy nhất ở lượt quét là **1 ca `E5` chính** ở rìa xa **49,8 m** (`s04f32 cam09`, ngoài bán kính 30 m Đơn A) đã được ghi nhận và bàn giao trong `qc5-frames.csv`.

### Hành động hành chính trước khi nộp cuối buổi (`submit`)
- Đề nghị **Guideline owner (`letuananhcntt05-star`)** cập nhật cột `trang_thai = da_duyet` và điền `nguoi_duyet` cho 6 đề xuất `CR-01` → `CR-06` trong `ket-qua/cr_form.csv` để đồng bộ với `ket-qua/guideline_v1.md` đã áp dụng ở vòng 2.
- Chốt đối chiếu Gold (`gold_report.md` bởi `nmduc2504`), hoàn thiện `script_report.md` (`nmduc2504`) và `present.pdf` 5 slide (`letuananhcntt05-star`), sau đó chạy `python -m labkit --checkpoint submit`.

**Người ký:** `ptt07042005` (QA lead · Audit lead · NhomAIdz99)
