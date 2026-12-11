# QC5 · vị trí 60 hộp trong mẫu

Nạp `r2_L<n>_K2.csv` lên CVAT rồi tìm hộp theo vị trí (số hộp trên task mới khác `box_id`).
Trước là phía đầu xe ta. Khoảng cách tính bằng mét.

Điền `qc5.csv`: `dung_sai` = dung hoặc sai; sai thì ghi `ma_loi`, `muc`, `rule_id`; `ambiguous_pending` = no hoặc yes.
Quét frame: tìm vật thiếu trong 50 m, điền `qc5-frames.csv`.

## L1 · người kiểm C (tác giả A) · quét frame s01f21

| qc_id | frame | lớp | vị trí | dài × rộng × cao |
| --- | --- | --- | --- | --- |
| Q001 | s01f21 | Car | 27 m (trước 26, trái 7) | 4.77 × 1.88 × 1.64 |
| Q002 | s01f21 | Car | 39 m (trước 39, trái 3) | 3.87 × 1.71 × 1.51 |
| Q003 | s01f53 | Car | 16 m (trước 16, trái 3) | 4.26 × 1.77 × 1.47 |
| Q004 | s01f53 | Car | 47 m (sau 47, trái 2) | 4.72 × 1.95 × 1.52 |
| Q005 | s01f53 | Cyclist | 36 m (trước 35, phải 8) | 1.86 × 0.75 × 1.78 |
| Q006 | s01f53 | Cyclist | 32 m (trước 31, phải 10) | 1.84 × 0.87 × 1.65 |
| Q007 | s01f53 | Cyclist | 10 m (trước 3, phải 10) | 1.73 × 0.60 × 1.52 |
| Q008 | s02f16 | Car | 20 m (sau 20, trái 4) | 4.41 × 1.74 × 1.46 |
| Q009 | s02f16 | Car | 12 m (trước 12, phải 0) | 4.44 × 1.86 × 1.55 |
| Q010 | s02f16 | Car | 34 m (sau 34, trái 4) | 3.70 × 1.66 × 1.66 |
| Q011 | s03f01 | Car | 8 m (trước 8, phải 0) | 4.26 × 1.77 × 1.57 |
| Q012 | s03f01 | Car | 29 m (sau 28, phải 6) | 3.65 × 1.67 × 1.44 |
| Q013 | s03f01 | Truck | 22 m (sau 21, trái 3) | 6.63 × 2.28 × 2.25 |
| Q014 | s04f22 | Car | 27 m (sau 0, phải 27) | 3.82 × 1.88 × 1.40 |
| Q015 | s04f22 | Car | 14 m (sau 7, trái 13) | 4.20 × 1.75 × 1.56 |
| Q016 | s04f22 | Car | 13 m (sau 12, phải 6) | 4.62 × 1.79 × 1.42 |
| Q017 | s04f22 | Car | 21 m (sau 21, trái 3) | 3.84 × 1.59 × 1.46 |
| Q018 | s05f28 | Car | 8 m (trước 3, phải 7) | 4.27 × 1.67 × 1.41 |
| Q019 | s05f28 | Car | 22 m (sau 18, trái 12) | 4.33 × 1.84 × 1.74 |
| Q020 | s05f28 | Car | 30 m (sau 26, trái 15) | 4.02 × 1.72 × 1.51 |

## L2 · người kiểm A (tác giả B) · quét frame s02f41

