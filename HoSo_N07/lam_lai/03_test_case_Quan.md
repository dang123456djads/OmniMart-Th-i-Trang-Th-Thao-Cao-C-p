---
buoc: M1
nguoi_viet: Hà Doãn Quân
nguoi_ra_soat: Lê Quang Trường
trang_thai: NHAP
---

# Test case của Hà Doãn Quân

Có 16 ca. Trước khi chạy, mở hệ thống, nạp lại dữ liệu mẫu và xoá sản phẩm còn trong giỏ. Mọi tài khoản mẫu có mật khẩu 123456. Trang bán hàng ở http://localhost:5174, trang quản trị ở http://localhost:5173.

## [TC-201] Tìm sản phẩm theo tên trên trang chủ khi chưa đăng nhập

Khách chưa đăng nhập vào trang chủ để tìm hàng. Trang phải mở bình thường và chỉ hiện các sản phẩm có tên khớp với từ khoá.

Yêu cầu liên quan là YC-201. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

Từ khoá [QA] có kết quả, từ khoá khongtontai123 không có kết quả.

### Các bước

1. Mở trang chủ.
2. Gõ [QA] vào ô tìm kiếm.
3. Xoá từ khoá, gõ khongtontai123.

### Kết quả mong đợi

Ở bước 1, trang mở được, không bị yêu cầu đăng nhập, có danh mục All, Giày, Quần áo, Phụ kiện. Ở bước 2, chỉ còn 8 sản phẩm có tên chứa [QA]. Ở bước 3, không còn sản phẩm nào.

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

Admin gõ nhầm giá sản phẩm thành số âm. Hệ thống phải báo rõ giá sai và không tạo sản phẩm.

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

Ở bước 2, trang báo rõ giá không hợp lệ. Ở bước 3, không có sản phẩm TEST_SP_GIA_AM.

## [TC-207] Thêm danh mục mới, tên danh mục là bắt buộc

Admin thêm danh mục mới. Tên danh mục là bắt buộc, có tên thì danh mục mới được tạo và hiện trong danh sách.

Yêu cầu liên quan là YC-206. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Dữ liệu

Lần 1 để trống tên. Lần 2 nhập tên TEST_DM_01, mô tả Danh mục kiểm thử.

### Các bước

1. Mở Danh mục, bấm Thêm danh mục.
2. Để trống tên, bấm Tạo danh mục.
3. Nhập dữ liệu lần 2, bấm Tạo danh mục.

### Kết quả mong đợi

Ở bước 2, trang yêu cầu nhập tên, không tạo danh mục. Ở bước 3, trang báo thêm danh mục thành công và có thẻ TEST_DM_01 trong danh sách.

## [TC-208] CSKH và shipper không vào được trang quản lý sản phẩm, danh mục

CSKH và shipper không phụ trách sản phẩm. Họ không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng phải bị chặn.

Yêu cầu liên quan là YC-207. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

cskh@gmail.com và shipper@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/products, rồi http://localhost:5173/admin/categories.
3. Đăng xuất, đăng nhập bằng shipper@gmail.com, làm lại như trên.

### Kết quả mong đợi

Ở bước 1, không có mục Sản phẩm và Danh mục. Ở bước 2, trang bị chặn hoặc chuyển về trang được phép, không có danh sách và không có nút Thêm sản phẩm, Thêm danh mục. Ở bước 3, shipper cũng bị chặn như CSKH.

## [TC-401] Khách xem mã giảm giá còn hạn và sao chép mã

Khách chưa đăng nhập xem các mã giảm giá đang có. Trang chỉ được hiện mã còn hạn, và khách sao chép được mã để dùng.

Yêu cầu liên quan là YC-401. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

Năm mã còn hạn là VALID10, MIN300, CAP50, TODAY, PCT100. Mã đã hết hạn là EXPIRED.

### Các bước

1. Bấm Mã Giảm Giá trên thanh menu.
2. Xem danh sách mã.
3. Bấm Sao chép ở mã VALID10.

### Kết quả mong đợi

Ở bước 1, trang mở được, không bị yêu cầu đăng nhập. Ở bước 2, có đủ 5 mã còn hạn, không có mã EXPIRED. Ở bước 3, trang báo "Đã sao chép mã: VALID10".

## [TC-402] Áp mã giảm giá tính đúng số tiền giảm

Khách áp mã giảm giá khi thanh toán. Số tiền giảm phải đúng phần trăm, không vượt mức tối đa và không trừ vào phí vận chuyển.

Yêu cầu liên quan là YC-402. Ca có ưu tiên cao, thiết kế theo bảng quyết định.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Chạy ba lần, giỏ hàng trống trước mỗi lần.

### Dữ liệu

