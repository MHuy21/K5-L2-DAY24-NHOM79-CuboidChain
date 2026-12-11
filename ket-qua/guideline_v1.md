# Guideline v1 · NHÓM79 · Day 24

**Phiên bản:** v1 · **Ngày:** 2026-12-11 · **Nền:** v0 của B

Áp dụng cho cuboid 3D trên dữ liệu VF (5 sequence, LiDAR + camera).
Hệ trục: x trái, y sau, z lên; đầu xe = hướng −y.

## Mã lỗi

| Mã | Mô tả | Mức (`muc`) |
|----|-------|-------------|
| E1 | Sai hướng: lệch > 90° (ngược đầu) hoặc 30°–90° (lệch hướng) | > 90°: `nang`; 30°–90°: `chinh` |
| E2 | Đáy lơ lửng hoặc ngập đất (lệch > 0,30 m) | `chinh` |
| E3 | Kích thước lệch > 15% so với vật, hoặc ngoài dải ở R-N79-03 | `chinh` |
| E4 | Sai lớp (Car/Truck, Pedestrian/Cyclist, Bus/Truck) | Pedestrian ↔ Cyclist: `nang`; còn lại: `chinh` hoặc `nang` |
| E5 | Thiếu vật trong 50 m (đủ điểm hoặc rõ trên camera) | ≤ 30 m: `nang`; 30–50 m: `chinh` |
| E6 | Hộp ma (không có vật thật) hoặc hộp trùng | `chinh` |
| E7 | Lệch tâm so với cụm điểm (thường > 0,30 m) | `chinh` |
| E8 | Sai đánh dấu `occluded` | `nhe` |

## Quy tắc

### R-N79-01 · Hướng đầu
Vạch đỏ ngắn (`+X` của cuboid) phải chỉ về đầu xe (hướng di chuyển hoặc đầu xe khi đứng yên). Đối chiếu ảnh camera để phân biệt đầu và đuôi.
**Sai:** góc lệch so với hướng thực > 30° (> 90° là ngược đầu). Mã: **E1**.
Kiểm: góc nhìn Top trong CVAT → đối chiếu ảnh camera; sửa bằng cách kéo chấm xanh ở Top.

### R-N79-02 · Đáy chạm đường
Đáy hộp (z − h/2) lệch mặt đường ≤ 0,30 m.
**Sai:** đáy lơ lửng hoặc ngập đất > 0,30 m. Mã: **E2**.
Kiểm: góc nhìn Side; đáy hộp phải sát hàng điểm nền; hạ bằng cách kéo trong lòng hộp ở Side.

### R-N79-03 · Kích thước
Dài (l), rộng (w), cao (h) phải nằm trong dải chuẩn theo lớp (±15%).
**Sai:** bất kỳ chiều nào vượt dải × 0,85–× 1,15. Mã: **E3**.
Dải tham chiếu:

| Lớp | l (m) | w (m) | h (m) |
|-----|-------|-------|-------|
| Car | 3,8–5,3 | 1,7–2,1 | 1,4–2,1 |
| Truck | 2,0–16,0 | 1,5–2,6 | 0,8–4,1 |
| Bus | 10,0–18,5 | 2,5–3,1 | 3,0–3,5 |
| Cyclist | 1,6–3,5 | 0,5–1,5 | 1,4–2,0 |
| Pedestrian | 0,3–0,9 | 0,3–0,9 | 0,9–1,95 |

### R-N79-04 · Phân lớp Car / Truck
Hộp có l > 5,5 m không được nhãn Car (phải là Truck hoặc Bus — Car max là 5,3 m theo bảng Day 14).
Hộp nhãn Truck có l < 3,0 m và h < 1,5 m phải kiểm lại (có thể là Car). Mã: **E4**.
Trường hợp hay nhầm: **van chở hàng** → Truck (không phải Car); **bán tải** → Truck; **người dắt xe** → Pedestrian (không phải Cyclist); **rơ-moóc** → Truck riêng, vẽ cuboid tách khỏi đầu kéo.
Kiểm: đo l trong CVAT → đối chiếu ảnh camera; thay nhãn trong bảng Objects.

### R-N79-05 · Thưa điểm / che khuất
Hộp có < 5 điểm bên trong (tương đương < 15% thể tích có điểm) bắt buộc kiểm bằng mắt qua camera.
**Giữ** nếu vật rõ trong camera và hình dạng nhận ra được. **Xóa** nếu không có căn cứ suy luận. Hộp phải xóa vì không có vật: mã **E6**.
Phạm vi áp dụng: chỉ kiểm vật có tâm ≤ 50 m (cùng phạm vi script).

### R-N79-06 · Che khuất (`occluded`)
Bật `occluded` (phím `Q`) khi vật bị vật khác che một phần; cuboid vẫn bao trọn phần suy luận được. Chỉ thưa điểm do xa thì không bật.
**Sai:** bật hoặc tắt không đúng. Mã: **E8**.
Kiểm: đối chiếu ảnh camera; xem cờ occluded trong bảng Objects.

## Thứ tự kiểm mỗi lượt (15 phút / 6 frame)

1. Vật thiếu gần xe — E5
2. Hộp ngược đầu — E1 (xem camera)
3. Đáy hộp — E2 (xem Side)
4. Kích thước — E3
5. Lớp Car / Truck — E4

## Changelog v0 → v1

Chưa có đề xuất nào được coach duyệt, nên **không quy tắc nào đổi** và `checks.py` giữ nguyên ngưỡng v0. Vòng 2 làm theo đúng các quy tắc trên. Khi coach duyệt, chỉ dòng `da_duyet` mới được đưa vào quy tắc và ghi mã `ĐX-xx` ở đây.

Ba đề xuất trong `cr_form.csv` đang `cho_duyet`:

| Mã | Quy tắc | Nội dung | Trạng thái |
| --- | --- | --- | --- |
| ĐX-01 | R-N79-02 | Xem đáy ở view Side trước khi lưu | cho_duyet, chưa áp dụng |
| ĐX-02 | R-N79-05 | Đối chiếu camera khi kiểm frame và trước khi xóa hộp | cho_duyet, chưa áp dụng |
| ĐX-03 | R-N79-04 | Xác nhận lại lớp khi Car dài dưới 3,0 m | cho_duyet, chưa áp dụng |

Cổng QC vòng 2: chạy `checks.py` sau mỗi lượt; mỗi cờ được sửa hoặc ghi lý do giữ trước khi chuyền.
