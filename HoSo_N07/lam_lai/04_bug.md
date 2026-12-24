# Bug

Có 25 bug dự kiến, chưa bug nào được chạy lại. Mỗi bug phải làm lại đúng các bước và chụp ảnh mới rồi mới đưa lên Jira. Nếu thấy khác thì sửa theo đúng những gì thấy. Không tái hiện được thì bỏ. Dòng ghi chú nội bộ ở đầu mỗi bug không đưa lên Jira.

## [BUG-01] Đăng ký được tài khoản với họ tên chỉ có khoảng trắng

> Ghi chú nội bộ. Lê Quang Trường chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Khi đăng ký, người dùng chỉ gõ dấu cách vào ô họ tên mà hệ thống vẫn nhận. Tài khoản tạo ra không có tên, nên nhân viên không biết đơn hàng là của ai.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-102, thuộc yêu cầu YC-102.

### Chuẩn bị

Chưa đăng nhập.

### Các bước

1. Mở trang đăng ký.
2. Nhập họ tên là ba dấu cách, email test_103@gmail.com, mật khẩu và xác nhận mật khẩu 123456.
3. Bấm Tạo tài khoản.

### Kết quả thực tế

Trang báo "Đăng ký thành công! Vui lòng đăng nhập." Đăng nhập vào thì ô họ tên trong Hồ sơ để trống.

### Kết quả mong đợi

Trang báo họ tên không hợp lệ và không tạo tài khoản.

## [BUG-02] Đăng ký được tài khoản với mật khẩu chỉ có 1 ký tự

> Ghi chú nội bộ. Lê Quang Trường chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Hệ thống cho đăng ký với mật khẩu chỉ có một ký tự. Mật khẩu như vậy rất dễ bị người khác đoán ra.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-103, thuộc yêu cầu YC-102.

### Chuẩn bị

Chưa đăng nhập.

### Các bước

1. Mở trang đăng ký.
2. Nhập họ tên Test Mật Khẩu Ngắn, email test_104@gmail.com, mật khẩu và xác nhận mật khẩu là 1.
3. Bấm Tạo tài khoản, rồi đăng nhập bằng tài khoản vừa tạo.

### Kết quả thực tế

Trang báo đăng ký thành công và đăng nhập được bằng mật khẩu 1 ký tự.

### Kết quả mong đợi

Trang báo mật khẩu quá ngắn và không tạo tài khoản.

## [BUG-03] Không đăng nhập được khi gõ email có chữ hoa

> Ghi chú nội bộ. Lê Quang Trường chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Khách gõ email có chữ hoa thì không đăng nhập được, dù đó đúng là email của mình. Điện thoại hay tự viết hoa chữ đầu nên khách dễ gặp lỗi này.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-105, thuộc yêu cầu YC-103.

### Chuẩn bị

Chưa đăng nhập.

### Các bước

1. Mở trang đăng nhập của trang bán hàng.
2. Nhập email Customer@Gmail.com, mật khẩu 123456.
3. Bấm Đăng nhập.

### Kết quả thực tế

Không đăng nhập được, vẫn ở trang đăng nhập và hiện thông báo lỗi. Gõ customer@gmail.com thì vào được.

### Kết quả mong đợi

Vào được trang chủ, vì chữ hoa và chữ thường là cùng một email.

## [BUG-04] Đăng nhập sai chỉ hiện câu tiếng Anh kỹ thuật, người dùng không biết sai ở đâu

> Ghi chú nội bộ. Lê Quang Trường chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Khi đăng nhập sai hoặc dùng tài khoản bị khoá, trang chỉ hiện một câu tiếng Anh khó hiểu. Khách không biết mình gõ sai mật khẩu hay tài khoản đã bị khoá.

Mức độ thấp. Bug được tìm thấy khi chạy TC-106 và TC-107, thuộc yêu cầu YC-105.

### Chuẩn bị

Chưa đăng nhập.

### Các bước

1. Mở trang đăng nhập, nhập customer@gmail.com và mật khẩu sai 654321, bấm Đăng nhập.
2. Nhập locked@gmail.com với mật khẩu 123456 (tài khoản đang bị khoá), bấm Đăng nhập.

### Kết quả thực tế

Cả hai lần trang chỉ hiện một câu tiếng Anh kỹ thuật, không nói mật khẩu sai hay tài khoản bị khoá.

