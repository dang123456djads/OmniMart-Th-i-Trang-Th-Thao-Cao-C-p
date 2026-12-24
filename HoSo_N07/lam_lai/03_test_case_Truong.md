---
buoc: M1
nguoi_viet: Lê Quang Trường
nguoi_ra_soat: Đặng Hải Đăng
trang_thai: NHAP
---

# Test case của Lê Quang Trường

Có 28 ca. Trước khi chạy, mở hệ thống, nạp lại dữ liệu mẫu và xoá sản phẩm còn trong giỏ. Mọi tài khoản mẫu có mật khẩu 123456. Trang bán hàng ở http://localhost:5174, trang quản trị ở http://localhost:5173.

## [TC-101] Không đăng ký được khi xác nhận mật khẩu không khớp

Người đăng ký gõ nhầm ở ô xác nhận mật khẩu. Hệ thống phải chỉ ra chỗ sai và chưa tạo tài khoản.

Yêu cầu liên quan là YC-102. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

Họ tên Test Không Khớp, email test_102@gmail.com, mật khẩu 123456, xác nhận mật khẩu 1234567.

### Các bước

1. Mở trang bán hàng, vào trang đăng ký.
2. Nhập bốn ô theo dữ liệu, bấm Tạo tài khoản.
3. Mở trang đăng nhập, đăng nhập bằng test_102@gmail.com với mật khẩu 123456.

### Kết quả mong đợi

Ở bước 2, trang báo "Mật khẩu xác nhận không khớp" và vẫn ở trang đăng ký. Ở bước 3, không đăng nhập được, vì tài khoản chưa được tạo.

## [TC-102] Không đăng ký được khi họ tên chỉ có khoảng trắng

Người đăng ký chỉ gõ dấu cách vào ô họ tên. Hệ thống phải coi như chưa nhập họ tên và không cho đăng ký.

Yêu cầu liên quan là YC-102. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

Họ tên là ba dấu cách, email test_103@gmail.com, mật khẩu và xác nhận mật khẩu 123456.

### Các bước

1. Mở trang đăng ký, nhập theo dữ liệu.
2. Bấm Tạo tài khoản.

### Kết quả mong đợi

Ở bước 2, trang báo họ tên không hợp lệ và vẫn ở trang đăng ký, không có thông báo đăng ký thành công.

## [TC-103] Không đăng ký được với mật khẩu quá ngắn

Người đăng ký đặt mật khẩu chỉ có một ký tự. Hệ thống phải từ chối vì mật khẩu quá ngắn.

Yêu cầu liên quan là YC-102. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập. Nhóm đã chốt độ dài mật khẩu tối thiểu.

### Dữ liệu

Họ tên Test Mật Khẩu Ngắn, email test_104@gmail.com, mật khẩu và xác nhận mật khẩu là 1.

### Các bước

1. Mở trang đăng ký, nhập theo dữ liệu.
2. Bấm Tạo tài khoản.

### Kết quả mong đợi

Ở bước 2, trang báo mật khẩu quá ngắn và vẫn ở trang đăng ký.

## [TC-104] Không đăng ký được bằng email đã có, viết khác chữ hoa

Khách đăng ký lại bằng email đã có, chỉ khác là viết hoa. Hệ thống phải nhận ra đây là email cũ và giữ nguyên tài khoản đang có.

Yêu cầu liên quan là YC-103. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập. Tài khoản customer@gmail.com đã có sẵn.

### Dữ liệu

Họ tên Test Trùng Email, email CUSTOMER@gmail.com, mật khẩu và xác nhận mật khẩu 654321.

### Các bước

1. Mở trang đăng ký, nhập theo dữ liệu, bấm Tạo tài khoản.
2. Mở trang đăng nhập, đăng nhập bằng customer@gmail.com với mật khẩu 123456.

### Kết quả mong đợi

Ở bước 1, trang báo email đã tồn tại và vẫn ở trang đăng ký. Ở bước 2, đăng nhập được bằng mật khẩu cũ, tài khoản cũ không bị thay đổi.

## [TC-105] Đăng nhập được khi gõ email có chữ hoa

Khách gõ email có chữ hoa khi đăng nhập. Hệ thống vẫn phải cho vào vì chữ hoa và chữ thường là cùng một email.

Yêu cầu liên quan là YC-103. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

Email Customer@Gmail.com, mật khẩu 123456.

### Các bước

1. Mở trang đăng nhập của trang bán hàng.
2. Nhập dữ liệu, bấm Đăng nhập.

