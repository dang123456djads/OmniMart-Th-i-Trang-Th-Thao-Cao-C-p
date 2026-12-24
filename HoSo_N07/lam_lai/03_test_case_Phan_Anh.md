---
buoc: M1
nguoi_viet: Nguyễn Phan Anh
nguoi_ra_soat: Trương Nguyễn Chí Nguyên
trang_thai: NHAP
---

# Test case của Nguyễn Phan Anh

Có 15 ca. Trước khi chạy, mở hệ thống, nạp lại dữ liệu mẫu và xoá sản phẩm còn trong giỏ. Mọi tài khoản mẫu có mật khẩu 123456. Trang bán hàng ở http://localhost:5174, trang quản trị ở http://localhost:5173.

## [TC-601] VIP xem được khu ưu đãi, khách thường và khách chưa đăng nhập thì không

Khu ưu đãi chỉ dành cho thành viên VIP. Ca này so trang ưu đãi giữa người chưa đăng nhập, khách thường và khách VIP.

Yêu cầu liên quan là YC-602. Ca có ưu tiên cao, thiết kế theo bảng quyết định.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

customer@gmail.com và vip@gmail.com, mật khẩu 123456. Sản phẩm [QA] Biên VIP 500.000, giá thường 600.000₫, giá VIP 500.000₫.

### Các bước

1. Khi chưa đăng nhập, bấm Special Offers.
2. Đăng nhập bằng customer@gmail.com, mở lại Special Offers.
3. Đăng xuất, đăng nhập bằng vip@gmail.com, mở lại Special Offers.
4. Mở sản phẩm [QA] Biên VIP 500.000.

### Kết quả mong đợi

Ở bước 1, trang bị khoá, có nút mời đăng nhập. Ở bước 2, trang bị khoá, có nút mời nâng cấp VIP. Ở bước 3, thấy khu Thế Giới Ưu Đãi VIP và các sản phẩm ưu đãi. Ở bước 4, giá 600.000₫ bị gạch, giá 500.000₫ nổi bật kèm chữ Giá VIP của bạn.

## [TC-602] VIP hết hạn không còn thấy ưu đãi VIP

Gói VIP của khách đã hết hạn. Khách phải trở về như khách thường, không còn thấy khu ưu đãi và giá VIP.

Yêu cầu liên quan là YC-603. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Tài khoản vipexpired@gmail.com đã hết hạn VIP trong dữ liệu mẫu.

### Dữ liệu

vipexpired@gmail.com với mật khẩu 123456. Sản phẩm [QA] Biên VIP 500.000.

### Các bước

1. Đăng nhập, mở trang Hồ sơ, tab Thành viên VIP.
2. Bấm Special Offers.
3. Mở sản phẩm [QA] Biên VIP 500.000.

### Kết quả mong đợi

Ở bước 1, trang cho biết gói VIP đã hết hạn và có nút gia hạn. Ở bước 2, trang ưu đãi bị khoá. Ở bước 3, không có chữ Giá VIP của bạn, giá đang áp dụng là 600.000₫.

## [TC-603] VIP hết hạn đặt hàng theo giá thường

Khách đã hết hạn VIP đặt một sản phẩm có giá VIP. Trang thanh toán và đơn đã đặt đều phải tính giá thường.

Yêu cầu liên quan là YC-603 và YC-604. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập bằng vipexpired@gmail.com, giỏ hàng trống.

### Dữ liệu

[QA] Biên VIP 500.000, giá thường 600.000₫, giá VIP 500.000₫.

### Các bước

1. Thêm 1 sản phẩm vào giỏ, mở trang thanh toán từ giỏ hàng, ghi lại tổng thanh toán.
2. Chọn COD, bấm Xác nhận Đặt hàng.
3. Xem tổng tiền đơn mới ở trang Đơn hàng.

### Kết quả mong đợi

Ở bước 1, không có dòng giảm giá VIP, miễn phí vận chuyển, tổng 600.000₫. Ở bước 3, đơn mới có tổng 600.000₫, bằng số ở trang thanh toán.

