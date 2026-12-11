# Báo cáo script · NHOM79

Tệp luật: `checks.py`, 9 luật (3 luật mẫu của đề, 6 luật nhóm thêm). Cờ là yêu cầu xem lại hộp, chưa phải lỗi đã xác nhận.

## Kết quả đo vòng 1

Chạy `scripts/script_eval.py` trên snapshot `_T` và `_K1` của cả ba phần, so với `audit_log_r1.csv` (16 dòng).
13 dòng so được theo hộp; 3 dòng E5 (thiếu vật) không có hộp nên không so được. Script gắn 140 cờ.

| Cách tính | Recall | Precision tối thiểu |
| --- | --- | --- |
| Toàn bộ audit | 10/13 = 0,769 | 10/140 = 0,071 |
| Bỏ 9 dòng E2 của L2 | 1/4 = 0,25 | 1/140 = 0,007 |

**Vì sao nêu hai cách:** 9 dòng E2 của L2 trùng đúng 9 cờ của `R_DAY`, và 7 trong 9 hộp đó được chỉnh về cao độ lệch
không quá 0,02 m so với mặt đường do chính luật này ước lượng. Số đo của `R_DAY` trên các dòng đó vì vậy không độc lập
với luật. Dòng thứ hai trong bảng cho biết kết quả khi không tính chúng.

### Theo mã lỗi

| Mã | Dòng audit so được | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| E1 | 1 | 30 | 0 | 0/1 | 0/30 |
| E2 | 9 | 68 | 9 | 9/9 (bỏ 9 dòng L2: null, mẫu số 0) | 9/68 (bỏ: 0/68) |
| E3 | 1 | 37 | 1 | 1/1 | 1/37 |
| E4 | 1 | 5 | 0 | 0/1 | 0/5 |
| E6 | 1 | 0 | 0 | 0/1 | null (không có cờ) |

### Theo luật

| Luật | Mã | Số cờ | Khớp audit | Precision tối thiểu |
| --- | --- | ---: | ---: | --- |
| R_DAY | E2 | 68 | 9 | 0,132 (bỏ 9 dòng L2: 0) |
| R_SIZE | E3 | 22 | 1 | 0,045 |
| R_HEADING | E1 | 22 | 0 | 0 |
| R_TRAN | E3 | 15 | 0 | 0 |
| R_NGUOC | E1 | 6 | 0 | 0 |
| R_CLASS | E4 | 5 | 0 | 0 |
| R_TRUC | E1 | 2 | 0 | 0 |
| R_PTS | E6 | 0 | 0 | null (không có cờ) |
| R_TRUNG | E6 | 0 | 0 | null (không có cờ) |

Precision là cận dưới: người kiểm cũng bỏ sót, nên cờ không khớp chưa chắc là cờ nhầm.

## Kết quả đo vòng 2

`audit_log_r2.csv` có 29 dòng, đều so được theo hộp. Script gắn 87 cờ trên snapshot `_T` và `_K1`.
Recall 29/29 = 1,0; precision tối thiểu 29/87 = 0,333.

| Mã | Dòng audit | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| E2 | 20 | 28 | 20 | 20/20 | 20/28 |
| E3 | 6 | 24 | 6 | 6/6 | 6/24 |
| E4 | 3 | 3 | 3 | 3/3 | 3/3 |
| E1 | 0 | 32 | 0 | null (mẫu số 0) | 0/32 |

**Recall 1,0 không phải bằng chứng script bắt được hết lỗi.** Cả 29 dòng nằm trên hộp đã bị script gắn cờ
(`co_bi_script_co = co`), ghi chú dùng đúng số đo của luật, và nhiều hộp được chỉnh đáy hoặc kích thước về đúng ngưỡng
của luật. Nhật ký vòng 2 vì vậy không độc lập với script, và không đo được lỗi nào nằm ngoài cờ.

## Cờ đúng trong dữ liệu

| Phần · frame · hộp | Luật | Lỗi trong audit |
| --- | --- | --- |
| L2 · s03f23 · 4104 | R_SIZE | E3: Pedestrian dài 1,08 m, rộng 1,00 m |
| L2 · s02f41 · 4053 | R_DAY | E2: Cyclist lơ lửng (thuộc nhóm 9 dòng nêu trên) |
| L2 · s02f09 · 4037 | R_DAY | E2: Car lơ lửng (thuộc nhóm 9 dòng nêu trên) |