| qc_id | frame | lớp | vị trí | dài × rộng × cao |
| --- | --- | --- | --- | --- |
| Q021 | s01f27 | Car | 12 m (sau 3, trái 11) | 4.62 × 1.74 × 1.51 |
| Q022 | s01f27 | Car | 13 m (trước 7, trái 11) | 5.07 × 1.83 × 1.42 |
| Q023 | s01f27 | Car | 21 m (sau 19, phải 7) | 5.24 × 1.94 × 1.43 |
| Q024 | s01f27 | Car | 17 m (sau 7, trái 15) | 4.23 × 1.68 × 1.37 |
| Q025 | s01f27 | Car | 37 m (sau 37, trái 0) | 4.40 × 1.85 × 1.60 |
| Q026 | s01f27 | Car | 34 m (sau 23, trái 25) | 4.34 × 1.98 × 1.42 |
| Q027 | s01f27 | Car | 31 m (sau 30, phải 8) | 4.06 × 1.75 × 1.53 |
| Q028 | s02f09 | Car | 33 m (sau 3, phải 32) | 4.46 × 1.73 × 1.54 |
| Q029 | s02f09 | Car | 22 m (sau 22, phải 1) | 4.22 × 1.93 × 1.47 |
| Q030 | s02f09 | Car | 20 m (trước 20, trái 4) | 3.96 × 1.72 × 1.78 |
| Q031 | s02f09 | Cyclist | 12 m (sau 7, phải 9) | 1.87 × 0.70 × 1.57 |
| Q032 | s02f09 | Car | 47 m (sau 33, phải 34) | 3.96 × 1.62 × 1.51 |
| Q033 | s02f09 | Bus | 11 m (sau 0, trái 11) | 12.58 × 3.12 × 3.39 |
| Q034 | s02f41 | Cyclist | 33 m (sau 26, trái 20) | 1.96 × 0.58 × 1.75 |
| Q035 | s03f23 | Car | 23 m (trước 23, trái 1) | 4.17 × 1.90 × 1.60 |
| Q036 | s03f23 | Car | 33 m (sau 26, phải 20) | 4.80 × 1.87 × 1.75 |
| Q037 | s04f00 | Car | 27 m (trước 22, trái 16) | 4.44 × 1.87 × 1.43 |
| Q038 | s04f00 | Car | 24 m (trước 24, phải 3) | 4.37 × 1.79 × 1.55 |
| Q039 | s04f00 | Car | 14 m (trước 14, phải 1) | 4.50 × 1.94 × 1.56 |
| Q040 | s05f00 | Car | 19 m (trước 14, trái 12) | 4.71 × 1.80 × 1.34 |

## L3 · người kiểm B (tác giả C) · quét frame s04f43

| qc_id | frame | lớp | vị trí | dài × rộng × cao |
| --- | --- | --- | --- | --- |
| Q041 | s01f08 | Car | 21 m (trước 21, trái 2) | 4.51 × 1.76 × 1.47 |
| Q042 | s01f08 | Car | 4 m (trước 2, trái 3) | 4.42 × 1.79 × 1.44 |
| Q043 | s01f08 | Car | 18 m (sau 4, trái 18) | 4.14 × 1.67 × 1.45 |
| Q044 | s01f08 | Car | 35 m (sau 31, trái 15) | 4.32 × 1.92 × 1.95 |
| Q045 | s01f08 | Car | 29 m (trước 25, trái 14) | 4.82 × 2.37 × 1.93 |
| Q046 | s02f03 | Car | 8 m (trước 7, trái 3) | 4.39 × 1.79 × 1.39 |
| Q047 | s02f03 | Car | 29 m (trước 29, phải 1) | 3.56 × 1.70 × 1.51 |
| Q048 | s02f03 | Car | 50 m (trước 46, trái 20) | 4.46 × 1.88 × 1.54 |
| Q049 | s02f03 | Bus | 7 m (sau 6, trái 3) | 12.52 × 3.41 × 3.25 |
| Q050 | s03f47 | Car | 15 m (trước 15, phải 3) | 4.03 × 1.81 × 1.50 |
| Q051 | s03f47 | Cyclist | 10 m (trước 7, phải 7) | 1.69 × 0.83 × 1.38 |
| Q052 | s03f47 | Car | 39 m (trước 1, trái 39) | 3.92 × 1.73 × 1.51 |
| Q053 | s03f57 | Car | 22 m (trước 22, phải 3) | 3.67 × 1.56 × 1.48 |
| Q054 | s03f57 | Bus | 26 m (sau 26, trái 3) | 13.01 × 3.22 × 3.62 |
| Q055 | s04f43 | Car | 6 m (trước 1, phải 6) | 4.45 × 1.84 × 1.47 |
| Q056 | s04f43 | Car | 37 m (sau 37, phải 3) | 4.63 × 1.95 × 2.02 |
| Q057 | s05f17 | Car | 33 m (trước 33, phải 2) | 3.98 × 1.81 × 1.58 |
| Q058 | s05f17 | Car | 19 m (trước 10, phải 16) | 4.54 × 2.15 × 1.78 |
| Q059 | s05f17 | Car | 20 m (sau 19, trái 5) | 4.89 × 2.30 × 2.26 |
| Q060 | s05f17 | Truck | 42 m (sau 42, phải 3) | 10.42 × 2.85 × 3.72 |