### Kết quả mong đợi

Lần 1 báo email hoặc mật khẩu không đúng. Lần 2 báo tài khoản đã bị khoá.

## [BUG-05] Lưu được số điện thoại là chữ trong hồ sơ

> Ghi chú nội bộ. Lê Quang Trường chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Trong trang Hồ sơ, khách nhập chữ vào ô số điện thoại mà hệ thống vẫn lưu. Cửa hàng sẽ không gọi được cho khách khi cần.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-108, thuộc yêu cầu YC-106.

### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

### Các bước

1. Mở trang Hồ sơ, tab Hồ sơ cá nhân.
2. Nhập số điện thoại abc.
3. Bấm Lưu thay đổi.

### Kết quả thực tế

Trang báo "Cập nhật hồ sơ thành công!" và số điện thoại là abc.

### Kết quả mong đợi

Trang báo số điện thoại không hợp lệ và không lưu.

## [BUG-06] Tab Bảo mật để trống, khách hàng không đổi được mật khẩu

> Ghi chú nội bộ. Lê Quang Trường chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Khách mở tab Bảo mật để đổi mật khẩu nhưng tab này trống. Khách không có cách nào tự đổi mật khẩu trên trang web.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-109, thuộc yêu cầu YC-107.

### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

### Các bước

1. Mở trang Hồ sơ.
2. Bấm tab Bảo mật.

### Kết quả thực tế

Khung bên phải trống, không có ô nhập mật khẩu và không có nút lưu.

### Kết quả mong đợi

Có chỗ nhập mật khẩu hiện tại, mật khẩu mới và nút lưu.

## [BUG-07] Tài khoản đã bị khoá vẫn sửa được hồ sơ nếu đang mở trang

> Ghi chú nội bộ. Lê Quang Trường chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Admin đã khoá tài khoản nhưng người đó đang mở sẵn trang thì vẫn sửa được hồ sơ. Việc khoá vì vậy không có tác dụng ngay.

Mức độ cao. Bug được tìm thấy khi chạy TC-110, thuộc yêu cầu YC-108.

### Chuẩn bị

Có tài khoản test_khoa@gmail.com với mật khẩu 123456. Dùng hai trình duyệt.

### Các bước

1. Ở trình duyệt B, đăng nhập bằng test_khoa@gmail.com, mở trang Hồ sơ.
2. Ở trình duyệt A, admin mở Khách hàng, khoá tài khoản test_khoa.
3. Ở trình duyệt B, đổi họ tên thành Test Sau Khoá, bấm Lưu thay đổi.

### Kết quả thực tế

Trang báo "Cập nhật hồ sơ thành công!" và họ tên mới được lưu.

### Kết quả mong đợi

Không lưu được, vì tài khoản đã bị khoá.

## [BUG-08] Người đã bị thu quyền shipper vẫn xem được đơn và địa chỉ khách

> Ghi chú nội bộ. Lê Quang Trường chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Admin đã đổi một shipper về khách hàng nhưng người đó vẫn dùng được cổng shipper. Họ còn xem được tên, số điện thoại và địa chỉ của khách.

Mức độ cao. Bug được tìm thấy khi chạy TC-111, thuộc yêu cầu YC-109.

### Chuẩn bị

Có tài khoản test_vai@gmail.com với mật khẩu 123456 đang là shipper. Dùng hai trình duyệt.

### Các bước

1. Ở trình duyệt B, đăng nhập trang quản trị bằng test_vai@gmail.com, mở Shipper Portal.
2. Ở trình duyệt A, admin mở Khách hàng, đổi vai test_vai về Customer.
3. Ở trình duyệt B, tải lại trang.

### Kết quả thực tế

Vẫn ở cổng shipper, thấy danh sách đơn kèm tên, số điện thoại, địa chỉ người nhận.

### Kết quả mong đợi

Không còn thấy đơn và thông tin người nhận.

## [BUG-09] Thêm được size đã hết hàng và số lượng vượt số còn lại vào giỏ

> Ghi chú nội bộ. Hà Doãn Quân chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Khách thêm được size đã hết hàng vào giỏ và chọn được số lượng nhiều hơn số còn lại. Khách tưởng còn hàng nhưng cửa hàng không có để giao.

