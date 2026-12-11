# Session · Day 24

- Mã nhóm: NhomAIdz99
- Lớp: K5-L2B
- SEED: không dùng
- Nguồn danh sách frame: 18 frame chọn từ mã số sinh viên của 3 thành viên, 6 frame mỗi người, cố định theo SHA-256 của mã (1 frame mỗi sequence 01–05 và 1 frame thêm, bỏ frame thưa điểm, không trùng giữa các thành viên).
- SHA256 danh sách frame (`local/frames.txt`): `c70e56bed87bcbc6f0644870c9f27823de7df35a0f3355c91f9b63fdf3fe39b4`

## Thành viên và vai phụ trách

| STT | Thành viên | Vai phụ trách |
| ---: | --- | --- |
| 1 | letuananhcntt05-star | Guideline owner, điều phối, trình bày |
| 2 | ptt07042005 | Audit lead, QA lead |
| 3 | nmduc2504 | Script lead, báo cáo Gold |

## Lịch vòng 1 (`schedule.csv`)

| Phần việc | Frame | T | K1 | K2 |
| --- | --- | --- | --- | --- |
| L1 | s01f58 s02f32 s03f46 s04f16 s04f32 s05f28 | letuananhcntt05-star | ptt07042005 | nmduc2504 |
| L2 | s01f23 s02f18 s03f09 s04f21 s04f45 s05f18 | ptt07042005 | nmduc2504 | letuananhcntt05-star |
| L3 | s01f11 s01f54 s02f15 s03f05 s04f02 s05f42 | nmduc2504 | letuananhcntt05-star | ptt07042005 |

## Lịch vòng 2 (`schedule_r2.csv`) · giữ tác giả và frame, đổi K1/K2

| Phần việc | T | K1 | K2 |
| --- | --- | --- | --- |
| L1 | letuananhcntt05-star | nmduc2504 | ptt07042005 |
| L2 | ptt07042005 | letuananhcntt05-star | nmduc2504 |
| L3 | nmduc2504 | ptt07042005 | letuananhcntt05-star |

## Task CVAT

| Phần việc | Máy tác giả | Task ID |
| --- | --- | --- |
| L1 | letuananhcntt05-star | 22 (`D14-DAY24-NHOMAIDZ99-L1-A`), pre-label 108 cuboid |
| L2 | ptt07042005 | 24 (`D14-DAY24-NHOMAIDZ99-L2-A`), pre-label 99 cuboid |
| L3 | nmduc2504 | 13 (`D14-DAY24-NHOMAIDZ99-L3-A`), pre-label 94 cuboid |

## Chỉ số cá nhân chốt trước vòng 2

Định nghĩa chung: số lỗi `nguon_loi = T` trên phần việc mình làm tác giả, chia cho số hộp trong snapshot tác giả, tính trên 10 hộp. Nguồn: `audit_log_r1.csv` / `audit_log_r2.csv`.

| Thành viên | Chỉ số | Vòng 1 | Mục tiêu vòng 2 |
| --- | --- | ---: | ---: |
| letuananhcntt05-star | Lỗi tác giả L1 / 10 hộp | 9 / 73 hộp = 1,23 | ≤ 0,50 |
| ptt07042005 | Lỗi tác giả L2 / 10 hộp | 14 / 83 hộp = 1,69 | ≤ 0,50 |
| nmduc2504 | Lỗi tác giả L3 / 10 hộp | 24 / 86 hộp = 2,79 | ≤ 1,00 (đề xuất Audit lead) |

Vòng 1 của `letuananhcntt05-star` tính theo nhật ký K1 (E3 4, E5 3, E6 1, E8 1); của `ptt07042005` tính theo nhật ký K2 của L2 (E4 2, E5 12); của `nmduc2504` tính đủ K1 + K2 của L3 (E1 1, E2 5, E3 2, E4 3, E5 10, E8 3). Nếu `nmduc2504` bổ sung dòng nhật ký L1 K2 hoặc L2 K1 thì cập nhật lại số vòng 1 trước khi chốt vòng 2.

## Cổng QC vòng 2 · cờ `checks.py` còn lại sau lượt của letuananhcntt05-star

| Snapshot | Hộp | Luật | Lý do giữ nguyên |
| --- | --- | --- | --- |
| r2_L2_K1 | 28862, 28866 | R_NGUOC_DAU | Hướng khớp xe cùng làn (lệch ngang ≤ 1,5 m); luật gộp hai làn ngược chiều cạnh nhau |
| r2_L2_K1 | 28878 | R_LOP | Xe tải nhỏ có thùng hàng tách cabin (cam03), là Truck theo R-AIDZ99-05 |
| r2_L2_K1 | 28891, 28914 | R_DAY | Xe sau bụi cây, mặt đường đo nhầm lên ngọn cây |
| r2_L2_K2 | 28862, 28866, 28878, 28891, 28914 | R_NGUOC_DAU, R_LOP, R_DAY | `nmduc2504` đối chiếu lại 7 ảnh camera & BEV của 102 cuboid trong `r2_L2_K1`: cả 5 cờ đều là cờ giả (`28862/28866` đi cùng chiều `-y` làn ego, `28878` tải thùng tách cabin trên cam03, `28891` bị xe Mazda che tia tầng thấp, `28914` sau bụi cây) |
| r2_L3_K2 | 28680, 28681, 28684 | R_DAY | Xe sau bụi cây giữa đường (cam06) |
| r2_L3_K2 | 28702 | R_DAY | Người đi xe máy sau bụi cây, cách 32,9 m (ngoài 30 m) |
| r2_L3_K2 | 28705, 28710, 28712 | R_NGUOC_DAU | Hướng khớp xe cùng làn; 28710 thấy đèn pha trên cam03, đi +y như 28708, 28711 |
| r2_L3_K2 | 28725, 29306 | R_LOP | Xe tải nhỏ có thùng tách cabin (cam03, cam08), là Truck theo R-AIDZ99-05 |
| r2_L3_K2 | 28737, 28741 | R_DAY | Xe ở dốc vào cây xăng, mặt đường quanh hộp thấp hơn chỗ bánh xe |
