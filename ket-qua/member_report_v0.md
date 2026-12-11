# Báo cáo lỗi vòng 1 (`member_report_v0.md`) · NhomAIdz99

- **Phụ trách (Audit lead):** `ptt07042005`
- **Nguồn dữ liệu:** `ket-qua/audit_log_r1.csv` (**125 dòng** đã xác nhận và sửa trong CVAT/snapshot; 100% dòng có `ma_loi`, `muc`, `nguon_loi` và bằng chứng + Rule ID), đối chiếu với `ket-qua/schedule.csv`, `scripts/audit_report.py` và các snapshot tác giả `r1_L1_T.csv` (73 hộp), `r1_L2_T.csv` (83 hộp), `r1_L3_T.csv` (86 hộp).
- **Phân bố theo nguồn lỗi (125 dòng):** `PL = 76` (60,8%), `T = 47` (37,6%), `K1 = 2` (1,6%).
- **Phân bố theo mức độ (125 dòng):** `nang = 22` (17,6%), `chinh = 53` (42,4%), `nhe = 50` (40,0%).
- **Phân bố theo lượt kiểm đã ghi nhật ký:** `L1` K1 (`ptt07042005`, 22 dòng), `L2` K2 (`letuananhcntt05-star`, 30 dòng), `L3` K1 (`letuananhcntt05-star`, 47 dòng), `L3` K2 (`ptt07042005`, 26 dòng). **Ghi chú thiếu nhật ký:** `nmduc2504` chưa ghi dòng vào `audit_log_r1.csv` cho lượt K1 của `L2` (snapshot `r1_L2_K1.csv` tăng 83 → 84 hộp) và lượt K2 của `L1` (snapshot `r1_L1_K2.csv` giữ 70 hộp); số liệu của `L1` K2 và `L2` K1 phản ánh đúng hiện trạng nhật ký tại thời điểm kết thúc vòng 1.

> **Nguyên tắc phản hồi nghề nghiệp:** Báo cáo chỉ phân tích loại lỗi để cải thiện quy trình và chất lượng vòng 2, **không xếp hạng thành viên hay người kiểm**.

---

## 1. Bảng lỗi theo Tác giả (`nguon_loi = T`, trích từ `scripts/audit_report.py`)

Đơn vị chỉ số cá nhân (thống nhất với `ket-qua/session.md`): **số lỗi `nguon_loi = T` trên phần việc làm tác giả / số hộp trong snapshot tác giả × 10** (lỗi trên 10 hộp).

