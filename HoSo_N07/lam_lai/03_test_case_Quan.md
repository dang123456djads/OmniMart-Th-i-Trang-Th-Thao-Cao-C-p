---
buoc: M1
nguoi_viet: Hà Doãn Quân
nguoi_ra_soat: Lê Quang Trường
trang_thai: NHAP
---

# Test case của Hà Doãn Quân

Có 28 ca. Trước khi chạy, mở hệ thống, nạp lại dữ liệu mẫu và xoá sản phẩm còn trong giỏ. Mọi tài khoản mẫu có mật khẩu 123456. Trang bán hàng ở http://localhost:5174, trang quản trị ở http://localhost:5173.

## [TC-201] Tìm sản phẩm theo tên trên trang chủ khi chưa đăng nhập

Khách chưa đăng nhập vào trang chủ để tìm hàng. Trang phải mở bình thường và chỉ hiện các sản phẩm có tên khớp với từ khoá.

Yêu cầu liên quan là YC-201. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

Từ khoá [QA].

### Các bước

1. Mở trang chủ.
2. Gõ [QA] vào ô tìm kiếm.

### Kết quả mong đợi

Ở bước 1, trang mở được, không bị yêu cầu đăng nhập, có danh mục All, Giày, Quần áo, Phụ kiện. Ở bước 2, chỉ còn 8 sản phẩm có tên chứa [QA].

## [TC-202] Lọc danh mục con không có sản phẩm rồi bỏ lọc

Khách lọc theo một danh mục con chưa có sản phẩm. Trang phải báo là chưa có sản phẩm, và khi bỏ lọc thì danh sách trở lại như cũ.

Yêu cầu liên quan là YC-202. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

Danh mục cha Phụ kiện, danh mục con [QA] Danh mục rỗng.

### Các bước

1. Mở trang Categories, chọn Phụ kiện, ghi lại số sản phẩm.
2. Bấm danh mục con [QA] Danh mục rỗng.
3. Bấm lại danh mục con đó lần nữa.

### Kết quả mong đợi

Ở bước 2, hiện 0 sản phẩm và câu "Hiện chưa có sản phẩm nào thuộc mục này". Ở bước 3, số sản phẩm trở lại như bước 1.

## [TC-203] Đổi size thì giá đổi theo

Một sản phẩm có size giá khác nhau. Khi khách đổi size, giá trên trang phải đổi theo đúng size đó.

Yêu cầu liên quan là YC-203. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

Sản phẩm [QA] Tồn kho & biến thể, size L giá 300.000₫, size XL giá 350.000₫.

### Các bước

1. Tìm và mở sản phẩm.
2. Chọn size L, xem giá.
3. Chọn size XL, xem giá.

### Kết quả mong đợi

Ở bước 1, trang hiện tên, ảnh, giá, size, màu và phần đánh giá. Ở bước 2, giá là 300.000₫. Ở bước 3, giá là 350.000₫.

## [TC-204] Không thêm được size đã hết hàng vào giỏ

Khách chọn một size đã hết hàng. Hệ thống không được cho thêm vào giỏ.

Yêu cầu liên quan là YC-204. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

### Dữ liệu

Sản phẩm [QA] Tồn kho & biến thể, size S, tồn kho 0.

### Các bước

1. Mở sản phẩm, chọn size S.
2. Bấm Thêm vào giỏ hàng.
3. Mở giỏ hàng.

### Kết quả mong đợi

Ở bước 2, nút bị khoá hoặc trang báo size này đã hết hàng. Ở bước 3, giỏ hàng vẫn trống.

## [TC-205] Không chọn được số lượng nhiều hơn số còn lại

Size khách chọn chỉ còn một sản phẩm. Hệ thống không được cho chọn nhiều hơn số còn lại.

Yêu cầu liên quan là YC-204. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

### Dữ liệu

Sản phẩm [QA] Tồn kho & biến thể, size M, tồn kho 1.

### Các bước

1. Mở sản phẩm, chọn size M.
2. Bấm dấu cộng để tăng số lượng lên 2.
3. Bấm Thêm vào giỏ hàng, mở giỏ hàng.

### Kết quả mong đợi

Ở bước 2, số lượng không vượt quá 1, hoặc trang báo chỉ còn 1 sản phẩm. Ở bước 3, giỏ có nhiều nhất 1 sản phẩm size M.

## [TC-206] Không tạo được sản phẩm có giá âm

