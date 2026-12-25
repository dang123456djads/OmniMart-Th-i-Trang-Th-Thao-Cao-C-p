# Kết quả chạy phần của Hà Doãn Quân

Kết quả lấy từ lượt chạy ngày 24/12/2026, cách chạy ghi ở `prompt/cau_hinh.md`. Bạn không phải chạy lại. Hãy đọc qua một lượt trước khi đưa lên Jira, thấy chỗ nào không đúng thì sửa hoặc hỏi Đăng.

Ảnh nằm trong thư mục `anh_chay_thu`.

## Các ca

| Ca | Tên ca | Kết quả | Bug gặp | Kết quả thực tế | Tên ảnh |
|---|---|---|---|---|---|
| TC-201 | Tìm sản phẩm theo tên trên trang chủ khi chưa đăng nhập | Đạt |  | Trang mở không cần đăng nhập. Từ khoá [QA] ra đúng 8 sản phẩm. | TC-201.jpg |
| TC-202 | Lọc danh mục con không có sản phẩm rồi bỏ lọc | Đạt |  | Phụ kiện có 5 sản phẩm. Chọn danh mục rỗng thì hiện 0 sản phẩm và câu "Hiện chưa có sản phẩm nào thuộc mục này". Bỏ chọn thì trở lại 5. | TC-202.jpg |
| TC-203 | Đổi size thì giá đổi theo | Đạt |  | Size L hiện 300.000₫, size XL hiện 350.000₫. Cạnh đó có dòng Giá VIP 270.000₫, dòng này không đổi theo size. | TC-203.jpg |
| TC-204 | Không thêm được size đã hết hàng vào giỏ | Không đạt | BUG-09 | Size S vẫn chọn được, trang báo "Đã thêm sản phẩm vào giỏ hàng!". Giỏ có 1 sản phẩm. | TC-204.jpg, TC-204_2.jpg |
| TC-205 | Không chọn được số lượng nhiều hơn số còn lại | Không đạt | BUG-09 | Số lượng tăng lên 2 không có cảnh báo. Giỏ có 2 sản phẩm size M. | TC-205.jpg, TC-205_2.jpg |
| TC-206 | Không tạo được sản phẩm có giá âm | Đạt |  | Không tạo được sản phẩm, hộp thoại ghi "Không thể thêm sản phẩm". Tìm lại không có TEST_SP_GIA_AM. | TC-206.jpg |
| TC-207 | Thêm danh mục mới thành công | Đạt |  | Trang báo "Thêm danh mục thành công!" và có thẻ TEST_DM_01. | TC-207.jpg |
| TC-208 | CSKH không quản lý được sản phẩm, danh mục | Đạt |  | Menu không có hai mục này. Gõ đường dẫn thì trang mở ra nhưng danh sách trống. Bấm Tạo danh mục thì nhận "Không thể thêm danh mục". Admin không thấy danh mục thử. | TC-208.jpg |
| TC-209 | Tìm từ khoá không có thì không hiện sản phẩm nào | Đạt |  | Không hiện sản phẩm nào. | TC-209.jpg |
| TC-210 | Không tạo được danh mục khi để trống tên | Đạt |  | Trang nhắc "Vui lòng điền vào trường này", không tạo danh mục. | TC-210.jpg |
| TC-211 | Shipper không quản lý được sản phẩm, danh mục | Đạt |  | Menu không có hai mục này. Gõ đường dẫn thì trang mở ra nhưng danh sách trống. Bấm Tạo danh mục thì nhận "Không thể thêm danh mục". Admin không thấy danh mục thử. | TC-211.jpg |
| TC-212 | Lọc sản phẩm theo danh mục trên trang chủ | Đạt |  | Bấm Giày thì chỉ còn các mẫu giày. Bấm Phụ kiện thì chỉ còn balo, túi, mũ, tất. Bấm All thì danh sách trở lại như đầu. | TC-212_2.jpg, TC-212_3.jpg |
| TC-401 | Khách xem mã giảm giá còn hạn và sao chép mã | Đạt |  | Có đủ 5 mã trong dữ liệu, không có EXPIRED. Bấm Sao chép thì hiện "Đã sao chép mã: VALID10". Trang còn 3 mã khác còn hạn là SALE20, FREESHIP, WELCOME10. | TC-401_2.jpg |
| TC-402 | Áp mã giảm 10%, gõ chữ thường vẫn nhận | Đạt |  | Mã được nhận. Giảm 30.000₫, tổng 300.000₫. | TC-402.jpg |
| TC-403 | Không áp được mã khi đơn chưa đủ giá trị tối thiểu | Đạt |  | Trang báo "Đơn hàng cần tối thiểu 300,000₫ để dùng voucher này", tổng 230.000₫. | TC-403.jpg |
| TC-404 | Không áp được mã đã hết hạn | Đạt |  | Trang báo "Voucher đã hết hạn", tổng vẫn 230.000₫. | TC-404.jpg |
| TC-405 | Không tạo được mã giảm giá 0% | Không đạt | BUG-12 | Không tạo được mã, đúng yêu cầu. Nhưng hộp thoại chỉ ghi một câu lỗi chung bằng tiếng Anh, không nói phần trăm sai. | TC-405.jpg |
| TC-406 | Không tạo được mã giảm giá trùng | Không đạt | BUG-12 | Không tạo thêm mã, đúng yêu cầu. Nhưng hộp thoại chỉ ghi một câu lỗi chung bằng tiếng Anh, không nói mã đã có. | TC-406.jpg |
| TC-407 | Thủ kho không quản lý được mã giảm giá | Đạt |  | Menu không có mục này. Gõ đường dẫn thì trang mở ra nhưng ghi chưa có mã nào. Bấm Tạo Voucher thì bị từ chối. Admin không thấy mã thử. | TC-407.jpg |
| TC-408 | Mã có mức giảm tối đa thì không giảm quá mức đó | Đạt |  | Giảm 50.000₫, miễn phí vận chuyển, tổng 450.000₫. | TC-408.jpg |
| TC-409 | Mã giảm 100% không trừ vào phí vận chuyển | Đạt |  | Giảm 300.000₫, phí vẫn 30.000₫, tổng 30.000₫. | TC-409.jpg |
| TC-410 | Áp được mã khi đơn vừa đủ giá trị tối thiểu | Đạt |  | Áp được mã, giảm 30.000₫, tổng 300.000₫. | TC-410.jpg |
| TC-411 | Không áp được mã không tồn tại | Đạt |  | Trang báo "Voucher không tồn tại", tổng vẫn 230.000₫. | TC-411.jpg |
| TC-412 | Không tạo được mã giảm giá 101% | Không đạt | BUG-12 | Không tạo được mã, đúng yêu cầu. Nhưng hộp thoại chỉ ghi một câu lỗi chung bằng tiếng Anh, không nói phần trăm sai. | TC-412.jpg |
| TC-413 | Không tạo được mã giảm giá 150% | Không đạt | BUG-12 | Không tạo được mã, đúng yêu cầu. Nhưng hộp thoại chỉ ghi một câu lỗi chung bằng tiếng Anh, không nói phần trăm sai. | TC-413.jpg |
| TC-414 | CSKH không quản lý được mã giảm giá | Đạt |  | Menu không có mục này. Gõ đường dẫn thì trang mở ra nhưng ghi chưa có mã nào. Bấm Tạo Voucher thì bị từ chối. Admin không thấy mã thử. | TC-414.jpg |
| TC-415 | Shipper không quản lý được mã giảm giá | Đạt |  | Menu không có mục này. Gõ đường dẫn thì trang mở ra nhưng ghi chưa có mã nào. Bấm Tạo Voucher thì bị từ chối. Admin không thấy mã thử. | TC-415.jpg |
| TC-805 | Luồng sản phẩm: thủ kho thêm, khách tìm thấy, thủ kho xoá | Đạt |  | Thêm sản phẩm thành công, khách tìm thấy với giá 250.000₫. Chờ quá 3 giây thì nút trở lại Gỡ bỏ và sản phẩm còn nguyên. Xác nhận ngay thì sản phẩm mất, khách không tìm thấy nữa. | TC-805_2.jpg |

## Các bug

| Bug | Tên bug | Gặp ở ca | Tên ảnh |
|---|---|---|---|
| BUG-09 | Thêm được size đã hết hàng và số lượng vượt số còn lại vào giỏ | TC-204, TC-205 | TC-204.jpg, TC-204_2.jpg, TC-205.jpg, TC-205_2.jpg |
| BUG-12 | Tạo mã giảm giá sai phần trăm hoặc trùng mã chỉ báo lỗi chung chung | TC-405, TC-406, TC-412, TC-413 | TC-405.jpg, TC-406.jpg, TC-412.jpg, TC-413.jpg |
