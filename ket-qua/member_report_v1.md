# Báo cáo điểm yếu v1 · Nhóm NHOM79

Nguồn: `audit_log_r2.csv` (29 dòng; 21 dòng ở lượt kiểm 1 của `L1` và 8 dòng ở lượt kiểm 2 của `L2`; `L3` có 0 dòng lỗi). Số liệu tổng hợp từ `ket-qua/audit_report_r2.json` và đối chiếu với `ket-qua/member_report_v0.md`.

## Bảng 1 · Mã lỗi × tác giả (Vòng 2, `nguon_loi = T`)

| Tác giả | Phần | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng | Số hộp `_T` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | L1 | 0 | 2 | 6 | 3 | 0 | 0 | 0 | 0 | 11 | 102 |
| B | L2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 79 |
| C | L3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 62 |

Ngoài bảng còn 17 lỗi E2 có `nguon_loi = PL` (10 ở `L1`, 7 ở `L2`): hộp giữ nguyên như pre-label `r0` nên không tính là lỗi do tác giả tạo ra.

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm 1 (K1 bỏ, K2 mới bắt — Vòng 2)

| Người kiểm 1 (Vòng 2) | Phần kiểm 1 | E2 | Tổng bỏ lọt | Gây thêm | Số hộp đã kiểm 1 |
| --- | --- | ---: | ---: | ---: | ---: |
| A | L2 (đổi từ L3) | 8 | 8 | 0 | 79 |
| B | L3 (đổi từ L1) | 0 | 0 | 0 | 62 |
| C | L1 (đổi từ L2) | 0 | 0 | 0 | 102 |

## Đánh giá cải thiện cá nhân (Vòng 1 → Vòng 2)

Công thức theo `RUBRIC.md`: `Mức đạt = clip((v2 − v1) / (mục tiêu − v1), 0, 1)`. Giữ cùng định nghĩa, đơn vị (`/ 100 hộp`) và cơ sở so sánh với `member_report_v0.md`.

| Thành viên | Điểm yếu vòng 1 (có số) | Hành động vòng 2 | Chỉ số kiểm tra | Vòng 1 | Mục tiêu | Kết quả vòng 2 | Mức đạt |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| A | Bỏ lọt 2/60 lỗi ở lượt K1 (`L3`) | Soi hướng đầu ở 30–50 m và quét camera tìm vật thiếu | Lỗi lượt sau tìm thêm / 100 hộp mình kiểm 1 | 3,3 | ≤ 1,6 | 10,1 (8/79 ở `L2`) | 0,00 (0%) |
| B | Còn 9/79 lỗi E2 sau lượt tác giả (`L2`) | Xem đáy từng hộp ở view Side trước khi xuất | Lỗi E2 còn sau lượt tác giả / 100 hộp phần mình | 11,4 | ≤ 5,7 | 10,1 (8/79 ở `L2`) | 0,23 (22,8%) |
| C | 1/60 lỗi E5 do xóa nhầm hộp (`L3`) | Đối chiếu camera trước khi xóa hộp pre-label | Lỗi E5 do xóa nhầm / 100 hộp phần mình | 1,7 | 0,0 | 0,0 (0/62 ở `L3`) | 1,00 (100%) |

- Số và mục tiêu của A đã commit trước vòng 2 (`8bc79ed`); A xác nhận ngày 2026-12-11, sau khi có kết quả vòng 2.
- **Trung bình mức đạt của nhóm:** `(0,00 + 0,23 + 1,00) / 3 = 0,41` (tương đương **2,87 / 7 điểm** cải thiện theo công thức Rubric).
- **Giải thích thay đổi vai & bối cảnh đo:** Ở vòng 2, lịch chuyền giữ nguyên tác giả và frame nhưng đổi chỗ K1/K2 (`A` kiểm 1 cho `L2` thay vì `L3`; `B` kiểm 1 cho `L3` thay vì `L1`; `C` kiểm 1 cho `L1` thay vì `L2`). Phần `L3` tăng từ 60 lên 62 hộp do khôi phục xe thiếu `s03f47` và giữ bổ sung từ vòng 1.

## Ba kết luận có số liệu

1. **Cổng QC `checks.py` phát hiện trực tiếp toàn bộ 29/29 lỗi được sửa ở vòng 2 (`co_bi_script_co = co`, đạt 100%):** C (ở vai K1 `L1` và K2 `L2`) xử lý sạch 20 lỗi `E2`, 6 lỗi `E3` và 3 lỗi `E4`, kéo số cờ còn lại của bộ v1 (`r2_*_K2.csv`, tổng 243 hộp) xuống còn 24 cờ cảnh báo hình thái đều đã ghi lý do giữ (`14` ở `L1`, `6` ở `L2`, `4` ở `L3`). Con số 100% không phải phép đo độc lập: cả 29 dòng đều nằm trên hộp script đã cờ và ghi chú dùng số đo của script.
2. **Hành động xử lý cổng QC ngay ở lượt tác giả tạo ra khác biệt rõ rệt:** Ở `L3`, C sửa hết 10/10 cờ `R_DAY` và 2/2 cờ `R_SIZE` đồng thời khôi phục 1 hộp `E5` ngay trước khi chuyền và `L3` được ghi **0/62 lỗi** ở cả lượt K1 lẫn K2; ngược lại ở `L1` và `L2`, các cờ `R_DAY`/`R_SIZE`/`R_CLASS` được ghi `giu` ở lượt tác giả, và **21/102 lỗi** ở `L1`, **8/79 lỗi** ở `L2` được xử lý ở các lượt kiểm sau.
3. **Đổi vai K1/K2 làm lộ khoảng trống kiểm đáy `E2`:** Khi A chuyển sang làm K1 cho `L2` (79 hộp), 8/79 hộp còn lỗi `E2` (10,1 lỗi/100 hộp) bị bỏ lọt sang lượt K2; điều này cho thấy nhóm cần bắt buộc xử lý các cờ `R_DAY` ngay tại bước cổng QC trước khi chuyền thay vì chỉ ghi nhận `giu`.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp dựa trên số liệu audit hai vòng, không dùng để xếp hạng thành viên.
