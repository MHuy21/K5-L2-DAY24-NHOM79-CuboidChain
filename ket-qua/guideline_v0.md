# Guideline v0 · NHÓM79 · Day 24

**Phiên bản:** v0 · **Ngày:** 2026-12-10 · **Tác giả:** B (Quân)

Áp dụng cho cuboid 3D trên dữ liệu VF (5 sequence, LiDAR + camera).
Hệ trục: x trái, y sau, z lên; đầu xe = hướng −y.

## Mã lỗi

| Mã | Mô tả |
|----|-------|
| E1 | Hướng đầu ngược (góc lệch > 90°) |
| E2 | Đáy lơ lửng hoặc ngập đất (lệch > 0,30 m) |
| E3 | Kích thước ngoài dải cho phép |
| E4 | Sai lớp (Car/Truck nhầm) |
| E5 | Thiếu vật (không có hộp dù vật rõ trong camera) |
| E6 | Thưa điểm / che khuất nặng (< 5 điểm bên trong) |
| E7 | Hộp lệch tâm hoặc chồng lấp hộp khác |
| E8 | Khác (ghi rõ trong ghi_chu) |

## Quy tắc

### R-N79-01 · Hướng đầu
Vạch đỏ ngắn (`+X` của cuboid) phải chỉ về đầu xe (hướng di chuyển hoặc đầu xe khi đứng yên). Đối chiếu ảnh camera để phân biệt đầu và đuôi.
**Sai:** góc lệch so với hướng thực > 90°. Mã: **E1**.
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
**Giữ** nếu vật rõ trong camera và hình dạng nhận ra được. **Xóa** nếu không có căn cứ suy luận. Mã: **E6**.
Phạm vi áp dụng: chỉ kiểm vật có tâm ≤ 50 m (cùng phạm vi script).

## Thứ tự kiểm mỗi lượt (15 phút / 6 frame)

1. Vật thiếu gần xe — E5
2. Hộp ngược đầu — E1 (xem camera)
3. Đáy hộp — E2 (xem Side)
4. Kích thước — E3
5. Lớp Car / Truck — E4