### Kết quả mong đợi

Ở bước 2, vào trang chủ và thấy nút Logout, giống như khi gõ customer@gmail.com.

## [TC-106] Đăng nhập sai mật khẩu thì bị từ chối và được báo rõ

Khách gõ đúng email nhưng sai mật khẩu. Hệ thống không cho vào và phải nói rõ lý do để khách biết đường sửa.

Yêu cầu liên quan là YC-105. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

Email customer@gmail.com, mật khẩu sai 654321.

### Các bước

1. Mở trang đăng nhập, nhập dữ liệu.
2. Bấm Đăng nhập, đọc thông báo.

### Kết quả mong đợi

Không đăng nhập được, vẫn ở trang đăng nhập. Thông báo cho biết email hoặc mật khẩu không đúng, bằng câu người dùng hiểu được.

## [TC-107] Tài khoản bị khoá không đăng nhập được

Người có tài khoản đang bị khoá thử đăng nhập. Hệ thống không cho vào và phải báo là tài khoản đã bị khoá.

Yêu cầu liên quan là YC-105. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập. Tài khoản locked@gmail.com đang bị khoá trong dữ liệu mẫu.

### Dữ liệu

locked@gmail.com với mật khẩu 123456.

### Các bước

1. Mở trang đăng nhập, nhập dữ liệu, bấm Đăng nhập.
2. Đọc thông báo trên trang.

### Kết quả mong đợi

Ở bước 1, không đăng nhập được, vẫn ở trang đăng nhập. Ở bước 2, thông báo cho biết tài khoản đã bị khoá.

## [TC-108] Không lưu được hồ sơ có số điện thoại là chữ

Khách sửa số điện thoại trong hồ sơ thành chữ. Hệ thống phải từ chối và báo số điện thoại chưa đúng.

Yêu cầu liên quan là YC-106. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

### Dữ liệu

Số điện thoại abc.

### Các bước

1. Mở trang Hồ sơ, tab Hồ sơ cá nhân.
2. Xoá số điện thoại, nhập abc, bấm Lưu thay đổi.

### Kết quả mong đợi

Ở bước 2, trang báo số điện thoại không hợp lệ, không báo cập nhật thành công.

## [TC-109] Khách hàng đổi mật khẩu ở tab Bảo mật

Khách muốn đổi mật khẩu ở tab Bảo mật. Ca này kiểm tra tab có chỗ đổi mật khẩu và mật khẩu mới dùng được.

Yêu cầu liên quan là YC-107. Ca có ưu tiên trung bình, thiết kế theo luồng chính.

### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com. Nếu đổi được mật khẩu thì nạp lại dữ liệu mẫu trước khi chạy ca khác.

### Dữ liệu

Mật khẩu hiện tại 123456, mật khẩu mới 1234567.

### Các bước

1. Mở trang Hồ sơ, bấm tab Bảo mật.
2. Nhập mật khẩu hiện tại và mật khẩu mới, bấm lưu.
3. Đăng xuất, đăng nhập lại bằng mật khẩu mới.

### Kết quả mong đợi

Ở bước 1, có chỗ nhập để đổi mật khẩu. Nếu không có thì ca Không đạt và dừng ở đây. Ở bước 2, trang báo đổi mật khẩu thành công. Ở bước 3, đăng nhập được bằng mật khẩu mới.

## [TC-110] Tài khoản bị khoá khi đang mở trang thì không thao tác tiếp được

Admin khoá một tài khoản trong lúc người đó đang mở trang. Việc khoá phải có hiệu lực ngay, người bị khoá không lưu thêm được gì.

Yêu cầu liên quan là YC-108. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Đã đăng ký sẵn tài khoản test_khoa@gmail.com với mật khẩu 123456 trên trang đăng ký. Dùng hai trình duyệt.

### Dữ liệu

Trình duyệt A dùng admin dang@gmail.com. Trình duyệt B dùng test_khoa@gmail.com. Họ tên mới Test Sau Khoá.

### Các bước

1. Ở trình duyệt B, đăng nhập trang bán hàng, mở trang Hồ sơ và để nguyên.
2. Ở trình duyệt A, đăng nhập trang quản trị, mở Khách hàng, tìm test_khoa, bấm Khóa tài khoản.
3. Ở trình duyệt B, không tải lại trang, đổi họ tên theo dữ liệu, bấm Lưu thay đổi.
4. Ở trình duyệt B, đăng xuất rồi đăng nhập lại.

### Kết quả mong đợi

