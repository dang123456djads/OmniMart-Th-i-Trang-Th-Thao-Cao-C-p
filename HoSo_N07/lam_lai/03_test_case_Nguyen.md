---
buoc: M1
nguoi_viet: Trương Nguyễn Chí Nguyên
nguoi_ra_soat: Hà Doãn Quân
trang_thai: NHAP
---

# Test case của Trương Nguyễn Chí Nguyên

Có 16 ca. Trước khi chạy, mở hệ thống, nạp lại dữ liệu mẫu và xoá sản phẩm còn trong giỏ. Mọi tài khoản mẫu có mật khẩu 123456. Trang bán hàng ở http://localhost:5174, trang quản trị ở http://localhost:5173.

## [TC-301] Thêm hai size của cùng một sản phẩm vào giỏ

Khách thêm hai size của cùng một sản phẩm. Mỗi size phải nằm ở một dòng riêng với giá riêng, tạm tính là tổng của hai dòng.

Yêu cầu liên quan là YC-301. Ca có ưu tiên cao, thiết kế theo luồng chính.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

### Dữ liệu

[QA] Tồn kho & biến thể, size L giá 300.000₫ và size XL giá 350.000₫.

### Các bước

1. Mở sản phẩm, thêm size L vào giỏ, rồi thêm size XL vào giỏ.
2. Mở giỏ hàng.

### Kết quả mong đợi

Ở bước 1, mỗi lần thêm, trang báo đã thêm vào giỏ hàng. Ở bước 2, có hai dòng riêng, tạm tính 650.000₫.

## [TC-302] Tải lại trang thì giỏ hàng vẫn còn

Khách tải lại trang khi đang có hàng trong giỏ. Giỏ hàng phải còn nguyên sản phẩm và số lượng.

Yêu cầu liên quan là YC-302. Ca có ưu tiên trung bình, thiết kế theo luồng chính.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có [QA] Tồn kho & biến thể size L, số lượng 3.

### Dữ liệu

Tạm tính 900.000₫.

### Các bước

1. Mở giỏ hàng, xem số lượng và tạm tính.
2. Nhấn F5.

### Kết quả mong đợi

Ở bước 2, vẫn còn sản phẩm với số lượng 3, tạm tính 900.000₫.

## [TC-303] Tài khoản khác đăng nhập không thấy giỏ hàng của người trước

Hai người dùng chung một máy. Người đăng nhập sau không được thấy hàng trong giỏ của người trước.

Yêu cầu liên quan là YC-302. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có 1 sản phẩm [QA] Tồn kho & biến thể size L.

### Dữ liệu

Tài khoản thứ hai noaddress@gmail.com với mật khẩu 123456.

### Các bước

1. Bấm Logout.
2. Trên cùng trình duyệt, đăng nhập bằng noaddress@gmail.com.
3. Mở giỏ hàng.

### Kết quả mong đợi

Ở bước 3, giỏ hàng trống, không có sản phẩm của customer@gmail.com.

## [TC-304] Khách chưa đăng nhập không mua hàng và không thanh toán được

Khách chưa đăng nhập muốn mua hàng hoặc mở thẳng trang thanh toán. Hệ thống phải yêu cầu đăng nhập trước.

Yêu cầu liên quan là YC-303. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

Sản phẩm [QA] Tồn kho & biến thể.

### Các bước

1. Mở sản phẩm, bấm Đăng nhập để mua hàng.
2. Đóng thông báo, xem trang hiện ra.
3. Gõ vào thanh địa chỉ http://localhost:5174/checkout.

### Kết quả mong đợi

Ở bước 1, trang báo cần đăng nhập để mua hàng. Ở bước 2, chuyển tới trang đăng nhập. Ở bước 3, cũng bị chuyển tới trang đăng nhập.

## [TC-305] Trang thanh toán chọn sẵn địa chỉ mặc định và đổi được địa chỉ

Khách có hai địa chỉ. Trang thanh toán phải chọn sẵn địa chỉ mặc định và cho khách đổi sang địa chỉ kia.

Yêu cầu liên quan là YC-304. Ca có ưu tiên cao, thiết kế theo luồng chính.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ có 1 sản phẩm.

### Dữ liệu

