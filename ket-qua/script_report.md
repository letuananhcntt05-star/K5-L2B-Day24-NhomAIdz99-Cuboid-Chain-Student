# Báo cáo Sprint Script (`script_report.md`) · NhomAIdz99

- **Người phụ trách (Script lead):** `nmduc2504`
- **Tệp luật:** [checks.py](checks.py) (**9 luật**: 3 luật starter + 6 luật nhóm bổ sung)
- **Phạm vi đo:** `scripts/script_eval.py` chạy trên đầy đủ 6 snapshot `_T` và `_K1` ở cả hai vòng:
  - **Vòng 1 (`schedule.csv`):** `r1_L1_T`, `r1_L1_K1`, `r1_L2_T`, `r1_L2_K1`, `r1_L3_T`, `r1_L3_K1` đối chiếu với `audit_log_r1.csv` (125 dòng: **99** dòng có `box_id` so được + **26** ca `E5` ngoài mẫu).
  - **Vòng 2 (`schedule_r2.csv`):** `r2_L1_T`, `r2_L1_K1`, `r2_L2_T`, `r2_L2_K1`, `r2_L3_T`, `r2_L3_K1` đối chiếu với `audit_log_r2.csv` (95 dòng: **83** dòng có `box_id` so được + **12** ca `E5` ngoài mẫu).

---

## 1. Danh sách 9 luật trong `ket-qua/checks.py`

| Luật | Mã lỗi | Nguồn / Rule ID | Điều kiện gắn cờ |
| --- | --- | --- | --- |
| `R_DAY` | `E2` | Starter (`R-AIDZ99-04`) | `abs(bottom - ground_z) > 0,30 m` (dùng phân vị 5% điểm mặt đường quanh hộp) |
| `R_SIZE` | `E3` | Starter (`R-AIDZ99-06`) | Kích thước ngoài Bảng 4.3 ± 15% |
| `R_PTS` | `E6` | Starter (`R-AIDZ99-02`) | Số điểm LiDAR trong cuboid `< 5` |
| `R_NGUOC_DAU` | `E1` | Mới (`R-AIDZ99-03`) | `Car/Truck/Bus` ngược đầu `> 90°` với đa số (≥ 2/3) xe song song trục (`≤ 20°`) trong bán kính `12 m` (cần ≥ 2 xe lân cận) |
| `R_TRUC_CUM` | `E1` | Mới (`R-AIDZ99-03`) | `Car/Truck/Bus` có ≥ 40 điểm, cụm kéo dài (`lambda1 >= 3 * lambda2`), trục PCA lệch `> 30°` (mod `180°`) so với `yaw` |
| `R_CHONG` | `E6` | Mới (`R-AIDZ99-06`) | Hai cuboid có `BEV-IoU > 0,30` *(đã sửa thứ tự đỉnh đa giác ngược chiều kim đồng hồ trong `_bev_corners` để `_clip` trả đúng giao diện tích)* |
| `R_EGO` | `E6` | Mới (`R-AIDZ99-02`) | Tâm hộp cách LiDAR `< 2,5 m` (hộp trùm xe thu dữ liệu ego) |
| `R_LOP` | `E4` | Mới (`R-AIDZ99-05`) | `Car` có `l > 5,6 m` hoặc `h > 2,4 m`; `Truck` có `l ≤ 5,3 m` và `h ≤ 2,1 m`; `Bus` có `l < 9,0 m` |
| `R_CHE_KHUAT` | `E8` | Mới (`R-AIDZ99-01`) | `occluded = 0` nhưng ≥ 20% thể tích hộp (lưới `4³ = 64` điểm) bị hộp gần hơn (`≥ 2,5 m`) chặn theo tia từ LiDAR |

---

## 2. Kết quả đối chiếu tổng hợp (`script_eval.py`) · Vòng 1 vs Vòng 2

| Chỉ số | Vòng 1 (`audit_log_r1.csv`) | Vòng 2 (`audit_log_r2.csv`) | Thay đổi V1 → V2 |
| --- | ---: | ---: | ---: |
| Số dòng audit có `box_id` so được (`mẫu số recall`) | **99** | **83** | −16 |
| Dòng audit ngoài mẫu (`E5`, không có `box_id`) | **26** | **12** | −14 (−53,8%) |
| Tổng số cờ duy nhất (`mẫu số precision`) | **125** | **78** | −47 |
| Số cờ khớp audit (`tử số`) | **60** | **43** | −17 |
| **Recall tổng** | **0,606** (`60/99`) | **0,518** (`43/83`) | −0,088 |
| **Precision tối thiểu tổng** | **0,480** (`60/125`) | **0,551** (`43/78`) | **+0,071** (+7,1 điểm %) |

*Lưu ý về precision tối thiểu:* theo thiết kế của `script_eval.py`, `precision_toi_thieu` là cận dưới vì một cờ `khop_audit=0` có thể là ca người kiểm chưa ghi nhật ký hoặc ca bị cây/làn ngược chiều gây nhiễu.

