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

**Các dòng dưới đây do trợ lý AI soạn từ số liệu để thành viên chọn; chưa được thành viên xác nhận.**

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra | Vòng 1 | Mục tiêu vòng 2 |
| --- | --- | --- | --- | ---: | ---: |
| A | Bỏ lọt 2 lỗi trên 60 hộp ở lượt kiểm 1 | Trước khi chuyền: xem hướng đầu mọi xe ở 30–50 m và quét camera tìm vật thiếu | Lỗi lượt sau tìm thêm / 100 hộp mình kiểm 1 | 3,3 | ≤ 1,6 |
| B | Phần mình còn 9 lỗi E2 trên 79 hộp sau lượt tác giả | Xem đáy từng hộp ở view Side trước khi xuất | Lỗi E2 / 100 hộp phần mình | 11,4 | ≤ 5,7 |
| C | 1 lỗi E5 do xóa hộp có vật thật (60 hộp) | Đối chiếu camera trước khi xóa mỗi hộp pre-label | Lỗi E5 do xóa nhầm / 100 hộp phần mình | 1,7 | 0 |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần | Quy tắc liên quan | Mã đề xuất |
| --- | ---: | --- | --- |
| E2 | 9 | R-N79-02 | ĐX-01 |
| E5 | 3 | (v0 chưa có quy tắc về vật thiếu) | ĐX-02 |
| E4 | 1 | R-N79-04 | ĐX-03 |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng. 9 dòng E2 của L2 trùng cờ của luật `R_DAY`
(xem `script_report.md`).