Mức độ cao. Bug được tìm thấy khi chạy TC-204 và TC-205, thuộc yêu cầu YC-204.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

### Các bước

1. Mở sản phẩm [QA] Tồn kho & biến thể.
2. Chọn size S (tồn 0), bấm Thêm vào giỏ hàng.
3. Chọn size M (tồn 1), tăng số lượng lên 2, bấm Thêm vào giỏ hàng.
4. Mở giỏ hàng.

### Kết quả thực tế

Cả hai lần đều thêm được, giỏ có 1 sản phẩm size S và 2 sản phẩm size M.

### Kết quả mong đợi

Không thêm được size S. Size M chỉ chọn được tối đa 1.

## [BUG-10] Tạo sản phẩm giá âm chỉ báo lỗi chung, không nói giá sai

> Ghi chú nội bộ. Hà Doãn Quân chạy lại. Lần chạy cũ ghi không rõ, chỉ dùng phần dưới nếu chạy ra đúng như vậy.

Admin nhập giá âm khi tạo sản phẩm thì trang chỉ báo lỗi chung. Admin không biết phải sửa ô nào.

Mức độ thấp. Bug được tìm thấy khi chạy TC-206, thuộc yêu cầu YC-205.

### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Các bước

1. Mở Sản phẩm, bấm Thêm sản phẩm.
2. Nhập tên TEST_SP_GIA_AM, giá -10000, danh mục Giày Sneaker.
3. Bấm lưu.

### Kết quả thực tế

Chưa có, điền sau khi chạy.

### Kết quả mong đợi

Trang báo rõ giá phải là số không âm.

## [BUG-11] CSKH và shipper mở được trang quản lý sản phẩm, danh mục bằng đường dẫn

> Ghi chú nội bộ. Hà Doãn Quân chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

CSKH và shipper không có mục Sản phẩm và Danh mục trên menu. Tuy vậy, khi gõ thẳng đường dẫn thì trang quản lý vẫn mở ra kèm nút thêm mới.

Mức độ cao. Bug được tìm thấy khi chạy TC-208, thuộc yêu cầu YC-207.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/products.
3. Đăng nhập lại bằng shipper@gmail.com, gõ http://localhost:5173/admin/categories.

### Kết quả thực tế

Trang quản lý vẫn mở ra, có nút Thêm sản phẩm và Thêm danh mục, danh sách trống.

### Kết quả mong đợi

Bị chặn hoặc chuyển về trang được phép.

## [BUG-12] Tạo mã giảm giá sai phần trăm hoặc trùng mã chỉ báo lỗi chung chung

> Ghi chú nội bộ. Hà Doãn Quân chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Admin tạo mã giảm giá với phần trăm không hợp lệ hoặc trùng mã đã có. Trang chỉ báo lỗi chung bằng tiếng Anh, admin không biết sai ở đâu.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-405 và TC-406, thuộc yêu cầu YC-405.

### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Các bước

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập mã TEST_V0 giảm 0%, bấm lưu.
3. Nhập mã TEST_V150 giảm 150%, bấm lưu.
4. Nhập mã VALID10 (đã có) giảm 10%, bấm lưu.

### Kết quả thực tế

Cả ba lần trang chỉ hiện cùng một câu báo lỗi chung bằng tiếng Anh.

### Kết quả mong đợi

Lần 1 và 2 báo phần trăm giảm phải từ 1 đến 100. Lần 3 báo mã đã tồn tại.

## [BUG-13] Tài khoản đăng nhập sau thấy giỏ hàng của người trước

> Ghi chú nội bộ. Trương Nguyễn Chí Nguyên chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Hai người dùng chung một máy, người đăng nhập sau vẫn thấy hàng trong giỏ của người trước. Người sau có thể đặt nhầm hàng không phải của mình.

Mức độ cao. Bug được tìm thấy khi chạy TC-303, thuộc yêu cầu YC-302.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ có 1 sản phẩm.

### Các bước

1. Bấm Logout.
2. Trên cùng trình duyệt, đăng nhập bằng noaddress@gmail.com.
3. Mở giỏ hàng.

### Kết quả thực tế

Giỏ hàng vẫn có sản phẩm của customer@gmail.com.

### Kết quả mong đợi

Giỏ hàng trống.

