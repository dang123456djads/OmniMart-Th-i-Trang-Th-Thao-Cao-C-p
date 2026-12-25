# Kết quả chạy phần của Nguyễn Phan Anh

Kết quả lấy từ lượt chạy ngày 24/12/2026, cách chạy ghi ở `prompt/cau_hinh.md`. Bạn không phải chạy lại. Hãy đọc qua một lượt trước khi đưa lên Jira, thấy chỗ nào không đúng thì sửa hoặc hỏi Đăng.

Ảnh nằm trong thư mục `anh_chay_thu`.

## Các ca

| Ca | Tên ca | Kết quả | Bug gặp | Kết quả thực tế | Tên ảnh |
|---|---|---|---|---|---|
| TC-601 | Khách chưa đăng nhập không xem được khu ưu đãi VIP | Đạt |  | Trang bị khoá, có nút Đăng Nhập Để Trở Thành VIP. | TC-601.jpg |
| TC-602 | VIP hết hạn không còn thấy ưu đãi VIP | Không đạt | BUG-22 | Hồ sơ ghi Thành viên VIP, hạn đến ngày hôm trước, không báo hết hạn và không có nút gia hạn. Special Offers vẫn mở. Trang sản phẩm vẫn có Giá VIP của bạn. | TC-602.jpg, TC-602_2.jpg |
| TC-603 | VIP hết hạn đặt hàng theo giá thường | Không đạt | BUG-22 | Trang thanh toán trừ 100.000₫ ưu đãi VIP, tổng 500.000₫. Đơn đã đặt lại ghi 600.000₫. | TC-603.jpg, TC-603_2.jpg |
| TC-604 | Đơn VIP có giá sau ưu đãi ngay dưới 500.000₫ thì tính phí vận chuyển | Đạt |  | Trang thanh toán ghi phí vận chuyển 30.000₫, tổng 529.999₫. Đơn mới cũng 529.999₫. | TC-604.jpg, TC-604_2.jpg |
| TC-605 | VIP mua sản phẩm không có giá VIP, tổng thanh toán bằng tổng của đơn | Không đạt | BUG-23 | Trang thanh toán ghi 210.000₫, đơn mới lại ghi 230.000₫. | TC-605.jpg, TC-605_2.jpg |
| TC-606 | Nâng cấp VIP thành công, hạn dùng 30 ngày | Đạt |  | Trang báo "Chúc mừng! Bạn đã trở thành thành viên VIP.", hạn đúng 30 ngày sau ngày nâng cấp. Tải lại vẫn còn. | TC-606.jpg |
| TC-607 | Khách thường không xem được khu ưu đãi VIP | Đạt |  | Trang bị khoá, có nút Nâng Cấp VIP Ngay. | TC-607.jpg |
| TC-608 | Khách VIP xem được khu ưu đãi và giá VIP | Đạt |  | Vào được khu ưu đãi. Trang sản phẩm ghi 500.000₫ kèm chữ Giá VIP của bạn. | TC-608.jpg, TC-608_2.jpg |
| TC-609 | Đơn VIP có giá sau ưu đãi đúng 500.000₫ thì được miễn phí vận chuyển | Đạt |  | Trang thanh toán ghi miễn phí vận chuyển, tổng 500.000₫. Đơn mới cũng 500.000₫. | TC-609.jpg |
| TC-610 | Đơn VIP có giá sau ưu đãi ngay trên 500.000₫ thì được miễn phí vận chuyển | Đạt |  | Trang thanh toán ghi miễn phí vận chuyển, tổng 500.001₫. Đơn mới cũng 500.001₫. | TC-610.jpg |
| TC-611 | VIP mua size có giá riêng, tổng thanh toán bằng tổng của đơn | Không đạt | BUG-23 | Trang thanh toán ghi 300.000₫, đơn mới lại ghi 345.000₫. | TC-611.jpg, TC-611_2.jpg |
| TC-701 | Chỉ đơn hoàn thành mới có nút Viết đánh giá | Đạt |  | Chỉ đơn 3 có nút Viết đánh giá. | TC-701_3.jpg |
| TC-702 | Không gửi được đánh giá khi để trống nhận xét | Đạt |  | Trang nhắc "Vui lòng nhập nội dung đánh giá", khung đánh giá vẫn mở. | TC-702.jpg |
| TC-703 | Mỗi sản phẩm trong đơn chỉ đánh giá được một lần | Đạt |  | Trang báo "Cảm ơn bạn đã đánh giá sản phẩm!". Tải lại thì hiện Đã đánh giá, không còn nút Viết đánh giá. | TC-703_2.jpg |
| TC-704 | Khách gửi tin nhắn hỗ trợ và lịch sử vẫn còn sau khi tải lại | Đạt |  | Tin hiện trong khung chat kèm giờ gửi, tải lại vẫn còn. | TC-704.jpg |
| TC-705 | Khách chưa đăng nhập được yêu cầu đăng nhập để chat | Đạt |  | Khung chat nhắc đăng nhập, có đường dẫn Đăng nhập ngay, không có ô nhập tin. | TC-705.jpg |
| TC-706 | CSKH tìm và trả lời khách, khách nhận được ngay | Đạt |  | Customer Demo đứng trước Khách VIP Demo. Tìm và trả lời được, khách thấy câu trả lời mà không phải tải lại. | TC-706_2.jpg, TC-706_3.jpg |
| TC-707 | Nút chat hiện đúng số tin chưa đọc khi khung chat đóng | Không đạt | BUG-24 | Nút chat hiện số 2 rồi tự mất sau khoảng 5 giây, dù khách chưa mở khung chat. Mở khung chat thì đủ hai tin. | TC-707_2.jpg, TC-707_4.jpg |
| TC-708 | Thủ kho không đọc được tin nhắn hỗ trợ của khách | Đạt |  | Menu không có mục CSKH Chat. Gõ đường dẫn thì trang mở ra nhưng ghi "Không tìm thấy cuộc trò chuyện nào", không đọc được tin của khách. | TC-708.jpg |
| TC-709 | Không gửi được đánh giá chỉ có khoảng trắng | Đạt |  | Trang nhắc "Vui lòng nhập nội dung đánh giá", khung đánh giá vẫn mở. | TC-709.jpg |
| TC-710 | Không gửi được tin nhắn chỉ có khoảng trắng | Đạt |  | Không có tin nào được gửi đi. | TC-710.jpg |
| TC-711 | Shipper không đọc được tin nhắn hỗ trợ của khách | Đạt |  | Menu không có mục CSKH Chat. Gõ đường dẫn thì trang mở ra nhưng ghi "Không tìm thấy cuộc trò chuyện nào", không đọc được tin của khách. | TC-711.jpg |
| TC-806 | Luồng VIP: nâng cấp, thấy giá VIP, đặt hàng theo giá VIP | Đạt |  | Nâng cấp xong vào được khu ưu đãi. Trang thanh toán trừ 100.000₫, tổng 500.000₫, đơn mới cũng 500.000₫. | TC-806_3.jpg, TC-806_4.jpg |

## Các bug

| Bug | Tên bug | Gặp ở ca | Tên ảnh |
|---|---|---|---|
| BUG-22 | VIP hết hạn vẫn được hưởng ưu đãi, tổng tiền đơn khác trang thanh toán | TC-602, TC-603 | TC-602.jpg, TC-602_2.jpg, TC-603.jpg, TC-603_2.jpg |
| BUG-23 | Khách VIP thấy tổng tiền ở trang thanh toán thấp hơn tổng tiền của đơn | TC-605, TC-611 | TC-605.jpg, TC-605_2.jpg, TC-611.jpg, TC-611_2.jpg |
| BUG-24 | Số tin chưa đọc trên nút chat tự mất khi khách chưa mở khung chat | TC-707 | TC-707_2.jpg, TC-707_4.jpg |