### 2.1. Theo mã lỗi (kèm tử số / mẫu số)

| Mã lỗi | V1 Audit | V1 Cờ | V1 Khớp | V1 Recall | V1 Precision tối thiểu | V2 Audit | V2 Cờ | V2 Khớp | V2 Recall | V2 Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | --- | --- |
| `E1` | 10 | 18 | 3 | `0,300` (`3/10`) | `0,167` (`3/18`) | 6 | 13 | 2 | `0,333` (`2/6`) | `0,154` (`2/13`) |
| `E2` | 18 | 44 | 16 | `0,889` (`16/18`) | `0,364` (`16/44`) | 20 | 35 | 15 | `0,750` (`15/20`) | `0,429` (`15/35`) |
| `E3` | 10 | 4 | 1 | `0,100` (`1/10`) | `0,250` (`1/4`) | 17 | 2 | 2 | `0,118` (`2/17`) | `1,000` (`2/2`) |
| `E4` | 5 | 7 | 2 | `0,400` (`2/5`) | `0,286` (`2/7`) | 4 | 4 | 0 | `0,000` (`0/4`) | `0,000` (`0/4`) |
| `E6` | 6 | 0 | 0 | `0,000` (`0/6`) | `null` (`0/0`) | 2 | 0 | 0 | `0,000` (`0/2`) | `null` (`0/0`) |
| `E7` | — | — | — | — | — | 1 | 0 | 0 | `0,000` (`0/1`) | `null` (`0/0`) |
| `E8` | 50 | 52 | 38 | `0,760` (`38/50`) | `0,731` (`38/52`) | 33 | 24 | 24 | `0,727` (`24/33`) | `1,000` (`24/24`) |

- **Giải thích các giá trị `null`:**
  - `E6` ở cả hai vòng (`0/0`): 3 luật `R_PTS`, `R_CHONG`, `R_EGO` không phát sinh cờ nào trên tập thực tế (hộp ma trong audit nằm trên bụi cây/cọc tiêu có > 5 điểm, không có hộp chồng lấn hay trùm ego) nên mẫu số precision = `0` → giữ `null`.
  - `E7` ở vòng 2 (`0/0`): `checks.py` chưa có luật kiểm lệch tâm (`#28776` lệch tâm 10,7 m ở `L1 s01f58`), mẫu số precision = `0` → giữ `null`.

### 2.2. Theo từng luật (kèm tử số / mẫu số)

| Luật | V1 Cờ (`mẫu số`) | V1 Khớp (`tử số`) | V1 Precision tối thiểu | V2 Cờ (`mẫu số`) | V2 Khớp (`tử số`) | V2 Precision tối thiểu |
| --- | ---: | ---: | --- | ---: | ---: | --- |
| `R_CHE_KHUAT` | 52 | 38 | `0,731` (`38/52`) | 24 | 24 | **`1,000` (`24/24`)** |
| `R_DAY` | 44 | 16 | `0,364` (`16/44`) | 35 | 15 | `0,429` (`15/35`) |
| `R_SIZE` | 4 | 1 | `0,250` (`1/4`) | 2 | 2 | **`1,000` (`2/2`)** |
| `R_NGUOC_DAU` | 14 | 2 | `0,143` (`2/14`) | 12 | 2 | `0,167` (`2/12`) |
| `R_TRUC_CUM` | 4 | 1 | `0,250` (`1/4`) | 1 | 0 | `0,000` (`0/1`) |
| `R_LOP` | 7 | 2 | `0,286` (`2/7`) | 4 | 0 | `0,000` (`0/4`) |
| `R_PTS`, `R_CHONG`, `R_EGO` | 0 | 0 | `null` (`0/0`) | 0 | 0 | `null` (`0/0`) |

---

## 3. Phân tích cờ đúng / cờ nhầm (đối chiếu trực tiếp bằng `bev_viz.py` và 7 camera)

- **Ví dụ cờ đúng (`khop_audit = 1`):**
  - `r1_L1_T · s02f32 #3571` (`E2 / R_DAY`): nhìn ngang BEV thấy đáy hộp (`-1,75 m`) cao hơn mặt đường `mặt đất ≈ -2,05 m` đúng `0,30 m`.
  - `r1_L2_K1 · s01f23 #28837` (`E8 / R_CHE_KHUAT`) & `r2_L3_T · s01f11 #28680` (`E8 / R_CHE_KHUAT`): tia LiDAR bị xe phía trước chắn `≥ 20%` thể tích trong khi `occluded = 0`.
  - `r1_L2_K1 · s05f18 #28916` (`E1 / R_TRUC_CUM`): trục dài hộp bị đảo 90° (`l = 1,77 m, w = 4,49 m`) so với trục cụm điểm.
  - `r1_L3_T · s01f54 #28593` (`E1 / R_NGUOC_DAU`) & `r2_L3_T · s01f54 #28698` (`E1 / R_NGUOC_DAU`): xe ngược đầu `180°` so với dòng xe cùng làn.
  - `r2_L3_T · s01f11 #28682` (`E3 / R_SIZE`): dài `l = 3,17 m < 3,23 m` do cắt cụt đuôi xe sau bụi cây.