Ở bước 2, dòng test_khoa chuyển sang trạng thái đã khoá. Ở bước 3, không lưu được, trang không báo cập nhật thành công. Ở bước 4, không đăng nhập được.

## [TC-111] Shipper bị đổi về khách hàng thì không dùng được cổng shipper nữa

Admin thu lại quyền shipper của một người đang mở cổng shipper. Người đó phải mất quyền xem đơn và địa chỉ khách ngay.

Yêu cầu liên quan là YC-109. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Đã đăng ký sẵn tài khoản test_vai@gmail.com với mật khẩu 123456 và admin đã đổi vai sang Shipper. Dùng hai trình duyệt.

### Dữ liệu

Trình duyệt A dùng admin dang@gmail.com. Trình duyệt B dùng test_vai@gmail.com.

### Các bước

1. Ở trình duyệt B, đăng nhập trang quản trị, mở Shipper Portal.
2. Ở trình duyệt A, mở Khách hàng, tìm test_vai, đổi vai về Customer.
3. Ở trình duyệt B, tải lại trang.

### Kết quả mong đợi

Ở bước 1, thấy cổng shipper và các đơn chờ nhận. Ở bước 2, ô vai hiện Customer. Ở bước 3, không còn thấy danh sách đơn, tên, số điện thoại và địa chỉ người nhận.

## [TC-112] Admin thấy đủ menu ở trang quản trị

Admin được dùng mọi chức năng của trang quản trị. Vì vậy menu của admin phải có đủ tất cả các mục.

Yêu cầu liên quan là YC-110. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

dang@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Đọc các mục ở menu trái.

### Kết quả mong đợi

Ở bước 2, menu có đúng 8 mục Tổng quan, Khách hàng, Danh mục, Sản phẩm, Đơn hàng, Mã giảm giá, CSKH Chat, Shipper Portal.

## [TC-113] Không nhận tệp văn bản làm ảnh đại diện

Khách chọn nhầm một tệp văn bản làm ảnh đại diện. Hệ thống phải từ chối và giữ nguyên ảnh cũ.

Yêu cầu liên quan là YC-106. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

### Dữ liệu

Tệp note.txt có sẵn trên máy.

### Các bước

1. Mở trang Hồ sơ, bấm đổi ảnh đại diện.
2. Trong cửa sổ chọn tệp, đổi kiểu tệp sang All files, chọn note.txt.
3. Nhấn F5.

### Kết quả mong đợi

Ở bước 2, trang báo chỉ nhận tệp ảnh, không báo cập nhật thành công. Ở bước 3, ảnh đại diện vẫn như cũ.

## [TC-114] Đăng ký tài khoản mới thành công

Khách nhập đủ thông tin hợp lệ để mở tài khoản. Tài khoản mới phải đăng nhập được ngay và có vai khách hàng.

Yêu cầu liên quan là YC-101. Ca có ưu tiên cao, thiết kế theo luồng chính.

### Chuẩn bị

Chưa đăng nhập. Email test_dangky@gmail.com chưa đăng ký.

### Dữ liệu

Họ tên Test Đăng Ký, email test_dangky@gmail.com, mật khẩu và xác nhận mật khẩu 123456. Admin dang@gmail.com.

### Các bước

1. Mở trang đăng ký, nhập theo dữ liệu, bấm Tạo tài khoản.
2. Đăng nhập trang bán hàng bằng tài khoản vừa tạo.
3. Đăng nhập trang quản trị bằng admin, mở Khách hàng, tìm test_dangky.

### Kết quả mong đợi

Ở bước 1, trang báo đăng ký thành công và chuyển tới trang đăng nhập. Ở bước 2, vào trang chủ, có nút Logout. Ở bước 3, có tài khoản test_dangky với vai Customer.

## [TC-115] Đăng nhập thành công bằng email và mật khẩu đúng

Khách đã có tài khoản nhập đúng email và mật khẩu. Hệ thống phải đưa khách vào trang chủ.

Yêu cầu liên quan là YC-104. Ca có ưu tiên cao, thiết kế theo luồng chính.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

customer@gmail.com với mật khẩu 123456.

### Các bước

1. Mở trang đăng nhập của trang bán hàng.
2. Nhập dữ liệu, bấm Đăng nhập.

### Kết quả mong đợi

Ở bước 2, vào trang chủ và thấy nút Logout.

## [TC-116] Đăng xuất rồi thì không vào được trang Hồ sơ

Khách đăng xuất sau khi dùng xong. Người dùng máy sau đó không được vào trang cá nhân của khách.

