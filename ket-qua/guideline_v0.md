# Guideline v0 · NhomAIdz99 · Day 24

Phạm vi: cuboid Shape từng frame, tâm hộp trong bán kính ngang 50 m. 5 lớp cố định: Car, Truck, Bus, Cyclist, Pedestrian. Kiểm mỗi hộp ở 3 view (Top, Side, Front) và ảnh camera trước khi lưu.

| Rule ID | Chủ đề | Quy tắc và tiêu chí đo được | Mã lỗi khi vi phạm |
| --- | --- | --- | --- |
| R-AIDZ99-01 | Che khuất | `occluded=1` khi ≥ 20% thân vật bị che trên camera hoặc mất điểm LiDAR ở mặt hướng cảm biến; < 15% thì `occluded=0`; 15–20% chọn `1` và ghi lý do vào `ghi_chu`. Vật bị che vẫn vẽ đủ kích thước thật, không co theo phần thấy được. | E8 (che khuất), E3 (co hộp) |
| R-AIDZ99-02 | Thưa điểm | Tạo hộp khi có ≥ 5 điểm LiDAR trong hộp, hoặc ≥ 3 điểm và thấy rõ vật trên camera. Ít hơn thì xóa hộp (hộp ma). Vật thưa điểm dùng kích thước trung bình của lớp (Car 4,5 × 1,8 × 1,6 m) và chỉ đặt tâm theo cụm điểm. | E6 (hộp ma), E5 (thiếu vật) |
| R-AIDZ99-03 | Hướng đầu xe | Mũi tên yaw chỉ về đầu xe, xác định bằng đèn trước/kính chắn gió hoặc đèn hậu trên camera. Không thấy đầu/đuôi thì theo hướng dòng xe cùng làn. Cạnh dài hộp lệch ≤ 30° so với trục dài cụm điểm. Cyclist theo hướng bánh trước, Pedestrian theo hướng mặt hoặc hướng bước. | E1 (> 90° nặng, 30–90° chính) |
| R-AIDZ99-04 | Đáy chạm đường | Ở view Side, đáy hộp cách hàng điểm mặt đường ≤ 0,3 m (mục tiêu ≤ 0,1 m). Chỉnh bằng cách kéo cả hộp lên/xuống, không kéo riêng cạnh đáy để giữ chiều cao. Đỉnh hộp cách điểm cao nhất của vật ≤ 0,1 m. | E2 |
| R-AIDZ99-05 | Ranh giới Car/Truck | Car khi dài ≤ 5,3 m và cao ≤ 2,1 m (gồm sedan, SUV, bán tải, van nhỏ). Truck khi dài > 5,6 m, hoặc cao > 2,4 m, hoặc thùng hàng tách khỏi cabin. Dài 5,3–5,6 m hoặc cao 2,1–2,4 m: quyết định theo camera và ghi `ghi_chu`. Bus khi dài ≥ 9 m và có dãy cửa sổ hành khách. | E4 |
| R-AIDZ99-06 | Kích thước và tâm | Mỗi mặt hộp ôm sát cụm điểm, khe hở ≤ 0,1 m. Kích thước nằm trong khoảng Bảng 4.3 ± 15% (Car 3,8–5,3 × 1,7–2,1 × 1,4–2,1 m; Cyclist 1,6–3,5 × 0,5–1,5 × 1,4–2,0 m; Pedestrian 0,3–0,9 × 0,3–0,9 × 0,9–1,95 m). Tâm lệch so với tâm cụm điểm ≤ 0,3 m. | E3, E7 |

## Bảng mã lỗi chốt (E1–E8, không thêm mã riêng)

| Mã | Lỗi | Mức |
| --- | --- | --- |
| E1 | Sai hướng: lệch > 90° (ngược đầu) / 30–90° | nặng / chính |
| E2 | Đáy lơ lửng hoặc chìm > 0,3 m | chính |
| E3 | Một chiều lệch > 15% so với vật hoặc ngoài khoảng Bảng 4.3 | chính |
| E4 | Sai lớp; Pedestrian ↔ Cyclist là nặng | nặng / chính |
| E5 | Thiếu hộp cho vật đủ điểm trong 50 m; ≤ 30 m là nặng | nặng / chính |
| E6 | Hộp ma (không có vật thật) | chính |
| E7 | Tâm lệch > 0,3 m so với cụm điểm | chính |
| E8 | Sai cờ `occluded` theo R-AIDZ99-01 | nhẹ |

Mỗi dòng nhật ký ghi Rule ID hoặc số đo làm bằng chứng trong `ghi_chu`, ví dụ "R-AIDZ99-04: đáy cao hơn mặt đường 0,45 m ở view Side". Ca mơ hồ ghi bằng chứng quan sát được và chuyển phân xử; chỉ đổi quy tắc qua `cr_form.csv` đã duyệt.
