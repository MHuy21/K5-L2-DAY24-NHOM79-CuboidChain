# Quyết định nghiệm thu lô · NHOM79 · Day 24

**Người ký:** B (Quân) · **Ngày:** 2026-12-11

## 1. Bộ nhãn được nghiệm thu

Bản nhãn v1 là tập `r2_L<n>_K2.csv` của cả ba phần việc, đã khóa tại commit:

| Snapshot | Commit khóa |
| --- | --- |
| `r2_L1_K2.csv` | `bb1180d` |
| `r2_L2_K2.csv` | `e07b6f2` |
| `r2_L3_K2.csv` | `b79902c` |

## 2. Lấy mẫu QC 5

Mẫu lấy từ ba bản K2 trên theo hạn ngạch ~20 hộp/phần, seed 79.

| Hạng mục | Số |
| --- | ---: |
| Tổng hộp trong mẫu | 60 |
| L1 (người kiểm C) | 20 |
| L2 (người kiểm A) | 20 |
| L3 (người kiểm B) | 20 |
| Truck + Bus | 5 |
| Hộp trong dải 30–50 m | 18 |
| Frame quét (tìm vật thiếu) | 3 (s01f21, s02f41, s04f43) |

Thành phần lớp: Car 49, Cyclist 6, Bus 3, Truck 2.

## 3. Kết quả kiểm

Dữ liệu từ `qc5.csv`. Cả ba phần đã kiểm đủ 60 hộp.

| Phần | Người kiểm | Đã kiểm | Lỗi |
| --- | --- | ---: | ---: |
| L1 | C | 20 | 0 |
| L2 | A | 20 | 0 |
| L3 | B | 20 | 0 |
| **Tổng** | | **60** | **0** |

### Khoảng Wilson 95% (n = 60, lỗi = 0)

- p = 0/60 = 0,000
- Khoảng Wilson 95%: **[0,000; 0,060]**
- Ngưỡng AQL: 10% (p_lỗi < 0,10)

Cận trên 0,060 < 0,10 → lô đạt ngưỡng chấp nhận.

## 4. Quyết định

**Release** — 60/60 hộp không lỗi, CI = [0,000; 0,060] nằm hoàn toàn dưới AQL 10%.