Yêu cầu liên quan là YC-104. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

### Dữ liệu

Đường dẫn trang Hồ sơ là http://localhost:5174/profile.

### Các bước

1. Mở trang Hồ sơ.
2. Bấm Logout.
3. Gõ đường dẫn trang Hồ sơ vào thanh địa chỉ.

### Kết quả mong đợi

Ở bước 1, thấy thông tin của khách. Ở bước 2, chuyển về trang đăng nhập. Ở bước 3, bị chặn, không mở được trang Hồ sơ và không thấy thông tin của khách.

## [TC-117] Tài khoản được mở khoá thì đăng nhập lại được

Admin mở khoá cho một người đang bị khoá. Người đó phải đăng nhập lại được bằng mật khẩu cũ.

Yêu cầu liên quan là YC-108. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Đã đăng ký sẵn tài khoản test_mokhoa@gmail.com với mật khẩu 123456 và admin đã khoá tài khoản này. Dùng hai trình duyệt.

### Dữ liệu

Trình duyệt A dùng admin dang@gmail.com. Trình duyệt B dùng test_mokhoa@gmail.com.

### Các bước

1. Ở trình duyệt B, đăng nhập trang bán hàng.
2. Ở trình duyệt A, mở Khách hàng, tìm test_mokhoa, mở khoá tài khoản.
3. Ở trình duyệt B, đăng nhập lại.

### Kết quả mong đợi

Ở bước 1, không đăng nhập được. Ở bước 2, dòng test_mokhoa trở lại trạng thái hoạt động. Ở bước 3, đăng nhập được, vào trang chủ.

## [TC-118] Đổi ảnh đại diện bằng ảnh hợp lệ, tải lại vẫn còn

Khách đổi ảnh đại diện bằng một tệp ảnh. Ảnh mới phải hiện ngay và vẫn còn sau khi tải lại trang.

Yêu cầu liên quan là YC-106. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

### Dữ liệu

Một tệp ảnh PNG hoặc JPG có sẵn trên máy.

### Các bước

1. Mở trang Hồ sơ, bấm biểu tượng máy ảnh, chọn tệp ảnh.
2. Nhấn F5.

### Kết quả mong đợi

Ở bước 1, trang báo đổi ảnh thành công và hiện ảnh mới. Ở bước 2, ảnh mới vẫn còn.

## [TC-119] Đăng nhập bằng email chưa đăng ký thì bị từ chối và được báo rõ

Khách đăng nhập bằng một email chưa có tài khoản. Hệ thống không cho vào và phải nói rõ lý do để khách biết đường sửa.

Yêu cầu liên quan là YC-105. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

### Chuẩn bị

Chưa đăng nhập.

### Dữ liệu

Email khongco@gmail.com, mật khẩu 123456.

### Các bước

1. Mở trang đăng nhập, nhập dữ liệu.
2. Bấm Đăng nhập, đọc thông báo.

### Kết quả mong đợi

Không đăng nhập được, vẫn ở trang đăng nhập. Thông báo cho biết email hoặc mật khẩu không đúng, bằng câu người dùng hiểu được.

## [TC-120] Không lưu được hồ sơ khi để trống họ tên, không sửa được email

Khách mở hồ sơ, thử sửa email rồi xoá trống họ tên. Email không được cho sửa, còn họ tên là bắt buộc.

Yêu cầu liên quan là YC-106. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

### Dữ liệu

Ô họ tên để trống.

### Các bước

1. Mở trang Hồ sơ, tab Hồ sơ cá nhân, thử sửa ô email.
2. Xoá trống họ tên, bấm Lưu thay đổi.
3. Tải lại trang.

### Kết quả mong đợi

Ở bước 1, không sửa được email. Ở bước 2, trang yêu cầu nhập họ tên, không báo cập nhật thành công. Ở bước 3, họ tên vẫn là Customer Demo.

## [TC-121] CSKH chỉ thấy đúng menu của mình ở trang quản trị

Mỗi vai trên trang quản trị chỉ được thấy phần việc của mình. Ca này kiểm tra menu của CSKH.

Yêu cầu liên quan là YC-110. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

cskh@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Đọc các mục ở menu trái.

### Kết quả mong đợi

Ở bước 2, menu có đúng 3 mục Tổng quan, Đơn hàng, CSKH Chat, không có mục nào khác.

## [TC-122] Thủ kho chỉ thấy đúng menu của mình ở trang quản trị

Mỗi vai trên trang quản trị chỉ được thấy phần việc của mình. Ca này kiểm tra menu của thủ kho.

