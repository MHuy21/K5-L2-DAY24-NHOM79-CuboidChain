# Báo cáo điểm yếu v0 · Nhóm NHOM79

Nguồn: `audit_log_r1.csv` (16 dòng; 2 dòng do lượt kiểm 2 tìm thêm). Số theo `scripts/audit_report.py`.

## Bảng 1 · Mã lỗi × tác giả (lỗi do tác giả tạo ra, `nguon_loi = T`)

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| B | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| C | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |

## Bảng 1b · Lỗi có sẵn từ pre-label còn trong phần việc sau lượt tác giả (`nguon_loi = PL`)

| Phần (tác giả) | E1 | E2 | E5 | E6 | Tổng | Số hộp bản `_T` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 (A) | 0 | 0 | 2 | 1 | 3 | 102 |
| L2 (B) | 0 | 9 | 0 | 0 | 9 | 79 |
| L3 (C) | 1 | 0 | 0 | 0 | 1 | 60 |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt)

| Người kiểm 1 | E1 | E5 | Tổng bỏ lọt | Gây thêm | Số hộp đã kiểm 1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| A (L3) | 1 | 1 | 2 | 0 | 60 |
| B (L1) | 0 | 0 | 0 | 0 | 102 |
| C (L2) | 0 | 0 | 0 | 0 | 79 |

## Mỗi người một điểm yếu, một hành động

Chốt trước vòng 2. Cùng định nghĩa, cùng đơn vị, cùng cơ sở so sánh ở vòng 2: số lỗi / 100 hộp của bản snapshot dùng để đếm (vòng 1: bản `_T`). Mức đạt = (v2 − v1) / (mục tiêu − v1), kẹp 0–1.

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra | Vòng 1 | Mục tiêu vòng 2 | Trạng thái |
| --- | --- | --- | --- | ---: | ---: | --- |
| A | Bỏ lọt 2 lỗi trên 60 hộp ở lượt kiểm 1 | Trước khi chuyền: xem hướng đầu mọi xe ở 30–50 m và quét camera tìm vật thiếu | Lỗi lượt sau tìm thêm / 100 hộp mình kiểm 1 | 3,3 | ≤ 1,6 | A xác nhận 2026-12-11, sau vòng 2 (số và mục tiêu đã commit trước vòng 2, `8bc79ed`) |
| B | Phần L2 còn 9 lỗi E2 trên 79 hộp bản `r1_L2_T.csv` sau lượt tác giả | Trước khi xuất bản tác giả: xem đáy từng hộp ở view Side, chỉnh đến lệch ≤ 0,30 m hoặc ghi lý do giữ | Lỗi E2 còn sau lượt tác giả / 100 hộp phần mình | 11,4 | ≤ 5,7 | B xác nhận 2026-12-11 |
| C | 1 lỗi E5 do xóa hộp có vật thật (60 hộp) | Đối chiếu camera trước khi xóa mỗi hộp pre-label | Lỗi E5 do xóa nhầm / 100 hộp phần mình | 1,7 | 0 | C xác nhận 2026-12-11 |

### Cách đếm của B

- Tử số: 9 dòng `ma_loi=E2`, `lat=L2`, `nguon_loi=PL` trong `audit_log_r1.csv` (box_id 4018, 4037, 4053, 4059, 4062, 4067, 4079, 4080, 4089). Cả 9 đều `da_sua=co` ở lượt K1, nên đây là lỗi pre-label còn sót sau lượt tác giả, không phải lỗi B tạo mới.
- Mẫu số: 79 hộp trong `ket-qua/snapshots/r1_L2_T.csv`.
- Vòng 1: 9/79 = 11,4 lỗi E2 / 100 hộp.
- Mục tiêu: ≤ 5,7 / 100 hộp, tức còn không quá 5 lỗi E2 trên 79 hộp nếu số hộp không đổi. Giảm một nửa so với vòng 1, không đặt 0 vì pre-label lệch đáy hàng loạt.
- Lỗi B tự tạo (`nguon_loi=T`) chỉ có 1 dòng E3 (box_id 4104). Không lấy làm chỉ số chính vì mẫu quá nhỏ để đo cải thiện.

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần | Quy tắc liên quan | Mã đề xuất |
| --- | ---: | --- | --- |
| E2 | 9 | R-N79-02 | ĐX-01 |
| E5 | 3 | (v0 chưa có quy tắc về vật thiếu) | ĐX-02 |
| E4 | 1 | R-N79-04 | ĐX-03 |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng. 9 dòng E2 của L2 trùng cờ của luật `R_DAY`
(xem `script_report.md`).
