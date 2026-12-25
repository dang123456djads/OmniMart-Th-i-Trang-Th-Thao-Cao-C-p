# Kết quả chạy phần của Đặng Hải Đăng

Kết quả lấy từ lượt chạy ngày 24/12/2026, cách chạy ghi ở `prompt/cau_hinh.md`. Bạn không phải chạy lại. Hãy đọc qua một lượt trước khi đưa lên Jira, thấy chỗ nào không đúng thì sửa hoặc hỏi Đăng.

Ảnh nằm trong thư mục `anh_chay_thu`.

## Các ca

| Ca | Tên ca | Kết quả | Bug gặp | Kết quả thực tế | Tên ảnh |
|---|---|---|---|---|---|
| TC-501 | Khách hàng xem danh sách đơn của mình | Đạt |  | Có đúng 4 đơn với trạng thái như mong đợi, mỗi đơn 330.000₫, không có đơn 5. | TC-501.jpg |
| TC-502 | Chi tiết đơn hiện đủ thông tin và các dòng tiền cộng đúng | Không đạt | BUG-61 | Sản phẩm, size, giá, số lượng đúng. Nhưng tạm tính ghi 330.000₫ và phí vận chuyển ghi Miễn phí. Đúng ra là 300.000₫ và 30.000₫. | TC-502.jpg |
| TC-503 | Không xem được đơn hàng khi chưa đăng nhập | Đạt |  | Chuyển tới trang đăng nhập, không thấy đơn nào. | TC-503.jpg |
| TC-504 | Không có nút huỷ ở đơn đang giao, đã hoàn thành, đã huỷ | Đạt |  | Chỉ đơn 1 có nút Hủy đơn hàng. Đơn 2, 3, 4 không có, cả ở danh sách và chi tiết. | TC-504.jpg |
| TC-505 | Admin xem đơn của mọi khách và tìm đơn | Đạt |  | Đủ 5 đơn. Tìm 3 chỉ ra đơn 3. Tìm chữ thường và chữ hoa đều ra đơn 1, 2, 3, 4. | TC-505.jpg |
| TC-506 | Admin chuyển đơn sang đang giao rồi hoàn thành | Đạt |  | Các nút hiện đúng theo từng trạng thái. Đơn 1 tới Hoàn thành thì không còn nút đổi trạng thái. | TC-506.jpg, TC-506_3.jpg |
| TC-507 | Không huỷ được đơn đã hoàn thành từ trang mở từ trước | Không đạt | BUG-17 | Bước 2 shipper báo giao thành công. Bước 3 admin bấm Hủy đơn thì trang vẫn báo "Cập nhật trạng thái thành công!". Tải lại thì đơn 2 là Đã hủy. | TC-507_2.jpg |
| TC-508 | Hai shipper cùng bấm nhận một đơn thì chỉ một người nhận được | Đạt |  | Shipper thứ nhất nhận được đơn 1. Shipper thứ hai thấy "Đơn hàng này đã có shipper khác nhận giao từ trước" và không có đơn 1. | TC-508_2.jpg |
| TC-509 | Shipper không nhận được đơn khách vừa huỷ | Không đạt | BUG-18 | Khách huỷ xong, shipper vẫn nhận được và trang báo nhận đơn thành công. Phía khách, đơn 1 từ Đã hủy thành Đang giao. | TC-509.jpg, TC-509_2.jpg |
| TC-510 | Shipper không hoàn tất được đơn admin vừa huỷ | Không đạt | BUG-19 | Bước 2 đơn 2 là Đã hủy. Bước 3 shipper vẫn bấm giao thành công được. Bước 4 đơn 2 là Hoàn thành. | TC-510.jpg, TC-510_2.jpg |
| TC-511 | Số liệu trang Tổng quan khớp với danh sách đơn | Không đạt | BUG-20 | Danh sách có 2 đơn chờ xử lý nhưng ô Đơn hàng chờ xử lý hiện 0. Đơn hàng 5, thành công 1, doanh thu 330.000₫ đều đúng. | TC-511.jpg |
| TC-512 | CSKH không thấy doanh thu | Không đạt | BUG-21 | Trang Tổng quan có ô Doanh thu 330.000₫ và biểu đồ doanh thu 7 ngày. | TC-512.jpg |
| TC-513 | Không xem được đơn hàng của người khác | Đạt |  | Trang để trống, không lộ thông tin đơn 5. Trang cũng không có lời báo nào. | TC-513.jpg |
| TC-514 | CSKH và thủ kho xem được đơn của mọi khách | Đạt |  | CSKH và thủ kho đều thấy đủ 5 đơn. | TC-514.jpg, TC-514_2.jpg |
| TC-515 | Admin huỷ đơn đang chờ xử lý | Đạt |  | Trang báo "Cập nhật trạng thái thành công!", đơn 5 là Đã hủy và không còn nút đổi trạng thái. | TC-515.jpg |
| TC-516 | Thủ kho không thấy doanh thu | Không đạt | BUG-21 | Trang Tổng quan có ô Doanh thu 330.000₫ và biểu đồ doanh thu 7 ngày. | TC-516.jpg |
| TC-517 | Shipper không thấy doanh thu | Không đạt | BUG-21 | Trang Tổng quan có ô Doanh thu 330.000₫ và biểu đồ doanh thu 7 ngày. | TC-517.jpg |
| TC-518 | CSKH chuyển được trạng thái đơn | Đạt |  | Đơn 1 chuyển sang Đang giao rồi Hoàn thành, mỗi lần trang đều báo "Cập nhật trạng thái thành công!". | TC-518.jpg |
| TC-519 | Thủ kho chuyển được trạng thái đơn | Đạt |  | Đơn 5 chuyển sang Đang giao rồi Hoàn thành, mỗi lần trang đều báo "Cập nhật trạng thái thành công!". | TC-519.jpg |
| TC-520 | Shipper không xem được trang quản lý đơn hàng | Đạt |  | Menu không có mục Đơn hàng. Gõ đường dẫn thì trang mở ra nhưng ghi "Không tìm thấy đơn hàng nào". | TC-520.jpg |
| TC-801 | Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá | Đạt |  | Đi hết luồng. Đơn mới 330.000₫ lần lượt là Đang xử lý, Đang giao, Hoàn thành ở cả hai phía. Đánh giá 4 sao hiện ở trang sản phẩm. | TC-801_2.jpg, TC-801_4.jpg |
| TC-802 | Luồng huỷ đơn: khách huỷ, shipper và admin đều thấy | Đạt |  | Có hộp hỏi xác nhận, huỷ xong báo "Đơn hàng đã được hủy". Trang khách, trang quản trị và cổng shipper đều khớp, doanh thu giữ 330.000₫. | TC-802.jpg, TC-802_2.jpg |

## Các bug

| Bug | Tên bug | Gặp ở ca | Tên ảnh |
|---|---|---|---|
| BUG-17 | Huỷ được đơn đã giao xong khi trang quản trị chưa tải lại | TC-507 | TC-507_2.jpg |
| BUG-18 | Shipper nhận được đơn khách vừa huỷ | TC-509 | TC-509.jpg, TC-509_2.jpg |
| BUG-19 | Shipper hoàn tất được đơn admin đã huỷ | TC-510 | TC-510.jpg, TC-510_2.jpg |
| BUG-20 | Ô Đơn hàng chờ xử lý ở trang Tổng quan hiện 0 dù còn đơn chờ | TC-511 | TC-511.jpg |
| BUG-21 | CSKH, thủ kho, shipper xem được doanh thu của cửa hàng | TC-512, TC-516, TC-517 | TC-512.jpg, TC-516.jpg, TC-517.jpg |
| BUG-61 | Chi tiết đơn ghi miễn phí vận chuyển dù khách đã trả 30.000₫ | TC-502 | TC-502.jpg |
