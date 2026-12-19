---
buoc: B2a
cum: C4
nguoi_viet: Hà Doãn Quân
trang_thai: NHAP
nguoi_ra_soat:
---

# Ghi chép phiên khám phá P-C4-2 (WebAdmin: Quản lý Voucher & Phân quyền)

- **Ngày thực hiện:** 2026-12-19 (16:41 – 16:44; bổ sung kiểm API cskh/shipper lúc 17:10)
- **Người thực hiện:** Hà Doãn Quân
- **Môi trường:** WebAdmin `http://localhost:5173` · Backend `http://localhost:3000` · Đã chạy `seed_qa.sql`

| Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh (tên tệp trong HoSo_N07/bang_chung/) |
|---|---|---|---|---|
| 16:41 | Đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/login`, mở `/admin/vouchers` | Hiển thị đủ 9 voucher (gồm cả `EXPIRED` với nhãn `Hết hạn`). Trên mỗi thẻ voucher **chỉ có nút Xoá**, không có nút Sửa. | Khác CNPM mục 2.1b ghi "Chỉnh sửa và xóa voucher" và `vouchers.js:89` có `PUT /admin/vouchers/:id`, nhưng WebAdmin không có chức năng sửa. | `P-C4-2_01.png` |
| 16:42 | Bấm `"Thêm mã mới"`, tạo `TEST_V15` (giảm `15%`, tối đa `40000`, tối thiểu `200000`, hạn `2027-12-31`) | Hiện alert `"Tạo mã giảm giá thành công!"`. `TEST_V15` xuất hiện trong danh sách (`15% OFF · Tối thiểu: 200,000₫ · Hết hạn: 31/12/2027 · Đang áp dụng`). | – | – |
| 16:42 | Thử tạo `TEST_V150` (`discount_percent = 150`), `TEST_V0` (`discount_percent = 0`), và mã trùng `VALID10` | Ô `% Giảm` không có thuộc tính `min`/`max`, nên UI vẫn cho bấm gửi. Cả 3 lần backend đều chặn ở tầng CSDL/server nhưng chỉ trả HTTP `500` chung chung, UI hiện alert `"Server error"`, modal giữ nguyên, không tạo được voucher. | Xác nhận một phần H-10: route `POST /admin/vouchers` ở `admin.js:698` không có validation nghiệp vụ (như `vouchers.js:50-66`), nên không trả HTTP `400` kèm thông báo cụ thể ("Phần trăm giảm phải từ 1 đến 100" / "Mã voucher đã tồn tại") mà rơi vào HTTP `500` `"Server error"`. | `P-C4-2_02.png` |
| 16:43 | Bấm nút xoá trên `TEST_V15` và xác nhận | Hiện `window.confirm`: `'Bạn có chắc muốn xóa mã giảm giá "TEST_V15"?'`. Bấm OK → `TEST_V15` bị xoá khỏi danh sách (còn lại 9 voucher ban đầu). | – | – |
| 16:43 | Đăng xuất, đăng nhập `thukho@gmail.com` / `123456`, kiểm tra Sidebar rồi gõ thẳng URL `http://localhost:5173/admin/vouchers` | Sidebar không có mục `"Mã giảm giá"`. Khi gõ thẳng URL: UI không chuyển hướng, vẫn mở khung trang `"Quản lý mã giảm giá"` kèm nút `"+ Thêm mã mới"` và chữ `"Chưa có mã giảm giá nào được tạo"`; console báo HTTP `403` (`Vouchers.jsx:25`). | Tương tự C2: `ProtectedLayout` không chặn theo vai cho `/admin/vouchers`, chỉ dựa vào API trả `403`. | `P-C4-2_03.png` |
| 16:44 | Gọi API `GET http://localhost:3000/admin/vouchers` bằng token `customer@gmail.com` | Backend trả HTTP `403`. | – | – |
| 17:10 | Dùng token `cskh@gmail.com` và `shipper@gmail.com` gọi API `GET http://localhost:3000/admin/vouchers` | Cả hai tài khoản đều nhận HTTP `403`. | – | – |

**Thời lượng thực tế:** 4 phút (16:41 – 16:44 + 1 phút kiểm API lúc 17:10)
