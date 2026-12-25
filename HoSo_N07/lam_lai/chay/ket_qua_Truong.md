# Kết quả chạy phần của Lê Quang Trường

Kết quả lấy từ lượt chạy ngày 24/12/2026, cách chạy ghi ở `prompt/cau_hinh.md`. Bạn không phải chạy lại. Hãy đọc qua một lượt trước khi đưa lên Jira, thấy chỗ nào không đúng thì sửa hoặc hỏi Đăng.

Ảnh nằm trong thư mục `anh_chay_thu`.

## Các ca

| Ca | Tên ca | Kết quả | Bug gặp | Kết quả thực tế | Tên ảnh |
|---|---|---|---|---|---|
| TC-101 | Không đăng ký được khi xác nhận mật khẩu không khớp | Đạt |  | Bước 2 hiện "Mật khẩu xác nhận không khớp", vẫn ở trang đăng ký. Bước 3 không đăng nhập được. | TC-101.jpg |
| TC-102 | Không đăng ký được khi họ tên chỉ có khoảng trắng | Không đạt | BUG-01 | Trang báo "Đăng ký thành công! Vui lòng đăng nhập." và chuyển tới trang đăng nhập. | TC-102.jpg |
| TC-103 | Không đăng ký được với mật khẩu quá ngắn | Không đạt | BUG-02 | Trang báo đăng ký thành công và chuyển tới trang đăng nhập. | TC-103.jpg |
| TC-104 | Không đăng ký được bằng email đã có, viết khác chữ hoa | Không đạt | BUG-34 | Bước 1 không tạo được tài khoản, nhưng trang chỉ hiện "Tạo tài khoản thất bại", không nói email đã có. Bước 2 đăng nhập được bằng mật khẩu cũ. | TC-104.jpg |
| TC-105 | Đăng nhập được khi gõ email có chữ hoa | Không đạt | BUG-03 | Không đăng nhập được, vẫn ở trang đăng nhập và hiện một câu tiếng Anh khó hiểu. | TC-105.jpg |
| TC-106 | Đăng nhập sai mật khẩu thì bị từ chối và được báo rõ | Không đạt | BUG-04 | Không vào được, đúng yêu cầu. Nhưng trang chỉ hiện một câu tiếng Anh kèm mã số, không nói email hoặc mật khẩu sai. | TC-106.jpg |
| TC-107 | Tài khoản bị khoá không đăng nhập được | Không đạt | BUG-04 | Không vào được, đúng yêu cầu. Nhưng trang chỉ hiện một câu tiếng Anh kèm mã số, không nói tài khoản bị khoá. | TC-107.jpg |
| TC-108 | Không lưu được hồ sơ có số điện thoại là chữ | Không đạt | BUG-05 | Nhập abc mà trang vẫn báo "Cập nhật hồ sơ thành công!". | TC-108.jpg |
| TC-109 | Khách hàng đổi mật khẩu ở tab Bảo mật | Không đạt | BUG-06 | Khung bên phải trống, không có ô nào để đổi mật khẩu. Dừng ở bước 1. | TC-109.jpg |
| TC-110 | Tài khoản bị khoá khi đang mở trang thì không thao tác tiếp được | Không đạt | BUG-07 | Bước 2 dòng test_khoa hiện Đã khóa. Bước 3 trang vẫn báo "Cập nhật hồ sơ thành công!". Bước 4 không đăng nhập được. | TC-110_2.jpg |
| TC-111 | Shipper bị đổi về khách hàng thì không dùng được cổng shipper nữa | Không đạt | BUG-08 | Bước 2 ô vai đã hiện Customer. Bước 3 tải lại vẫn ở cổng shipper, thấy đơn 1 và đơn 5 kèm tên, số điện thoại, địa chỉ người nhận. | TC-111_2.jpg |
| TC-112 | Admin thấy đủ menu ở trang quản trị | Đạt |  | Menu có đúng 8 mục như mong đợi. | TC-112.jpg |
| TC-113 | Không nhận tệp văn bản làm ảnh đại diện | Không đạt | BUG-25 | Trang báo "Cập nhật ảnh đại diện thành công!" và ảnh bị vỡ ngay. Tải lại trang thì trở về chữ cái đầu của tên như cũ. | TC-113.jpg |
| TC-114 | Đăng ký tài khoản mới thành công | Đạt |  | Đăng ký thành công, chuyển tới trang đăng nhập, đăng nhập được. Admin thấy tài khoản mới với vai Customer. | TC-114_2.jpg |
| TC-115 | Đăng nhập thành công bằng email và mật khẩu đúng | Đạt |  | Vào trang chủ, có nút Logout. | TC-115.jpg |
| TC-116 | Đăng xuất rồi thì không vào được trang Hồ sơ | Không đạt | BUG-33 | Bước 2 về trang đăng nhập. Bước 3 khung trang Hồ sơ vẫn mở với các ô trống và nút Lưu thay đổi. Trang không lộ thông tin của khách. | TC-116.jpg |
| TC-117 | Tài khoản được mở khoá thì đăng nhập lại được | Đạt |  | Bước 1 không đăng nhập được. Bước 2 dòng test_mokhoa trở lại Hoạt động. Bước 3 vào được trang chủ. | TC-117.jpg |
| TC-118 | Đổi ảnh đại diện bằng ảnh hợp lệ, tải lại vẫn còn | Không đạt | BUG-32 | Bước 1 báo "Cập nhật ảnh đại diện thành công!" và hiện ảnh mới. Bước 2 ảnh mới mất, trở về chữ cái đầu của tên. | TC-118.jpg, TC-118_2.jpg |
| TC-119 | Đăng nhập bằng email chưa đăng ký thì bị từ chối và được báo rõ | Không đạt | BUG-04 | Không vào được, đúng yêu cầu. Nhưng trang chỉ hiện một câu tiếng Anh kèm mã số, không nói email hoặc mật khẩu sai. | TC-119.jpg |
| TC-120 | Không lưu được hồ sơ khi để trống họ tên, không sửa được email | Đạt |  | Ô email bị khoá, không sửa được. Để trống họ tên thì trang nhắc "Vui lòng điền vào trường này". Tải lại vẫn là Customer Demo. | TC-120.jpg |
| TC-121 | CSKH chỉ thấy đúng menu của mình ở trang quản trị | Đạt |  | Menu có đúng 3 mục như mong đợi. | TC-121.jpg |
| TC-122 | Thủ kho chỉ thấy đúng menu của mình ở trang quản trị | Đạt |  | Menu có đúng 4 mục như mong đợi. | TC-122.jpg |
| TC-123 | Shipper chỉ thấy đúng menu của mình ở trang quản trị | Đạt |  | Menu có đúng 2 mục như mong đợi. | TC-123.jpg |
| TC-124 | Khách hàng không đăng nhập được trang quản trị | Đạt |  | Khách hàng vẫn ở trang đăng nhập, không thấy menu quản trị. | TC-124.jpg |
| TC-125 | CSKH không xem được danh sách khách hàng | Đạt |  | Menu chỉ có Tổng quan, Đơn hàng, CSKH Chat. Gõ đường dẫn thì trang mở ra nhưng ghi "Không tìm thấy người dùng", không thấy tên hay email của ai. | TC-125.jpg |
| TC-126 | Thủ kho không xem được danh sách khách hàng | Đạt |  | Menu chỉ có Tổng quan, Danh mục, Sản phẩm, Đơn hàng. Gõ đường dẫn thì trang mở ra nhưng ghi "Không tìm thấy người dùng", không thấy tên hay email của ai. | TC-126.jpg |
| TC-127 | Shipper không xem được danh sách khách hàng | Đạt |  | Menu chỉ có Tổng quan, Shipper Portal. Gõ đường dẫn thì trang mở ra nhưng ghi "Không tìm thấy người dùng", không thấy tên hay email của ai. | TC-127.jpg |
| TC-803 | Luồng tài khoản: đăng ký, sửa hồ sơ, được cấp vai CSKH | Không đạt | BUG-31, BUG-33 | Bước 1, 2, 5, 6 đúng. Bước 3 trang báo "Cập nhật hồ sơ thành công!" nhưng tải lại thì họ tên trở về Test Luồng và ô số điện thoại trống. Bước 4 khung trang Hồ sơ vẫn mở với các ô trống. | TC-803_2.jpg, TC-803_3.jpg |