- **Ví dụ cờ nhầm (`khop_audit = 0`, đã mở `bev_viz.py` và ảnh camera kiểm chứng):**
  - `r1_L1_K1 · s04f16 #3619` (`E1 / R_NGUOC_DAU`, ảnh `ket-qua/bev/eval_r1_L1_K1/s04f16_3619.png`): xe `#3619` (`x = 10,3, y = -41,5, yaw = 86°`) chạy đúng chiều làn ngược lại (`+y`, hướng về ego), nhưng bị gắn cờ vì 2 xe làn bên kia dải phân cách (`x = 2,5..6,0`) nằm trong bán kính `12 m` đi `-y`. Tương tự với `r2_L2_K1 · s02f18 #28862, #28866`.
  - `r2_L3_T · s01f11 #28680` (`E2 / R_DAY`, ảnh `ket-qua/bev/eval_r2_L3_T/s01f11_28680.png`): đáy hộp thực tế nằm ở `-2,08 m` khớp hàng điểm bánh xe (`-2,00 m`), nhưng bụi cây dải phân cách ngay cạnh (`x = 22..25 m`) kéo phân vị 5% `ground_z` lên `-1,59 m`. Cơ chế tương tự ở `r2_L2_K1 · s05f18 #28914` (`ground_z = -0,70 m` do bụi cây) và `#28891` (`ground_z = -0,98 m` do xe Mazda bên cạnh chắn tia tầng thấp).
  - `r2_L2_K1 · s03f09 #28878` (`E4 / R_LOP`): kích thước `4,35 × 1,72 × 1,98 m` nằm dưới ngưỡng chiều dài `Truck`, nhưng `cam03` cho thấy rõ là xe tải nhỏ có thùng hàng tách cabin → hợp lệ theo `R-AIDZ99-05`.

---

## 4. Ca tự tạo minh họa các luật có 0 cờ thực tế (ghi riêng ngoài số đo `script_eval.py`)

Vì `R_PTS`, `R_EGO` và `R_CHONG` đều có `0` cờ trên tập dữ liệu thực tế ở cả vòng 1 và vòng 2, nhóm kiểm thử trên cảnh tự tạo (không gộp vào recall/precision ở mục 2):
- **`R_PTS` (`E6`):** cuboid `Car` tại `(15,0; 0,0; -0,9)` trên nền point cloud trống (0 điểm trong hộp `< 5`) → trả về `['E6']`.
- **`R_EGO` (`E6`):** cuboid `Car` tại `(0,5; 0,0; -0,9)` (`d = 0,5 m < 2,5 m`) → trả về `['E6']`.
- **`R_CHONG` (`E6`):** hai cuboid `Car` tại `(20,0; 0,0)` và `(20,4; 0,1)` (`l = 4,2, w = 1,8`). Sau khi sửa thứ tự đỉnh `_bev_corners` từ cùng chiều sang ngược chiều kim đồng hồ trong `ket-qua/checks.py`, `bev_iou = 0,746 > 0,30` → trả về `['E6']` (kiểm tra lại `script_eval.py` vòng 1 & 2 và quét toàn bộ snapshot thực tế cho thấy `0` thay đổi số đo vì dữ liệu thực không có cặp chồng lấn `> 0,30`).

---

## 5. Kết luận cho cổng QC vòng 2 và đề xuất cải tiến

1. Ở vòng 2, `checks.py` giúp nâng **precision tối thiểu** từ **48,0%** (`60/125`) lên **55,1%** (`43/78`), đặc biệt `R_CHE_KHUAT` đạt **24/24 = 100%** và `R_SIZE` đạt **2/2 = 100%** — đóng vai trò chốt chặn hiệu quả trước khi chuyền lượt.
2. Toàn bộ cờ còn lại sau khi sửa ở bộ khóa `v1` (`r2_L1_K2`, `r2_L2_K2`, `r2_L3_K2`) đều đã được kiểm chứng qua `bev_viz.py` + 7 camera là cờ giả do địa hình/bụi cây (`R_DAY`), làn ngược chiều (`R_NGUOC_DAU`), hoặc xe tải nhỏ thùng rời (`R_LOP`).
3. Điểm hạn chế cần cải thiện tiếp: script chưa bắt được **12 ca `E5`** và **1 ca `E7`** ở vòng 2, nên cổng QC tự động bắt buộc phải đi kèm bước quét 7 ảnh camera (`cam01..cam09`) và kiểm riêng dải `≤ 30 m`.
