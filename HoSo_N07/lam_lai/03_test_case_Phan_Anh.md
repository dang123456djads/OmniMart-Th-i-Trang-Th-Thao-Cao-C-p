---
buoc: M1
nguoi_viet: Nguyễn Phan Anh
nguoi_ra_soat: Trương Nguyễn Chí Nguyên
trang_thai: NHAP
---

# Test case của Nguyễn Phan Anh

Có 23 ca. Trước khi chạy, mở hệ thống, nạp lại dữ liệu mẫu và xoá sản phẩm còn trong giỏ. Mọi tài khoản mẫu có mật khẩu 123456. Trang bán hàng ở http://localhost:5174, trang quản trị ở http://localhost:5173.

## [TC-601] Khách chưa đăng nhập không xem được khu ưu đãi VIP

Khu ưu đãi chỉ dành cho thành viên VIP. Người chưa đăng nhập chỉ thấy lời mời đăng nhập.

Yêu cầu liên quan là YC-602. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Chưa đăng nhập.

### Các bước

1. Mở trang chủ, bấm Special Offers.

### Kết quả mong đợi

Trang bị khoá, có nút mời đăng nhập, không thấy sản phẩm ưu đãi.

## [TC-602] VIP hết hạn không còn thấy ưu đãi VIP

Gói VIP của khách đã hết hạn. Khách phải trở về như khách thường, không còn thấy khu ưu đãi và giá VIP.

Yêu cầu liên quan là YC-603. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập. Tài khoản vipexpired@gmail.com đã hết hạn VIP trong dữ liệu mẫu.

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

## [TC-604] Đơn VIP có giá sau ưu đãi ngay dưới 500.000₫ thì tính phí vận chuyển

Với khách VIP, mức 500.000₫ để miễn phí vận chuyển được tính trên giá sau ưu đãi. Ca này thử sản phẩm có giá VIP 499.999₫.

Yêu cầu liên quan là YC-306 và YC-604. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

### Dữ liệu

[QA] Biên VIP 499.999, giá thường 600.000₫, giá VIP 499.999₫.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc ưu đãi VIP, phí vận chuyển và tổng thanh toán.
3. Chọn COD, đặt hàng, xem tổng tiền đơn mới.

### Kết quả mong đợi

Ở bước 2, có dòng giảm 100.001₫ của VIP, phí vận chuyển là 30.000₫, tổng 529.999₫. Ở bước 3, đơn mới cũng có tổng 529.999₫.

## [TC-605] VIP mua sản phẩm không có giá VIP, tổng thanh toán bằng tổng của đơn

Khách VIP mua sản phẩm không có giá VIP. Số tiền khách thấy lúc thanh toán phải đúng bằng số tiền của đơn.

Yêu cầu liên quan là YC-604. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

### Dữ liệu

[QA] Không có giá VIP, giá 200.000₫.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng, ghi lại tổng thanh toán.
2. Chọn COD, đặt hàng.
3. Xem tổng tiền đơn mới ở trang Đơn hàng.

### Kết quả mong đợi

Ở bước 3, tổng của đơn mới bằng đúng tổng đã ghi ở bước 1.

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

## [TC-607] Khách thường không xem được khu ưu đãi VIP

Khu ưu đãi chỉ dành cho thành viên VIP. Khách thường chỉ thấy lời mời nâng cấp.

Yêu cầu liên quan là YC-602. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com (chưa là VIP).

### Các bước

1. Mở trang chủ, bấm Special Offers.

### Kết quả mong đợi

Trang bị khoá, có nút mời nâng cấp VIP, không thấy sản phẩm ưu đãi.

## [TC-608] Khách VIP xem được khu ưu đãi và giá VIP

Khách VIP còn hạn được vào khu ưu đãi và thấy giá dành riêng cho mình ở trang sản phẩm.

Yêu cầu liên quan là YC-602. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com.

### Dữ liệu

Sản phẩm [QA] Biên VIP 500.000, giá thường 600.000₫, giá VIP 500.000₫.

### Các bước

1. Mở trang chủ, bấm Special Offers.
2. Mở sản phẩm [QA] Biên VIP 500.000.

### Kết quả mong đợi

Ở bước 1, thấy khu Thế Giới Ưu Đãi VIP và các sản phẩm ưu đãi. Ở bước 2, giá 600.000₫ bị gạch, giá 500.000₫ nổi bật kèm chữ Giá VIP của bạn.

## [TC-609] Đơn VIP có giá sau ưu đãi đúng 500.000₫ thì được miễn phí vận chuyển

Với khách VIP, mức 500.000₫ để miễn phí vận chuyển được tính trên giá sau ưu đãi. Ca này thử sản phẩm có giá VIP 500.000₫.

Yêu cầu liên quan là YC-306 và YC-604. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

### Dữ liệu

[QA] Biên VIP 500.000, giá thường 600.000₫, giá VIP 500.000₫.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc ưu đãi VIP, phí vận chuyển và tổng thanh toán.
3. Chọn COD, đặt hàng, xem tổng tiền đơn mới.

### Kết quả mong đợi

Ở bước 2, có dòng giảm 100.000₫ của VIP, miễn phí vận chuyển, tổng 500.000₫. Ở bước 3, đơn mới cũng có tổng 500.000₫.

## [TC-610] Đơn VIP có giá sau ưu đãi ngay trên 500.000₫ thì được miễn phí vận chuyển

Với khách VIP, mức 500.000₫ để miễn phí vận chuyển được tính trên giá sau ưu đãi. Ca này thử sản phẩm có giá VIP 500.001₫.