## [TC-604] Phí vận chuyển của VIP tính trên giá sau ưu đãi

Với khách VIP, mức 500.000₫ để miễn phí vận chuyển được tính trên giá sau ưu đãi. Ca này thử ba sản phẩm có giá VIP ngay dưới, bằng và ngay trên mức đó.

Yêu cầu liên quan là YC-306 và YC-604. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống trước mỗi lần chạy.

### Dữ liệu

Lần 1 dùng [QA] Biên VIP 499.999. Lần 2 dùng [QA] Biên VIP 500.000. Lần 3 dùng [QA] Biên VIP 500.001. Cả ba có giá thường 600.000₫.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc ưu đãi VIP, phí vận chuyển và tổng thanh toán.
3. Chọn COD, đặt hàng, xem tổng tiền đơn mới.

### Kết quả mong đợi

Ở lần 1, phí 30.000₫, tổng 529.999₫. Ở lần 2, miễn phí vận chuyển, tổng 500.000₫. Ở lần 3, miễn phí vận chuyển, tổng 500.001₫. Cả ba lần, tổng của đơn mới bằng tổng ở trang thanh toán.

## [TC-605] Tổng tiền VIP ở trang thanh toán bằng tổng tiền của đơn

Khách VIP mua sản phẩm không có giá VIP và mua size có giá riêng. Số tiền khách thấy lúc thanh toán phải đúng bằng số tiền của đơn.

Yêu cầu liên quan là YC-604. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống trước mỗi lần chạy.

### Dữ liệu

Lần 1 dùng [QA] Không có giá VIP, giá 200.000₫. Lần 2 dùng [QA] Tồn kho & biến thể size XL, giá 350.000₫.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng, ghi lại tổng thanh toán.
2. Chọn COD, đặt hàng.
3. Xem tổng tiền đơn mới ở trang Đơn hàng.

### Kết quả mong đợi

Ở lần 1, không có giảm giá VIP, tổng 230.000₫, đơn mới cũng 230.000₫. Ở lần 2, tổng của đơn mới bằng đúng tổng ở trang thanh toán.

## [TC-606] Nâng cấp VIP thành công, hạn dùng 30 ngày

Khách thường nâng cấp lên VIP ở trang Hồ sơ. Khách phải thành VIP ngay, hạn dùng 30 ngày và vẫn còn sau khi tải lại trang.

Yêu cầu liên quan là YC-601. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com (chưa là VIP).

### Dữ liệu

Ngày nâng cấp là ngày chạy ca này.

### Các bước

1. Mở Hồ sơ, tab Thành viên VIP, bấm Nâng cấp ngay.
2. Xem hạn dùng của gói VIP.
3. Nhấn F5, mở lại tab Thành viên VIP.

### Kết quả mong đợi

Ở bước 1, trang báo đã trở thành thành viên VIP. Ở bước 2, hạn dùng là 30 ngày kể từ hôm nay. Ở bước 3, vẫn là thành viên VIP với hạn dùng như ở bước 2.

## [TC-701] Chỉ đơn hoàn thành mới có nút Viết đánh giá

Khách chỉ được đánh giá sau khi đã nhận hàng. Ca này mở bốn đơn ở bốn trạng thái để xem đơn nào có nút đánh giá.

Yêu cầu liên quan là YC-701. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

### Dữ liệu

Đơn 1 Đang xử lý, đơn 2 Đang giao, đơn 3 Hoàn thành, đơn 4 Đã hủy.

### Các bước

1. Mở trang Đơn hàng, lần lượt mở chi tiết đơn 1, 2, 3, 4.

### Kết quả mong đợi

Ở bước 1, chỉ đơn 3 có nút Viết đánh giá.

## [TC-702] Không gửi được đánh giá trống hoặc toàn khoảng trắng

Khách bấm gửi đánh giá khi chưa viết nhận xét hoặc chỉ gõ dấu cách. Hệ thống phải nhắc nhập nội dung và chưa gửi.

