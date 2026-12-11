# Báo cáo Đối chiếu Gold (`gold_report.md`) · NhomAIdz99

- **Người phụ trách (Báo cáo Gold):** `nmduc2504`
- **Bộ snapshot `v1` đã khóa để đối chiếu Gold (commit `7f73672`, quyết định QC 5: `Release`):**
  - [r2_L1_K2.csv](snapshots/r2_L1_K2.csv): **70** cuboid (**51** hộp `≤ 30,0 m` và `1` hộp ở `30,01 m`; **70** hộp `≤ 50 m`)
  - [r2_L2_K2.csv](snapshots/r2_L2_K2.csv): **102** cuboid (**67** hộp `≤ 30,0 m`; **102** hộp `≤ 50 m`)
  - [r2_L3_K2.csv](snapshots/r2_L3_K2.csv): **95** dòng (**71** hộp `≤ 30,0 m`; **92** hộp `≤ 50 m`; 3 hộp `> 50 m`)
  - **Tổng lô `v1`:** **267** dòng (**264** cuboid `≤ 50 m`, **189** cuboid `≤ 30,0 m` + 1 hộp `30,01 m`)
- **Trạng thái đối chiếu Gold:** **`[CHỜ COACH CHIẾU BẢNG GOLD]`** *(theo `RULES.md` và `SUBMISSION.md`, tệp này chỉ điền số từ bảng Coach chiếu công bố tại buổi học, không tự ước lượng hoặc lấy từ nguồn ngoài buổi).*

---

## 1. Thống kê bộ nhãn `v1` đầu vào trước khi so Gold

| Phần việc | Tác giả / K1 / K2 (V2) | Tổng dòng `v1` | `≤ 50 m` | `≤ 30,0 m` | Phân bố theo lớp (`≤ 30,0 m` / toàn bộ) |
| --- | --- | ---: | ---: | ---: | --- |
| `L1` | `letuananh` / `nmduc` / `ptt` | 70 | 70 | 51 *(+1 ở 30,01 m)* | Car `43/60`, Cyclist `7/9`, Ped `1/1`, Truck `0/0`, Bus `0/0` |
| `L2` | `ptt` / `letuananh` / `nmduc` | 102 | 102 | 67 | Car `52/81`, Cyclist `8/11`, Ped `4/4`, Truck `2/5`, Bus `1/1` |
| `L3` | `nmduc` / `ptt` / `letuananh` | 95 | 92 | 71 | Car `56/73`, Cyclist `4/6`, Ped `8/10`, Truck `2/4`, Bus `1/2` |
| **Tổng lô `v1`** | **3 phần việc (18 frame)** | **267** | **264** | **189** | **Car `151/214`, Cyclist `19/26`, Ped `13/15`, Truck `4/9`, Bus `2/3`** |

- **Mốc QC 5 (`ket-qua/decision.md`):** Mẫu phân tầng **66** cuboid `≤ 50 m` (`22/22/22`) đạt **0/66** lỗi nặng, **0/66** lỗi chính (Wilson 95%: `0,0–5,5%`), **0/66** lỗi nhẹ, quét **6/6** frame có **0** `E5` nặng `≤ 30 m` (chỉ có 1 `E5` chính ngoài 30 m tại `L1 s04f32 d = 49,8 m`) → Quyết định: **`Release`**.

---

## 2. Bảng số liệu Coach chiếu (`23 điểm` theo `RUBRIC.md`)

### 2.1. F1 theo lớp (`BEV-IoU ≥ 0,50`, tối đa `15 điểm`)