## Các bug

| Bug | Tên bug | Gặp ở ca | Tên ảnh |
|---|---|---|---|
| BUG-01 | Đăng ký được tài khoản với họ tên chỉ có khoảng trắng | TC-102 | TC-102.jpg |
| BUG-02 | Đăng ký được tài khoản với mật khẩu chỉ có 1 ký tự | TC-103 | TC-103.jpg |
| BUG-03 | Không đăng nhập được khi gõ email có chữ hoa | TC-105 | TC-105.jpg |
| BUG-04 | Đăng nhập sai chỉ hiện câu tiếng Anh kỹ thuật, người dùng không biết sai ở đâu | TC-106, TC-107, TC-119 | TC-106.jpg, TC-107.jpg, TC-119.jpg |
| BUG-05 | Nhập số điện thoại là chữ trong hồ sơ vẫn báo cập nhật thành công | TC-108 | TC-108.jpg |
| BUG-06 | Tab Bảo mật để trống, khách hàng không đổi được mật khẩu | TC-109 | TC-109.jpg |
| BUG-07 | Tài khoản đã bị khoá vẫn sửa được hồ sơ nếu đang mở trang | TC-110 | TC-110_2.jpg |
| BUG-08 | Người đã bị thu quyền shipper vẫn xem được đơn và địa chỉ khách | TC-111 | TC-111_2.jpg |
| BUG-25 | Chọn tệp văn bản làm ảnh đại diện vẫn báo thành công, ảnh bị vỡ | TC-113 | TC-113.jpg |
| BUG-31 | Lưu hồ sơ xong, tải lại trang thì không thấy thông tin mới | TC-803 | BUG-31.jpg, BUG-31_2.jpg |
| BUG-32 | Đổi ảnh đại diện xong, tải lại trang thì mất ảnh mới | TC-118 | TC-118.jpg, TC-118_2.jpg |
| BUG-33 | Đăng xuất rồi vẫn mở được trang Hồ sơ | TC-116, TC-803 | TC-116.jpg, TC-803_2.jpg, TC-803_3.jpg |
| BUG-34 | Đăng ký trùng email viết hoa không được báo là email đã có | TC-104 | TC-104.jpg |