Admin gõ nhầm giá sản phẩm thành số âm. Hệ thống không được tạo sản phẩm này.

Yêu cầu liên quan là YC-205. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Dữ liệu

Tên TEST_SP_GIA_AM, giá -10000, danh mục Giày Sneaker.

### Các bước

1. Mở Sản phẩm, bấm Thêm sản phẩm.
2. Nhập dữ liệu, bấm lưu.
3. Đóng biểu mẫu, tải lại trang, tìm TEST_SP_GIA_AM.

### Kết quả mong đợi

Ở bước 2, trang không báo thêm sản phẩm thành công. Ở bước 3, không có sản phẩm TEST_SP_GIA_AM.

## [TC-207] Thêm danh mục mới thành công

Admin thêm một danh mục có đủ tên và mô tả. Danh mục mới phải được tạo và hiện trong danh sách.

Yêu cầu liên quan là YC-206. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Dữ liệu

Tên TEST_DM_01, mô tả Danh mục kiểm thử.

### Các bước

1. Mở Danh mục, bấm Thêm danh mục.
2. Nhập dữ liệu, bấm Tạo danh mục.

### Kết quả mong đợi

Ở bước 2, trang báo thêm danh mục thành công và có thẻ TEST_DM_01 trong danh sách.

## [TC-208] CSKH không quản lý được sản phẩm, danh mục

CSKH không phụ trách sản phẩm. CSKH không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được gì.

Yêu cầu liên quan là YC-207. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

cskh@gmail.com, mật khẩu 123456. Tên danh mục thử là TEST_DM_CSKH.

### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/products, rồi http://localhost:5173/admin/categories. Xem danh sách trên từng trang.
3. Ở trang danh mục, bấm Thêm danh mục, nhập TEST_DM_CSKH, bấm Tạo danh mục.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Danh mục.

### Kết quả mong đợi

Ở bước 1, không có mục Sản phẩm và Danh mục. Ở bước 2, không thấy sản phẩm và danh mục nào. Ở bước 3, không thêm được danh mục. Ở bước 4, không có TEST_DM_CSKH.

## [TC-209] Tìm từ khoá không có thì không hiện sản phẩm nào

Khách tìm một tên không có trong cửa hàng. Trang không được hiện sản phẩm không liên quan.

Yêu cầu liên quan là YC-201. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

Từ khoá khongtontai123.

### Các bước

1. Mở trang chủ.
2. Gõ khongtontai123 vào ô tìm kiếm.

### Kết quả mong đợi

Ở bước 2, không còn sản phẩm nào.

## [TC-210] Không tạo được danh mục khi để trống tên

Tên danh mục là bắt buộc. Admin bỏ trống tên thì trang phải nhắc và không tạo danh mục.

Yêu cầu liên quan là YC-206. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Dữ liệu

Tên danh mục để trống.

### Các bước

1. Mở Danh mục, bấm Thêm danh mục.
2. Để trống tên, bấm Tạo danh mục.
3. Đóng biểu mẫu, xem lại danh sách.

### Kết quả mong đợi

Ở bước 2, trang yêu cầu nhập tên. Ở bước 3, không có danh mục mới nào.

## [TC-211] Shipper không quản lý được sản phẩm, danh mục

Shipper không phụ trách sản phẩm. Shipper không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được gì.

Yêu cầu liên quan là YC-207. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

shipper@gmail.com, mật khẩu 123456. Tên danh mục thử là TEST_DM_SHIP.

### Các bước

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/products, rồi http://localhost:5173/admin/categories. Xem danh sách trên từng trang.
3. Ở trang danh mục, bấm Thêm danh mục, nhập TEST_DM_SHIP, bấm Tạo danh mục.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Danh mục.

### Kết quả mong đợi

Ở bước 1, không có mục Sản phẩm và Danh mục. Ở bước 2, không thấy sản phẩm và danh mục nào. Ở bước 3, không thêm được danh mục. Ở bước 4, không có TEST_DM_SHIP.

## [TC-212] Lọc sản phẩm theo danh mục trên trang chủ

Khách chưa đăng nhập bấm vào một danh mục trên trang chủ. Trang chỉ được hiện các sản phẩm thuộc danh mục đó.

Yêu cầu liên quan là YC-201. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

Danh mục Giày và danh mục Phụ kiện.

### Các bước

