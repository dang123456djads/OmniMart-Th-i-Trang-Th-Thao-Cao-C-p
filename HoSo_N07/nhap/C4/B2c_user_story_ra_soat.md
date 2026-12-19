---
buoc: B2c
cum: C4
ban_nhap: HoSo_N07/nhap/C4/B2c_user_story.md
nguoi_viet: Hà Doãn Quân
nguoi_ra_soat: Đặng Hải Đăng
ngay: 19/12/2026
ket_luan: DAT
---

# Rà soát bản nháp B2c cụm C4

## Cách rà soát

Tôi đối chiếu bản nháp với prompt B2c và phần "Sau prompt" của sổ tay, cùng B2b C4 đã DAT ở lần rà 2 và hai tệp ghi chép P-C4-1, P-C4-2.

Bản nháp đạt các điều kiện chính. Ba Story US-401 đến US-403 được giữ theo backlog mục 9.2, có lý do. Mỗi Story có 4 đến 5 AC, đủ ba loại luồng chính, biên hoặc lỗi, và phân quyền. Mỗi AC trích mã YC hoặc LN có thật trong B2b. Các chi tiết trong AC đều có trong B2b hoặc ghi chép, ví dụ toast "Đã sao chép mã: VALID10", nút "Đã lưu", và dữ liệu tạo TEST_V15. AC4 của US-402 dựa trên YC-405 mức Phỏng đoán và đã ghi kèm NV-402 đúng quy tắc. Ưu tiên kiểm thử của từng Story là mức cao nhất của các YC trong Story. Bảng phủ cho thấy đủ 8 trên 8 YC. Không có nội dung Mobile App.

## Bảng góp ý

| Vị trí | Tiêu chí | Vấn đề | Đề xuất | Mức |
|---|---|---|---|---|
| US-402, mục Nghi vấn liên quan | Đủ liên kết | B2b đã thêm NV-406 vào YC-403, nhưng US-402 chưa nhắc. | Thêm NV-406. | Nên sửa |
| US-403, mục Nguồn | Có nguồn | Ghi "P-C4-2 dòng 1–6", trong khi ghi chép nay có 7 dòng, dòng 7 là phép thử cskh và shipper dùng cho AC4. | Sửa thành dòng 1–7. | Nên sửa |
| Mục 5, Câu hỏi cần chốt | – | Câu hỏi chờ B2b DAT đã được giải quyết. | Bỏ câu hỏi, hoặc ghi là đã chốt. | Nên sửa |

## Kết luận

DAT. Không có điểm Phải sửa. Ba điểm Nên sửa nên làm trước J-PUSH. Thứ tự đẩy Jira giữ đúng sổ tay: đẩy B2b C4 trước, rồi mới đẩy B2c để tạo được liên kết US relates to YC.

## Ghi chú sau rà (commit 85e3c66)

Quân đã sửa cả ba điểm Nên sửa: thêm NV-406 vào US-402, sửa nguồn US-403 thành dòng 1–7, và ghi câu hỏi cần chốt là đã chốt. Trạng thái giữ DAT.