Yêu cầu liên quan là YC-702. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

### Dữ liệu

Lần 1 để trống nhận xét. Lần 2 nhập ba dấu cách.

### Các bước

1. Mở chi tiết đơn 3, bấm Viết đánh giá.
2. Chọn 4 sao, để trống nhận xét, bấm Gửi đánh giá.
3. Nhập ba dấu cách, bấm Gửi đánh giá.

### Kết quả mong đợi

Ở bước 2 và 3, trang nhắc nhập nội dung đánh giá, khung đánh giá vẫn mở.

## [TC-703] Mỗi sản phẩm trong đơn chỉ đánh giá được một lần

Khách đánh giá xong một sản phẩm rồi quay lại đơn đó. Trang phải ghi là đã đánh giá và không cho đánh giá lần nữa.

Yêu cầu liên quan là YC-702. Ca có ưu tiên trung bình, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

### Dữ liệu

Đơn 3, 5 sao, nhận xét Vải tốt.

### Các bước

1. Mở chi tiết đơn 3, bấm Viết đánh giá, nhập dữ liệu, bấm Gửi đánh giá.
2. Tải lại trang chi tiết đơn 3.

### Kết quả mong đợi

Ở bước 1, trang báo đã gửi đánh giá thành công. Ở bước 2, hiện Đã đánh giá, không còn nút Viết đánh giá.

## [TC-704] Khách gửi tin nhắn hỗ trợ và lịch sử vẫn còn sau khi tải lại

Khách nhắn tin cho bộ phận hỗ trợ. Tin trống không được gửi, tin đã gửi thì vẫn còn sau khi tải lại trang.

Yêu cầu liên quan là YC-703. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com.

### Dữ liệu

Lần 1 nhập ba dấu cách. Lần 2 nhập Shop ơi, đơn 1 bao giờ giao?

### Các bước

1. Bấm nút chat ở góc dưới bên phải.
2. Nhập ba dấu cách, thử gửi.
3. Nhập tin lần 2, bấm gửi.
4. Nhấn F5, mở lại khung chat.

### Kết quả mong đợi

Ở bước 2, không gửi được. Ở bước 3, tin nhắn hiện trong khung chat kèm giờ gửi. Ở bước 4, tin nhắn vẫn còn.

## [TC-705] Khách chưa đăng nhập được yêu cầu đăng nhập để chat

Người chưa đăng nhập bấm vào nút chat. Hệ thống phải mời đăng nhập trước khi nhắn tin.

Yêu cầu liên quan là YC-703. Ca có ưu tiên trung bình, thiết kế theo phân quyền.

### Chuẩn bị

Chưa đăng nhập.

### Các bước

1. Bấm nút chat ở góc dưới bên phải.

### Kết quả mong đợi

Ở bước 1, khung chat yêu cầu đăng nhập và có đường dẫn tới trang đăng nhập, không có ô nhập tin nhắn.

## [TC-706] CSKH tìm và trả lời khách, khách nhận được ngay

Hai khách cùng nhắn tin, CSKH tìm đúng một người để trả lời. Khách đang mở khung chat phải thấy câu trả lời mà không cần tải lại trang.

Yêu cầu liên quan là YC-704 và YC-705. Ca có ưu tiên cao, thiết kế theo luồng chính.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

### Dữ liệu

Trình duyệt A dùng cskh@gmail.com ở trang quản trị. Trình duyệt B mở trang bán hàng, dùng vip@gmail.com rồi customer@gmail.com. Câu trả lời là "Chào bạn, đơn 1 đang chờ xử lý."

### Các bước

1. Ở trình duyệt B, đăng nhập vip@gmail.com, gửi một tin. Đăng xuất, đăng nhập customer@gmail.com, gửi một tin và để khung chat mở.
2. Ở trình duyệt A, mở CSKH Chat, xem thứ tự các cuộc trò chuyện.
3. Ở trình duyệt A, gõ customer vào ô tìm khách hàng, chọn Customer Demo.
4. Ở trình duyệt A, gửi câu trả lời.
5. Ở trình duyệt B, chờ vài giây, không tải lại trang.

