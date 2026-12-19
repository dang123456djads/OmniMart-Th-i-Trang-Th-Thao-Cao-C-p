---
buoc: B2a
cum: C5
nguoi_viet: Đặng Hải Đăng
trang_thai: NHAP
nguoi_ra_soat:
---

# Ghi chép phiên P-C5-1

Ngày: 19/12/2026
Giờ bắt đầu: 16:50:13
Giờ kết thúc: 17:25:13
Commit hệ thống: 808c0b8 (mã sản phẩm không đổi đến 7815383)

Dữ liệu đầu phiên: đã chạy lại seed_qa.sql, năm đơn mẫu đúng như hiến chương. Mật khẩu 123456 dùng được cho customer, dang, cskh, thukho, shipper. Không mở được DevTools bằng phím F12, đã mở bằng cách khác để xem tab Network; không đọc được phần Response.

| Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh (tên tệp trong HoSo_N07/bang_chung/) |
|---|---|---|---|---|
| 16:51:28 | Ý 6. Chưa đăng nhập, mở /orders và /orders/1 trên WebClient. | Cả hai trang chuyển về /login. | – | – |
| 16:53:33 | Ý 1. Đăng nhập customer, mở /orders. | Có 4 đơn theo thứ tự #1 Đang xử lý, #2 Đang giao, #3 Hoàn thành, #4 Đã hủy. Cả bốn có ngày đặt 19/12/2026 và tổng 330,000₫. | – | – |
| 16:53:33 | Ý 2 và ý 5. Xem nút trên danh sách /orders. | Chỉ đơn #1 có nút "Hủy đơn hàng". Đơn #2 và #4 không có nút hủy trên danh sách. Chưa mở trang chi tiết đơn 2 và đơn 4. | – | – |
| 16:55:23 | Ý 2. Mở chi tiết đơn 1. | Có 1 sản phẩm "[QA] Tồn kho & biến thể" Size L, Màu Đỏ, giá 300,000₫ × 1. Tạm tính 330,000₫, phí ship "Miễn phí", tổng 330,000₫. | Tạm tính lớn hơn giá sản phẩm 30,000₫. Phí ship ghi miễn phí nhưng tổng vẫn cao hơn giá sản phẩm 30,000₫. | – |
| 16:56:48 | Ý 2. Mở chi tiết đơn 3. | Trạng thái "Đã hoàn thành". Có nút "Viết đánh giá" cạnh sản phẩm, không có nút hủy. | – | – |
| 16:58:25 | Ý 3. Đang là customer, gõ thẳng /orders/5 (đơn của vip). | Trang hiện vòng "Đang tải chi tiết đơn hàng…" rồi trống, không có chi tiết đơn. Tab Network: GET localhost:3000/orders/5 trả 200 khi đang đăng nhập customer. | API trả 200 cho đơn của người khác. Chưa đọc được phần Response nên chưa xác nhận phản hồi có danh sách sản phẩm của đơn 5 hay không. | P-C5-1_01.png (trang /orders/5 trống, chưa có trong thư mục) |
| 17:00:58 | Ý 4. Bấm "Hủy đơn hàng" ở đơn 1. | Hộp xác nhận hiện "Bạn có chắc chắn muốn hủy đơn hàng #1? Thao tác này không thể hoàn tác.". Sau khi xác nhận hiện "Đơn hàng đã được hủy". Ở /orders đơn 1 thành "Đã hủy". | – | – |
| 17:02:21 | Ý 4. Mở /profile, tab "Đơn hàng của tôi". | Đơn 1 cũng ghi "Đã hủy". Thứ tự là #2, #3, #4, #1. | Thứ tự đơn ở /profile khác với /orders. | – |
| 17:04:43 | Ý 11. Đăng nhập customer vào WebAdmin. | Tab Network: POST /auth/login trả 200. Giao diện xoá trắng form, vẫn ở /login, không có thông báo lỗi. | Bị chặn nhưng không báo lý do. | – |
| 17:06:38 | Ý 9 và ý 10. Đăng nhập dang, mở /admin (sau khi đã hủy đơn 1). | Doanh thu 330,000₫, "Đơn hàng chờ xử lý" 0, "Đơn hàng thành công" 1. Ở /admin/orders đơn 5 vẫn "Chờ xử lý". | Ô chờ xử lý ghi 0 dù đơn 5 đang chờ xử lý. Ô chỉ ghi "Doanh thu", không ghi "hôm nay". Doanh thu khớp một đơn hoàn thành (đơn 3), không cộng đơn đã hủy. | P-C5-1_02.png (chưa có trong thư mục) |
| 17:09:23 | Ý 7. Tìm kiếm ở /admin/orders. | Tìm "3" ra 1 đơn (#3). Tìm "Customer" và "customer" đều ra 4 đơn #2, #3, #4, #1. | Tìm theo tên khách không phân biệt hoa thường. Chưa rõ có tìm theo email hay không. | – |
| 17:11:18 | Ý 7. Mở chi tiết đơn 3 trong WebAdmin. | Có tiêu đề "Cập nhật trạng thái" nhưng không có nút đổi trạng thái nào. | – | – |
| 17:13:53 | Ý 8. Đăng nhập cskh, thukho, shipper vào WebAdmin. | cskh thấy Tổng quan, Đơn hàng, CSKH Chat. thukho thấy Tổng quan, Danh mục, Sản phẩm, Đơn hàng. shipper thấy Tổng quan, Shipper Portal. | – | – |
| 17:17:28 | Ý 8. Shipper gõ thẳng /admin/orders. | Vào được trang "Quản lý đơn hàng", bảng ghi "Không tìm thấy đơn hàng nào". | Menu ẩn mục Đơn hàng nhưng đường dẫn vẫn mở được trang. | – |
| 17:19:55 | Quan sát thêm. Đăng xuất bằng cskh và thukho. | Nút "Đăng xuất" phản hồi chậm, phải bấm nhiều lần mới thoát. | – | – |
| 17:22:31 | Quan sát thêm. Dashboard của cskh, thukho, shipper. | Cả ba vai thấy "Doanh thu 330,000₫". | Chưa rõ các vai này có được xem doanh thu hay không. | – |

Thời lượng thực tế: 35 phút (16:50:13 đến 17:25:13)