Yêu cầu liên quan là YC-306 và YC-604. Ca có ưu tiên cao, thiết kế theo giá trị biên.

### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

### Dữ liệu

[QA] Biên VIP 500.001, giá thường 600.000₫, giá VIP 500.001₫.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc ưu đãi VIP, phí vận chuyển và tổng thanh toán.
3. Chọn COD, đặt hàng, xem tổng tiền đơn mới.

### Kết quả mong đợi

Ở bước 2, có dòng giảm 99.999₫ của VIP, miễn phí vận chuyển, tổng 500.001₫. Ở bước 3, đơn mới cũng có tổng 500.001₫.

## [TC-611] VIP mua size có giá riêng, tổng thanh toán bằng tổng của đơn

Khách VIP mua một size có giá khác các size còn lại. Số tiền khách thấy lúc thanh toán phải đúng bằng số tiền của đơn.

Yêu cầu liên quan là YC-604. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

### Dữ liệu

[QA] Tồn kho & biến thể size XL, giá 350.000₫.

### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng, ghi lại tổng thanh toán.
2. Chọn COD, đặt hàng.
3. Xem tổng tiền đơn mới ở trang Đơn hàng.

### Kết quả mong đợi

Ở bước 3, tổng của đơn mới bằng đúng tổng đã ghi ở bước 1.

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

## [TC-702] Không gửi được đánh giá khi để trống nhận xét

Khách chọn sao rồi bấm gửi mà chưa viết nhận xét. Hệ thống phải nhắc nhập nội dung và chưa gửi.

Yêu cầu liên quan là YC-702. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

### Dữ liệu

Chọn 4 sao, nhận xét để trống.

### Các bước

1. Mở chi tiết đơn 3, bấm Viết đánh giá.
2. Nhập dữ liệu, bấm Gửi đánh giá.

### Kết quả mong đợi

Ở bước 2, trang nhắc nhập nội dung đánh giá, khung đánh giá vẫn mở.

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

Khách nhắn tin cho bộ phận hỗ trợ. Tin đã gửi phải hiện ngay và vẫn còn sau khi tải lại trang.

Yêu cầu liên quan là YC-703. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com.

### Dữ liệu

Tin nhắn Shop ơi, đơn 1 bao giờ giao?

### Các bước

1. Bấm nút chat ở góc dưới bên phải.
2. Nhập tin nhắn, bấm gửi.
3. Nhấn F5, mở lại khung chat.

### Kết quả mong đợi

Ở bước 2, tin nhắn hiện trong khung chat kèm giờ gửi. Ở bước 3, tin nhắn vẫn còn.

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
3. Ở trình duyệt B, xem nút chat ngay khi tin tới. Không mở khung chat, chờ thêm 10 giây rồi xem lại.
4. Ở trình duyệt B, mở khung chat.

### Kết quả mong đợi

Ở bước 3, nút chat hiện số 2 và số này vẫn còn sau 10 giây. Ở bước 4, thấy đủ hai tin và số trên nút biến mất.

## [TC-708] Thủ kho không đọc được tin nhắn hỗ trợ của khách

Tin nhắn của khách chỉ dành cho CSKH và admin. Thủ kho không được thấy mục này, và gõ thẳng đường dẫn cũng không đọc được tin.

Yêu cầu liên quan là YC-706. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Đã có ít nhất một khách gửi tin nhắn hỗ trợ. Trang quản trị chưa đăng nhập.

### Dữ liệu

thukho@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng thukho@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/chat.

### Kết quả mong đợi

Ở bước 1, không có mục CSKH Chat. Ở bước 2, trang bị chặn hoặc không hiện cuộc trò chuyện nào của khách.

## [TC-709] Không gửi được đánh giá chỉ có khoảng trắng

Khách chỉ gõ dấu cách vào ô nhận xét. Hệ thống phải coi như chưa nhập, nhắc khách và chưa gửi.

Yêu cầu liên quan là YC-702. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

### Dữ liệu

Chọn 4 sao, nhận xét là ba dấu cách.

### Các bước

1. Mở chi tiết đơn 3, bấm Viết đánh giá.
2. Nhập dữ liệu, bấm Gửi đánh giá.

### Kết quả mong đợi

Ở bước 2, trang nhắc nhập nội dung đánh giá, khung đánh giá vẫn mở.

## [TC-710] Không gửi được tin nhắn chỉ có khoảng trắng

Khách chỉ gõ dấu cách vào ô chat rồi bấm gửi. Tin trống không được gửi đi.

Yêu cầu liên quan là YC-703. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com.

### Dữ liệu

Ba dấu cách.

### Các bước

1. Bấm nút chat ở góc dưới bên phải.
2. Nhập ba dấu cách, bấm gửi.

### Kết quả mong đợi

Ở bước 2, không có tin nhắn mới trong khung chat.

## [TC-711] Shipper không đọc được tin nhắn hỗ trợ của khách

Tin nhắn của khách chỉ dành cho CSKH và admin. Shipper không được thấy mục này, và gõ thẳng đường dẫn cũng không đọc được tin.

Yêu cầu liên quan là YC-706. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Đã có ít nhất một khách gửi tin nhắn hỗ trợ. Trang quản trị chưa đăng nhập.

### Dữ liệu

shipper@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/chat.

### Kết quả mong đợi

Ở bước 1, không có mục CSKH Chat. Ở bước 2, trang bị chặn hoặc không hiện cuộc trò chuyện nào của khách.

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

