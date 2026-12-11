# Báo cáo lỗi vòng 2 (`member_report_v1.md`) · NhomAIdz99

- **Phụ trách (Audit lead):** `ptt07042005`
- **Nguồn dữ liệu:** `ket-qua/audit_log_r1.csv` (**125 dòng**) và `ket-qua/audit_log_r2.csv` (**95 dòng**, 100% có đủ 14 cột gồm `co_bi_script_co`, `ma_loi`, `muc`, `nguon_loi`, bằng chứng + Rule ID), đối chiếu bằng `scripts/audit_report.py` và `scripts/script_eval.py` trên 3 snapshot tác giả vòng 2: `r2_L1_T.csv` (70 hộp), `r2_L2_T.csv` (102 hộp), `r2_L3_T.csv` (85 hộp).
- **Phân bố `audit_log_r2.csv` (95 dòng):**
  - Theo lượt kiểm: `L3` K1 (`ptt07042005`, 74 dòng), `L1` K2 (`ptt07042005`, 17 dòng), `L2` K1 (`letuananhcntt05-star`, 3 dòng), `L3` K2 (`letuananhcntt05-star`, 1 dòng). Lượt `L1` K1 (`nmduc2504`, 0 dòng) và `L2` K2 (`nmduc2504`, 0 dòng sau khi sửa bản `7f73672` giữ 102 hộp từ `r2_L2_K1` và xác minh 5 cờ giả trong `session.md`).
  - Theo nguồn lỗi: `PL = 50` (52,6%), `T = 32` (33,7%), `K1 = 13` (13,7%).
  - Theo mức độ: `nang = 16` (16,8%), `chinh = 46` (48,4%), `nhe = 33` (34,7%).
  - Theo cổng QC `checks.py` (`co_bi_script_co`): `co = 43` (45,3%), `khong = 52` (54,7%).

> **Nguyên tắc phản hồi nghề nghiệp:** Báo cáo đối chiếu trước/sau để đánh giá hiệu quả quy trình và cải tiến kỹ năng theo từng nhóm lỗi, **không dùng để xếp hạng thành viên hay người kiểm**.

---

## 1. Bảng lỗi theo Tác giả vòng 2 (`nguon_loi = T`, trích từ `scripts/audit_report.py`)

Đơn vị chỉ số cá nhân (giữ nguyên định nghĩa và cơ sở với vòng 1): **số lỗi `nguon_loi = T` trên phần việc làm tác giả / số hộp trong snapshot tác giả × 10** (lỗi trên 10 hộp).