Địa chỉ mặc định 12 Nguyễn Trãi, Thanh Xuân, Hà Nội. Địa chỉ thứ hai 96A Trần Phú, Hà Đông, Hà Nội.

### Các bước

1. Mở giỏ hàng, bấm Thanh toán ngay.
2. Bấm vào thẻ địa chỉ 96A Trần Phú.

### Kết quả mong đợi

Ở bước 1, địa chỉ 12 Nguyễn Trãi có nhãn Mặc định và được chọn sẵn. Ở bước 2, dấu chọn chuyển sang 96A Trần Phú.

## [TC-306] Thêm địa chỉ giao hàng đầu tiên

Khách chưa có địa chỉ nào thêm địa chỉ đầu tiên ngay khi thanh toán. Địa chỉ đó phải được chọn làm mặc định và vẫn còn ở lần sau.

Yêu cầu liên quan là YC-304. Ca có ưu tiên cao, thiết kế theo luồng chính.

### Chuẩn bị

Đã đăng nhập bằng noaddress@gmail.com (chưa có địa chỉ), giỏ có 1 sản phẩm.

### Dữ liệu

Họ tên Nguyễn Văn A, số điện thoại 0912345678, địa chỉ 100 Cầu Giấy, Hà Nội.

### Các bước

1. Mở giỏ hàng, bấm Thanh toán ngay.
2. Bấm Thêm địa chỉ mới, nhập dữ liệu, bấm Lưu địa chỉ.
3. Quay lại giỏ hàng, bấm Thanh toán ngay lần nữa.

### Kết quả mong đợi

Ở bước 2, trang báo thêm địa chỉ thành công, địa chỉ mới được chọn và có nhãn Mặc định. Ở bước 3, địa chỉ vừa thêm vẫn còn.

## [TC-307] Không lưu được địa chỉ toàn khoảng trắng

Khách chỉ gõ dấu cách vào các ô địa chỉ. Hệ thống phải coi như chưa nhập và không lưu.

Yêu cầu liên quan là YC-305. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập bằng noaddress@gmail.com, đang ở trang thanh toán.

### Dữ liệu

Ba dấu cách ở cả ba ô họ tên, số điện thoại, địa chỉ.

### Các bước

1. Bấm Thêm địa chỉ mới, nhập dữ liệu.
2. Bấm Lưu địa chỉ.

### Kết quả mong đợi

Ở bước 2, trang báo thông tin chưa hợp lệ, không có địa chỉ mới trong danh sách.

## [TC-308] Không lưu được địa chỉ có số điện thoại là chữ

Khách nhập số điện thoại nhận hàng bằng chữ. Hệ thống không được lưu vì shipper sẽ không gọi được.

Yêu cầu liên quan là YC-305. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập bằng noaddress@gmail.com, đang ở trang thanh toán.

### Dữ liệu

Họ tên Nguyễn Văn B, số điện thoại abc, địa chỉ 200 Cầu Giấy, Hà Nội.

### Các bước

1. Bấm Thêm địa chỉ mới, nhập dữ liệu.
2. Bấm Lưu địa chỉ.

### Kết quả mong đợi

Ở bước 2, trang báo số điện thoại không hợp lệ, không có địa chỉ mới trong danh sách.

## [TC-309] Phí vận chuyển đúng ở ba mức quanh 500.000₫

Đơn từ 500.000₫ được miễn phí vận chuyển, dưới mức đó thì tính 30.000₫. Ca này thử ba mức tiền ngay dưới, bằng và ngay trên 500.000₫.

Yêu cầu liên quan là YC-306 và YC-307. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống trước mỗi lần chạy.

### Dữ liệu

Lần 1 dùng [QA] Biên ship 499.999. Lần 2 dùng [QA] Biên ship 500.000. Lần 3 dùng [QA] Biên ship 500.001.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc phí vận chuyển và tổng thanh toán.
3. Chọn COD, bấm Xác nhận Đặt hàng, đọc tổng tiền của đơn mới ở trang Đơn hàng.

### Kết quả mong đợi