| Tác giả | Phần việc (hộp `r1_*_T`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi T | Chỉ số Vòng 1 (lỗi/10 hộp) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `letuananhcntt05-star` | L1 (73 hộp) | 0 | 0 | 4 | 0 | 3 | 1 | 0 | 1 | **9** | **1,23** *(từ K1)* |
| `ptt07042005` | L2 (83 hộp) | 0 | 0 | 0 | 2 | 12 | 0 | 0 | 0 | **14** | **1,69** *(từ K2)* |
| `nmduc2504` | L3 (86 hộp) | 1 | 5 | 2 | 3 | 10 | 0 | 0 | 3 | **24** | **2,79** *(đủ K1+K2)* |
| **Tổng nhóm (`nguon_loi = T`)** | **242 hộp** | **1** | **5** | **6** | **5** | **25** | **1** | **0** | **4** | **47** | **1,94** |

Nhận xét định lượng:
- `E5` (thiếu hộp / xóa nhầm hộp thật) chiếm **25/47 = 53,2%** tổng lỗi tác giả toàn nhóm (`ptt07042005`: 12, `nmduc2504`: 10, `letuananhcntt05-star`: 3).
- `E3` (kích thước, **6/47 = 12,8%**), `E2` (đáy hộp, **5/47 = 10,6%**) và `E4` (nhầm lớp Car/Truck/Bus/Cyclist, **5/47 = 10,6%**) là nhóm lỗi hình học và phân lớp phổ biến tiếp theo.

---

## 2. Bảng lỗi còn tồn sau K1 (`luot = 3`, `nguon_loi ∈ {T, PL}`) và lỗi gây thêm ở K1

Bảng tổng hợp các lỗi có sẵn từ `T`/`PL` mà lượt K1 chưa xử lý, được lượt K2 phát hiện ở `luot = 3` (khớp `loi_con_ton_sau_k1` trong `scripts/audit_report.py`), kèm cột lỗi mới phát sinh do thao tác sửa ở K1 (`nguon_loi = K1`).

| Người kiểm K1 | Phần việc kiểm K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng còn tồn sau K1 | Gây thêm (`nguon_loi = K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `ptt07042005` | L1 *(K2 chưa ghi dòng)* | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0*** | **0*** |
| `nmduc2504` | L2 *(K2: `letuananhcntt05-star`)* | 0 | 0 | 0 | 2 | 13 | 0 | 0 | 14 | **29** | **1** (`s05f18 #28916` E1) |
| `letuananhcntt05-star` | L3 *(K2: `ptt07042005`)* | 2 | 6 | 1 | 0 | 9 | 0 | 0 | 7 | **25** | **1** (`s01f54 #28666` E1) |
| **Tổng** | **3 phần việc** | **2** | **6** | **1** | **2** | **22** | **0** | **0** | **21** | **54** | **2** |

*\*Số liệu K1 của `L1` (`ptt07042005`) hiện ở mức 0 vì `nmduc2504` chưa ghi dòng kiểm K2 (`luot = 3`) của `L1` vào `audit_log_r1.csv`; sẽ cập nhật ngay nếu K2 bổ sung.*

Nhận xét định lượng cho quy trình K1:
- Hai nhóm lỗi dễ lọt qua lượt K1 nhất là `E5` (**22/54 = 40,7%**, chủ yếu là người đi bộ/xe hai bánh trên vỉa hè, vạch qua đường hoặc hộp pre-label bị tác giả xóa nhầm) và `E8` (**21/54 = 38,9%**, chủ yếu cờ che khuất bởi bụi cây dải phân cách hoặc xe trước).
- Có **2 ca `nguon_loi = K1`** (đều thuộc `E1` lệch 90° khi chỉnh kích thước/đổi lớp mà quên xoay `yaw`): `L2 s05f18 #28916` (`l=1,77, w=4,49`) và `L3 s01f54 #28666` (`Pedestrian → Cyclist 1,80×0,70` nhưng giữ `yaw = 0°`).

---

## 3. Điểm yếu, hành động đo được và mục tiêu vòng 2 của từng thành viên

Mỗi thành viên có đúng 1 điểm yếu ưu tiên (có số liệu), 1 hành động cụ thể đo được trước/trong vòng 2, và 1 mục tiêu vòng 2 đo trên **cùng định nghĩa và đơn vị** với vòng 1 (số lỗi `nguon_loi = T` trên 10 hộp tác giả).

| Thành viên | Điểm yếu chính vòng 1 (kèm số liệu) | Hành động đo được cho vòng 2 | Chỉ số Vòng 1 | Mục tiêu Vòng 2 |
| --- | --- | --- | ---: | ---: |
| `letuananhcntt05-star` | Kích thước và sót đối tượng nhỏ/bị che ở L1: **4 lỗi E3** (44,4% lỗi T) và **3 lỗi E5** (33,3% lỗi T); ở vai K1 của L3 để lọt **9 ca E5** (7 ca ≤ 30 m trên vỉa hè/vạch qua đường) và **6 ca E2** (đáy lơ lửng/chìm > 0,3 m), đồng thời phát sinh **1 ca `nguon_loi=K1`** (`E1` khi đổi lớp `#28666` giữ `yaw=0°`). | Khi gắn/sửa mọi hộp ≤ 30 m theo Đơn A, đo cả đáy và đỉnh độc lập với khe hở ≤ 0,1 m, chạy `ket-qua/checks.py` đạt 0 cờ lỗi thật trước khi xuất snapshot; khi đổi lớp `Pedestrian ↔ Cyclist` luôn kiểm lại `yaw` và quét riêng vỉa hè + vạch qua đường trên `cam03/cam07/cam08` tối thiểu 1 lượt/frame. | **1,23** lỗi/10 hộp *(9 / 73 hộp)* | **≤ 0,50** lỗi/10 hộp *(giảm ≥ 59%)* |
| `ptt07042005` | Xóa nhầm hộp pre-label có đủ điểm/vật thật và phân lớp van ở L2: **12 lỗi E5** (85,7% lỗi T, 100% là hộp `r0` bị xóa nhầm dù có 27–303 điểm ở `s04f21`, `s02f18`, `s01f23`, `s05f18`) và **2 lỗi E4** (gán nhầm van liền khối đỏ-trắng `#28874`, `#28913` thành `Truck`). | Áp dụng bắt buộc `R-AIDZ99-02` (không xóa bất kỳ hộp pre-label ≥ 20 điểm nào nếu chưa mở ảnh camera chứng minh không có vật và ghi tên camera) và `R-AIDZ99-05` (van liền khối `l ≤ 5,3 m, h ≤ 2,4 m → Car`); chạy `ket-qua/checks.py` trước khi chuyền `r2_L2_T.csv` với 0 cờ lỗi thật. | **1,69** lỗi/10 hộp *(14 / 83 hộp)* | **≤ 0,50** lỗi/10 hộp *(giảm ≥ 70%)* |
| `nmduc2504` | Bỏ sót đối tượng nhỏ/phương tiện ngoài làn chính và sai đáy/lớp ở L3: **10 lỗi E5** (41,7% lỗi T; gồm 7 ca ≤ 30 m như xe tải trạm xăng `s04f02`, 2 người đi bộ/2 xe máy vạch qua đường `s05f42`), **5 lỗi E2** (20,8%, đáy hở 0,33–0,59 m do giữ chiều cao pre-label), **3 lỗi E4** (Bus/Truck/Cyclist); ở vai K1 của L2 chưa ghi nhật ký và để lọt **14 ca E8**, **13 ca E5**, phát sinh **1 ca `nguon_loi=K1`** (`s05f18 #28916` đảo `l/w`). | Quét đủ 7 camera (đặc biệt `cam07/cam08/cam09` cho vỉa hè, trạm xăng, vạch qua đường) cho 100% đối tượng ≤ 30 m có ≥ 5 điểm; đo đáy và đỉnh độc lập theo `R-AIDZ99-04`, kiểm kích thước/lớp theo `R-AIDZ99-05`; bắt buộc chạy `ket-qua/checks.py` trước khi chuyền và ghi đủ dòng `audit_log_r2.csv` cho mọi lượt K1/K2 đảm nhiệm. | **2,79** lỗi/10 hộp *(24 / 86 hộp)* | **≤ 1,00** lỗi/10 hộp *(giảm ≥ 64%, đề xuất)* |

---

## 4. Liên kết lỗi lặp lại toàn nhóm với đề xuất sửa Guideline (`cr_form.csv`) và Script QC

| Nhóm lỗi lặp lại vòng 1 (toàn bộ 125 dòng) | Số dòng & tỷ trọng | Đề xuất tương ứng (`cr_form.csv`) | Hỗ trợ từ cổng QC `ket-qua/checks.py` (`script_eval.py` vòng 1) |
| --- | ---: | --- | --- |
| `E8` (thiếu cờ `occluded=1` do hộp trước hoặc bụi cây) | 50 / 125 (40,0%) | **CR-05** (`R-AIDZ99-01`) | `R_CHE_KHUAT`: khớp **38/50** ca E8 (recall **76,0%**, precision tối thiểu **38/52 = 73,1%**) |
| `E5` (xóa nhầm hộp pre-label / sót người & xe hai bánh) | 26 / 125 (20,8%) | **CR-01** (`R-AIDZ99-02`) | Ngoài phạm vi script (0 hộp để quét), xử lý bằng quy trình kiểm ảnh camera + quét vỉa hè |
| `E2` (đáy hộp lơ lửng/chìm > 0,3 m, giữ chiều cao PL) | 18 / 125 (14,4%) | **CR-02** (`R-AIDZ99-04`) | `R_DAY`: khớp **16/18** ca E2 (recall **88,9%**, precision tối thiểu **16/44 = 36,4%**, cờ giả chủ yếu do bụi cây/bậc thềm) |
| `E1` (ngược đầu 180° từ PL hoặc xoay lệch 90° khi sửa) | 10 / 125 (8,0%) | **CR-03** (`R-AIDZ99-03`) | `R_NGUOC_DAU` + `R_TRUC_CUM`: khớp **3/10** ca E1 (recall **30,0%**), cần kết hợp so cùng làn & kiểm camera |
| `E3` (kích thước lệch > 15% hoặc co hộp sau bụi cây) | 10 / 125 (8,0%) | **CR-05, CR-06** (`R-AIDZ99-01`, `R-AIDZ99-06`) | `R_SIZE`: khớp **1/10** ca E3 (chặt hơn ở vòng 2 theo Đơn A ±5%/±10%) |
| `E4` (nhầm ranh giới Car/van/Truck nhỏ/Bus/Cyclist) | 5 / 125 (4,0%) | **CR-04** (`R-AIDZ99-05`) | `R_LOP`: khớp **2/5** ca E4 (recall **40,0%**), loại trừ xe tải nhỏ thùng rời theo camera |
| **Tổng hợp cổng QC trên 99 lỗi có `box_id` so được** | **99 lỗi (+26 E5)** | **CR-01 → CR-06 (`guideline_v1.md`)** | Tổng recall **60/99 = 60,6%**, precision tối thiểu **60/125 = 48,0%** |