| Tác giả | Phần việc (hộp `r2_*_T`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi T (V2) | Chỉ số V1 | Chỉ số V2 | Mục tiêu V2 | Tỷ lệ đạt mục tiêu |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `letuananhcntt05-star` | L1 (70 hộp) | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | **2** | 1,23 | **0,29** | ≤ 0,50 | **100%** (1,00) |
| `ptt07042005` | L2 (102 hộp) | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | **3** | 1,69 | **0,29** | ≤ 0,50 | **100%** (1,00) |
| `nmduc2504` | L3 (85 hộp) | 1 | 6 | 3 | 3 | 11 | 0 | 0 | 3 | **27** | 2,79 | **3,18** | ≤ 1,00 | **0%** (0,00)* |
| **Tổng nhóm (`nguon_loi = T`)** | **257 hộp** | **1** | **6** | **5** | **4** | **12** | **0** | **1** | **3** | **32** | **1,94** | **1,25** | — | **TB 66,7%** (0,667) |

*\*Ghi chú minh bạch cho `L3`: `r2_L3_T.csv` (85 hộp) được xuất từ task CVAT vòng 1 chưa nhập các chỉnh sửa từ `r1_L3_K2.csv`, nên toàn bộ lỗi vòng 1 lặp lại ở đầu vào vòng 2 (`3,18 > 2,79` → tỷ lệ đạt mục tiêu tính 0 theo công thức rubric); toàn bộ lỗi này đã được lượt K1 (`ptt07042005`) và K2 (`letuananhcntt05-star`) xử lý dứt điểm trước khi khóa `r2_L3_K2.csv`.*

---

## 2. Bảng lỗi còn tồn sau K1 vòng 2 (`luot = 3`, `nguon_loi ∈ {T, PL}`) và lỗi gây thêm ở K1

| Người kiểm K1 (V2) | Phần việc kiểm K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng còn tồn sau K1 | Gây thêm (`nguon_loi = K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `nmduc2504` | L1 *(K2: `ptt07042005`)* | 0 | 0 | 2 | 0 | 1 | 1 | 1 | 0 | **5** | **12** *(xuất nhầm `r1_L1_K2` làm mất 12 hộp siết Đơn A)* |
| `letuananhcntt05-star` | L2 *(K2: `nmduc2504`)* | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | **0** |
| `ptt07042005` | L3 *(K2: `letuananhcntt05-star`)* | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | **1** (`s02f15 #29303` E6: khôi phục hộp PL trên lan can) |
| **Tổng vòng 2** | **3 phần việc** | **0** | **0** | **2** | **0** | **1** | **1** | **1** | **0** | **5** | **13** |

So với vòng 1 (**54 lỗi còn tồn sau K1**), tổng lỗi lọt qua K1 ở vòng 2 giảm **90,7%** (từ **54** xuống **5**); riêng `E1`, `E2`, `E4`, `E8` lọt qua K1 giảm từ **31** về **0**.

---

## 3. Đối chiếu Điểm yếu → Hành động → Kết quả vòng 2 theo từng thành viên

| Thành viên | Điểm yếu vòng 1 (có số) | Hành động vòng 2 đã áp dụng | Kết quả vòng 2 (trước → sau) | Đánh giá mục tiêu |
| --- | --- | --- | --- | --- |
| `letuananhcntt05-star` | 4 lỗi `E3` và 3 lỗi `E5` ở L1 (`9/73 = 1,23` lỗi/10 hộp); ở K1 L3 bỏ lọt 9 ca `E5`, 6 ca `E2` và gây thêm 1 ca `E1` (`#28666`). | Siết đáy/đỉnh ≤ 0,1 m cho các hộp ≤ 30 m ở L1, chạy `checks.py` trước chuyền; ở K1 L2 kiểm kỹ nóc Bus/van (`#28849`, `#28893`) và ở K2 L3 kiểm chứng `cam01` bắt hộp ma `#29303`. | Lỗi tác giả L1 giảm **76,4%**: từ **1,23** (`9/73`) xuống **0,29** (`2/70`, còn 1 `E5` + 1 `E7`, **0 lỗi E3**). Ở K1 L2: **0** lỗi tồn, **0** gây thêm. | **Đạt 100%** (`0,29 ≤ 0,50`) |
| `ptt07042005` | 12 lỗi `E5` (xóa nhầm hộp pre-label 27–303 điểm) và 2 lỗi `E4` van đỏ-trắng ở L2 (`14/83 = 1,69` lỗi/10 hộp). | Không xóa hộp pre-label ≥ 20 điểm khi chưa có bằng chứng camera (`R-AIDZ99-02`), phân lớp van theo `R-AIDZ99-05`, siết 20 hộp Đơn A và bổ sung 5 đối tượng sót, chạy cổng `checks.py` còn 0 cờ thật; ở K1 L3 sửa 74 lỗi tồn từ `r2_L3_T`. | Lỗi tác giả L2 giảm **82,8%**: từ **1,69** (`14/83`) xuống **0,29** (`3/102`, **0 lỗi E5**, còn 2 `E3` + 1 `E4` Ford Transit). Ở K1 L3: **0** lỗi tồn từ `T/PL` (giảm từ 25 → 0), 1 ca `K1` (`#29303`). | **Đạt 100%** (`0,29 ≤ 0,50`) |
| `nmduc2504` | 10 lỗi `E5`, 5 lỗi `E2`, 3 lỗi `E4` ở L3 (`24/86 = 2,79` lỗi/10 hộp); chưa ghi dòng audit ở vòng 1 và gây thêm 1 ca `K1` (`#28916`). | Đã hoàn thiện `checks.py` 9 luật dùng làm cổng QC vòng 2 và sửa lại bản cuối `r2_L2_K2.csv` (102 hộp, 5 cờ giả có đối chiếu camera trong `session.md`). Tuy nhiên đầu vòng 2 xuất nhầm task CVAT vòng 1 cho `r2_L3_T.csv` và `r2_L1_K1.csv` khiến lỗi cũ lặp lại. | Lỗi tác giả L3: **2,79** (`24/86`) → **3,18** (`27/85`). Ở K1 L1: lọt **5** lỗi và gây **12** ca đảo ngược siết Đơn A (đã được K2 khôi phục toàn bộ trong `r2_L1_K2.csv`). | **Đạt 0%** (cần chuẩn hóa bước nhập lại snapshot K2 mới nhất vào CVAT trước khi bắt đầu vòng mới) |

---

## 4. Hiệu quả cổng QC `checks.py` và 3 kết luận định lượng sau hai vòng

- **Đối chiếu `scripts/script_eval.py` (Vòng 1 → Vòng 2):**
  - Vòng 1: `60/99` khớp → recall **60,6%**, precision tối thiểu **60/125 = 48,0%**.
  - Vòng 2: `43/83` khớp (cộng 12 ca `E5` ngoài mẫu) → recall **51,8%**, precision tối thiểu **43/78 = 55,1%** (+7,1 điểm phần trăm); hai luật `R_CHE_KHUAT` (**24/24 = 100%**) và `R_SIZE` (**2/2 = 100%**) đạt precision tuyệt đối ở vòng 2.

### Ba kết luận có số liệu
1. **Cải thiện rõ rệt ở các lát áp dụng đúng quy trình v1:** Tỷ lệ lỗi tác giả trên 10 hộp của toàn nhóm giảm **35,6%** (từ **1,94** xuống **1,25**); riêng hai thành viên áp dụng đúng bản kế thừa vòng 1 + cổng QC `checks.py` (`letuananhcntt05-star` và `ptt07042005`) đều giảm **76,4%–82,8%** về cùng mức **0,29 lỗi/10 hộp** (đạt **100%** mục tiêu `≤ 0,50`, xóa hoàn toàn `E5` ở L2 từ **12 → 0** và `E3` ở L1 từ **4 → 0**).
2. **Dây chuyền K1 → K2 ngăn chặn thành công lỗi quy trình (versioning/export nhầm):** Số lỗi tồn từ `T/PL` sau K1 giảm **90,7%** (từ **54** xuống **5**). Đặc biệt, cơ chế kiểm chéo K2 + cổng QC `checks.py` đã phát hiện kịp thời **12 hộp bị đảo ngược Đơn A** ở `r2_L1_K1` (`nguon_loi=K1`), **1 hộp ma khôi phục nhầm** ở `r2_L3_K1` (`#29303`) và **1 lần xuất nhầm 84 hộp** ở `r2_L2_K2` (đã khắc phục trước khi khóa QC 5 ở commit `7f73672`, giữ đủ **267 hộp** sạch trên bộ `v1`).
3. **Cổng QC tự động mạnh về hình học/che khuất nhưng không thay thế kiểm ảnh camera:** `checks.py` bắt được **100%** các cờ `R_CHE_KHUAT` (`24/24`) và `75,0%` lỗi `E2` (`15/20`) ở vòng 2, nhưng toàn bộ **12 ca `E5`**, **2 ca `E6`** và **1 ca `E7`** (lệch tâm 10,7 m ở `s01f58 #28776`) đều nằm ngoài phạm vi script (`co_bi_script_co = khong`), khẳng định bắt buộc phải kết hợp script với bước quét 7 ảnh camera.
