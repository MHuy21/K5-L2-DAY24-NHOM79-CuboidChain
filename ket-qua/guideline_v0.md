# Guideline v0 · NHOM79 · Day 24

Lớp: **Car, Truck, Bus, Cyclist, Pedestrian**. Phạm vi: tâm hộp ≤ 50 m theo mặt ngang. Mỗi vật một cuboid **Shape**.

## Quy tắc

| Rule ID | Khi | Thì (tiêu chí đo được) |
| --- | --- | --- |
| R-N79-01 · Che khuất | Vật bị vật khác che một phần | Bật `occluded` (phím `Q`); hộp vẫn bao trọn phần suy luận được. Không bị che thì tắt. |
| R-N79-02 · Thưa điểm | Thấy ≥ 15–20% thể tích hộp, hoặc ảnh camera đủ rõ để nhận hình dạng | Vẽ hộp. Không đủ cơ sở thì bỏ qua và ghi ca chờ. Hộp có < 5 điểm phải mở ảnh camera trước khi giữ. |
| R-N79-03 · Hướng đầu | Mọi hộp | Vạch `+X` chỉ về đầu xe (hướng đi; xe đứng yên thì theo đầu xe thấy trên camera). Lệch ≤ 30°. Người đi bộ theo hướng đi hoặc hướng mặt. |
| R-N79-04 · Đáy | Mọi hộp | Đáy cách mặt đường quanh hộp ≤ 0,20 m, kiểm ở view Side. Sửa bằng cách dời cả hộp nếu chiều cao đã đúng. |
| R-N79-05 · Car/Truck | Bán tải, van | Bán tải và van chở hàng là **Truck**; van, minivan, SUV chở người là **Car**. Rơ-moóc là hộp Truck riêng. |
| R-N79-06 · Hai bánh | Người và xe hai bánh | Đang ngồi lái: **một** hộp **Cyclist** gồm người và xe. Dắt xe: **Pedestrian**. Xe dựng không người: không vẽ. |
| R-N79-07 · Kích thước | Mọi hộp | Mỗi chiều lệch ≤ 15% so với vật (đo ở Top, Side, Front), đối chiếu bảng 4.3 của Day 13. |

## Mã lỗi

| Mã | Lỗi | Ngưỡng | Mức (`muc`) |
| --- | --- | --- | --- |
| E1 | Sai hướng | > 90°: ngược đầu · 30–90°: lệch hướng | `nang` · `chinh` |
| E2 | Sai đáy | Lơ lửng hoặc chìm > 0,3 m | `chinh` |
| E3 | Sai kích thước | Một chiều lệch > 15% hoặc ngoài bảng 4.3 | `chinh` |
| E4 | Sai lớp | Pedestrian ↔ Cyclist là `nang` | `nang` / `chinh` |
| E5 | Thiếu vật | ≤ 30 m: `nang` · 30–50 m: `chinh` | `nang` / `chinh` |
| E6 | Hộp ma hoặc hộp trùng | Không có vật thật | `chinh` |
| E7 | Lệch tâm | Tâm lệch > 0,3 m so với cụm điểm | `chinh` |
| E8 | Sai `occluded` | Trái R-N79-01 | `nhe` |

## Cách kiểm và ghi

- Thứ tự mỗi frame: vật thiếu gần xe → ngược đầu → đáy → kích thước → lớp.
- Lượt K1, K2: **ghi nhật ký trước khi sửa**, kèm bằng chứng quan sát được và Rule ID.
- Đổi quy tắc chỉ qua `cr_form.csv` đã được duyệt.