Lần 1 dùng [QA] Tồn kho & biến thể size L giá 300.000₫, mã valid10 viết thường. Lần 2 dùng [QA] Biên ship 500.000, mã CAP50 giảm 20% tối đa 50.000₫. Lần 3 dùng [QA] Tồn kho & biến thể size L giá 300.000₫, mã PCT100 giảm 100%.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở giỏ hàng, bấm Thanh toán ngay.
2. Nhập mã, bấm Áp dụng.
3. Đọc số tiền giảm, phí vận chuyển và tổng thanh toán.

### Kết quả mong đợi

Ở lần 1, giảm 30.000₫, phí 30.000₫, tổng 300.000₫. Ở lần 2, giảm đúng 50.000₫, miễn phí vận chuyển, tổng 450.000₫. Ở lần 3, giảm 300.000₫, phí vẫn là 30.000₫, tổng 30.000₫.

## [TC-403] Mã có đơn tối thiểu 300.000₫ chỉ áp được khi đủ giá trị

Mã MIN300 chỉ dùng cho đơn từ 300.000₫. Ca này thử một đơn chưa đủ và một đơn vừa đủ giá trị.

Yêu cầu liên quan là YC-403. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống trước mỗi lần.

### Dữ liệu

Mã MIN300 giảm 10%, đơn tối thiểu 300.000₫. Lần 1 dùng [QA] Không có giá VIP, giá 200.000₫. Lần 2 dùng [QA] Tồn kho & biến thể size L, giá 300.000₫.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Nhập MIN300, bấm Áp dụng.
3. Đọc thông báo và tổng thanh toán.

### Kết quả mong đợi

Ở lần 1, trang báo "Đơn hàng cần tối thiểu 300,000₫ để dùng voucher này", tổng vẫn là 230.000₫. Ở lần 2, áp được mã, giảm 30.000₫, tổng 300.000₫.

## [TC-404] Không áp được mã hết hạn hoặc mã không tồn tại

Khách nhập một mã đã hết hạn và một mã không có thật. Cả hai phải bị từ chối, trang nói rõ lý do và tổng tiền giữ nguyên.

Yêu cầu liên quan là YC-403. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có 1 sản phẩm [QA] Không có giá VIP, giá 200.000₫.

### Dữ liệu

Mã EXPIRED và mã KHONGTONTAI.

### Các bước

1. Mở trang thanh toán từ giỏ hàng, nhập EXPIRED, bấm Áp dụng.
2. Xoá mã, nhập KHONGTONTAI, bấm Áp dụng.

### Kết quả mong đợi

Ở bước 1, trang báo "Voucher đã hết hạn", tổng vẫn là 230.000₫. Ở bước 2, trang báo "Voucher không tồn tại", tổng vẫn là 230.000₫.

## [TC-405] Không tạo được mã giảm giá có phần trăm ngoài khoảng 1 đến 100

Admin nhập nhầm phần trăm giảm thành 0, 101 và 150. Hệ thống phải từ chối và nói rõ phần trăm phải từ 1 đến 100.

Yêu cầu liên quan là YC-405. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Dữ liệu

TEST_V0 giảm 0%, TEST_V101 giảm 101%, TEST_V150 giảm 150%. Hạn dùng 31/12/2027.

### Các bước

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Lần lượt nhập từng mã, mỗi lần bấm lưu và đọc thông báo.
3. Tải lại trang, tìm các mã vừa nhập.

### Kết quả mong đợi

Ở bước 2, cả ba lần đều bị từ chối, thông báo cho biết phần trăm giảm phải từ 1 đến 100. Ở bước 3, không có mã nào trong ba mã trên.

## [TC-406] Không tạo được mã giảm giá trùng

Admin tạo một mã giảm giá đã có. Hệ thống phải báo mã bị trùng và không tạo thêm.

Yêu cầu liên quan là YC-405. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com. Mã VALID10 đã có.

### Dữ liệu

Mã VALID10, giảm 10%, hạn dùng 31/12/2027.

### Các bước

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập dữ liệu, bấm lưu và đọc thông báo.
3. Tải lại trang, đếm số mã VALID10.

### Kết quả mong đợi

Ở bước 2, bị từ chối, thông báo cho biết mã đã tồn tại. Ở bước 3, chỉ có một mã VALID10.

## [TC-407] Thủ kho, CSKH và shipper không quản lý được mã giảm giá

Chỉ admin phụ trách mã giảm giá. Ca này kiểm tra ba vai còn lại. Họ không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng phải bị chặn.

Yêu cầu liên quan là YC-406. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

thukho@gmail.com, cskh@gmail.com và shipper@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng thukho@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/vouchers.
3. Đăng xuất, làm lại với cskh@gmail.com, rồi với shipper@gmail.com.

### Kết quả mong đợi

Ở bước 1, không có mục Mã giảm giá. Ở bước 2, trang bị chặn hoặc chuyển về trang được phép, không thấy mã nào và không có nút Thêm mã mới. Ở bước 3, hai vai này cũng bị chặn như thủ kho.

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

