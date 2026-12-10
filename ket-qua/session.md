# Phiên làm bài · Day 24

- Mã nhóm: NHOM79
- Lớp: L2
- SEED: 79 (nhóm tự chọn, không phải SEED của coach)
- SHA256 danh sách frame: `581bfa84f8a4d2cecfb0237743d1c368fec2e6dce14d3b90b75f8d9c86c85480`

## Cách chọn frame

Nhóm tự bốc 18 frame từ Data-VF bằng bộ sinh ngẫu nhiên có seed 79: bỏ các frame thưa vật mà công cụ Day 14 loại,
hai frame cùng sequence cách nhau ít nhất 5 chỉ số, xếp xen kẽ sequence để mỗi phần việc có nhiều bối cảnh.

## Vai (bí danh)

| Bí danh | Vai phụ trách |
| --- | --- |
| A | Sprint script, điều phối, snapshot |
| B | Guideline và mã lỗi, nghiệm thu QC 5 |
| C | Gom audit, báo cáo điểm yếu |

## Phần việc vòng 1

| Phần | Frame | T | K1 | K2 | Task ID |
| --- | --- | --- | --- | --- | --- |
| L1 | s01f21 s02f16 s03f01 s04f22 s05f28 s01f53 | A | B | C | 46 |
| L2 | s02f41 s03f23 s04f00 s05f00 s01f27 s02f09 | B | C | A | 47 |
| L3 | s03f47 s04f43 s05f17 s01f08 s02f03 s03f57 | C | A | B | 48 |

Vòng 2 giữ tác giả và frame, đổi chỗ K1/K2 (`schedule_r2.csv`).

## Khác biệt so với đề

- CVAT local là bản 2.81.0 (đề yêu cầu từ 2.83), dùng `cvat-sdk` 2.81.0 cùng nhánh server.