### Kết quả mong đợi

Ở bước 2, Customer Demo đứng trước Khách VIP Demo vì nhắn sau. Ở bước 3, chỉ còn Customer Demo, mở ra thấy đúng tin khách vừa gửi. Ở bước 4, câu trả lời hiện trong khung chat. Ở bước 5, khách thấy câu trả lời.

## [TC-707] Nút chat hiện đúng số tin chưa đọc khi khung chat đóng

Khách đã đóng khung chat thì CSKH gửi hai tin mới. Nút chat phải hiện đúng số tin chưa đọc.

Yêu cầu liên quan là YC-704. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

### Chuẩn bị

Khách customer@gmail.com đã gửi ít nhất một tin. Dùng hai trình duyệt.

### Dữ liệu

Trình duyệt A dùng cskh@gmail.com. Trình duyệt B dùng customer@gmail.com. Hai tin nhắn là Tin số 1 và Tin số 2.

### Các bước

1. Ở trình duyệt B, mở khung chat rồi đóng lại.
2. Ở trình duyệt A, gửi liên tiếp hai tin cho Customer Demo.
3. Ở trình duyệt B, chờ khoảng 10 giây, xem nút chat.
4. Ở trình duyệt B, mở khung chat.

### Kết quả mong đợi

Ở bước 3, nút chat hiện số 2. Ở bước 4, thấy đủ hai tin và số trên nút biến mất.

## [TC-708] Thủ kho và shipper không vào được trang chat hỗ trợ

Tin nhắn của khách chỉ dành cho CSKH và admin. Thủ kho và shipper không được thấy mục này, và gõ thẳng đường dẫn cũng không đọc được tin.

Yêu cầu liên quan là YC-706. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Đã có ít nhất một khách gửi tin nhắn hỗ trợ. Trang quản trị chưa đăng nhập.

### Dữ liệu

thukho@gmail.com và shipper@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng thukho@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/chat.
3. Đăng xuất, làm lại với shipper@gmail.com.

### Kết quả mong đợi

Ở bước 1, không có mục CSKH Chat. Ở bước 2, trang bị chặn hoặc không hiện cuộc trò chuyện nào của khách. Ở bước 3, shipper cũng bị chặn như thủ kho.

## [TC-806] Luồng VIP: nâng cấp, thấy giá VIP, đặt hàng theo giá VIP

Khách thường nâng cấp lên VIP rồi mua hàng. Từ lúc nâng cấp, khách phải thấy khu ưu đãi, giá VIP và đơn đặt được tính theo giá VIP.

Yêu cầu liên quan là YC-601, YC-602 và YC-604. Ca có ưu tiên cao, thiết kế theo luồng hệ thống.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu, giỏ hàng trống. Đã đăng nhập bằng customer@gmail.com (chưa là VIP).

### Dữ liệu

[QA] Biên VIP 500.000, giá thường 600.000₫, giá VIP 500.000₫.

### Các bước

1. Mở Hồ sơ, tab Thành viên VIP, bấm Nâng cấp ngay.
2. Nhấn F5, mở lại tab Thành viên VIP.
3. Bấm Special Offers.
4. Mở sản phẩm, thêm 1 vào giỏ, mở trang thanh toán từ giỏ hàng.
5. Chọn COD, đặt hàng, xem đơn mới ở trang Đơn hàng.

### Kết quả mong đợi

Ở bước 1, trang chúc mừng đã trở thành thành viên VIP. Ở bước 2, vẫn là Thành viên VIP, hạn dùng là 30 ngày kể từ hôm nay. Ở bước 3, xem được khu ưu đãi VIP.

Ở bước 4, có dòng giảm 100.000₫ của VIP, miễn phí vận chuyển, tổng 500.000₫. Ở bước 5, đơn mới có tổng 500.000₫.

