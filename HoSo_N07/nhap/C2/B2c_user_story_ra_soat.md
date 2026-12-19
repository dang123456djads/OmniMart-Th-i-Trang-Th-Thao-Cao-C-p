---
buoc: B2c
cum: C2
ban_nhap: HoSo_N07/nhap/C2/B2c_user_story.md
nguoi_viet: Hà Doãn Quân
nguoi_ra_soat: Đặng Hải Đăng
ngay: 19/12/2026
ket_luan: DAT
---

# Rà soát bản nháp B2c cụm C2

## Cách rà soát

Tôi đối chiếu bản nháp với prompt B2c và phần "Sau prompt" của sổ tay, cùng B2b C2 đã DAT ở lần rà 4 và hai tệp ghi chép P-C2-1, P-C2-2.

Năm Story US-201 đến US-205 được giữ theo backlog mục 9.2, có lý do. Mỗi Story có 3 đến 4 AC, đủ ba loại luồng chính, biên hoặc lỗi, và phân quyền. Mỗi AC trích YC hoặc LN có thật. Các chi tiết trong AC đều có trong B2b hoặc ghi chép, ví dụ thông báo "Thêm sản phẩm thành công!" ở P-C2-2. AC3 của US-205 (bỏ trống tên danh mục) dựa trên YC-209 ghi Tên là bắt buộc, khớp thuộc tính `required` ở `Categories.jsx:106`. AC3 của US-202 dựa trên YC-205 mức Phỏng đoán và đã ghi kèm NV-202 đúng quy tắc. Ưu tiên kiểm thử lấy mức cao nhất của YC trong Story. Bảng phủ đủ 10 trên 10 YC. Yêu thích bật tắt, sửa và xoá danh mục được để ở Ngoài phạm vi đúng mục 9.3.

## Bảng góp ý

| Vị trí | Tiêu chí | Vấn đề | Đề xuất | Mức |
|---|---|---|---|---|
| US-202 và US-203, mục Nguồn | Có nguồn | P-C2-1 đã đổi thứ tự dòng. US-202 ghi "dòng 4–7" nhưng nay trang 404 là dòng 8 và dòng 6 là Yêu thích. US-203 ghi "dòng 8–9" nhưng Yêu thích nay là dòng 6. | US-202 sửa thành dòng 4, 5, 7, 8. US-203 sửa thành dòng 6, 9. | Nên sửa |
| Mục 5, Câu hỏi cần chốt | – | Câu hỏi chờ B2b DAT đã được giải quyết. | Ghi là đã chốt, giữ thứ tự đẩy B2b trước B2c. | Nên sửa |

## Kết luận

DAT. Không có điểm Phải sửa. Hai điểm Nên sửa nên làm trước J-PUSH.