Ở lần 1, phí 30.000₫, tổng 529.999₫. Ở lần 2, miễn phí vận chuyển, tổng 500.000₫. Ở lần 3, miễn phí vận chuyển, tổng 500.001₫. Cả ba lần, tổng tiền ở trang Đơn hàng bằng tổng ở trang thanh toán.

## [TC-310] Đặt hàng chuyển khoản, chi tiết đơn hiện đúng thông tin đã chọn

Khách đặt hàng theo hình thức chuyển khoản và giao tới địa chỉ thứ hai. Đơn đã đặt phải ghi đúng địa chỉ và hình thức khách chọn.

Yêu cầu liên quan là YC-308. Ca có ưu tiên cao, thiết kế theo luồng chính.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có 1 sản phẩm [QA] Biên ship 500.000.

### Dữ liệu

Địa chỉ 96A Trần Phú, Hà Đông, Hà Nội. Hình thức Chuyển khoản Ngân hàng.

### Các bước

1. Mở trang thanh toán từ giỏ hàng, chọn địa chỉ và hình thức theo dữ liệu.
2. Xem thông tin ngân hàng, bấm Xác nhận Đặt hàng.
3. Mở Xem chi tiết ở đơn vừa đặt.

### Kết quả mong đợi

Ở bước 1, hiện thông tin tài khoản ngân hàng để chuyển khoản. Ở bước 2, trang báo đặt hàng thành công, giỏ hàng trống, đơn mới ở trạng thái Đang xử lý, tổng 500.000₫. Ở bước 3, chi tiết đơn hiện địa chỉ 96A Trần Phú và hình thức chuyển khoản.

## [TC-311] Không đặt được hàng khi chưa có địa chỉ

Khách bấm đặt hàng khi chưa có địa chỉ nhận. Hệ thống phải chặn lại, báo lý do và không tạo đơn.

Yêu cầu liên quan là YC-309. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập bằng noaddress@gmail.com (chưa có địa chỉ, chưa có đơn). Giỏ có 1 sản phẩm [QA] Tồn kho & biến thể size L.

### Dữ liệu

Không thêm địa chỉ.

### Các bước

1. Mở trang thanh toán từ giỏ hàng.
2. Bấm Xác nhận Đặt hàng.
3. Mở trang Đơn hàng.

### Kết quả mong đợi

Ở bước 2, trang báo cần chọn địa chỉ giao hàng, không báo đặt hàng thành công. Ở bước 3, không có đơn nào.

## [TC-312] Không đặt được quá số hàng còn lại

Khách đặt nhiều hơn số hàng cửa hàng đang có. Hệ thống phải từ chối và giữ nguyên số tồn.

Yêu cầu liên quan là YC-310. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Giỏ hàng trống. Trang bán hàng đăng nhập bằng customer@gmail.com, trang quản trị đăng nhập bằng dang@gmail.com.

### Dữ liệu

[QA] Tồn kho & biến thể, size M còn 1. Số lượng đặt là 2.

### Các bước

1. Ở trang quản trị, mở Sản phẩm, mở phần Biến thể của sản phẩm, ghi lại số tồn size M.
2. Ở trang bán hàng, thêm size M số lượng 2 vào giỏ rồi đặt hàng COD. Nếu bị chặn sớm hơn thì ghi lại bị chặn ở bước nào.
3. Ở trang quản trị, tải lại phần Biến thể, xem số tồn size M.

### Kết quả mong đợi

Ở bước 1, size M còn 1. Ở bước 2, không đặt được, trang báo không đủ hàng. Ở bước 3, size M vẫn còn 1.

## [TC-313] Tăng giảm số lượng trong giỏ thì tạm tính thay đổi theo

Khách tăng rồi giảm số lượng của một sản phẩm trong giỏ. Tạm tính phải cập nhật ngay, sản phẩm còn lại không bị ảnh hưởng.

Yêu cầu liên quan là YC-301. Ca có ưu tiên cao, thiết kế theo luồng chính.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có [QA] Tồn kho & biến thể size L và size XL, mỗi size số lượng 1.

### Dữ liệu

Size L giá 300.000₫, size XL giá 350.000₫, tạm tính ban đầu 650.000₫.

### Các bước

1. Mở giỏ hàng, bấm dấu cộng ở dòng giá 300.000₫.
2. Bấm dấu trừ ở dòng đó.