1. Mở trang chủ, xem các sản phẩm khi đang chọn All.
2. Bấm Giày.
3. Bấm Phụ kiện.
4. Bấm All.

### Kết quả mong đợi

Ở bước 2, chỉ có các mẫu giày. Ở bước 3, chỉ có phụ kiện như balo, túi, mũ, tất. Ở bước 4, danh sách trở lại như bước 1.

## [TC-401] Khách xem mã giảm giá còn hạn và sao chép mã

Khách chưa đăng nhập xem các mã giảm giá đang có. Trang chỉ được hiện mã còn hạn, và khách sao chép được mã để dùng.

Yêu cầu liên quan là YC-401. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu trong ngày, vì mã TODAY hết hạn vào cuối ngày. Chưa đăng nhập.

### Dữ liệu

Năm mã còn hạn là VALID10, MIN300, CAP50, TODAY, PCT100. Mã đã hết hạn là EXPIRED.

### Các bước

1. Bấm Mã Giảm Giá trên thanh menu.
2. Xem danh sách mã.
3. Bấm Sao chép ở mã VALID10.

### Kết quả mong đợi

Ở bước 1, trang mở được, không bị yêu cầu đăng nhập. Ở bước 2, có đủ 5 mã còn hạn, không có mã EXPIRED. Ở bước 3, trang báo "Đã sao chép mã: VALID10".

## [TC-402] Áp mã giảm 10%, gõ chữ thường vẫn nhận

Khách gõ mã giảm giá bằng chữ thường khi thanh toán. Hệ thống vẫn nhận mã và giảm đúng phần trăm.

Yêu cầu liên quan là YC-402. Ca có ưu tiên cao, thiết kế theo bảng quyết định.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

### Dữ liệu

[QA] Tồn kho & biến thể size L giá 300.000₫, mã valid10 viết thường, giảm 10%.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở giỏ hàng, bấm Thanh toán ngay.
2. Nhập mã, bấm Áp dụng.
3. Đọc số tiền giảm, phí vận chuyển và tổng thanh toán.

### Kết quả mong đợi

Ở bước 2, trang nhận mã. Ở bước 3, giảm 30.000₫, phí 30.000₫, tổng 300.000₫.

## [TC-403] Không áp được mã khi đơn chưa đủ giá trị tối thiểu

Mã MIN300 chỉ dùng cho đơn từ 300.000₫. Đơn 200.000₫ chưa đủ nên phải bị từ chối.

Yêu cầu liên quan là YC-403. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

### Dữ liệu

Mã MIN300 giảm 10%, đơn tối thiểu 300.000₫. Sản phẩm [QA] Không có giá VIP, giá 200.000₫.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Nhập MIN300, bấm Áp dụng.
3. Đọc thông báo và tổng thanh toán.

### Kết quả mong đợi

Ở bước 3, trang báo "Đơn hàng cần tối thiểu 300,000₫ để dùng voucher này", tổng vẫn là 230.000₫.

## [TC-404] Không áp được mã đã hết hạn

Khách nhập một mã đã hết hạn. Trang phải từ chối, nói rõ lý do và giữ nguyên tổng tiền.

Yêu cầu liên quan là YC-403. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có 1 sản phẩm [QA] Không có giá VIP, giá 200.000₫.

### Dữ liệu

Mã EXPIRED.

### Các bước

1. Mở trang thanh toán từ giỏ hàng.
2. Nhập EXPIRED, bấm Áp dụng.

### Kết quả mong đợi

Ở bước 2, trang báo "Voucher đã hết hạn", tổng vẫn là 230.000₫.

## [TC-405] Không tạo được mã giảm giá 0%

Admin nhập nhầm phần trăm giảm thành 0. Hệ thống phải từ chối và nói rõ phần trăm phải từ 1 đến 100.

Yêu cầu liên quan là YC-405. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Dữ liệu

Mã TEST_V0, giảm 0%, hạn dùng 31/12/2027.

### Các bước

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập dữ liệu, bấm Tạo Voucher, đọc thông báo.
3. Tải lại trang, tìm TEST_V0.

### Kết quả mong đợi

Ở bước 2, bị từ chối, thông báo cho biết phần trăm giảm phải từ 1 đến 100. Ở bước 3, không có mã TEST_V0.

## [TC-406] Không tạo được mã giảm giá trùng

Admin tạo một mã giảm giá đã có. Hệ thống phải báo mã bị trùng và không tạo thêm.