## [BUG-14] Lưu được địa chỉ toàn khoảng trắng và số điện thoại là chữ

> Ghi chú nội bộ. Trương Nguyễn Chí Nguyên chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Khi thêm địa chỉ nhận hàng, khách chỉ gõ dấu cách hoặc nhập số điện thoại bằng chữ mà hệ thống vẫn lưu. Đơn dùng địa chỉ này sẽ không giao được.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-307 và TC-308, thuộc yêu cầu YC-305.

### Chuẩn bị

Đã đăng nhập bằng noaddress@gmail.com, đang ở trang thanh toán.

### Các bước

1. Bấm Thêm địa chỉ mới, nhập ba dấu cách ở cả ba ô, bấm Lưu địa chỉ.
2. Bấm Thêm địa chỉ mới, nhập họ tên Nguyễn Văn B, số điện thoại abc, địa chỉ 200 Cầu Giấy, Hà Nội, bấm Lưu địa chỉ.

### Kết quả thực tế

Cả hai lần trang báo "Thêm địa chỉ giao hàng thành công!" và địa chỉ có trong danh sách.

### Kết quả mong đợi

Cả hai lần đều bị từ chối, trang chỉ rõ ô nhập sai.

## [BUG-15] Chi tiết đơn không hiện đúng địa chỉ và hình thức chuyển khoản đã chọn

> Ghi chú nội bộ. Trương Nguyễn Chí Nguyên chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Khách chọn chuyển khoản và giao tới địa chỉ thứ hai, nhưng chi tiết đơn không hiện đúng hai thông tin này. Khách không kiểm tra lại được đơn mình vừa đặt.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-310, thuộc yêu cầu YC-308.

### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ có 1 sản phẩm [QA] Biên ship 500.000.

### Các bước

1. Mở trang thanh toán từ giỏ hàng, chọn địa chỉ 96A Trần Phú, chọn Chuyển khoản Ngân hàng.
2. Bấm Xác nhận Đặt hàng.
3. Mở Xem chi tiết ở đơn vừa đặt.

### Kết quả thực tế

Chi tiết đơn không hiện địa chỉ thật và không ghi là chuyển khoản.

### Kết quả mong đợi

Chi tiết đơn hiện địa chỉ 96A Trần Phú và hình thức chuyển khoản.

## [BUG-16] Đặt được nhiều hơn số hàng còn lại và số tồn không giảm

> Ghi chú nội bộ. Trương Nguyễn Chí Nguyên chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Khách đặt được nhiều hơn số hàng cửa hàng còn. Sau khi đặt, số tồn trên trang quản trị cũng không giảm, nên cửa hàng có thể bán quá số hàng đang có.

Mức độ nghiêm trọng. Bug được tìm thấy khi chạy TC-312 và TC-315, thuộc yêu cầu YC-310.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Khách customer@gmail.com, admin dang@gmail.com.

### Các bước

1. Admin mở Sản phẩm, xem Biến thể của [QA] Tồn kho & biến thể, size M còn 1.
2. Khách thêm size M số lượng 2 vào giỏ, đặt hàng COD.
3. Admin tải lại phần Biến thể.

### Kết quả thực tế

Đặt hàng thành công 2 sản phẩm size M, số tồn vẫn là 1.

### Kết quả mong đợi

Không đặt được, trang báo không đủ hàng.

## [BUG-17] Huỷ được đơn đã giao xong khi trang quản trị chưa tải lại

> Ghi chú nội bộ. Đặng Hải Đăng chạy lại. Chưa thử trên màn hình lần nào, chỉ dùng phần dưới nếu chạy ra đúng như vậy.

Shipper đã giao xong đơn nhưng admin vẫn huỷ được từ trang mở từ trước. Đơn khách đã nhận hàng lại thành đơn đã huỷ.

Mức độ cao. Bug được tìm thấy khi chạy TC-507, thuộc yêu cầu YC-505.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đơn 2 đang giao. Dùng hai trình duyệt.

### Các bước

1. Ở trình duyệt A, admin mở Chi tiết đơn 2 và để nguyên.
2. Ở trình duyệt B, shipper bấm Đã giao thành công ở đơn 2.
3. Ở trình duyệt A, không tải lại trang, bấm Hủy đơn, sau đó tải lại trang.

### Kết quả thực tế