### Kết quả mong đợi

Ở bước 1, số lượng dòng này là 2, tạm tính 950.000₫. Ở bước 2, số lượng trở lại 1, tạm tính 650.000₫. Dòng size XL luôn giữ số lượng 1.

## [TC-314] Xoá sản phẩm khỏi giỏ hàng

Khách xoá lần lượt từng sản phẩm trong giỏ. Chỉ dòng được xoá mất đi, xoá hết thì giỏ trống.

Yêu cầu liên quan là YC-301. Ca có ưu tiên cao, thiết kế theo luồng chính.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có [QA] Tồn kho & biến thể size L và size XL, mỗi size số lượng 1.

### Dữ liệu

Size L giá 300.000₫, size XL giá 350.000₫, tạm tính ban đầu 650.000₫.

### Các bước

1. Mở giỏ hàng, bấm biểu tượng thùng rác ở dòng size XL.
2. Bấm biểu tượng thùng rác ở dòng size L.

### Kết quả mong đợi

Ở bước 1, chỉ còn dòng size L, tạm tính 300.000₫. Ở bước 2, trang cho biết giỏ hàng đang trống.

## [TC-315] Đặt hàng thành công thì số tồn giảm đúng số đã mua

Khách mua một sản phẩm còn hàng. Số tồn trên trang quản trị phải giảm đúng bằng số khách đã mua.

Yêu cầu liên quan là YC-310. Ca có ưu tiên cao, thiết kế theo luồng chính.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Giỏ hàng trống. Trang bán hàng đăng nhập bằng customer@gmail.com, trang quản trị đăng nhập bằng dang@gmail.com.

### Dữ liệu

[QA] Tồn kho & biến thể, size L còn 100. Số lượng đặt là 1.

### Các bước

1. Ở trang quản trị, mở Sản phẩm, mở phần Biến thể của sản phẩm, ghi lại số tồn size L.
2. Ở trang bán hàng, thêm size L số lượng 1 vào giỏ, đặt hàng COD.
3. Ở trang quản trị, tải lại phần Biến thể, xem số tồn size L.

### Kết quả mong đợi

Ở bước 1, size L còn 100. Ở bước 2, đặt hàng thành công. Ở bước 3, size L còn 99.

## [TC-804] Luồng mã giảm giá: admin tạo mã, khách dùng mã, admin xoá mã

Admin tạo mã giảm giá mới, khách nhìn thấy và dùng được. Khi admin xoá mã thì khách không còn dùng được nữa.

Yêu cầu liên quan là YC-307, YC-402 và YC-404. Ca có ưu tiên cao, thiết kế theo luồng hệ thống.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu, giỏ hàng trống. Dùng hai trình duyệt.

### Dữ liệu

Mã TEST_V15 giảm 15%, giảm tối đa 40.000₫, đơn tối thiểu 200.000₫, hạn 31/12/2027. [QA] Tồn kho & biến thể size L giá 300.000₫. Admin dang@gmail.com, khách customer@gmail.com.

### Các bước

1. Admin mở Mã giảm giá, tạo mã TEST_V15 theo dữ liệu.
2. Khách mở trang Mã Giảm Giá.
3. Khách thêm sản phẩm vào giỏ, mở trang thanh toán, áp mã TEST_V15.
4. Khách chọn COD, đặt hàng, xem tổng tiền đơn mới.
5. Admin xoá mã TEST_V15 và xác nhận.
6. Khách tải lại trang Mã Giảm Giá. Thêm lại sản phẩm vào giỏ, mở trang thanh toán, áp mã TEST_V15.

### Kết quả mong đợi

Ở bước 1, trang báo "Tạo mã giảm giá thành công!". Danh sách của admin có cả mã EXPIRED với nhãn Hết hạn. Ở bước 2, khách thấy TEST_V15. Ở bước 3, giảm 40.000₫ vì 15% là 45.000₫ vượt mức tối đa, phí 30.000₫, tổng 290.000₫.

Ở bước 4, đơn mới có tổng 290.000₫. Ở bước 5, mã biến mất khỏi danh sách của admin. Ở bước 6, khách không còn thấy mã, áp mã thì báo "Voucher không tồn tại".