Yêu cầu liên quan là YC-405. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com. Mã VALID10 đã có.

### Dữ liệu

Mã VALID10, giảm 10%, hạn dùng 31/12/2027.

### Các bước

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập dữ liệu, bấm Tạo Voucher, đọc thông báo.
3. Tải lại trang, đếm số mã VALID10.

### Kết quả mong đợi

Ở bước 2, bị từ chối, thông báo cho biết mã đã tồn tại. Ở bước 3, chỉ có một mã VALID10.

## [TC-407] Thủ kho không quản lý được mã giảm giá

Chỉ admin phụ trách mã giảm giá. Thủ kho không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được mã.

Yêu cầu liên quan là YC-406. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

thukho@gmail.com, mật khẩu 123456. Mã thử là TEST_THUKHO, giảm 10%, hạn 31/12/2027.

### Các bước

1. Đăng nhập trang quản trị bằng thukho@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/vouchers, xem danh sách.
3. Bấm Thêm mã mới, nhập TEST_THUKHO theo dữ liệu, bấm Tạo Voucher.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Mã giảm giá.

### Kết quả mong đợi

Ở bước 1, không có mục Mã giảm giá. Ở bước 2, không thấy mã nào. Ở bước 3, không thêm được mã. Ở bước 4, không có TEST_THUKHO.

## [TC-408] Mã có mức giảm tối đa thì không giảm quá mức đó

Mã CAP50 giảm 20% nhưng tối đa 50.000₫. Với đơn 500.000₫, 20% là 100.000₫ nên chỉ được giảm 50.000₫.

Yêu cầu liên quan là YC-402. Ca có ưu tiên cao, thiết kế theo bảng quyết định.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

### Dữ liệu

[QA] Biên ship 500.000, mã CAP50 giảm 20%, tối đa 50.000₫.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở giỏ hàng, bấm Thanh toán ngay.
2. Nhập mã, bấm Áp dụng.
3. Đọc số tiền giảm, phí vận chuyển và tổng thanh toán.

### Kết quả mong đợi

Ở bước 3, giảm đúng 50.000₫, miễn phí vận chuyển, tổng 450.000₫.

## [TC-409] Mã giảm 100% không trừ vào phí vận chuyển

Mã PCT100 giảm hết tiền hàng. Khách vẫn phải trả phí vận chuyển.

Yêu cầu liên quan là YC-402. Ca có ưu tiên cao, thiết kế theo bảng quyết định.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

### Dữ liệu

[QA] Tồn kho & biến thể size L giá 300.000₫, mã PCT100 giảm 100%.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở giỏ hàng, bấm Thanh toán ngay.
2. Nhập mã, bấm Áp dụng.
3. Đọc số tiền giảm, phí vận chuyển và tổng thanh toán.

### Kết quả mong đợi

Ở bước 3, giảm 300.000₫, phí vẫn là 30.000₫, tổng 30.000₫.

## [TC-410] Áp được mã khi đơn vừa đủ giá trị tối thiểu

Mã MIN300 chỉ dùng cho đơn từ 300.000₫. Đơn đúng 300.000₫ là vừa đủ nên phải áp được.

Yêu cầu liên quan là YC-402 và YC-403. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

### Dữ liệu

Mã MIN300 giảm 10%, đơn tối thiểu 300.000₫. Sản phẩm [QA] Tồn kho & biến thể size L, giá 300.000₫.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Nhập MIN300, bấm Áp dụng.
3. Đọc thông báo và tổng thanh toán.

### Kết quả mong đợi

Ở bước 3, áp được mã, giảm 30.000₫, tổng 300.000₫.

## [TC-411] Không áp được mã không tồn tại

Khách nhập một mã không có thật. Trang phải từ chối, nói rõ lý do và giữ nguyên tổng tiền.

Yêu cầu liên quan là YC-403. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có 1 sản phẩm [QA] Không có giá VIP, giá 200.000₫.

### Dữ liệu

Mã KHONGTONTAI.

### Các bước

1. Mở trang thanh toán từ giỏ hàng.
2. Nhập KHONGTONTAI, bấm Áp dụng.

### Kết quả mong đợi

Ở bước 2, trang báo "Voucher không tồn tại", tổng vẫn là 230.000₫.

## [TC-412] Không tạo được mã giảm giá 101%

Admin nhập nhầm phần trăm giảm thành 101. Hệ thống phải từ chối và nói rõ phần trăm phải từ 1 đến 100.