Chưa có, điền sau khi chạy.

### Kết quả mong đợi

Bị từ chối, đơn 2 vẫn là Hoàn thành.

## [BUG-18] Shipper nhận được đơn khách vừa huỷ

> Ghi chú nội bộ. Đặng Hải Đăng chạy lại. Chưa thử trên màn hình lần nào, chỉ dùng phần dưới nếu chạy ra đúng như vậy.

Khách đã huỷ đơn nhưng shipper vẫn nhận được từ danh sách mở từ trước. Shipper sẽ đi giao một đơn mà khách không còn muốn nhận.

Mức độ cao. Bug được tìm thấy khi chạy TC-509, thuộc yêu cầu YC-506.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

### Các bước

1. Ở trình duyệt A, shipper mở tab Đơn hàng chờ nhận và để nguyên.
2. Ở trình duyệt B, khách customer@gmail.com huỷ đơn 1.
3. Ở trình duyệt A, không tải lại trang, bấm Nhận giao đơn này ở đơn 1.
4. Ở trình duyệt B, tải lại trang Đơn hàng.

### Kết quả thực tế

Chưa có, điền sau khi chạy.

### Kết quả mong đợi

Bị từ chối, đơn 1 vẫn là Đã hủy.

## [BUG-19] Shipper hoàn tất được đơn admin đã huỷ

> Ghi chú nội bộ. Đặng Hải Đăng chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Admin đã huỷ đơn nhưng shipper vẫn bấm hoàn tất được từ trang mở từ trước. Đơn đã huỷ thành đơn hoàn thành và bị tính vào doanh thu.

Mức độ nghiêm trọng. Bug được tìm thấy khi chạy TC-510, thuộc yêu cầu YC-507.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đơn 2 đang giao. Dùng hai trình duyệt.

### Các bước

1. Ở trình duyệt A, shipper mở tab Đang đi giao và để nguyên.
2. Ở trình duyệt B, admin mở Chi tiết đơn 2, bấm Hủy đơn.
3. Ở trình duyệt A, không tải lại trang, bấm Đã giao thành công ở đơn 2.
4. Ở trình duyệt B, tải lại trang, xem đơn 2.

### Kết quả thực tế

Thao tác vẫn được nhận, đơn 2 chuyển từ Đã hủy sang Hoàn thành.

### Kết quả mong đợi

Bị từ chối, đơn 2 vẫn là Đã hủy.

## [BUG-20] Ô Đơn hàng chờ xử lý ở trang Tổng quan hiện 0 dù còn đơn chờ

> Ghi chú nội bộ. Đặng Hải Đăng chạy lại. Lần chạy cũ ghi không rõ, chỉ dùng phần dưới nếu chạy ra đúng như vậy.

Trang Tổng quan hiện không có đơn nào chờ xử lý, trong khi danh sách đơn vẫn còn. Admin nhìn vào sẽ bỏ sót đơn của khách.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-511, thuộc yêu cầu YC-508.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Các bước

1. Mở Đơn hàng, đếm số đơn đang chờ xử lý.
2. Mở Tổng quan, xem ô Đơn hàng chờ xử lý.

### Kết quả thực tế

Chưa có, điền sau khi chạy.

### Kết quả mong đợi

Ô Đơn hàng chờ xử lý hiện 2.

## [BUG-21] CSKH, thủ kho, shipper xem được doanh thu của cửa hàng

> Ghi chú nội bộ. Đặng Hải Đăng chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

CSKH, thủ kho và shipper mở trang Tổng quan thì thấy doanh thu giống hệt admin. Đây là số liệu chỉ admin được xem.

Mức độ cao. Bug được tìm thấy khi chạy TC-512, thuộc yêu cầu YC-509.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com, mở Tổng quan.
2. Làm lại với thukho@gmail.com và shipper@gmail.com.

### Kết quả thực tế

Cả ba vai đều thấy ô Doanh thu và biểu đồ doanh thu giống admin.

### Kết quả mong đợi

Chỉ admin thấy doanh thu.

## [BUG-22] VIP hết hạn vẫn được hưởng ưu đãi, tổng tiền đơn khác trang thanh toán