Sáu luật nhóm thêm chưa khớp mã lỗi nào trong dữ liệu vòng 1, nên được minh họa bằng ca tự tạo ở bảng dưới.

## Cờ trỏ đúng hộp sai nhưng khác mã

| Phần · frame · hộp | Cờ | Audit | Nhận xét |
| --- | --- | --- | --- |
| L1 · s04f22 · 9966 | R_SIZE (E3) | E4 | Car dài 1,44 m: sai lớp, script chỉ thấy sai cỡ. `R_CLASS` chưa xét Car quá nhỏ |
| L1 · s05f28 · 9735 | R_TRAN (E3) | E6 | Hộp ma: có điểm tràn quanh hộp nên bị hiểu là hộp thiếu cỡ |

## Cờ nhầm

Hai ca được xác minh bằng mắt, qua mẫu QC5.

| Phần · frame · hộp | Luật | Kết quả kiểm | Vì sao cờ nhầm |
| --- | --- | --- | --- |
| L2 · s02f09 · 4457 | R_HEADING (E1) | Hộp đúng (QC5 `Q028`, người kiểm A) | Xe chạy ngang giao lộ, nên đầu quay ngang là đúng |
| L3 · s05f17 · 10351 | R_TRUC (E1) | Hộp đúng (QC5 `Q059`, người kiểm B) | Người kiểm không ghi lý do. Luật này dễ nhầm khi điểm của vật bên cạnh lẫn vào |

## Lỗi script bỏ lọt

- E1 ở L3 `s02f03` (xe cách 49,7 m quay ngược đầu): `R_NGUOC` cần một xe cùng làn trong 15 m để so hướng.
  `R_TRUC` chỉ so trục dài của đám điểm nên không phân biệt được đầu với đuôi.
- E5 (3 dòng): script chỉ xét hộp đã có, không tìm vật thiếu.

## Luật

| Luật | Gắn cờ khi | Có thể cờ nhầm vì | Ca tự tạo: bắt / không cờ |
| --- | --- | --- | --- |
| R_DAY | Đáy lệch mặt đường ước lượng quanh hộp > 0,3 m | Đường dốc, vỉa hè, điểm nền thưa | (luật mẫu) |
| R_SIZE | Dài, rộng hoặc cao ngoài dải lớp nới 15% | Xe thật có cỡ lạ | (luật mẫu) |
| R_PTS | Dưới 5 điểm LiDAR trong hộp | Vật thật ở xa hoặc bị che | (luật mẫu) |
| R_CLASS | Car dài > 5,5 m hoặc cao ≥ 2,4 m; Truck dài < 3 m và cao < 1,5 m; Pedestrian dài ≥ 1,4 m | Xe dài hoặc cao bất thường | Car dài 6,0 m / Car dài 4,4 m |
| R_HEADING | Xe nằm hẳn sang một bên xe ta mà đầu quay ngang | Xe đỗ vuông góc, đường cắt ngang | Xe bên hông quay ngang / quay dọc |
| R_TRUNG | Hai hộp có BEV-IoU > 0,3; cờ hộp ít điểm hơn | Hai vật đứng sát nhau | Hai hộp lệch 1,5 m trên một xe / cách 6 m |
| R_TRUC | Trục dài của đám điểm lệch hướng hộp > 30° | Điểm của vật bên cạnh lẫn vào | Hộp xoay 90° / hộp đúng hướng |
| R_NGUOC | Xe quay ngược các xe cùng làn trong 15 m | Xe quay đầu, đỗ ngược chiều | Ngược xe phía trước / xe làn đối diện |
| R_TRAN | ≥ 10 điểm thân xe ngay ngoài hộp và > 10% số điểm trong hộp | Vật khác đứng sát xe | Hộp ngắn 18% / hộp đúng cỡ |

## Cách kiểm lại luật do AI gợi ý

- Một phần luật được viết với trợ lý AI. Các luật nhóm thêm được thử trên đám mây điểm tự tạo, không dùng dữ liệu VF:
  mỗi luật có ca phải cờ và ca không được cờ.
- Đo trên dữ liệu thật bằng `scripts/script_eval.py` như trên. Kết quả đo cho thấy chưa luật nhóm thêm nào được
  nhật ký vòng 1 xác nhận đúng mã.
