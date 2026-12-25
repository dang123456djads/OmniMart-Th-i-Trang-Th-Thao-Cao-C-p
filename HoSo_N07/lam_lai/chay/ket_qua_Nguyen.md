# Kết quả chạy phần của Trương Nguyễn Chí Nguyên

Kết quả lấy từ lượt chạy ngày 24/12/2026, cách chạy ghi ở `prompt/cau_hinh.md`. Bạn không phải chạy lại. Hãy đọc qua một lượt trước khi đưa lên Jira, thấy chỗ nào không đúng thì sửa hoặc hỏi Đăng.

Ảnh nằm trong thư mục `anh_chay_thu`.

## Các ca

| Ca | Tên ca | Kết quả | Bug gặp | Kết quả thực tế | Tên ảnh |
|---|---|---|---|---|---|
| TC-301 | Thêm hai size của cùng một sản phẩm vào giỏ | Đạt |  | Có hai dòng riêng 300.000₫ và 350.000₫, tạm tính 650.000₫. | TC-301.jpg |
| TC-302 | Tải lại trang thì giỏ hàng vẫn còn | Đạt |  | Tải lại vẫn còn 3 sản phẩm, tạm tính 900.000₫. | TC-302.jpg |
| TC-303 | Tài khoản khác đăng nhập không thấy giỏ hàng của người trước | Không đạt | BUG-13 | Giỏ của noaddress vẫn có 1 sản phẩm của customer. | TC-303.jpg |
| TC-304 | Khách chưa đăng nhập bấm mua hàng thì được yêu cầu đăng nhập | Đạt |  | Hộp thoại ghi "Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!", sau đó tới trang đăng nhập. | TC-304.jpg |
| TC-305 | Trang thanh toán chọn sẵn địa chỉ mặc định và đổi được địa chỉ | Đạt |  | 12 Nguyễn Trãi có nhãn Mặc định và được chọn sẵn. Bấm 96A Trần Phú thì dấu chọn chuyển sang. | TC-305_2.jpg |
| TC-306 | Thêm địa chỉ giao hàng đầu tiên | Đạt |  | Trang báo "Thêm địa chỉ giao hàng thành công!", địa chỉ có nhãn Mặc định. Quay lại vẫn còn. | TC-306.jpg |
| TC-307 | Không lưu được địa chỉ toàn khoảng trắng | Không đạt | BUG-14 | Trang báo "Thêm địa chỉ giao hàng thành công!", danh sách có một thẻ địa chỉ trống. | TC-307.jpg |
| TC-308 | Không lưu được địa chỉ có số điện thoại là chữ | Không đạt | BUG-14 | Trang báo thêm thành công, danh sách có địa chỉ với số điện thoại abc. | TC-308.jpg |
| TC-309 | Đơn ngay dưới 500.000₫ thì tính phí vận chuyển 30.000₫ | Đạt |  | Trang thanh toán ghi phí vận chuyển 30.000₫, tổng 529.999₫. Đơn mới cũng 529.999₫. | TC-309.jpg, TC-309_2.jpg |
| TC-310 | Đặt hàng chuyển khoản, chi tiết đơn hiện đúng thông tin đã chọn | Không đạt | BUG-15 | Bước 1 và 2 đúng, đơn mới tổng 500.000₫. Bước 3 chi tiết đơn ghi người nhận Minh Tú (Demo), địa chỉ Số 1 Đại Cồ Việt và hình thức COD, khác hẳn những gì đã chọn. | TC-310.jpg, TC-310_2.jpg |
| TC-311 | Không đặt được hàng khi chưa có địa chỉ | Đạt |  | Trang báo "Vui lòng chọn hoặc thêm địa chỉ nhận hàng". Trang Đơn hàng ghi chưa có đơn nào. | TC-311.jpg |
| TC-312 | Không đặt được quá số hàng còn lại | Không đạt | BUG-16 | Không bị chặn ở bước nào. Đặt được 2 sản phẩm size M, đơn 600.000₫. Trang quản trị vẫn ghi size M còn 1. | TC-312_2.jpg, TC-312_3.jpg |
| TC-313 | Tăng giảm số lượng trong giỏ thì tạm tính thay đổi theo | Đạt |  | Tăng thì số lượng 2, tạm tính 950.000₫. Giảm thì về 1, tạm tính 650.000₫. Dòng size XL giữ nguyên. | TC-313.jpg |
| TC-314 | Xoá sản phẩm khỏi giỏ hàng | Đạt |  | Xoá size XL thì còn 300.000₫. Xoá nốt thì hiện "Giỏ hàng của bạn trống". | TC-314_2.jpg |
| TC-315 | Đặt hàng thành công thì số tồn giảm đúng số đã mua | Không đạt | BUG-16 | Đặt hàng thành công nhưng số tồn size L vẫn là 100. | TC-315.jpg, TC-315_2.jpg |
| TC-316 | Phí vận chuyển ở giỏ hàng khớp với trang thanh toán | Không đạt | BUG-51 | Giỏ hàng ghi phí Miễn phí, tổng 300.000₫. Trang thanh toán ghi phí 30.000₫, tổng 330.000₫. | TC-316.jpg, TC-316_2.jpg |
| TC-317 | Khách chưa đăng nhập không mở được trang thanh toán | Đạt |  | Chuyển tới trang đăng nhập kèm câu "Vui lòng đăng nhập để thanh toán". | TC-317.jpg |
| TC-318 | Đơn đúng 500.000₫ thì được miễn phí vận chuyển | Đạt |  | Trang thanh toán ghi miễn phí vận chuyển, tổng 500.000₫. Đơn mới cũng 500.000₫. | TC-318.jpg |
| TC-319 | Đơn ngay trên 500.000₫ thì được miễn phí vận chuyển | Đạt |  | Trang thanh toán ghi miễn phí vận chuyển, tổng 500.001₫. Đơn mới cũng 500.001₫. | TC-319.jpg |
| TC-804 | Luồng mã giảm giá: admin tạo mã, khách dùng mã, admin xoá mã | Đạt |  | Tạo mã thành công, khách thấy mã. Áp mã giảm 40.000₫, tổng 290.000₫, đơn mới cũng 290.000₫. Xoá mã thì khách không thấy nữa, nhập lại thì báo "Voucher không tồn tại". | TC-804_3.jpg, TC-804_5.jpg |

## Các bug

| Bug | Tên bug | Gặp ở ca | Tên ảnh |
|---|---|---|---|
| BUG-13 | Tài khoản đăng nhập sau thấy giỏ hàng của người trước | TC-303 | TC-303.jpg |
| BUG-14 | Lưu được địa chỉ toàn khoảng trắng và số điện thoại là chữ | TC-307, TC-308 | TC-307.jpg, TC-308.jpg |
| BUG-15 | Chi tiết đơn không hiện đúng địa chỉ và hình thức chuyển khoản đã chọn | TC-310 | TC-310.jpg, TC-310_2.jpg |
| BUG-16 | Đặt được nhiều hơn số hàng còn lại và số tồn không giảm | TC-312, TC-315 | TC-312_2.jpg, TC-312_3.jpg, TC-315.jpg, TC-315_2.jpg |
| BUG-51 | Giỏ hàng ghi miễn phí vận chuyển nhưng trang thanh toán tính 30.000₫ | TC-316 | TC-316.jpg, TC-316_2.jpg |