> Ghi chú nội bộ. Nguyễn Phan Anh chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Khách đã hết hạn VIP vẫn vào được khu ưu đãi và thấy giá VIP khi thanh toán. Đến lúc đặt xong thì đơn lại tính giá thường, nên khách phải trả nhiều hơn số đã thấy.

Mức độ cao. Bug được tìm thấy khi chạy TC-602 và TC-603, thuộc yêu cầu YC-603 và YC-604.

### Chuẩn bị

Đã đăng nhập bằng vipexpired@gmail.com, giỏ hàng trống.

### Các bước

1. Mở Hồ sơ, tab Thành viên VIP, rồi mở Special Offers.
2. Mở sản phẩm [QA] Biên VIP 500.000, thêm 1 vào giỏ, mở trang thanh toán.
3. Chọn COD, đặt hàng, xem tổng tiền đơn mới ở trang Đơn hàng.

### Kết quả thực tế

Trang Hồ sơ vẫn ghi Thành viên VIP, Special Offers vẫn mở. Trang thanh toán báo 500.000₫ nhưng đơn đã đặt ghi 600.000₫.

### Kết quả mong đợi

Special Offers bị khoá, trang thanh toán và đơn đều là 600.000₫.

## [BUG-23] Khách VIP thấy tổng tiền ở trang thanh toán thấp hơn tổng tiền của đơn

> Ghi chú nội bộ. Nguyễn Phan Anh chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Khách VIP thấy một số tiền ở trang thanh toán nhưng đơn đặt xong lại ghi số tiền cao hơn. Khách phải trả nhiều hơn số mình đã đồng ý.

Mức độ cao. Bug được tìm thấy khi chạy TC-605, thuộc yêu cầu YC-604.

### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com, giỏ hàng trống trước mỗi lần.

### Các bước

1. Thêm [QA] Không có giá VIP (200.000₫) vào giỏ, mở trang thanh toán, đặt hàng COD.
2. Thêm [QA] Tồn kho & biến thể size XL (350.000₫) vào giỏ, mở trang thanh toán, đặt hàng COD.
3. So tổng ở trang thanh toán với tổng ở trang Đơn hàng.

### Kết quả thực tế

Lần 1: trang thanh toán 210.000₫, đơn 230.000₫. Lần 2: trang thanh toán 300.000₫, đơn 345.000₫.

### Kết quả mong đợi

Hai số bằng nhau ở cả hai lần. Lần 1 là 230.000₫.

## [BUG-24] Nút chat hiện 1 tin chưa đọc trong khi có 2 tin mới

> Ghi chú nội bộ. Nguyễn Phan Anh chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Khách nhận hai tin nhắn mới khi khung chat đang đóng nhưng nút chat chỉ báo một tin. Tin nhắn không bị mất, chỉ sai con số hiển thị.

Mức độ thấp. Bug được tìm thấy khi chạy TC-707, thuộc yêu cầu YC-704.

### Chuẩn bị

Khách customer@gmail.com đã gửi ít nhất một tin. Dùng hai trình duyệt.

### Các bước

1. Ở trình duyệt B, khách mở khung chat rồi đóng lại.
2. Ở trình duyệt A, CSKH gửi liên tiếp hai tin cho Customer Demo.
3. Ở trình duyệt B, chờ khoảng 10 giây, xem nút chat.

### Kết quả thực tế

Nút chat hiện số 1.

### Kết quả mong đợi

Nút chat hiện số 2.

## [BUG-25] Chọn tệp văn bản làm ảnh đại diện vẫn báo thành công, ảnh bị vỡ

> Ghi chú nội bộ. Lê Quang Trường chạy lại. Lần chạy cũ đã thấy lỗi này trên màn hình, cần chạy lại.

Khách chọn một tệp văn bản làm ảnh đại diện mà trang vẫn báo thành công. Sau đó ảnh đại diện bị vỡ.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-113, thuộc yêu cầu YC-106.

### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com. Có sẵn tệp note.txt.

### Các bước

1. Mở trang Hồ sơ, bấm đổi ảnh đại diện.
2. Trong cửa sổ chọn tệp, đổi kiểu tệp sang All files, chọn note.txt.

### Kết quả thực tế

Trang báo "Cập nhật ảnh đại diện thành công!" nhưng ảnh đại diện bị vỡ.

### Kết quả mong đợi

Trang báo chỉ nhận tệp ảnh, ảnh cũ giữ nguyên.