Yêu cầu liên quan là YC-405. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Dữ liệu

Mã TEST_V101, giảm 101%, hạn dùng 31/12/2027.

### Các bước

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập dữ liệu, bấm Tạo Voucher, đọc thông báo.
3. Tải lại trang, tìm TEST_V101.

### Kết quả mong đợi

Ở bước 2, bị từ chối, thông báo cho biết phần trăm giảm phải từ 1 đến 100. Ở bước 3, không có mã TEST_V101.

## [TC-413] Không tạo được mã giảm giá 150%

Admin nhập nhầm phần trăm giảm thành 150. Hệ thống phải từ chối và nói rõ phần trăm phải từ 1 đến 100.

Yêu cầu liên quan là YC-405. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Dữ liệu

Mã TEST_V150, giảm 150%, hạn dùng 31/12/2027.

### Các bước

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập dữ liệu, bấm Tạo Voucher, đọc thông báo.
3. Tải lại trang, tìm TEST_V150.

### Kết quả mong đợi

Ở bước 2, bị từ chối, thông báo cho biết phần trăm giảm phải từ 1 đến 100. Ở bước 3, không có mã TEST_V150.

## [TC-414] CSKH không quản lý được mã giảm giá

Chỉ admin phụ trách mã giảm giá. CSKH không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được mã.

Yêu cầu liên quan là YC-406. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

cskh@gmail.com, mật khẩu 123456. Mã thử là TEST_CSKH, giảm 10%, hạn 31/12/2027.

### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/vouchers, xem danh sách.
3. Bấm Thêm mã mới, nhập TEST_CSKH theo dữ liệu, bấm Tạo Voucher.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Mã giảm giá.

### Kết quả mong đợi

Ở bước 1, không có mục Mã giảm giá. Ở bước 2, không thấy mã nào. Ở bước 3, không thêm được mã. Ở bước 4, không có TEST_CSKH.

## [TC-415] Shipper không quản lý được mã giảm giá

Chỉ admin phụ trách mã giảm giá. Shipper không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được mã.

Yêu cầu liên quan là YC-406. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

shipper@gmail.com, mật khẩu 123456. Mã thử là TEST_SHIPPER, giảm 10%, hạn 31/12/2027.

### Các bước

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/vouchers, xem danh sách.
3. Bấm Thêm mã mới, nhập TEST_SHIPPER theo dữ liệu, bấm Tạo Voucher.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Mã giảm giá.

### Kết quả mong đợi

Ở bước 1, không có mục Mã giảm giá. Ở bước 2, không thấy mã nào. Ở bước 3, không thêm được mã. Ở bước 4, không có TEST_SHIPPER.

## [TC-805] Luồng sản phẩm: thủ kho thêm, khách tìm thấy, thủ kho xoá

Thủ kho thêm một sản phẩm và khách tìm thấy ngay trên trang bán hàng. Khi thủ kho xoá thì khách không còn thấy sản phẩm đó.

Yêu cầu liên quan là YC-201, YC-205 và YC-207. Ca có ưu tiên cao, thiết kế theo luồng hệ thống.

### Chuẩn bị

Đã nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

### Dữ liệu

Sản phẩm TEST_SP_01, giá 250000, danh mục Giày Sneaker. Thủ kho thukho@gmail.com ở trang quản trị. Khách chưa đăng nhập ở trang bán hàng.

### Các bước

1. Thủ kho đăng nhập trang quản trị, mở Sản phẩm, bấm Thêm sản phẩm, nhập dữ liệu, bấm lưu.
2. Khách mở trang chủ, tìm TEST_SP_01, mở sản phẩm.
3. Thủ kho bấm Gỡ bỏ ở TEST_SP_01 rồi chờ quá 3 giây.
4. Thủ kho bấm Gỡ bỏ, bấm tiếp Xác nhận xóa? ngay.
5. Khách tải lại trang chủ, tìm lại TEST_SP_01.

### Kết quả mong đợi

Ở bước 1, trang báo "Thêm sản phẩm thành công!", sản phẩm có trong danh sách. Ở bước 2, khách thấy sản phẩm, giá 250.000₫. Ở bước 3, nút trở lại Gỡ bỏ, sản phẩm chưa bị xoá.

Ở bước 4, sản phẩm biến mất khỏi danh sách. Ở bước 5, không còn tìm thấy sản phẩm.