Yêu cầu liên quan là YC-110. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

thukho@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Đọc các mục ở menu trái.

### Kết quả mong đợi

Ở bước 2, menu có đúng 4 mục Tổng quan, Danh mục, Sản phẩm, Đơn hàng, không có mục nào khác.

## [TC-123] Shipper chỉ thấy đúng menu của mình ở trang quản trị

Mỗi vai trên trang quản trị chỉ được thấy phần việc của mình. Ca này kiểm tra menu của shipper.

Yêu cầu liên quan là YC-110. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

shipper@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Đọc các mục ở menu trái.

### Kết quả mong đợi

Ở bước 2, menu có đúng 2 mục Tổng quan, Shipper Portal, không có mục nào khác.

## [TC-124] Khách hàng không đăng nhập được trang quản trị

Trang quản trị chỉ dành cho nhân viên. Khách hàng nhập đúng email và mật khẩu của mình cũng không được vào.

Yêu cầu liên quan là YC-110. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

customer@gmail.com, mật khẩu 123456.

### Các bước

1. Mở trang quản trị, nhập dữ liệu, bấm nút đăng nhập.

### Kết quả mong đợi

Khách hàng vẫn ở trang đăng nhập, không thấy menu quản trị.

## [TC-125] CSKH không xem được danh sách khách hàng

Chỉ admin được quản lý người dùng. CSKH không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem được thông tin của ai.

Yêu cầu liên quan là YC-111. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

cskh@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/users, chờ tải xong.

### Kết quả mong đợi

Ở bước 1, không có mục Khách hàng. Ở bước 2, không thấy tên và email của người dùng nào.

## [TC-126] Thủ kho không xem được danh sách khách hàng

Chỉ admin được quản lý người dùng. Thủ kho không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem được thông tin của ai.

Yêu cầu liên quan là YC-111. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

thukho@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng thukho@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/users, chờ tải xong.

### Kết quả mong đợi

Ở bước 1, không có mục Khách hàng. Ở bước 2, không thấy tên và email của người dùng nào.

## [TC-127] Shipper không xem được danh sách khách hàng

Chỉ admin được quản lý người dùng. Shipper không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem được thông tin của ai.

Yêu cầu liên quan là YC-111. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

shipper@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/users, chờ tải xong.

### Kết quả mong đợi

Ở bước 1, không có mục Khách hàng. Ở bước 2, không thấy tên và email của người dùng nào.

## [TC-803] Luồng tài khoản: đăng ký, sửa hồ sơ, được cấp vai CSKH

Một người mới đăng ký, cập nhật hồ sơ rồi được admin cấp vai CSKH. Sau đó người này vào được trang quản trị với đúng menu của CSKH.

Yêu cầu liên quan là YC-101, YC-104, YC-106 và YC-109. Ca có ưu tiên cao, thiết kế theo luồng hệ thống.

### Chuẩn bị

Email test_luong01@gmail.com chưa đăng ký. Dùng hai trình duyệt.

### Dữ liệu

Họ tên Test Luồng, email test_luong01@gmail.com, mật khẩu 123456, họ tên mới Test Luồng Mới, số điện thoại 0912345678. Admin dang@gmail.com.

### Các bước

1. Người dùng mở trang đăng ký, nhập dữ liệu, bấm Tạo tài khoản.
2. Người dùng đăng nhập trang bán hàng bằng tài khoản mới.
3. Người dùng mở Hồ sơ, sửa họ tên thành Test Luồng Mới, nhập số điện thoại, bấm Lưu thay đổi. Sau đó tải lại trang.
4. Người dùng bấm Logout, rồi gõ vào thanh địa chỉ http://localhost:5174/profile.
5. Admin đăng nhập trang quản trị, mở Khách hàng, tìm test_luong01, đổi vai sang CSKH.
6. Người dùng đăng nhập trang quản trị bằng tài khoản mới.

### Kết quả mong đợi

Ở bước 1, trang báo "Đăng ký thành công! Vui lòng đăng nhập." và chuyển tới trang đăng nhập. Ở bước 2, vào trang chủ, có nút Logout. Ở bước 3, trang báo "Cập nhật hồ sơ thành công!", tải lại vẫn thấy họ tên và số điện thoại vừa nhập.

Ở bước 4, bị chặn, không mở được trang Hồ sơ. Ở bước 5, ô vai hiện CSKH. Ở bước 6, vào được trang quản trị, menu có Tổng quan, Đơn hàng, CSKH Chat.