| Lớp | Số hộp Gold | Số hộp `v1` | Khớp đúng (`TP`) | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Car` | `[CHỜ COACH]` | 214 *(151 ≤ 30 m)* | `[CHỜ COACH]` | `[CHỜ COACH]` | `[CHỜ COACH]` | `[CHỜ COACH]` |
| `Truck` | `[CHỜ COACH]` | 9 *(4 ≤ 30 m)* | `[CHỜ COACH]` | `[CHỜ COACH]` | `[CHỜ COACH]` | `[CHỜ COACH]` |
| `Bus` | `[CHỜ COACH]` | 3 *(2 ≤ 30 m)* | `[CHỜ COACH]` | `[CHỜ COACH]` | `[CHỜ COACH]` | `[CHỜ COACH]` |
| `Cyclist` | `[CHỜ COACH]` | 26 *(19 ≤ 30 m)* | `[CHỜ COACH]` | `[CHỜ COACH]` | `[CHỜ COACH]` | `[CHỜ COACH]` |
| `Pedestrian` | `[CHỜ COACH]` | 15 *(13 ≤ 30 m)* | `[CHỜ COACH]` | `[CHỜ COACH]` | `[CHỜ COACH]` | `[CHỜ COACH]` |
| **Trung bình theo số hộp Gold** | **`[CHỜ COACH]`** | **267** | **`[CHỜ COACH]`** | **`[CHỜ COACH]`** | **`[CHỜ COACH]`** | **`[CHỜ COACH]`** |

### 2.2. Chỉ số hình học và hướng đầu (`8 điểm`)

| Chỉ tiêu chấm Gold (`RUBRIC.md`) | Ngưỡng tối đa | Số Coach chiếu | Điểm dự kiến |
| --- | --- | ---: | ---: |
| Số ca ngược đầu (`lệch yaw > 90°`) | `0` ca → 4 đ; `1` ca → 3 đ; `2` ca → 1 đ; `≥ 3` ca → 0 đ | `[CHỜ COACH]` | `[CHỜ COACH] / 4` |
| Sai số đáy trung bình (`m`) | `≤ 0,20 m` | `[CHỜ COACH]` | — |
| Sai số kích thước trung bình (`%`, max tương đối trên `l, w, h`) | `≤ 15%` | `[CHỜ COACH]` | `[CHỜ COACH] / 4` *(gộp đáy + kích thước)* |
| Cặp `BEV-IoU ∈ [0,50; 0,70)` (ghi nhận lỗi `E7`) | Ghi nhận riêng | `[CHỜ COACH]` | — |
| **Tổng điểm Gold (`15 + 4 + 4`)** | **23 điểm** | — | **`[CHỜ COACH] / 23`** |

---

## 3. Ba nhận xét có số liệu sau đối chiếu Gold *(khung chờ số từ Coach)*

*(Theo mẫu slide 5 trong [present.pdf](present.pdf), cập nhật ngay số liệu cụ thể sau khi Coach chiếu bảng Gold):*

1. **Một lỗi còn sót sau `v1` (từ đối chiếu Gold / QC 5):** `[CHỜ COACH]` — ghi cụ thể lớp, khoảng cách, mã lỗi (`E1`–`E8` hoặc `E5`) và số ca trên bảng Coach chiếu; đối chiếu với ca `E5` ngoài 30 m đã ghi trước ở `qc5-frames.csv` (`L1 s04f32 d = 49,8 m`, xe buýt 162 điểm) và các ca `E7` (`IoU ∈ [0,50; 0,70)`).
2. **Một thao tác kiểm gây thêm lỗi (`nguon_loi = K1`) và cách phòng tránh:** Qua `audit_log_r1.csv` và `audit_log_r2.csv`, nhóm ghi nhận **2 ca K1 ở vòng 1** (đều lỗi `E1` lệch `90°` khi chỉnh kích thước/lớp mà quên xoay `yaw`: `L2 s05f18 #28916` và `L3 s01f54 #28666`) và **13 ca K1 ở vòng 2** (`12` ca ở `L1` do xuất nhầm snapshot cũ làm đảo ngược bản siết Đơn A của tác giả, `1` ca `E6` ở `L3 s02f15 #29303`). **Cách phòng:** bắt buộc kéo bản `git pull` mới nhất trước khi mở CVAT, chạy `prelabel.py cost` so với lượt trước để phát hiện hộp đảo ngược và kiểm `checks.py` trước khi xuất snapshot.
3. **Một chỗ pre-label PointPillars sai mà cả nhóm không sửa / điểm yếu của pre-label:** `[CHỜ COACH]` — đối chiếu bảng Gold với xu hướng pre-label vòng 1–2 (PointPillars hay tạo hộp ma trên bụi cây/cọc tiêu, co ngắn đuôi xe bị che dẫn tới sai `l` và giữ chiều cao `1,5 m` cho van/MPV dẫn tới `E2`; từ `301` hộp `r0` chỉ giữ nguyên **97/301 = 32,2%**, phải sửa **117** hộp, xóa **87** hộp và thêm mới **53** hộp tới bản `v1`).
