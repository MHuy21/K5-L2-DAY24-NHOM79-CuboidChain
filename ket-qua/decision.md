# Quyết định nghiệm thu lô · NHOM79 · Day 24

**Quyết định: Hold** · **Người ký:** B · **Ngày:** 2026-12-11

## 1. Phạm vi

- Bộ nhãn v1: `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv` (243 hộp, 18 frame), khóa tại commit `e07b6f2`.
- SHA256 bộ snapshot: `80f68e90c0c13c3579e2972066d4877b0252d5d9612c4bcfa2c7e111d0f9a190`.
- Guideline v1; seed lấy mẫu 79.

## 2. Mẫu cuboid

| Hạng mục | Số | Yêu cầu |
| --- | ---: | --- |
| Hộp đã kiểm | 60 | ≥ 60 |
| L1 (người kiểm C) / L2 (A) / L3 (B) | 20 / 20 / 20 | ≥ 10 mỗi phần |
| Truck + Bus | 5 | ≥ 1 |
| Hộp trong dải 30–50 m | 18 | có |
| **Hộp ở frame khó do coach chỉ định** | **0** | **≥ 6 (thiếu)** |
| Lỗi nặng / chính / nhẹ / chờ phân xử | 0 / 0 / 0 / 0 | |

Tỷ lệ lỗi chính trong mẫu: 0/60 = 0%, khoảng Wilson 95%: 0–6,0%.

## 3. Quét frame

| Frame | Phần | Người quét | Kết quả |
| --- | --- | --- | --- |
| s01f21 | L1 | C | không thấy vật thiếu trong 50 m |
| s02f41 | L2 | A | không thấy vật thiếu trong 50 m |
| s04f43 | L3 | B | không thấy vật thiếu trong 50 m |

Đã quét 3/3 frame trong danh sách; frame có E5 xác minh: 0/3.

## 4. Căn cứ

Áp quy tắc của phiếu QC 5 theo thứ tự:

1. Không có lỗi nặng hay E5 ≤ 30 m được xác minh, nên chưa phải Rework.
2. Hạn ngạch mẫu còn thiếu: 0 hộp ở frame khó, yêu cầu ≥ 6. Quyết định là **Hold**.

Coach không đưa danh sách frame khó, nên nhóm không lấy được hộp nào cho hạn ngạch này.

0/60 lỗi không chứng minh tỷ lệ lỗi thật dưới 5%, vì cận trên của khoảng tin cậy là 6,0%. Nhóm cũng chưa có gold để đối chiếu.

## 5. Việc cần làm để ra khỏi Hold

- Xin coach danh sách frame khó, rồi kiểm bổ sung ≥ 6 hộp ở các frame đó.
