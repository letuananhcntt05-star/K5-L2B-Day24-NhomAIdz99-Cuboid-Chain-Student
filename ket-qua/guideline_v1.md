# Guideline v1 · NhomAIdz99 · Day 24

Phạm vi: cuboid Shape từng frame, tâm hộp trong bán kính ngang **30 m** (đơn đổi yêu cầu A). 5 lớp cố định: Car, Truck, Bus, Cyclist, Pedestrian. Kiểm mỗi hộp ở 3 view (Top, Side, Front) và ảnh camera trước khi lưu. Quy ước khung: ego đi về −y; cam03 nhìn trước, cam09 nhìn sau, cam06/cam05 bên trái (+x), cam07/cam08 bên phải (−x).

| Rule ID | Chủ đề | Quy tắc và tiêu chí đo được | Mã lỗi khi vi phạm |
| --- | --- | --- | --- |
| R-AIDZ99-01 | Che khuất | `occluded=1` khi ≥ 20% thể tích hộp bị hộp gần hơn chặn theo tia LiDAR, khi chỉ có điểm ở nửa trên vật, hoặc khi camera thấy ≥ 20% thân bị che. Chỉ hạ cờ 1 → 0 khi camera thấy toàn thân. Vật bị che (kể cả sau bụi cây) vẫn vẽ đủ kích thước thật, đáy chạm mặt đường. | E8, E3 |
| R-AIDZ99-02 | Thưa điểm và xóa hộp | Tạo hộp khi có ≥ 5 điểm LiDAR, hoặc ≥ 3 điểm và thấy rõ vật trên camera. Hộp pre-label có ≥ 20 điểm và cụm dài ≥ 2 m chỉ được xóa khi camera cho thấy rõ không có vật; ghi tên camera vào `ghi_chu`. Camera bị che thì giữ hộp. | E6, E5 |
| R-AIDZ99-03 | Hướng đầu xe | Mũi tên yaw chỉ về đầu xe theo camera (đèn trước/kính chắn gió hoặc đèn hậu). Bắt buộc so với các hộp cùng làn (lệch ngang ≤ 1,5 m): hộp ngược đa số làn phải có bằng chứng camera, nếu không thì lật theo làn. Xe bám sau ego thấy đầu xe trên cam09 là đúng. Cạnh dài lệch ≤ 30° so với trục cụm điểm. | E1 (> 90° nặng, 30–90° chính) |
| R-AIDZ99-04 | Đáy và đỉnh | Đáy hộp cách mặt đường quanh hộp ≤ 0,1 m (lỗi khi > 0,3 m); đỉnh cách điểm cao nhất của vật ≤ 0,1 m. Đo cả hai đầu, chiều cao = đỉnh − đáy; không giữ chiều cao pre-label cho van, MPV, SUV. | E2, E3 |
| R-AIDZ99-05 | Ranh giới lớp | Car: dài ≤ 5,3 m và cao ≤ 2,1 m, gồm sedan, SUV, bán tải, MPV. Van chở người hoặc van chở hàng liền khối, dài ≤ 5,3 m và cao ≤ 2,4 m: Car. Xe tải nhỏ có thùng hàng tách khỏi cabin: Truck ở mọi chiều dài. Truck khi dài > 5,6 m hoặc cao > 2,4 m. Bus khi dài ≥ 9 m và có dãy cửa sổ hành khách. Hộp cao 2,1–2,4 m ghi loại xe vào `ghi_chu`. | E4 |
| R-AIDZ99-06 | Kích thước và tâm | Mỗi mặt hộp ôm sát cụm điểm, khe hở ≤ 0,1 m. Sai số kích thước so với vật ≤ 5% cho Car, Truck, Bus và ≤ 10% cho Pedestrian, Cyclist. Phần bị che lấy theo kích thước trung bình của lớp. Tâm lệch so với tâm vật ≤ 0,3 m. | E3, E7 |

Bảng mã lỗi E1–E8 giữ như v0. Cổng QC vòng 2: chạy `checks.py` trước khi chuyền. Cờ còn lại phải sửa hoặc ghi lý do vào nhật ký, ví dụ "vật sau bụi cây" hay "xe bám sau".

## Changelog v0 → v1

| Rule ID | Thay đổi | Mã đề xuất |
| --- | --- | --- |
| R-AIDZ99-02 | Thêm điều kiện bằng chứng camera trước khi xóa hộp pre-label ≥ 20 điểm | CR-01 |
| R-AIDZ99-04 | Đo đáy và đỉnh độc lập, bỏ "giữ chiều cao khi kéo hộp" | CR-02 |
| R-AIDZ99-03 | Bắt buộc so hướng với làn, thêm quy ước khung và camera | CR-03 |
| R-AIDZ99-05 | Tách van và xe tải nhỏ có thùng; nới trần van lên 2,4 m | CR-04 |
| R-AIDZ99-01 | Đo che khuất theo tia LiDAR, chỉ hạ cờ khi camera thấy toàn thân, vẽ đủ vật sau bụi cây | CR-05 |
| Phạm vi, R-AIDZ99-06 | 50 m → 30 m; sai số kích thước 15% → 5% (xe) và 10% (người, xe hai bánh) theo Đơn A | CR-06 |
