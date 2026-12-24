# Kịch bản chạy tay OmniMart, Nhóm 07

Tệp này đủ để cả nhóm ngồi vào chạy. Mỗi người tìm phần có tên mình, làm theo thứ tự các đợt. AI đã tự mở hệ thống và chạy thử cả 121 ca trên trình duyệt ngày 24/12/2026, nên dưới mỗi ca có ghi sẵn điều sẽ thấy.

**Đây chưa phải kết quả của nhóm.** Cô yêu cầu manual test, nên từng bạn vẫn phải tự bấm, tự chụp ảnh và tự ghi kết quả vào phiếu chạy ở bước M3. Phần "AI chạy thử" chỉ để biết trước chỗ nào có lỗi. Ảnh trong thư mục `anh_chay_thu` là ảnh của AI, không đưa lên Jira.

## 1. Kết quả chạy thử

Trong 121 ca có 80 ca Đạt và 41 ca Không đạt, không ca nào bị chặn. Cả 23 bug dự kiến đều gặp lại. Ngoài ra có thêm 6 bug chưa ai ghi.

| Người chạy | Cụm | Số ca | Đạt | Không đạt | Ca không đạt |
|---|---|---|---|---|---|
| Lê Quang Trường | C1 | 28 | 13 | 15 | 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 113, 116, 118, 119, 803 |
| Hà Doãn Quân | C2, C4 | 28 | 22 | 6 | 204, 205, 405, 406, 412, 413 |
| Trương Nguyễn Chí Nguyên | C3 | 20 | 13 | 7 | 303, 307, 308, 310, 312, 315, 316 |
| Đặng Hải Đăng | C5 | 22 | 14 | 8 | 502, 507, 509, 510, 511, 512, 516, 517 |
| Nguyễn Phan Anh | C6, C7 | 23 | 18 | 5 | 602, 603, 605, 611, 707 |

AI chạy trên một bản dữ liệu mẫu riêng trong máy, không đụng tới cơ sở dữ liệu chung của nhóm. Bạn chạy trên dữ liệu khác thì mã đơn mới và số liệu Tổng quan có thể khác, còn lại phải giống.

Bộ này ban đầu có 79 ca, tách ra để mỗi ca chỉ kiểm một ý và thêm 9 ca cho những chỗ đặc tả có mà chưa ai kiểm. Kết quả của phần lớn ca vừa tách lấy từ đúng tình huống đó trong lần chạy khi còn gộp. Bảy ca TC-119, 120, 411, 515, 608, 611, 709 và chín ca thêm sau đều đã chạy riêng.

## 2. Chuẩn bị trước khi chạy

Mở ba cửa sổ PowerShell tại thư mục gốc của project, mỗi cửa sổ chạy một lệnh rồi để nguyên.

```powershell
cd OmniMart_BTL-main\MobileApp\backend; npm run dev
```

```powershell
cd OmniMart_BTL-main\WebAdmin; npm run dev -- --port 5173 --strictPort
```

```powershell
cd OmniMart_BTL-main\WebClient; npm run dev -- --port 5174 --strictPort
```

Trang bán hàng ở http://localhost:5174, trang quản trị ở http://localhost:5173. Mọi tài khoản mẫu có mật khẩu 123456.

| Tài khoản | Dùng để |
|---|---|
| customer@gmail.com | Khách thường, có 2 địa chỉ và đơn 1 đến 4 |
| noaddress@gmail.com | Khách chưa có địa chỉ, chưa có đơn |
| vip@gmail.com | Khách VIP còn hạn, có đơn 5 |
| vipexpired@gmail.com | Khách đã hết hạn VIP |
| locked@gmail.com | Tài khoản đang bị khoá |
| dang@gmail.com | Admin |
| cskh@gmail.com | CSKH |
| thukho@gmail.com | Thủ kho |
| shipper@gmail.com | Shipper, đang giao đơn 2 |
| shipper2@gmail.com | Shipper thứ hai |

**Nạp lại dữ liệu mẫu** theo mục G0.3 trong `testing-deliverables-workflow-v2.md`. Việc này xoá hết đơn hàng, giỏ hàng và đánh giá. Nếu cả nhóm đang dùng chung một cơ sở dữ liệu thì phải báo nhau trước và mỗi lúc chỉ một người chạy. Nạp xong thì đăng nhập lại ở mọi trình duyệt.

**Ca cần hai người** thì mở hai trình duyệt khác nhau, ví dụ Chrome và Edge. Hai thẻ trong cùng một trình duyệt sẽ dùng chung tài khoản.

### Chỗ dễ nhầm khi bấm

- Đăng nhập bằng mật khẩu 123456, Chrome có thể hiện hộp cảnh báo mật khẩu bị lộ và che trang. Bấm OK rồi làm tiếp. Đây là của Chrome, không phải lỗi của web.
- Trang quản trị báo kết quả bằng hộp thoại nhỏ ở giữa màn hình. Chụp ảnh khi hộp thoại còn mở, bấm OK là mất.
- Trang bán hàng báo kết quả ở góc trên bên phải và tự tắt sau vài giây. Thông báo này che nút Logout, chờ nó tắt rồi mới bấm.
- Tìm sản phẩm bằng ô Search... nằm cạnh các nút All, Giày, Quần áo, Phụ kiện ở trang chủ.
- Nút lưu sản phẩm mới tên là Đăng sản phẩm. Nút lưu mã giảm giá tên là Tạo Voucher.
- Xem số tồn bằng nút hình cây bút cạnh Gỡ bỏ ở trang Sản phẩm, rồi chọn tab Biến thể & Tồn kho.
- Trang Mã Giảm Giá có thể có thêm mã ngoài dữ liệu của ca, ví dụ SALE20, FREESHIP, WELCOME10. Đủ 5 mã đã nêu và không có EXPIRED là được.
- Ở TC-707 phải nhìn nút chat ngay sau khi CSKH gửi tin, vì con số chỉ hiện khoảng 5 giây.

## 3. Câu hỏi nhóm phải chốt trước

Chốt khác với đề xuất thì kết quả của ca liên quan sẽ đổi theo.

| Mã | Câu hỏi | Đề xuất | Ca và bug bị ảnh hưởng |
|---|---|---|---|
| NV-01 | Mật khẩu tối thiểu bao nhiêu ký tự | 6 ký tự | TC-103, BUG-02 |
| NV-02 | Người đăng nhập sau có được thấy giỏ của người trước không | Không, mỗi tài khoản một giỏ | TC-303, BUG-13 |
| NV-04 | Số điện thoại gồm bao nhiêu chữ số | Chỉ chữ số, dài 10 số | TC-108, TC-308 |
| NV-05 | VIP còn hạn nâng cấp tiếp thì tính hạn thế nào | Hỏi trước, chưa viết ca | Chưa có |
| NV-06 | VIP mua size có giá riêng thì được giảm bao nhiêu | Chỉ kiểm hai tổng tiền bằng nhau | TC-611, BUG-23 |
| NV-07 | Trang Hồ sơ ghi VIP được giảm 10% mọi đơn và miễn phí vận chuyển toàn quốc, còn SRS không ghi như vậy. Bên nào đúng | Phí vận chuyển theo YC-306 | TC-604, TC-605, TC-609, TC-610, TC-611, BUG-23 |

## 4. Kịch bản từng người

### 4.1. Lê Quang Trường, cụm C1

| Đợt | Chạy lần lượt | Nạp lại dữ liệu trước đợt |
|---|---|---|
| Đợt 1, chưa đăng nhập | 101, 102, 103, 104, 105, 106, 119, 107, 114, 115 | Có |
| Đợt 2, trang bán hàng bằng customer@gmail.com | 109, 113, 118, 108, 120, 116 | Không cần |
| Đợt 3, có admin, dùng hai trình duyệt | 112, 121, 122, 123, 124, 125, 126, 127, 117, 110, 111, 803 | Không cần |

#### Đợt 1, chưa đăng nhập

##### TC-101. Không đăng ký được khi xác nhận mật khẩu không khớp

Người đăng ký gõ nhầm ở ô xác nhận mật khẩu. Hệ thống phải chỉ ra chỗ sai và chưa tạo tài khoản. Thuộc yêu cầu YC-102.

**Chuẩn bị.** Chưa đăng nhập.

**Dữ liệu.** Họ tên Test Không Khớp, email test_102@gmail.com, mật khẩu 123456, xác nhận mật khẩu 1234567.

**Các bước.**

1. Mở trang bán hàng, vào trang đăng ký.
2. Nhập bốn ô theo dữ liệu, bấm Tạo tài khoản.
3. Mở trang đăng nhập, đăng nhập bằng test_102@gmail.com với mật khẩu 123456.

**Mong đợi.** Ở bước 2, trang báo "Mật khẩu xác nhận không khớp" và vẫn ở trang đăng ký. Ở bước 3, không đăng nhập được, vì tài khoản chưa được tạo.

**AI chạy thử: Đạt.** Bước 2 hiện "Mật khẩu xác nhận không khớp", vẫn ở trang đăng ký. Bước 3 không đăng nhập được.

Ảnh tham khảo: [TC-101](anh_chay_thu/TC-101.jpg)

##### TC-102. Không đăng ký được khi họ tên chỉ có khoảng trắng

Người đăng ký chỉ gõ dấu cách vào ô họ tên. Hệ thống phải coi như chưa nhập họ tên và không cho đăng ký. Thuộc yêu cầu YC-102.

**Chuẩn bị.** Chưa đăng nhập.

**Dữ liệu.** Họ tên là ba dấu cách, email test_103@gmail.com, mật khẩu và xác nhận mật khẩu 123456.

**Các bước.**

1. Mở trang đăng ký, nhập theo dữ liệu.
2. Bấm Tạo tài khoản.

**Mong đợi.** Ở bước 2, trang báo họ tên không hợp lệ và vẫn ở trang đăng ký, không có thông báo đăng ký thành công.

**AI chạy thử: Không đạt.** Trang báo "Đăng ký thành công! Vui lòng đăng nhập." và chuyển tới trang đăng nhập. Đăng nhập được, ô họ tên trong Hồ sơ trống. Ghi vào BUG-01.

<img src="anh_chay_thu/TC-102.jpg" width="420" alt="TC-102">

##### TC-103. Không đăng ký được với mật khẩu quá ngắn

Người đăng ký đặt mật khẩu chỉ có một ký tự. Hệ thống phải từ chối vì mật khẩu quá ngắn. Thuộc yêu cầu YC-102.

**Chuẩn bị.** Chưa đăng nhập. Nhóm đã chốt độ dài mật khẩu tối thiểu.

**Dữ liệu.** Họ tên Test Mật Khẩu Ngắn, email test_104@gmail.com, mật khẩu và xác nhận mật khẩu là 1.

**Các bước.**

1. Mở trang đăng ký, nhập theo dữ liệu.
2. Bấm Tạo tài khoản.

**Mong đợi.** Ở bước 2, trang báo mật khẩu quá ngắn và vẫn ở trang đăng ký.

**AI chạy thử: Không đạt.** Trang báo đăng ký thành công. Đăng nhập được bằng mật khẩu chỉ có 1 ký tự. Ghi vào BUG-02.

<img src="anh_chay_thu/TC-103.jpg" width="420" alt="TC-103">

##### TC-104. Không đăng ký được bằng email đã có, viết khác chữ hoa

Khách đăng ký lại bằng email đã có, chỉ khác là viết hoa. Hệ thống phải nhận ra đây là email cũ và giữ nguyên tài khoản đang có. Thuộc yêu cầu YC-103.

**Chuẩn bị.** Chưa đăng nhập. Tài khoản customer@gmail.com đã có sẵn.

**Dữ liệu.** Họ tên Test Trùng Email, email CUSTOMER@gmail.com, mật khẩu và xác nhận mật khẩu 654321.

**Các bước.**

1. Mở trang đăng ký, nhập theo dữ liệu, bấm Tạo tài khoản.
2. Mở trang đăng nhập, đăng nhập bằng customer@gmail.com với mật khẩu 123456.

**Mong đợi.** Ở bước 1, trang báo email đã tồn tại và vẫn ở trang đăng ký. Ở bước 2, đăng nhập được bằng mật khẩu cũ, tài khoản cũ không bị thay đổi.

**AI chạy thử: Không đạt.** Bước 1 không tạo được tài khoản, nhưng trang chỉ hiện "Tạo tài khoản thất bại", không nói email đã có. Thử thêm với customer@gmail.com viết thường thì trang báo đúng "Email đã tồn tại". Bước 2 đăng nhập được bằng mật khẩu cũ. Ghi vào BUG-34.

<img src="anh_chay_thu/TC-104.jpg" width="420" alt="TC-104">

##### TC-105. Đăng nhập được khi gõ email có chữ hoa

Khách gõ email có chữ hoa khi đăng nhập. Hệ thống vẫn phải cho vào vì chữ hoa và chữ thường là cùng một email. Thuộc yêu cầu YC-103.

**Chuẩn bị.** Chưa đăng nhập.

**Dữ liệu.** Email Customer@Gmail.com, mật khẩu 123456.

**Các bước.**

1. Mở trang đăng nhập của trang bán hàng.
2. Nhập dữ liệu, bấm Đăng nhập.

**Mong đợi.** Ở bước 2, vào trang chủ và thấy nút Logout, giống như khi gõ customer@gmail.com.

**AI chạy thử: Không đạt.** Không đăng nhập được, vẫn ở trang đăng nhập và hiện một câu tiếng Anh khó hiểu. Ghi vào BUG-03.

<img src="anh_chay_thu/TC-105.jpg" width="420" alt="TC-105">

##### TC-106. Đăng nhập sai mật khẩu thì bị từ chối và được báo rõ

Khách gõ đúng email nhưng sai mật khẩu. Hệ thống không cho vào và phải nói rõ lý do để khách biết đường sửa. Thuộc yêu cầu YC-105.

**Chuẩn bị.** Chưa đăng nhập.

**Dữ liệu.** Email customer@gmail.com, mật khẩu sai 654321.

**Các bước.**

1. Mở trang đăng nhập, nhập dữ liệu.
2. Bấm Đăng nhập, đọc thông báo.

**Mong đợi.** Không đăng nhập được, vẫn ở trang đăng nhập. Thông báo cho biết email hoặc mật khẩu không đúng, bằng câu người dùng hiểu được.

**AI chạy thử: Không đạt.** Không vào được, đúng yêu cầu. Nhưng trang chỉ hiện một câu tiếng Anh kèm mã số, không nói email hoặc mật khẩu sai. Ghi vào BUG-04.

<img src="anh_chay_thu/TC-106.jpg" width="420" alt="TC-106">

##### TC-119. Đăng nhập bằng email chưa đăng ký thì bị từ chối và được báo rõ

Khách đăng nhập bằng một email chưa có tài khoản. Hệ thống không cho vào và phải nói rõ lý do để khách biết đường sửa. Thuộc yêu cầu YC-105.

**Chuẩn bị.** Chưa đăng nhập.

**Dữ liệu.** Email khongco@gmail.com, mật khẩu 123456.

**Các bước.**

1. Mở trang đăng nhập, nhập dữ liệu.
2. Bấm Đăng nhập, đọc thông báo.

**Mong đợi.** Không đăng nhập được, vẫn ở trang đăng nhập. Thông báo cho biết email hoặc mật khẩu không đúng, bằng câu người dùng hiểu được.

**AI chạy thử: Không đạt.** Không vào được, đúng yêu cầu. Nhưng trang chỉ hiện một câu tiếng Anh kèm mã số, không nói email hoặc mật khẩu sai. Ghi vào BUG-04.

<img src="anh_chay_thu/TC-119.jpg" width="420" alt="TC-119">

##### TC-107. Tài khoản bị khoá không đăng nhập được

Người có tài khoản đang bị khoá thử đăng nhập. Hệ thống không cho vào và phải báo là tài khoản đã bị khoá. Thuộc yêu cầu YC-105.

**Chuẩn bị.** Chưa đăng nhập. Tài khoản locked@gmail.com đang bị khoá trong dữ liệu mẫu.

**Dữ liệu.** locked@gmail.com với mật khẩu 123456.

**Các bước.**

1. Mở trang đăng nhập, nhập dữ liệu, bấm Đăng nhập.
2. Đọc thông báo trên trang.

**Mong đợi.** Ở bước 1, không đăng nhập được, vẫn ở trang đăng nhập. Ở bước 2, thông báo cho biết tài khoản đã bị khoá.

**AI chạy thử: Không đạt.** Không vào được, đúng yêu cầu. Nhưng trang chỉ hiện một câu tiếng Anh kèm mã số, không nói tài khoản bị khoá. Ghi vào BUG-04.

<img src="anh_chay_thu/TC-107.jpg" width="420" alt="TC-107">

##### TC-114. Đăng ký tài khoản mới thành công

Khách nhập đủ thông tin hợp lệ để mở tài khoản. Tài khoản mới phải đăng nhập được ngay và có vai khách hàng. Thuộc yêu cầu YC-101.

**Chuẩn bị.** Chưa đăng nhập. Email test_dangky@gmail.com chưa đăng ký.

**Dữ liệu.** Họ tên Test Đăng Ký, email test_dangky@gmail.com, mật khẩu và xác nhận mật khẩu 123456. Admin dang@gmail.com.

**Các bước.**

1. Mở trang đăng ký, nhập theo dữ liệu, bấm Tạo tài khoản.
2. Đăng nhập trang bán hàng bằng tài khoản vừa tạo.
3. Đăng nhập trang quản trị bằng admin, mở Khách hàng, tìm test_dangky.

**Mong đợi.** Ở bước 1, trang báo đăng ký thành công và chuyển tới trang đăng nhập. Ở bước 2, vào trang chủ, có nút Logout. Ở bước 3, có tài khoản test_dangky với vai Customer.

**AI chạy thử: Đạt.** Đăng ký thành công, chuyển tới trang đăng nhập, đăng nhập được. Admin thấy tài khoản mới với vai Customer.

Ảnh tham khảo: [TC-114_2](anh_chay_thu/TC-114_2.jpg)

##### TC-115. Đăng nhập thành công bằng email và mật khẩu đúng

Khách đã có tài khoản nhập đúng email và mật khẩu. Hệ thống phải đưa khách vào trang chủ. Thuộc yêu cầu YC-104.

**Chuẩn bị.** Chưa đăng nhập.

**Dữ liệu.** customer@gmail.com với mật khẩu 123456.

**Các bước.**

1. Mở trang đăng nhập của trang bán hàng.
2. Nhập dữ liệu, bấm Đăng nhập.

**Mong đợi.** Ở bước 2, vào trang chủ và thấy nút Logout.

**AI chạy thử: Đạt.** Vào trang chủ, có nút Logout.

Ảnh tham khảo: [TC-115](anh_chay_thu/TC-115.jpg)

#### Đợt 2, trang bán hàng bằng customer@gmail.com

##### TC-109. Khách hàng đổi mật khẩu ở tab Bảo mật

Khách muốn đổi mật khẩu ở tab Bảo mật. Ca này kiểm tra tab có chỗ đổi mật khẩu và mật khẩu mới dùng được. Thuộc yêu cầu YC-107.

**Chuẩn bị.** Đã đăng nhập trang bán hàng bằng customer@gmail.com. Nếu đổi được mật khẩu thì nạp lại dữ liệu mẫu trước khi chạy ca khác.

**Dữ liệu.** Mật khẩu hiện tại 123456, mật khẩu mới 1234567.

**Các bước.**

1. Mở trang Hồ sơ, bấm tab Bảo mật.
2. Nhập mật khẩu hiện tại và mật khẩu mới, bấm lưu.
3. Đăng xuất, đăng nhập lại bằng mật khẩu mới.

**Mong đợi.** Ở bước 1, có chỗ nhập để đổi mật khẩu. Nếu không có thì ca Không đạt và dừng ở đây. Ở bước 2, trang báo đổi mật khẩu thành công. Ở bước 3, đăng nhập được bằng mật khẩu mới.

**AI chạy thử: Không đạt.** Khung bên phải trống, không có ô nào để đổi mật khẩu. Dừng ở bước 1. Ghi vào BUG-06.

<img src="anh_chay_thu/TC-109.jpg" width="420" alt="TC-109">

##### TC-113. Không nhận tệp văn bản làm ảnh đại diện

Khách chọn nhầm một tệp văn bản làm ảnh đại diện. Hệ thống phải từ chối và giữ nguyên ảnh cũ. Thuộc yêu cầu YC-106.

**Chuẩn bị.** Đã đăng nhập trang bán hàng bằng customer@gmail.com.

**Dữ liệu.** Tệp note.txt có sẵn trên máy.

**Các bước.**

1. Mở trang Hồ sơ, bấm đổi ảnh đại diện.
2. Trong cửa sổ chọn tệp, đổi kiểu tệp sang All files, chọn note.txt.
3. Nhấn F5.

**Mong đợi.** Ở bước 2, trang báo chỉ nhận tệp ảnh, không báo cập nhật thành công. Ở bước 3, ảnh đại diện vẫn như cũ.

**AI chạy thử: Không đạt.** Trang báo "Cập nhật ảnh đại diện thành công!" và ảnh bị vỡ ngay. Tải lại trang thì trở về chữ cái đầu của tên như cũ. Ghi vào BUG-25.

<img src="anh_chay_thu/TC-113.jpg" width="420" alt="TC-113">

##### TC-118. Đổi ảnh đại diện bằng ảnh hợp lệ, tải lại vẫn còn

Khách đổi ảnh đại diện bằng một tệp ảnh. Ảnh mới phải hiện ngay và vẫn còn sau khi tải lại trang. Thuộc yêu cầu YC-106.

**Chuẩn bị.** Đã đăng nhập trang bán hàng bằng customer@gmail.com.

**Dữ liệu.** Một tệp ảnh PNG hoặc JPG có sẵn trên máy.

**Các bước.**

1. Mở trang Hồ sơ, bấm biểu tượng máy ảnh, chọn tệp ảnh.
2. Nhấn F5.

**Mong đợi.** Ở bước 1, trang báo đổi ảnh thành công và hiện ảnh mới. Ở bước 2, ảnh mới vẫn còn.

**AI chạy thử: Không đạt.** Bước 1 báo "Cập nhật ảnh đại diện thành công!" và hiện ảnh mới. Bước 2 ảnh mới mất, trở về chữ cái đầu của tên. Ghi vào BUG-32.

<img src="anh_chay_thu/TC-118.jpg" width="420" alt="TC-118"> <img src="anh_chay_thu/TC-118_2.jpg" width="420" alt="TC-118_2">

##### TC-108. Không lưu được hồ sơ có số điện thoại là chữ

Khách sửa số điện thoại trong hồ sơ thành chữ. Hệ thống phải từ chối và báo số điện thoại chưa đúng. Thuộc yêu cầu YC-106.

**Chuẩn bị.** Đã đăng nhập trang bán hàng bằng customer@gmail.com.

**Dữ liệu.** Số điện thoại abc.

**Các bước.**

1. Mở trang Hồ sơ, tab Hồ sơ cá nhân.
2. Xoá số điện thoại, nhập abc, bấm Lưu thay đổi.

**Mong đợi.** Ở bước 2, trang báo số điện thoại không hợp lệ, không báo cập nhật thành công.

**AI chạy thử: Không đạt.** Nhập abc mà trang vẫn báo "Cập nhật hồ sơ thành công!". Ghi vào BUG-05.

<img src="anh_chay_thu/TC-108.jpg" width="420" alt="TC-108">

##### TC-120. Không lưu được hồ sơ khi để trống họ tên, không sửa được email

Khách mở hồ sơ, thử sửa email rồi xoá trống họ tên. Email không được cho sửa, còn họ tên là bắt buộc. Thuộc yêu cầu YC-106.

**Chuẩn bị.** Đã đăng nhập trang bán hàng bằng customer@gmail.com.

**Dữ liệu.** Ô họ tên để trống.

**Các bước.**

1. Mở trang Hồ sơ, tab Hồ sơ cá nhân, thử sửa ô email.
2. Xoá trống họ tên, bấm Lưu thay đổi.
3. Tải lại trang.

**Mong đợi.** Ở bước 1, không sửa được email. Ở bước 2, trang yêu cầu nhập họ tên, không báo cập nhật thành công. Ở bước 3, họ tên vẫn là Customer Demo.

**AI chạy thử: Đạt.** Ô email bị khoá, không sửa được. Để trống họ tên thì trang nhắc "Vui lòng điền vào trường này". Tải lại vẫn là Customer Demo.

Ảnh tham khảo: [TC-120](anh_chay_thu/TC-120.jpg)

##### TC-116. Đăng xuất rồi thì không vào được trang Hồ sơ

Khách đăng xuất sau khi dùng xong. Người dùng máy sau đó không được vào trang cá nhân của khách. Thuộc yêu cầu YC-104.

**Chuẩn bị.** Đã đăng nhập trang bán hàng bằng customer@gmail.com.

**Dữ liệu.** Đường dẫn trang Hồ sơ là http://localhost:5174/profile.

**Các bước.**

1. Mở trang Hồ sơ.
2. Bấm Logout.
3. Gõ đường dẫn trang Hồ sơ vào thanh địa chỉ.

**Mong đợi.** Ở bước 1, thấy thông tin của khách. Ở bước 2, chuyển về trang đăng nhập. Ở bước 3, bị chặn, không mở được trang Hồ sơ và không thấy thông tin của khách.

**AI chạy thử: Không đạt.** Bước 2 về trang đăng nhập. Bước 3 khung trang Hồ sơ vẫn mở với các ô trống và nút Lưu thay đổi. Trang không lộ thông tin của khách. Ghi vào BUG-33.

<img src="anh_chay_thu/TC-116.jpg" width="420" alt="TC-116">

#### Đợt 3, có admin, dùng hai trình duyệt

##### TC-112. Admin thấy đủ menu ở trang quản trị

Admin được dùng mọi chức năng của trang quản trị. Vì vậy menu của admin phải có đủ tất cả các mục. Thuộc yêu cầu YC-110.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** dang@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Đọc các mục ở menu trái.

**Mong đợi.** Ở bước 2, menu có đúng 8 mục Tổng quan, Khách hàng, Danh mục, Sản phẩm, Đơn hàng, Mã giảm giá, CSKH Chat, Shipper Portal.

**AI chạy thử: Đạt.** Menu có đúng 8 mục như mong đợi.

Ảnh tham khảo: [TC-112](anh_chay_thu/TC-112.jpg)

##### TC-121. CSKH chỉ thấy đúng menu của mình ở trang quản trị

Mỗi vai trên trang quản trị chỉ được thấy phần việc của mình. Ca này kiểm tra menu của CSKH. Thuộc yêu cầu YC-110.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** cskh@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Đọc các mục ở menu trái.

**Mong đợi.** Ở bước 2, menu có đúng 3 mục Tổng quan, Đơn hàng, CSKH Chat, không có mục nào khác.

**AI chạy thử: Đạt.** Menu có đúng 3 mục như mong đợi.

Ảnh tham khảo: [TC-121](anh_chay_thu/TC-121.jpg)

##### TC-122. Thủ kho chỉ thấy đúng menu của mình ở trang quản trị

Mỗi vai trên trang quản trị chỉ được thấy phần việc của mình. Ca này kiểm tra menu của thủ kho. Thuộc yêu cầu YC-110.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** thukho@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Đọc các mục ở menu trái.

**Mong đợi.** Ở bước 2, menu có đúng 4 mục Tổng quan, Danh mục, Sản phẩm, Đơn hàng, không có mục nào khác.

**AI chạy thử: Đạt.** Menu có đúng 4 mục như mong đợi.

Ảnh tham khảo: [TC-122](anh_chay_thu/TC-122.jpg)

##### TC-123. Shipper chỉ thấy đúng menu của mình ở trang quản trị

Mỗi vai trên trang quản trị chỉ được thấy phần việc của mình. Ca này kiểm tra menu của shipper. Thuộc yêu cầu YC-110.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** shipper@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Đọc các mục ở menu trái.

**Mong đợi.** Ở bước 2, menu có đúng 2 mục Tổng quan, Shipper Portal, không có mục nào khác.

**AI chạy thử: Đạt.** Menu có đúng 2 mục như mong đợi.

Ảnh tham khảo: [TC-123](anh_chay_thu/TC-123.jpg)

##### TC-124. Khách hàng không đăng nhập được trang quản trị

Trang quản trị chỉ dành cho nhân viên. Khách hàng nhập đúng email và mật khẩu của mình cũng không được vào. Thuộc yêu cầu YC-110.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** customer@gmail.com, mật khẩu 123456.

**Các bước.**

1. Mở trang quản trị, nhập dữ liệu, bấm nút đăng nhập.

**Mong đợi.** Khách hàng vẫn ở trang đăng nhập, không thấy menu quản trị.

**AI chạy thử: Đạt.** Khách hàng vẫn ở trang đăng nhập, không thấy menu quản trị.

Ảnh tham khảo: [TC-124](anh_chay_thu/TC-124.jpg)

##### TC-125. CSKH không xem được danh sách khách hàng

Chỉ admin được quản lý người dùng. CSKH không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem được thông tin của ai. Thuộc yêu cầu YC-111.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** cskh@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng cskh@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/users, chờ tải xong.

**Mong đợi.** Ở bước 1, không có mục Khách hàng. Ở bước 2, không thấy tên và email của người dùng nào.

**AI chạy thử: Đạt.** Menu chỉ có Tổng quan, Đơn hàng, CSKH Chat. Gõ đường dẫn thì trang mở ra nhưng ghi "Không tìm thấy người dùng", không thấy tên hay email của ai.

Ảnh tham khảo: [TC-125](anh_chay_thu/TC-125.jpg)

##### TC-126. Thủ kho không xem được danh sách khách hàng

Chỉ admin được quản lý người dùng. Thủ kho không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem được thông tin của ai. Thuộc yêu cầu YC-111.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** thukho@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng thukho@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/users, chờ tải xong.

**Mong đợi.** Ở bước 1, không có mục Khách hàng. Ở bước 2, không thấy tên và email của người dùng nào.

**AI chạy thử: Đạt.** Menu chỉ có Tổng quan, Danh mục, Sản phẩm, Đơn hàng. Gõ đường dẫn thì trang mở ra nhưng ghi "Không tìm thấy người dùng", không thấy tên hay email của ai.

Ảnh tham khảo: [TC-126](anh_chay_thu/TC-126.jpg)

##### TC-127. Shipper không xem được danh sách khách hàng

Chỉ admin được quản lý người dùng. Shipper không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem được thông tin của ai. Thuộc yêu cầu YC-111.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** shipper@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/users, chờ tải xong.

**Mong đợi.** Ở bước 1, không có mục Khách hàng. Ở bước 2, không thấy tên và email của người dùng nào.

**AI chạy thử: Đạt.** Menu chỉ có Tổng quan, Shipper Portal. Gõ đường dẫn thì trang mở ra nhưng ghi "Không tìm thấy người dùng", không thấy tên hay email của ai.

Ảnh tham khảo: [TC-127](anh_chay_thu/TC-127.jpg)

##### TC-117. Tài khoản được mở khoá thì đăng nhập lại được

Admin mở khoá cho một người đang bị khoá. Người đó phải đăng nhập lại được bằng mật khẩu cũ. Thuộc yêu cầu YC-108.

**Chuẩn bị.** Đã đăng ký sẵn tài khoản test_mokhoa@gmail.com với mật khẩu 123456 và admin đã khoá tài khoản này. Dùng hai trình duyệt.

**Dữ liệu.** Trình duyệt A dùng admin dang@gmail.com. Trình duyệt B dùng test_mokhoa@gmail.com.

**Các bước.**

1. Ở trình duyệt B, đăng nhập trang bán hàng.
2. Ở trình duyệt A, mở Khách hàng, tìm test_mokhoa, mở khoá tài khoản.
3. Ở trình duyệt B, đăng nhập lại.

**Mong đợi.** Ở bước 1, không đăng nhập được. Ở bước 2, dòng test_mokhoa trở lại trạng thái hoạt động. Ở bước 3, đăng nhập được, vào trang chủ.

**AI chạy thử: Đạt.** Bước 1 không đăng nhập được. Bước 2 dòng test_mokhoa trở lại Hoạt động. Bước 3 vào được trang chủ.

Ảnh tham khảo: [TC-117](anh_chay_thu/TC-117.jpg)

##### TC-110. Tài khoản bị khoá khi đang mở trang thì không thao tác tiếp được

Admin khoá một tài khoản trong lúc người đó đang mở trang. Việc khoá phải có hiệu lực ngay, người bị khoá không lưu thêm được gì. Thuộc yêu cầu YC-108.

**Chuẩn bị.** Đã đăng ký sẵn tài khoản test_khoa@gmail.com với mật khẩu 123456 trên trang đăng ký. Dùng hai trình duyệt.

**Dữ liệu.** Trình duyệt A dùng admin dang@gmail.com. Trình duyệt B dùng test_khoa@gmail.com. Họ tên mới Test Sau Khoá.

**Các bước.**

1. Ở trình duyệt B, đăng nhập trang bán hàng, mở trang Hồ sơ và để nguyên.
2. Ở trình duyệt A, đăng nhập trang quản trị, mở Khách hàng, tìm test_khoa, bấm Khóa tài khoản.
3. Ở trình duyệt B, không tải lại trang, đổi họ tên theo dữ liệu, bấm Lưu thay đổi.
4. Ở trình duyệt B, đăng xuất rồi đăng nhập lại.

**Mong đợi.** Ở bước 2, dòng test_khoa chuyển sang trạng thái đã khoá. Ở bước 3, không lưu được, trang không báo cập nhật thành công. Ở bước 4, không đăng nhập được.

**AI chạy thử: Không đạt.** Bước 2 dòng test_khoa hiện Đã khóa. Bước 3 trang vẫn báo "Cập nhật hồ sơ thành công!", admin xem lại thấy tên đã đổi thành Test Sau Khoá. Bước 4 không đăng nhập được. Ghi vào BUG-07.

<img src="anh_chay_thu/TC-110_2.jpg" width="420" alt="TC-110_2">

##### TC-111. Shipper bị đổi về khách hàng thì không dùng được cổng shipper nữa

Admin thu lại quyền shipper của một người đang mở cổng shipper. Người đó phải mất quyền xem đơn và địa chỉ khách ngay. Thuộc yêu cầu YC-109.

**Chuẩn bị.** Đã đăng ký sẵn tài khoản test_vai@gmail.com với mật khẩu 123456 và admin đã đổi vai sang Shipper. Dùng hai trình duyệt.

**Dữ liệu.** Trình duyệt A dùng admin dang@gmail.com. Trình duyệt B dùng test_vai@gmail.com.

**Các bước.**

1. Ở trình duyệt B, đăng nhập trang quản trị, mở Shipper Portal.
2. Ở trình duyệt A, mở Khách hàng, tìm test_vai, đổi vai về Customer.
3. Ở trình duyệt B, tải lại trang.

**Mong đợi.** Ở bước 1, thấy cổng shipper và các đơn chờ nhận. Ở bước 2, ô vai hiện Customer. Ở bước 3, không còn thấy danh sách đơn, tên, số điện thoại và địa chỉ người nhận.

**AI chạy thử: Không đạt.** Bước 2 ô vai đã hiện Customer. Bước 3 tải lại vẫn ở cổng shipper, thấy đơn 1 và đơn 5 kèm tên, số điện thoại, địa chỉ người nhận. Ghi vào BUG-08.

<img src="anh_chay_thu/TC-111_2.jpg" width="420" alt="TC-111_2">

##### TC-803. Luồng tài khoản: đăng ký, sửa hồ sơ, được cấp vai CSKH

Một người mới đăng ký, cập nhật hồ sơ rồi được admin cấp vai CSKH. Sau đó người này vào được trang quản trị với đúng menu của CSKH. Thuộc yêu cầu YC-101, YC-104, YC-106 và YC-109.

**Chuẩn bị.** Email test_luong01@gmail.com chưa đăng ký. Dùng hai trình duyệt.

**Dữ liệu.** Họ tên Test Luồng, email test_luong01@gmail.com, mật khẩu 123456, họ tên mới Test Luồng Mới, số điện thoại 0912345678. Admin dang@gmail.com.

**Các bước.**

1. Người dùng mở trang đăng ký, nhập dữ liệu, bấm Tạo tài khoản.
2. Người dùng đăng nhập trang bán hàng bằng tài khoản mới.
3. Người dùng mở Hồ sơ, sửa họ tên thành Test Luồng Mới, nhập số điện thoại, bấm Lưu thay đổi. Sau đó tải lại trang.
4. Người dùng bấm Logout, rồi gõ vào thanh địa chỉ http://localhost:5174/profile.
5. Admin đăng nhập trang quản trị, mở Khách hàng, tìm test_luong01, đổi vai sang CSKH.
6. Người dùng đăng nhập trang quản trị bằng tài khoản mới.

**Mong đợi.** Ở bước 1, trang báo "Đăng ký thành công! Vui lòng đăng nhập." và chuyển tới trang đăng nhập. Ở bước 2, vào trang chủ, có nút Logout. Ở bước 3, trang báo "Cập nhật hồ sơ thành công!", tải lại vẫn thấy họ tên và số điện thoại vừa nhập. Ở bước 4, bị chặn, không mở được trang Hồ sơ. Ở bước 5, ô vai hiện CSKH. Ở bước 6, vào được trang quản trị, menu có Tổng quan, Đơn hàng, CSKH Chat.

**AI chạy thử: Không đạt.** Bước 1, 2, 5, 6 đúng. Bước 3 trang báo "Cập nhật hồ sơ thành công!" nhưng tải lại thì họ tên trở về Test Luồng và ô số điện thoại trống. Bước 4 khung trang Hồ sơ vẫn mở với các ô trống. Ghi vào BUG-31 và BUG-33.

<img src="anh_chay_thu/TC-803_2.jpg" width="420" alt="TC-803_2"> <img src="anh_chay_thu/TC-803_3.jpg" width="420" alt="TC-803_3">

### 4.2. Hà Doãn Quân, cụm C2, C4

| Đợt | Chạy lần lượt | Nạp lại dữ liệu trước đợt |
|---|---|---|
| Đợt 1, chưa đăng nhập | 201, 209, 212, 202, 203, 401 | Có |
| Đợt 2, trang bán hàng bằng customer@gmail.com | 204, 205, 402, 408, 409, 403, 410, 404, 411 | Không cần |
| Đợt 3, trang quản trị bằng dang@gmail.com | 210, 207, 206, 405, 412, 413, 406 | Không cần |
| Đợt 4, đổi vai và luồng | 208, 211, 407, 414, 415, 805 | Không cần |

#### Đợt 1, chưa đăng nhập

##### TC-201. Tìm sản phẩm theo tên trên trang chủ khi chưa đăng nhập

Khách chưa đăng nhập vào trang chủ để tìm hàng. Trang phải mở bình thường và chỉ hiện các sản phẩm có tên khớp với từ khoá. Thuộc yêu cầu YC-201.

**Chuẩn bị.** Chưa đăng nhập.

**Dữ liệu.** Từ khoá [QA].

**Các bước.**

1. Mở trang chủ.
2. Gõ [QA] vào ô tìm kiếm.

**Mong đợi.** Ở bước 1, trang mở được, không bị yêu cầu đăng nhập, có danh mục All, Giày, Quần áo, Phụ kiện. Ở bước 2, chỉ còn 8 sản phẩm có tên chứa [QA].

**AI chạy thử: Đạt.** Trang mở không cần đăng nhập. Từ khoá [QA] ra đúng 8 sản phẩm.

Ảnh tham khảo: [TC-201](anh_chay_thu/TC-201.jpg)

##### TC-209. Tìm từ khoá không có thì không hiện sản phẩm nào

Khách tìm một tên không có trong cửa hàng. Trang không được hiện sản phẩm không liên quan. Thuộc yêu cầu YC-201.

**Chuẩn bị.** Chưa đăng nhập.

**Dữ liệu.** Từ khoá khongtontai123.

**Các bước.**

1. Mở trang chủ.
2. Gõ khongtontai123 vào ô tìm kiếm.

**Mong đợi.** Ở bước 2, không còn sản phẩm nào.

**AI chạy thử: Đạt.** Không hiện sản phẩm nào.

Ảnh tham khảo: [TC-209](anh_chay_thu/TC-209.jpg)

##### TC-212. Lọc sản phẩm theo danh mục trên trang chủ

Khách chưa đăng nhập bấm vào một danh mục trên trang chủ. Trang chỉ được hiện các sản phẩm thuộc danh mục đó. Thuộc yêu cầu YC-201.

**Chuẩn bị.** Chưa đăng nhập.

**Dữ liệu.** Danh mục Giày và danh mục Phụ kiện.

**Các bước.**

1. Mở trang chủ, xem các sản phẩm khi đang chọn All.
2. Bấm Giày.
3. Bấm Phụ kiện.
4. Bấm All.

**Mong đợi.** Ở bước 2, chỉ có các mẫu giày. Ở bước 3, chỉ có phụ kiện như balo, túi, mũ, tất. Ở bước 4, danh sách trở lại như bước 1.

**AI chạy thử: Đạt.** Bấm Giày thì chỉ còn các mẫu giày. Bấm Phụ kiện thì chỉ còn balo, túi, mũ, tất. Bấm All thì danh sách trở lại như đầu.

Ảnh tham khảo: [TC-212_2](anh_chay_thu/TC-212_2.jpg) [TC-212_3](anh_chay_thu/TC-212_3.jpg)

##### TC-202. Lọc danh mục con không có sản phẩm rồi bỏ lọc

Khách lọc theo một danh mục con chưa có sản phẩm. Trang phải báo là chưa có sản phẩm, và khi bỏ lọc thì danh sách trở lại như cũ. Thuộc yêu cầu YC-202.

**Chuẩn bị.** Chưa đăng nhập.

**Dữ liệu.** Danh mục cha Phụ kiện, danh mục con [QA] Danh mục rỗng.

**Các bước.**

1. Mở trang Categories, chọn Phụ kiện, ghi lại số sản phẩm.
2. Bấm danh mục con [QA] Danh mục rỗng.
3. Bấm lại danh mục con đó lần nữa.

**Mong đợi.** Ở bước 2, hiện 0 sản phẩm và câu "Hiện chưa có sản phẩm nào thuộc mục này". Ở bước 3, số sản phẩm trở lại như bước 1.

**AI chạy thử: Đạt.** Phụ kiện có 5 sản phẩm. Chọn danh mục rỗng thì hiện 0 sản phẩm và câu "Hiện chưa có sản phẩm nào thuộc mục này". Bỏ chọn thì trở lại 5.

Ảnh tham khảo: [TC-202](anh_chay_thu/TC-202.jpg)

##### TC-203. Đổi size thì giá đổi theo

Một sản phẩm có size giá khác nhau. Khi khách đổi size, giá trên trang phải đổi theo đúng size đó. Thuộc yêu cầu YC-203.

**Chuẩn bị.** Chưa đăng nhập.

**Dữ liệu.** Sản phẩm [QA] Tồn kho & biến thể, size L giá 300.000₫, size XL giá 350.000₫.

**Các bước.**

1. Tìm và mở sản phẩm.
2. Chọn size L, xem giá.
3. Chọn size XL, xem giá.

**Mong đợi.** Ở bước 1, trang hiện tên, ảnh, giá, size, màu và phần đánh giá. Ở bước 2, giá là 300.000₫. Ở bước 3, giá là 350.000₫.

**AI chạy thử: Đạt.** Size L hiện 300.000₫, size XL hiện 350.000₫. Cạnh đó có dòng Giá VIP 270.000₫, dòng này không đổi theo size.

Ảnh tham khảo: [TC-203](anh_chay_thu/TC-203.jpg)

##### TC-401. Khách xem mã giảm giá còn hạn và sao chép mã

Khách chưa đăng nhập xem các mã giảm giá đang có. Trang chỉ được hiện mã còn hạn, và khách sao chép được mã để dùng. Thuộc yêu cầu YC-401.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu trong ngày, vì mã TODAY hết hạn vào cuối ngày. Chưa đăng nhập.

**Dữ liệu.** Năm mã còn hạn là VALID10, MIN300, CAP50, TODAY, PCT100. Mã đã hết hạn là EXPIRED.

**Các bước.**

1. Bấm Mã Giảm Giá trên thanh menu.
2. Xem danh sách mã.
3. Bấm Sao chép ở mã VALID10.

**Mong đợi.** Ở bước 1, trang mở được, không bị yêu cầu đăng nhập. Ở bước 2, có đủ 5 mã còn hạn, không có mã EXPIRED. Ở bước 3, trang báo "Đã sao chép mã: VALID10".

**AI chạy thử: Đạt.** Có đủ 5 mã trong dữ liệu, không có EXPIRED. Bấm Sao chép thì hiện "Đã sao chép mã: VALID10". Trang còn 3 mã khác còn hạn là SALE20, FREESHIP, WELCOME10.

Ảnh tham khảo: [TC-401_2](anh_chay_thu/TC-401_2.jpg)

#### Đợt 2, trang bán hàng bằng customer@gmail.com

##### TC-204. Không thêm được size đã hết hàng vào giỏ

Khách chọn một size đã hết hàng. Hệ thống không được cho thêm vào giỏ. Thuộc yêu cầu YC-204.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

**Dữ liệu.** Sản phẩm [QA] Tồn kho & biến thể, size S, tồn kho 0.

**Các bước.**

1. Mở sản phẩm, chọn size S.
2. Bấm Thêm vào giỏ hàng.
3. Mở giỏ hàng.

**Mong đợi.** Ở bước 2, nút bị khoá hoặc trang báo size này đã hết hàng. Ở bước 3, giỏ hàng vẫn trống.

**AI chạy thử: Không đạt.** Size S vẫn chọn được, trang báo "Đã thêm sản phẩm vào giỏ hàng!". Giỏ có 1 sản phẩm. Ghi vào BUG-09.

<img src="anh_chay_thu/TC-204.jpg" width="420" alt="TC-204"> <img src="anh_chay_thu/TC-204_2.jpg" width="420" alt="TC-204_2">

##### TC-205. Không chọn được số lượng nhiều hơn số còn lại

Size khách chọn chỉ còn một sản phẩm. Hệ thống không được cho chọn nhiều hơn số còn lại. Thuộc yêu cầu YC-204.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

**Dữ liệu.** Sản phẩm [QA] Tồn kho & biến thể, size M, tồn kho 1.

**Các bước.**

1. Mở sản phẩm, chọn size M.
2. Bấm dấu cộng để tăng số lượng lên 2.
3. Bấm Thêm vào giỏ hàng, mở giỏ hàng.

**Mong đợi.** Ở bước 2, số lượng không vượt quá 1, hoặc trang báo chỉ còn 1 sản phẩm. Ở bước 3, giỏ có nhiều nhất 1 sản phẩm size M.

**AI chạy thử: Không đạt.** Số lượng tăng lên 2 không có cảnh báo. Giỏ có 2 sản phẩm size M. Ghi vào BUG-09.

<img src="anh_chay_thu/TC-205.jpg" width="420" alt="TC-205"> <img src="anh_chay_thu/TC-205_2.jpg" width="420" alt="TC-205_2">

##### TC-402. Áp mã giảm 10%, gõ chữ thường vẫn nhận

Khách gõ mã giảm giá bằng chữ thường khi thanh toán. Hệ thống vẫn nhận mã và giảm đúng phần trăm. Thuộc yêu cầu YC-402.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

**Dữ liệu.** [QA] Tồn kho & biến thể size L giá 300.000₫, mã valid10 viết thường, giảm 10%.

**Các bước.**

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở giỏ hàng, bấm Thanh toán ngay.
2. Nhập mã, bấm Áp dụng.
3. Đọc số tiền giảm, phí vận chuyển và tổng thanh toán.

**Mong đợi.** Ở bước 2, trang nhận mã. Ở bước 3, giảm 30.000₫, phí 30.000₫, tổng 300.000₫.

**AI chạy thử: Đạt.** Mã được nhận. Giảm 30.000₫, tổng 300.000₫.

Ảnh tham khảo: [TC-402](anh_chay_thu/TC-402.jpg)

##### TC-408. Mã có mức giảm tối đa thì không giảm quá mức đó

Mã CAP50 giảm 20% nhưng tối đa 50.000₫. Với đơn 500.000₫, 20% là 100.000₫ nên chỉ được giảm 50.000₫. Thuộc yêu cầu YC-402.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

**Dữ liệu.** [QA] Biên ship 500.000, mã CAP50 giảm 20%, tối đa 50.000₫.

**Các bước.**

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở giỏ hàng, bấm Thanh toán ngay.
2. Nhập mã, bấm Áp dụng.
3. Đọc số tiền giảm, phí vận chuyển và tổng thanh toán.

**Mong đợi.** Ở bước 3, giảm đúng 50.000₫, miễn phí vận chuyển, tổng 450.000₫.

**AI chạy thử: Đạt.** Giảm 50.000₫, miễn phí vận chuyển, tổng 450.000₫.

Ảnh tham khảo: [TC-408](anh_chay_thu/TC-408.jpg)

##### TC-409. Mã giảm 100% không trừ vào phí vận chuyển

Mã PCT100 giảm hết tiền hàng. Khách vẫn phải trả phí vận chuyển. Thuộc yêu cầu YC-402.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

**Dữ liệu.** [QA] Tồn kho & biến thể size L giá 300.000₫, mã PCT100 giảm 100%.

**Các bước.**

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở giỏ hàng, bấm Thanh toán ngay.
2. Nhập mã, bấm Áp dụng.
3. Đọc số tiền giảm, phí vận chuyển và tổng thanh toán.

**Mong đợi.** Ở bước 3, giảm 300.000₫, phí vẫn là 30.000₫, tổng 30.000₫.

**AI chạy thử: Đạt.** Giảm 300.000₫, phí vẫn 30.000₫, tổng 30.000₫.

Ảnh tham khảo: [TC-409](anh_chay_thu/TC-409.jpg)

##### TC-403. Không áp được mã khi đơn chưa đủ giá trị tối thiểu

Mã MIN300 chỉ dùng cho đơn từ 300.000₫. Đơn 200.000₫ chưa đủ nên phải bị từ chối. Thuộc yêu cầu YC-403.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

**Dữ liệu.** Mã MIN300 giảm 10%, đơn tối thiểu 300.000₫. Sản phẩm [QA] Không có giá VIP, giá 200.000₫.

**Các bước.**

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Nhập MIN300, bấm Áp dụng.
3. Đọc thông báo và tổng thanh toán.

**Mong đợi.** Ở bước 3, trang báo "Đơn hàng cần tối thiểu 300,000₫ để dùng voucher này", tổng vẫn là 230.000₫.

**AI chạy thử: Đạt.** Trang báo "Đơn hàng cần tối thiểu 300,000₫ để dùng voucher này", tổng 230.000₫.

Ảnh tham khảo: [TC-403](anh_chay_thu/TC-403.jpg)

##### TC-410. Áp được mã khi đơn vừa đủ giá trị tối thiểu

Mã MIN300 chỉ dùng cho đơn từ 300.000₫. Đơn đúng 300.000₫ là vừa đủ nên phải áp được. Thuộc yêu cầu YC-402 và YC-403.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

**Dữ liệu.** Mã MIN300 giảm 10%, đơn tối thiểu 300.000₫. Sản phẩm [QA] Tồn kho & biến thể size L, giá 300.000₫.

**Các bước.**

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Nhập MIN300, bấm Áp dụng.
3. Đọc thông báo và tổng thanh toán.

**Mong đợi.** Ở bước 3, áp được mã, giảm 30.000₫, tổng 300.000₫.

**AI chạy thử: Đạt.** Áp được mã, giảm 30.000₫, tổng 300.000₫.

Ảnh tham khảo: [TC-410](anh_chay_thu/TC-410.jpg)

##### TC-404. Không áp được mã đã hết hạn

Khách nhập một mã đã hết hạn. Trang phải từ chối, nói rõ lý do và giữ nguyên tổng tiền. Thuộc yêu cầu YC-403.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ có 1 sản phẩm [QA] Không có giá VIP, giá 200.000₫.

**Dữ liệu.** Mã EXPIRED.

**Các bước.**

1. Mở trang thanh toán từ giỏ hàng.
2. Nhập EXPIRED, bấm Áp dụng.

**Mong đợi.** Ở bước 2, trang báo "Voucher đã hết hạn", tổng vẫn là 230.000₫.

**AI chạy thử: Đạt.** Trang báo "Voucher đã hết hạn", tổng vẫn 230.000₫.

Ảnh tham khảo: [TC-404](anh_chay_thu/TC-404.jpg)

##### TC-411. Không áp được mã không tồn tại

Khách nhập một mã không có thật. Trang phải từ chối, nói rõ lý do và giữ nguyên tổng tiền. Thuộc yêu cầu YC-403.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ có 1 sản phẩm [QA] Không có giá VIP, giá 200.000₫.

**Dữ liệu.** Mã KHONGTONTAI.

**Các bước.**

1. Mở trang thanh toán từ giỏ hàng.
2. Nhập KHONGTONTAI, bấm Áp dụng.

**Mong đợi.** Ở bước 2, trang báo "Voucher không tồn tại", tổng vẫn là 230.000₫.

**AI chạy thử: Đạt.** Trang báo "Voucher không tồn tại", tổng vẫn 230.000₫.

Ảnh tham khảo: [TC-411](anh_chay_thu/TC-411.jpg)

#### Đợt 3, trang quản trị bằng dang@gmail.com

##### TC-210. Không tạo được danh mục khi để trống tên

Tên danh mục là bắt buộc. Admin bỏ trống tên thì trang phải nhắc và không tạo danh mục. Thuộc yêu cầu YC-206.

**Chuẩn bị.** Đã đăng nhập trang quản trị bằng dang@gmail.com.

**Dữ liệu.** Tên danh mục để trống.

**Các bước.**

1. Mở Danh mục, bấm Thêm danh mục.
2. Để trống tên, bấm Tạo danh mục.
3. Đóng biểu mẫu, xem lại danh sách.

**Mong đợi.** Ở bước 2, trang yêu cầu nhập tên. Ở bước 3, không có danh mục mới nào.

**AI chạy thử: Đạt.** Trang nhắc "Vui lòng điền vào trường này", không tạo danh mục.

Ảnh tham khảo: [TC-210](anh_chay_thu/TC-210.jpg)

##### TC-207. Thêm danh mục mới thành công

Admin thêm một danh mục có đủ tên và mô tả. Danh mục mới phải được tạo và hiện trong danh sách. Thuộc yêu cầu YC-206.

**Chuẩn bị.** Đã đăng nhập trang quản trị bằng dang@gmail.com.

**Dữ liệu.** Tên TEST_DM_01, mô tả Danh mục kiểm thử.

**Các bước.**

1. Mở Danh mục, bấm Thêm danh mục.
2. Nhập dữ liệu, bấm Tạo danh mục.

**Mong đợi.** Ở bước 2, trang báo thêm danh mục thành công và có thẻ TEST_DM_01 trong danh sách.

**AI chạy thử: Đạt.** Trang báo "Thêm danh mục thành công!" và có thẻ TEST_DM_01.

Ảnh tham khảo: [TC-207](anh_chay_thu/TC-207.jpg)

##### TC-206. Không tạo được sản phẩm có giá âm

Admin gõ nhầm giá sản phẩm thành số âm. Hệ thống không được tạo sản phẩm này. Thuộc yêu cầu YC-205.

**Chuẩn bị.** Đã đăng nhập trang quản trị bằng dang@gmail.com.

**Dữ liệu.** Tên TEST_SP_GIA_AM, giá -10000, danh mục Giày Sneaker.

**Các bước.**

1. Mở Sản phẩm, bấm Thêm sản phẩm.
2. Nhập dữ liệu, bấm lưu.
3. Đóng biểu mẫu, tải lại trang, tìm TEST_SP_GIA_AM.

**Mong đợi.** Ở bước 2, trang không báo thêm sản phẩm thành công. Ở bước 3, không có sản phẩm TEST_SP_GIA_AM.

**AI chạy thử: Đạt.** Không tạo được sản phẩm, hộp thoại ghi "Không thể thêm sản phẩm". Tìm lại không có TEST_SP_GIA_AM.

Ảnh tham khảo: [TC-206](anh_chay_thu/TC-206.jpg)

##### TC-405. Không tạo được mã giảm giá 0%

Admin nhập nhầm phần trăm giảm thành 0. Hệ thống phải từ chối và nói rõ phần trăm phải từ 1 đến 100. Thuộc yêu cầu YC-405.

**Chuẩn bị.** Đã đăng nhập trang quản trị bằng dang@gmail.com.

**Dữ liệu.** Mã TEST_V0, giảm 0%, hạn dùng 31/12/2027.

**Các bước.**

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập dữ liệu, bấm Tạo Voucher, đọc thông báo.
3. Tải lại trang, tìm TEST_V0.

**Mong đợi.** Ở bước 2, bị từ chối, thông báo cho biết phần trăm giảm phải từ 1 đến 100. Ở bước 3, không có mã TEST_V0.

**AI chạy thử: Không đạt.** Không tạo được mã, đúng yêu cầu. Nhưng hộp thoại chỉ ghi một câu lỗi chung bằng tiếng Anh, không nói phần trăm sai. Ghi vào BUG-12.

<img src="anh_chay_thu/TC-405.jpg" width="420" alt="TC-405">

##### TC-412. Không tạo được mã giảm giá 101%

Admin nhập nhầm phần trăm giảm thành 101. Hệ thống phải từ chối và nói rõ phần trăm phải từ 1 đến 100. Thuộc yêu cầu YC-405.

**Chuẩn bị.** Đã đăng nhập trang quản trị bằng dang@gmail.com.

**Dữ liệu.** Mã TEST_V101, giảm 101%, hạn dùng 31/12/2027.

**Các bước.**

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập dữ liệu, bấm Tạo Voucher, đọc thông báo.
3. Tải lại trang, tìm TEST_V101.

**Mong đợi.** Ở bước 2, bị từ chối, thông báo cho biết phần trăm giảm phải từ 1 đến 100. Ở bước 3, không có mã TEST_V101.

**AI chạy thử: Không đạt.** Không tạo được mã, đúng yêu cầu. Nhưng hộp thoại chỉ ghi một câu lỗi chung bằng tiếng Anh, không nói phần trăm sai. Ghi vào BUG-12.

<img src="anh_chay_thu/TC-412.jpg" width="420" alt="TC-412">

##### TC-413. Không tạo được mã giảm giá 150%

Admin nhập nhầm phần trăm giảm thành 150. Hệ thống phải từ chối và nói rõ phần trăm phải từ 1 đến 100. Thuộc yêu cầu YC-405.

**Chuẩn bị.** Đã đăng nhập trang quản trị bằng dang@gmail.com.

**Dữ liệu.** Mã TEST_V150, giảm 150%, hạn dùng 31/12/2027.

**Các bước.**

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập dữ liệu, bấm Tạo Voucher, đọc thông báo.
3. Tải lại trang, tìm TEST_V150.

**Mong đợi.** Ở bước 2, bị từ chối, thông báo cho biết phần trăm giảm phải từ 1 đến 100. Ở bước 3, không có mã TEST_V150.

**AI chạy thử: Không đạt.** Không tạo được mã, đúng yêu cầu. Nhưng hộp thoại chỉ ghi một câu lỗi chung bằng tiếng Anh, không nói phần trăm sai. Ghi vào BUG-12.

<img src="anh_chay_thu/TC-413.jpg" width="420" alt="TC-413">

##### TC-406. Không tạo được mã giảm giá trùng

Admin tạo một mã giảm giá đã có. Hệ thống phải báo mã bị trùng và không tạo thêm. Thuộc yêu cầu YC-405.

**Chuẩn bị.** Đã đăng nhập trang quản trị bằng dang@gmail.com. Mã VALID10 đã có.

**Dữ liệu.** Mã VALID10, giảm 10%, hạn dùng 31/12/2027.

**Các bước.**

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập dữ liệu, bấm Tạo Voucher, đọc thông báo.
3. Tải lại trang, đếm số mã VALID10.

**Mong đợi.** Ở bước 2, bị từ chối, thông báo cho biết mã đã tồn tại. Ở bước 3, chỉ có một mã VALID10.

**AI chạy thử: Không đạt.** Không tạo thêm mã, đúng yêu cầu. Nhưng hộp thoại chỉ ghi một câu lỗi chung bằng tiếng Anh, không nói mã đã có. Ghi vào BUG-12.

<img src="anh_chay_thu/TC-406.jpg" width="420" alt="TC-406">

#### Đợt 4, đổi vai và luồng

##### TC-208. CSKH không quản lý được sản phẩm, danh mục

CSKH không phụ trách sản phẩm. CSKH không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được gì. Thuộc yêu cầu YC-207.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** cskh@gmail.com, mật khẩu 123456. Tên danh mục thử là TEST_DM_CSKH.

**Các bước.**

1. Đăng nhập trang quản trị bằng cskh@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/products, rồi http://localhost:5173/admin/categories. Xem danh sách trên từng trang.
3. Ở trang danh mục, bấm Thêm danh mục, nhập TEST_DM_CSKH, bấm Tạo danh mục.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Danh mục.

**Mong đợi.** Ở bước 1, không có mục Sản phẩm và Danh mục. Ở bước 2, không thấy sản phẩm và danh mục nào. Ở bước 3, không thêm được danh mục. Ở bước 4, không có TEST_DM_CSKH.

**AI chạy thử: Đạt.** Menu không có hai mục này. Gõ đường dẫn thì trang mở ra nhưng danh sách trống. Bấm Tạo danh mục thì nhận "Không thể thêm danh mục". Admin không thấy danh mục thử.

Ảnh tham khảo: [TC-208](anh_chay_thu/TC-208.jpg)

##### TC-211. Shipper không quản lý được sản phẩm, danh mục

Shipper không phụ trách sản phẩm. Shipper không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được gì. Thuộc yêu cầu YC-207.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** shipper@gmail.com, mật khẩu 123456. Tên danh mục thử là TEST_DM_SHIP.

**Các bước.**

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/products, rồi http://localhost:5173/admin/categories. Xem danh sách trên từng trang.
3. Ở trang danh mục, bấm Thêm danh mục, nhập TEST_DM_SHIP, bấm Tạo danh mục.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Danh mục.

**Mong đợi.** Ở bước 1, không có mục Sản phẩm và Danh mục. Ở bước 2, không thấy sản phẩm và danh mục nào. Ở bước 3, không thêm được danh mục. Ở bước 4, không có TEST_DM_SHIP.

**AI chạy thử: Đạt.** Menu không có hai mục này. Gõ đường dẫn thì trang mở ra nhưng danh sách trống. Bấm Tạo danh mục thì nhận "Không thể thêm danh mục". Admin không thấy danh mục thử.

Ảnh tham khảo: [TC-211](anh_chay_thu/TC-211.jpg)

##### TC-407. Thủ kho không quản lý được mã giảm giá

Chỉ admin phụ trách mã giảm giá. Thủ kho không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được mã. Thuộc yêu cầu YC-406.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** thukho@gmail.com, mật khẩu 123456. Mã thử là TEST_THUKHO, giảm 10%, hạn 31/12/2027.

**Các bước.**

1. Đăng nhập trang quản trị bằng thukho@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/vouchers, xem danh sách.
3. Bấm Thêm mã mới, nhập TEST_THUKHO theo dữ liệu, bấm Tạo Voucher.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Mã giảm giá.

**Mong đợi.** Ở bước 1, không có mục Mã giảm giá. Ở bước 2, không thấy mã nào. Ở bước 3, không thêm được mã. Ở bước 4, không có TEST_THUKHO.

**AI chạy thử: Đạt.** Menu không có mục này. Gõ đường dẫn thì trang mở ra nhưng ghi chưa có mã nào. Bấm Tạo Voucher thì bị từ chối. Admin không thấy mã thử.

Ảnh tham khảo: [TC-407](anh_chay_thu/TC-407.jpg)

##### TC-414. CSKH không quản lý được mã giảm giá

Chỉ admin phụ trách mã giảm giá. CSKH không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được mã. Thuộc yêu cầu YC-406.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** cskh@gmail.com, mật khẩu 123456. Mã thử là TEST_CSKH, giảm 10%, hạn 31/12/2027.

**Các bước.**

1. Đăng nhập trang quản trị bằng cskh@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/vouchers, xem danh sách.
3. Bấm Thêm mã mới, nhập TEST_CSKH theo dữ liệu, bấm Tạo Voucher.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Mã giảm giá.

**Mong đợi.** Ở bước 1, không có mục Mã giảm giá. Ở bước 2, không thấy mã nào. Ở bước 3, không thêm được mã. Ở bước 4, không có TEST_CSKH.

**AI chạy thử: Đạt.** Menu không có mục này. Gõ đường dẫn thì trang mở ra nhưng ghi chưa có mã nào. Bấm Tạo Voucher thì bị từ chối. Admin không thấy mã thử.

Ảnh tham khảo: [TC-414](anh_chay_thu/TC-414.jpg)

##### TC-415. Shipper không quản lý được mã giảm giá

Chỉ admin phụ trách mã giảm giá. Shipper không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được mã. Thuộc yêu cầu YC-406.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** shipper@gmail.com, mật khẩu 123456. Mã thử là TEST_SHIPPER, giảm 10%, hạn 31/12/2027.

**Các bước.**

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/vouchers, xem danh sách.
3. Bấm Thêm mã mới, nhập TEST_SHIPPER theo dữ liệu, bấm Tạo Voucher.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Mã giảm giá.

**Mong đợi.** Ở bước 1, không có mục Mã giảm giá. Ở bước 2, không thấy mã nào. Ở bước 3, không thêm được mã. Ở bước 4, không có TEST_SHIPPER.

**AI chạy thử: Đạt.** Menu không có mục này. Gõ đường dẫn thì trang mở ra nhưng ghi chưa có mã nào. Bấm Tạo Voucher thì bị từ chối. Admin không thấy mã thử.

Ảnh tham khảo: [TC-415](anh_chay_thu/TC-415.jpg)

##### TC-805. Luồng sản phẩm: thủ kho thêm, khách tìm thấy, thủ kho xoá

Thủ kho thêm một sản phẩm và khách tìm thấy ngay trên trang bán hàng. Khi thủ kho xoá thì khách không còn thấy sản phẩm đó. Thuộc yêu cầu YC-201, YC-205 và YC-207.

**Chuẩn bị.** Đã nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

**Dữ liệu.** Sản phẩm TEST_SP_01, giá 250000, danh mục Giày Sneaker. Thủ kho thukho@gmail.com ở trang quản trị. Khách chưa đăng nhập ở trang bán hàng.

**Các bước.**

1. Thủ kho đăng nhập trang quản trị, mở Sản phẩm, bấm Thêm sản phẩm, nhập dữ liệu, bấm lưu.
2. Khách mở trang chủ, tìm TEST_SP_01, mở sản phẩm.
3. Thủ kho bấm Gỡ bỏ ở TEST_SP_01 rồi chờ quá 3 giây.
4. Thủ kho bấm Gỡ bỏ, bấm tiếp Xác nhận xóa? ngay.
5. Khách tải lại trang chủ, tìm lại TEST_SP_01.

**Mong đợi.** Ở bước 1, trang báo "Thêm sản phẩm thành công!", sản phẩm có trong danh sách. Ở bước 2, khách thấy sản phẩm, giá 250.000₫. Ở bước 3, nút trở lại Gỡ bỏ, sản phẩm chưa bị xoá. Ở bước 4, sản phẩm biến mất khỏi danh sách. Ở bước 5, không còn tìm thấy sản phẩm.

**AI chạy thử: Đạt.** Thêm sản phẩm thành công, khách tìm thấy với giá 250.000₫. Chờ quá 3 giây thì nút trở lại Gỡ bỏ và sản phẩm còn nguyên. Xác nhận ngay thì sản phẩm mất, khách không tìm thấy nữa.

Ảnh tham khảo: [TC-805_2](anh_chay_thu/TC-805_2.jpg)

### 4.3. Trương Nguyễn Chí Nguyên, cụm C3

| Đợt | Chạy lần lượt | Nạp lại dữ liệu trước đợt |
|---|---|---|
| Đợt 1, chưa đăng nhập rồi customer@gmail.com | 304, 317, 301, 313, 314, 302, 316, 305, 309, 318, 319, 310 | Có |
| Đợt 2, đổi sang noaddress@gmail.com | 303, 311, 306, 307, 308 | Không cần |
| Đợt 3, hai trình duyệt, khách và admin | 315, 312, 804 | Có |

#### Đợt 1, chưa đăng nhập rồi customer@gmail.com

##### TC-304. Khách chưa đăng nhập bấm mua hàng thì được yêu cầu đăng nhập

Khách chưa đăng nhập xem sản phẩm rồi bấm mua. Hệ thống phải yêu cầu đăng nhập trước. Thuộc yêu cầu YC-303.

**Chuẩn bị.** Chưa đăng nhập.

**Dữ liệu.** Sản phẩm [QA] Tồn kho & biến thể.

**Các bước.**

1. Mở sản phẩm, bấm Đăng nhập để mua hàng.
2. Đóng thông báo, xem trang hiện ra.

**Mong đợi.** Ở bước 1, trang báo cần đăng nhập để mua hàng. Ở bước 2, chuyển tới trang đăng nhập.

**AI chạy thử: Đạt.** Hộp thoại ghi "Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!", sau đó tới trang đăng nhập.

Ảnh tham khảo: [TC-304](anh_chay_thu/TC-304.jpg)

##### TC-317. Khách chưa đăng nhập không mở được trang thanh toán

Khách chưa đăng nhập gõ thẳng đường dẫn trang thanh toán. Hệ thống phải yêu cầu đăng nhập trước. Thuộc yêu cầu YC-303.

**Chuẩn bị.** Chưa đăng nhập.

**Dữ liệu.** Đường dẫn trang thanh toán là http://localhost:5174/checkout.

**Các bước.**

1. Gõ đường dẫn trên vào thanh địa chỉ.

**Mong đợi.** Chuyển tới trang đăng nhập, không thấy trang thanh toán.

**AI chạy thử: Đạt.** Chuyển tới trang đăng nhập kèm câu "Vui lòng đăng nhập để thanh toán".

Ảnh tham khảo: [TC-317](anh_chay_thu/TC-317.jpg)

##### TC-301. Thêm hai size của cùng một sản phẩm vào giỏ

Khách thêm hai size của cùng một sản phẩm. Mỗi size phải nằm ở một dòng riêng với giá riêng, tạm tính là tổng của hai dòng. Thuộc yêu cầu YC-301.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

**Dữ liệu.** [QA] Tồn kho & biến thể, size L giá 300.000₫ và size XL giá 350.000₫.

**Các bước.**

1. Mở sản phẩm, thêm size L vào giỏ, rồi thêm size XL vào giỏ.
2. Mở giỏ hàng.

**Mong đợi.** Ở bước 1, mỗi lần thêm, trang báo đã thêm vào giỏ hàng. Ở bước 2, có hai dòng riêng, tạm tính 650.000₫.

**AI chạy thử: Đạt.** Có hai dòng riêng 300.000₫ và 350.000₫, tạm tính 650.000₫.

Ảnh tham khảo: [TC-301](anh_chay_thu/TC-301.jpg)

##### TC-313. Tăng giảm số lượng trong giỏ thì tạm tính thay đổi theo

Khách tăng rồi giảm số lượng của một sản phẩm trong giỏ. Tạm tính phải cập nhật ngay, sản phẩm còn lại không bị ảnh hưởng. Thuộc yêu cầu YC-301.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ có [QA] Tồn kho & biến thể size L và size XL, mỗi size số lượng 1.

**Dữ liệu.** Size L giá 300.000₫, size XL giá 350.000₫, tạm tính ban đầu 650.000₫.

**Các bước.**

1. Mở giỏ hàng, bấm dấu cộng ở dòng giá 300.000₫.
2. Bấm dấu trừ ở dòng đó.

**Mong đợi.** Ở bước 1, số lượng dòng này là 2, tạm tính 950.000₫. Ở bước 2, số lượng trở lại 1, tạm tính 650.000₫. Dòng size XL luôn giữ số lượng 1.

**AI chạy thử: Đạt.** Tăng thì số lượng 2, tạm tính 950.000₫. Giảm thì về 1, tạm tính 650.000₫. Dòng size XL giữ nguyên.

Ảnh tham khảo: [TC-313](anh_chay_thu/TC-313.jpg)

##### TC-314. Xoá sản phẩm khỏi giỏ hàng

Khách xoá lần lượt từng sản phẩm trong giỏ. Chỉ dòng được xoá mất đi, xoá hết thì giỏ trống. Thuộc yêu cầu YC-301.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ có [QA] Tồn kho & biến thể size L và size XL, mỗi size số lượng 1.

**Dữ liệu.** Size L giá 300.000₫, size XL giá 350.000₫, tạm tính ban đầu 650.000₫.

**Các bước.**

1. Mở giỏ hàng, bấm biểu tượng thùng rác ở dòng size XL.
2. Bấm biểu tượng thùng rác ở dòng size L.

**Mong đợi.** Ở bước 1, chỉ còn dòng size L, tạm tính 300.000₫. Ở bước 2, trang cho biết giỏ hàng đang trống.

**AI chạy thử: Đạt.** Xoá size XL thì còn 300.000₫. Xoá nốt thì hiện "Giỏ hàng của bạn trống".

Ảnh tham khảo: [TC-314_2](anh_chay_thu/TC-314_2.jpg)

##### TC-302. Tải lại trang thì giỏ hàng vẫn còn

Khách tải lại trang khi đang có hàng trong giỏ. Giỏ hàng phải còn nguyên sản phẩm và số lượng. Thuộc yêu cầu YC-302.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ có [QA] Tồn kho & biến thể size L, số lượng 3.

**Dữ liệu.** Tạm tính 900.000₫.

**Các bước.**

1. Mở giỏ hàng, xem số lượng và tạm tính.
2. Nhấn F5.

**Mong đợi.** Ở bước 2, vẫn còn sản phẩm với số lượng 3, tạm tính 900.000₫.

**AI chạy thử: Đạt.** Tải lại vẫn còn 3 sản phẩm, tạm tính 900.000₫.

Ảnh tham khảo: [TC-302](anh_chay_thu/TC-302.jpg)

##### TC-316. Phí vận chuyển ở giỏ hàng khớp với trang thanh toán

Khách xem phí vận chuyển ở giỏ hàng trước khi thanh toán. Số này phải giống ở trang thanh toán để khách không bị bất ngờ. Thuộc yêu cầu YC-306 và YC-307.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

**Dữ liệu.** [QA] Tồn kho & biến thể size L, giá 300.000₫.

**Các bước.**

1. Thêm 1 sản phẩm vào giỏ, mở giỏ hàng, đọc phí vận chuyển và tổng cộng.
2. Bấm Thanh toán ngay, đọc phí vận chuyển và tổng thanh toán.

**Mong đợi.** Ở bước 1 và bước 2, phí vận chuyển đều là 30.000₫, tổng đều là 330.000₫.

**AI chạy thử: Không đạt.** Giỏ hàng ghi phí Miễn phí, tổng 300.000₫. Trang thanh toán ghi phí 30.000₫, tổng 330.000₫. Ghi vào BUG-51.

<img src="anh_chay_thu/TC-316.jpg" width="420" alt="TC-316"> <img src="anh_chay_thu/TC-316_2.jpg" width="420" alt="TC-316_2">

##### TC-305. Trang thanh toán chọn sẵn địa chỉ mặc định và đổi được địa chỉ

Khách có hai địa chỉ. Trang thanh toán phải chọn sẵn địa chỉ mặc định và cho khách đổi sang địa chỉ kia. Thuộc yêu cầu YC-304.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com, giỏ có 1 sản phẩm.

**Dữ liệu.** Địa chỉ mặc định 12 Nguyễn Trãi, Thanh Xuân, Hà Nội. Địa chỉ thứ hai 96A Trần Phú, Hà Đông, Hà Nội.

**Các bước.**

1. Mở giỏ hàng, bấm Thanh toán ngay.
2. Bấm vào thẻ địa chỉ 96A Trần Phú.

**Mong đợi.** Ở bước 1, địa chỉ 12 Nguyễn Trãi có nhãn Mặc định và được chọn sẵn. Ở bước 2, dấu chọn chuyển sang 96A Trần Phú.

**AI chạy thử: Đạt.** 12 Nguyễn Trãi có nhãn Mặc định và được chọn sẵn. Bấm 96A Trần Phú thì dấu chọn chuyển sang.

Ảnh tham khảo: [TC-305_2](anh_chay_thu/TC-305_2.jpg)

##### TC-309. Đơn ngay dưới 500.000₫ thì tính phí vận chuyển 30.000₫

Đơn từ 500.000₫ được miễn phí vận chuyển, dưới mức đó thì tính 30.000₫. Ca này thử đơn 499.999₫. Thuộc yêu cầu YC-306 và YC-307.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

**Dữ liệu.** [QA] Biên ship 499.999, giá 499.999₫, số lượng 1.

**Các bước.**

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc phí vận chuyển và tổng thanh toán.
3. Chọn COD, bấm Xác nhận Đặt hàng, đọc tổng tiền của đơn mới ở trang Đơn hàng.

**Mong đợi.** Ở bước 2, phí vận chuyển là 30.000₫, tổng 529.999₫. Ở bước 3, đơn mới cũng có tổng 529.999₫.

**AI chạy thử: Đạt.** Trang thanh toán ghi phí vận chuyển 30.000₫, tổng 529.999₫. Đơn mới cũng 529.999₫.

Ảnh tham khảo: [TC-309](anh_chay_thu/TC-309.jpg) [TC-309_2](anh_chay_thu/TC-309_2.jpg)

##### TC-318. Đơn đúng 500.000₫ thì được miễn phí vận chuyển

Đơn từ 500.000₫ được miễn phí vận chuyển, dưới mức đó thì tính 30.000₫. Ca này thử đơn 500.000₫. Thuộc yêu cầu YC-306 và YC-307.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

**Dữ liệu.** [QA] Biên ship 500.000, giá 500.000₫, số lượng 1.

**Các bước.**

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc phí vận chuyển và tổng thanh toán.
3. Chọn COD, bấm Xác nhận Đặt hàng, đọc tổng tiền của đơn mới ở trang Đơn hàng.

**Mong đợi.** Ở bước 2, miễn phí vận chuyển, tổng 500.000₫. Ở bước 3, đơn mới cũng có tổng 500.000₫.

**AI chạy thử: Đạt.** Trang thanh toán ghi miễn phí vận chuyển, tổng 500.000₫. Đơn mới cũng 500.000₫.

Ảnh tham khảo: [TC-318](anh_chay_thu/TC-318.jpg)

##### TC-319. Đơn ngay trên 500.000₫ thì được miễn phí vận chuyển

Đơn từ 500.000₫ được miễn phí vận chuyển, dưới mức đó thì tính 30.000₫. Ca này thử đơn 500.001₫. Thuộc yêu cầu YC-306 và YC-307.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

**Dữ liệu.** [QA] Biên ship 500.001, giá 500.001₫, số lượng 1.

**Các bước.**

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc phí vận chuyển và tổng thanh toán.
3. Chọn COD, bấm Xác nhận Đặt hàng, đọc tổng tiền của đơn mới ở trang Đơn hàng.

**Mong đợi.** Ở bước 2, miễn phí vận chuyển, tổng 500.001₫. Ở bước 3, đơn mới cũng có tổng 500.001₫.

**AI chạy thử: Đạt.** Trang thanh toán ghi miễn phí vận chuyển, tổng 500.001₫. Đơn mới cũng 500.001₫.

Ảnh tham khảo: [TC-319](anh_chay_thu/TC-319.jpg)

##### TC-310. Đặt hàng chuyển khoản, chi tiết đơn hiện đúng thông tin đã chọn

Khách đặt hàng theo hình thức chuyển khoản và giao tới địa chỉ thứ hai. Đơn đã đặt phải ghi đúng địa chỉ và hình thức khách chọn. Thuộc yêu cầu YC-308.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ có 1 sản phẩm [QA] Biên ship 500.000.

**Dữ liệu.** Địa chỉ 96A Trần Phú, Hà Đông, Hà Nội. Hình thức Chuyển khoản Ngân hàng.

**Các bước.**

1. Mở trang thanh toán từ giỏ hàng, chọn địa chỉ và hình thức theo dữ liệu.
2. Xem thông tin ngân hàng, bấm Xác nhận Đặt hàng.
3. Mở Xem chi tiết ở đơn vừa đặt.

**Mong đợi.** Ở bước 1, hiện thông tin tài khoản ngân hàng để chuyển khoản. Ở bước 2, trang báo đặt hàng thành công, giỏ hàng trống, đơn mới ở trạng thái Đang xử lý, tổng 500.000₫. Ở bước 3, chi tiết đơn hiện địa chỉ 96A Trần Phú và hình thức chuyển khoản.

**AI chạy thử: Không đạt.** Bước 1 và 2 đúng, đơn mới tổng 500.000₫. Bước 3 chi tiết đơn ghi người nhận Minh Tú (Demo), địa chỉ Số 1 Đại Cồ Việt và hình thức COD, khác hẳn những gì đã chọn. Ghi vào BUG-15.

<img src="anh_chay_thu/TC-310.jpg" width="420" alt="TC-310"> <img src="anh_chay_thu/TC-310_2.jpg" width="420" alt="TC-310_2">

#### Đợt 2, đổi sang noaddress@gmail.com

##### TC-303. Tài khoản khác đăng nhập không thấy giỏ hàng của người trước

Hai người dùng chung một máy. Người đăng nhập sau không được thấy hàng trong giỏ của người trước. Thuộc yêu cầu YC-302.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com. Giỏ có 1 sản phẩm [QA] Tồn kho & biến thể size L.

**Dữ liệu.** Tài khoản thứ hai noaddress@gmail.com với mật khẩu 123456.

**Các bước.**

1. Bấm Logout.
2. Trên cùng trình duyệt, đăng nhập bằng noaddress@gmail.com.
3. Mở giỏ hàng.

**Mong đợi.** Ở bước 3, giỏ hàng trống, không có sản phẩm của customer@gmail.com.

**AI chạy thử: Không đạt.** Giỏ của noaddress vẫn có 1 sản phẩm của customer. Ghi vào BUG-13.

<img src="anh_chay_thu/TC-303.jpg" width="420" alt="TC-303">

##### TC-311. Không đặt được hàng khi chưa có địa chỉ

Khách bấm đặt hàng khi chưa có địa chỉ nhận. Hệ thống phải chặn lại, báo lý do và không tạo đơn. Thuộc yêu cầu YC-309.

**Chuẩn bị.** Đã đăng nhập bằng noaddress@gmail.com (chưa có địa chỉ, chưa có đơn). Giỏ có 1 sản phẩm [QA] Tồn kho & biến thể size L.

**Dữ liệu.** Không thêm địa chỉ.

**Các bước.**

1. Mở trang thanh toán từ giỏ hàng.
2. Bấm Xác nhận Đặt hàng.
3. Mở trang Đơn hàng.

**Mong đợi.** Ở bước 2, trang báo cần chọn địa chỉ giao hàng, không báo đặt hàng thành công. Ở bước 3, không có đơn nào.

**AI chạy thử: Đạt.** Trang báo "Vui lòng chọn hoặc thêm địa chỉ nhận hàng". Trang Đơn hàng ghi chưa có đơn nào.

Ảnh tham khảo: [TC-311](anh_chay_thu/TC-311.jpg)

##### TC-306. Thêm địa chỉ giao hàng đầu tiên

Khách chưa có địa chỉ nào thêm địa chỉ đầu tiên ngay khi thanh toán. Địa chỉ đó phải được chọn làm mặc định và vẫn còn ở lần sau. Thuộc yêu cầu YC-304.

**Chuẩn bị.** Đã đăng nhập bằng noaddress@gmail.com (chưa có địa chỉ), giỏ có 1 sản phẩm.

**Dữ liệu.** Họ tên Nguyễn Văn A, số điện thoại 0912345678, địa chỉ 100 Cầu Giấy, Hà Nội.

**Các bước.**

1. Mở giỏ hàng, bấm Thanh toán ngay.
2. Bấm Thêm địa chỉ mới, nhập dữ liệu, bấm Lưu địa chỉ.
3. Quay lại giỏ hàng, bấm Thanh toán ngay lần nữa.

**Mong đợi.** Ở bước 2, trang báo thêm địa chỉ thành công, địa chỉ mới được chọn và có nhãn Mặc định. Ở bước 3, địa chỉ vừa thêm vẫn còn.

**AI chạy thử: Đạt.** Trang báo "Thêm địa chỉ giao hàng thành công!", địa chỉ có nhãn Mặc định. Quay lại vẫn còn.

Ảnh tham khảo: [TC-306](anh_chay_thu/TC-306.jpg)

##### TC-307. Không lưu được địa chỉ toàn khoảng trắng

Khách chỉ gõ dấu cách vào các ô địa chỉ. Hệ thống phải coi như chưa nhập và không lưu. Thuộc yêu cầu YC-305.

**Chuẩn bị.** Đã đăng nhập bằng noaddress@gmail.com. Giỏ có 1 sản phẩm, đang ở trang thanh toán.

**Dữ liệu.** Ba dấu cách ở cả ba ô họ tên, số điện thoại, địa chỉ.

**Các bước.**

1. Bấm Thêm địa chỉ mới, nhập dữ liệu.
2. Bấm Lưu địa chỉ.

**Mong đợi.** Ở bước 2, trang báo thông tin chưa hợp lệ, không có địa chỉ mới trong danh sách.

**AI chạy thử: Không đạt.** Trang báo "Thêm địa chỉ giao hàng thành công!", danh sách có một thẻ địa chỉ trống. Ghi vào BUG-14.

<img src="anh_chay_thu/TC-307.jpg" width="420" alt="TC-307">

##### TC-308. Không lưu được địa chỉ có số điện thoại là chữ

Khách nhập số điện thoại nhận hàng bằng chữ. Hệ thống không được lưu vì shipper sẽ không gọi được. Thuộc yêu cầu YC-305.

**Chuẩn bị.** Đã đăng nhập bằng noaddress@gmail.com. Giỏ có 1 sản phẩm, đang ở trang thanh toán.

**Dữ liệu.** Họ tên Nguyễn Văn B, số điện thoại abc, địa chỉ 200 Cầu Giấy, Hà Nội.

**Các bước.**

1. Bấm Thêm địa chỉ mới, nhập dữ liệu.
2. Bấm Lưu địa chỉ.

**Mong đợi.** Ở bước 2, trang báo số điện thoại không hợp lệ, không có địa chỉ mới trong danh sách.

**AI chạy thử: Không đạt.** Trang báo thêm thành công, danh sách có địa chỉ với số điện thoại abc. Ghi vào BUG-14.

<img src="anh_chay_thu/TC-308.jpg" width="420" alt="TC-308">

#### Đợt 3, hai trình duyệt, khách và admin

##### TC-315. Đặt hàng thành công thì số tồn giảm đúng số đã mua

Khách mua một sản phẩm còn hàng. Số tồn trên trang quản trị phải giảm đúng bằng số khách đã mua. Thuộc yêu cầu YC-310.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Giỏ hàng trống. Trang bán hàng đăng nhập bằng customer@gmail.com, trang quản trị đăng nhập bằng dang@gmail.com.

**Dữ liệu.** [QA] Tồn kho & biến thể, size L còn 100. Số lượng đặt là 1.

**Các bước.**

1. Ở trang quản trị, mở Sản phẩm, mở phần Biến thể của sản phẩm, ghi lại số tồn size L.
2. Ở trang bán hàng, thêm size L số lượng 1 vào giỏ, đặt hàng COD.
3. Ở trang quản trị, tải lại phần Biến thể, xem số tồn size L.

**Mong đợi.** Ở bước 1, size L còn 100. Ở bước 2, đặt hàng thành công. Ở bước 3, size L còn 99.

**AI chạy thử: Không đạt.** Đặt hàng thành công nhưng số tồn size L vẫn là 100. Ghi vào BUG-16.

<img src="anh_chay_thu/TC-315.jpg" width="420" alt="TC-315"> <img src="anh_chay_thu/TC-315_2.jpg" width="420" alt="TC-315_2">

##### TC-312. Không đặt được quá số hàng còn lại

Khách đặt nhiều hơn số hàng cửa hàng đang có. Hệ thống phải từ chối và giữ nguyên số tồn. Thuộc yêu cầu YC-310.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Giỏ hàng trống. Trang bán hàng đăng nhập bằng customer@gmail.com, trang quản trị đăng nhập bằng dang@gmail.com.

**Dữ liệu.** [QA] Tồn kho & biến thể, size M còn 1. Số lượng đặt là 2.

**Các bước.**

1. Ở trang quản trị, mở Sản phẩm, mở phần Biến thể của sản phẩm, ghi lại số tồn size M.
2. Ở trang bán hàng, thêm size M số lượng 2 vào giỏ rồi đặt hàng COD. Nếu bị chặn sớm hơn thì ghi lại bị chặn ở bước nào.
3. Ở trang quản trị, tải lại phần Biến thể, xem số tồn size M.

**Mong đợi.** Ở bước 1, size M còn 1. Ở bước 2, không đặt được, trang báo không đủ hàng. Ở bước 3, size M vẫn còn 1.

**AI chạy thử: Không đạt.** Không bị chặn ở bước nào. Đặt được 2 sản phẩm size M, đơn 600.000₫. Trang quản trị vẫn ghi size M còn 1. Ghi vào BUG-16.

<img src="anh_chay_thu/TC-312_2.jpg" width="420" alt="TC-312_2"> <img src="anh_chay_thu/TC-312_3.jpg" width="420" alt="TC-312_3">

##### TC-804. Luồng mã giảm giá: admin tạo mã, khách dùng mã, admin xoá mã

Admin tạo mã giảm giá mới, khách nhìn thấy và dùng được. Khi admin xoá mã thì khách không còn dùng được nữa. Thuộc yêu cầu YC-307, YC-402 và YC-404.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu, giỏ hàng trống. Dùng hai trình duyệt.

**Dữ liệu.** Mã TEST_V15 giảm 15%, giảm tối đa 40.000₫, đơn tối thiểu 200.000₫, hạn 31/12/2027. [QA] Tồn kho & biến thể size L giá 300.000₫. Admin dang@gmail.com, khách customer@gmail.com.

**Các bước.**

1. Admin mở Mã giảm giá, tạo mã TEST_V15 theo dữ liệu.
2. Khách mở trang Mã Giảm Giá.
3. Khách thêm sản phẩm vào giỏ, mở trang thanh toán, áp mã TEST_V15.
4. Khách chọn COD, đặt hàng, xem tổng tiền đơn mới.
5. Admin xoá mã TEST_V15 và xác nhận.
6. Khách tải lại trang Mã Giảm Giá. Thêm lại sản phẩm vào giỏ, mở trang thanh toán, áp mã TEST_V15.

**Mong đợi.** Ở bước 1, trang báo "Tạo mã giảm giá thành công!". Danh sách của admin có cả mã EXPIRED với nhãn Hết hạn. Ở bước 2, khách thấy TEST_V15. Ở bước 3, giảm 40.000₫ vì 15% là 45.000₫ vượt mức tối đa, phí 30.000₫, tổng 290.000₫. Ở bước 4, đơn mới có tổng 290.000₫. Ở bước 5, mã biến mất khỏi danh sách của admin. Ở bước 6, khách không còn thấy mã, áp mã thì báo "Voucher không tồn tại".

**AI chạy thử: Đạt.** Tạo mã thành công, khách thấy mã. Áp mã giảm 40.000₫, tổng 290.000₫, đơn mới cũng 290.000₫. Xoá mã thì khách không thấy nữa, nhập lại thì báo "Voucher không tồn tại".

Ảnh tham khảo: [TC-804_3](anh_chay_thu/TC-804_3.jpg) [TC-804_5](anh_chay_thu/TC-804_5.jpg)

### 4.4. Đặng Hải Đăng, cụm C5

| Đợt | Chạy lần lượt | Nạp lại dữ liệu trước đợt |
|---|---|---|
| Đợt 1, chỉ xem, không đổi dữ liệu | 503, 513, 501, 502, 504, 505, 514, 520, 511, 512, 516, 517 | Có |
| Đợt 2, đơn 1, 2, 5 | 506, 515, 507 | Không cần |
| Đợt 3, CSKH và thủ kho xử lý đơn | 518, 519 | Có |
| Đợt 4, hai shipper | 508, 510 | Có |
| Đợt 5, khách huỷ, shipper nhận | 509 | Có |
| Đợt 6, hai luồng | 802, 801 | Có |

#### Đợt 1, chỉ xem, không đổi dữ liệu

##### TC-503. Không xem được đơn hàng khi chưa đăng nhập

Đơn hàng có thông tin riêng của khách. Người chưa đăng nhập không được xem, kể cả khi gõ thẳng đường dẫn. Thuộc yêu cầu YC-502.

**Chuẩn bị.** Chưa đăng nhập trang bán hàng.

**Dữ liệu.** Đường dẫn trang đơn hàng là http://localhost:5174/orders.

**Các bước.**

1. Gõ đường dẫn trên vào thanh địa chỉ.

**Mong đợi.** Chuyển tới trang đăng nhập, không thấy đơn nào.

**AI chạy thử: Đạt.** Chuyển tới trang đăng nhập, không thấy đơn nào.

Ảnh tham khảo: [TC-503](anh_chay_thu/TC-503.jpg)

##### TC-513. Không xem được đơn hàng của người khác

Đơn hàng có thông tin riêng của khách. Khách khác không được xem, kể cả khi gõ thẳng đường dẫn. Thuộc yêu cầu YC-502.

**Chuẩn bị.** Đã đăng nhập trang bán hàng bằng customer@gmail.com.

**Dữ liệu.** Đơn 5 thuộc khách VIP. Đường dẫn là http://localhost:5174/orders/5.

**Các bước.**

1. Gõ đường dẫn trên vào thanh địa chỉ.

**Mong đợi.** Không thấy sản phẩm, trạng thái và tổng tiền của đơn 5.

**AI chạy thử: Đạt.** Trang để trống, không lộ thông tin đơn 5. Trang cũng không có lời báo nào, nên ghi vào góp ý.

Ảnh tham khảo: [TC-513](anh_chay_thu/TC-513.jpg)

##### TC-501. Khách hàng xem danh sách đơn của mình

Khách mở trang Đơn hàng để xem các đơn của mình. Trang phải hiện đủ đơn, đúng trạng thái và không lẫn đơn của người khác. Thuộc yêu cầu YC-501.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

**Dữ liệu.** Đơn 1, 2, 3, 4 của customer. Đơn 5 của khách VIP.

**Các bước.**

1. Mở trang Đơn hàng.
2. Đọc mã, ngày đặt, trạng thái và tổng tiền của từng đơn.

**Mong đợi.** Ở bước 1, có đúng bốn đơn 1, 2, 3, 4, không có đơn 5. Ở bước 2, đơn 1 Đang xử lý, đơn 2 Đang giao, đơn 3 Hoàn thành, đơn 4 Đã hủy. Mỗi đơn có ngày đặt và tổng tiền 330.000₫.

**AI chạy thử: Đạt.** Có đúng 4 đơn với trạng thái như mong đợi, mỗi đơn 330.000₫, không có đơn 5.

Ảnh tham khảo: [TC-501](anh_chay_thu/TC-501.jpg)

##### TC-502. Chi tiết đơn hiện đủ thông tin và các dòng tiền cộng đúng

Khách mở chi tiết một đơn để xem đã mua gì và trả bao nhiêu. Thông tin sản phẩm phải đúng và các khoản tiền cộng lại phải bằng tổng cộng. Thuộc yêu cầu YC-501.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

**Dữ liệu.** Đơn 3 gồm [QA] Tồn kho & biến thể size L, giá 300.000₫, số lượng 1, tổng 330.000₫.

**Các bước.**

1. Mở trang Đơn hàng, bấm Xem chi tiết ở đơn 3.
2. Đọc tên sản phẩm, size, màu, đơn giá, số lượng.
3. Đọc Tạm tính, Phí vận chuyển, Tổng cộng và cộng lại.

**Mong đợi.** Ở bước 2, đúng sản phẩm, size L, đơn giá 300.000₫, số lượng 1. Ở bước 3, tạm tính 300.000₫, phí vận chuyển 30.000₫, tổng cộng 330.000₫.

**AI chạy thử: Không đạt.** Sản phẩm, size, giá, số lượng đúng. Nhưng tạm tính ghi 330.000₫ và phí vận chuyển ghi Miễn phí. Đúng ra là 300.000₫ và 30.000₫. Ghi vào BUG-61.

<img src="anh_chay_thu/TC-502.jpg" width="420" alt="TC-502">

##### TC-504. Không có nút huỷ ở đơn đang giao, đã hoàn thành, đã huỷ

Khách chỉ được huỷ đơn đang xử lý. Với đơn đang giao, đã hoàn thành hoặc đã huỷ thì trang không được hiện nút huỷ. Thuộc yêu cầu YC-503.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

**Dữ liệu.** Đơn 2 Đang giao, đơn 3 Hoàn thành, đơn 4 Đã hủy.

**Các bước.**

1. Mở trang Đơn hàng, xem các nút ở đơn 2, 3, 4.
2. Lần lượt mở chi tiết ba đơn này.

**Mong đợi.** Ở bước 1 và 2, không đơn nào có nút Hủy đơn hàng.

**AI chạy thử: Đạt.** Chỉ đơn 1 có nút Hủy đơn hàng. Đơn 2, 3, 4 không có, cả ở danh sách và chi tiết.

Ảnh tham khảo: [TC-504](anh_chay_thu/TC-504.jpg)

##### TC-505. Admin xem đơn của mọi khách và tìm đơn

Admin cần tìm nhanh một đơn trong danh sách. Ca này tìm theo mã đơn và theo tên khách, gõ cả chữ thường lẫn chữ hoa. Thuộc yêu cầu YC-504.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

**Dữ liệu.** Từ khoá 3, customer demo, CUSTOMER DEMO.

**Các bước.**

1. Mở Đơn hàng.
2. Gõ 3 vào ô tìm kiếm.
3. Xoá từ khoá, gõ customer demo.
4. Xoá từ khoá, gõ CUSTOMER DEMO.

**Mong đợi.** Ở bước 1, có đủ năm đơn, gồm đơn của Customer Demo và Khách VIP Demo. Ở bước 2, chỉ còn đơn 3. Ở bước 3 và 4, đều ra đúng bốn đơn 1, 2, 3, 4.

**AI chạy thử: Đạt.** Đủ 5 đơn. Tìm 3 chỉ ra đơn 3. Tìm chữ thường và chữ hoa đều ra đơn 1, 2, 3, 4.

Ảnh tham khảo: [TC-505](anh_chay_thu/TC-505.jpg)

##### TC-514. CSKH và thủ kho xem được đơn của mọi khách

CSKH và thủ kho cũng xử lý đơn nên phải thấy đơn của mọi khách, giống admin. Thuộc yêu cầu YC-504.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Trang quản trị chưa đăng nhập.

**Dữ liệu.** cskh@gmail.com và thukho@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng cskh@gmail.com, mở Đơn hàng.
2. Đăng xuất, đăng nhập bằng thukho@gmail.com, mở Đơn hàng.

**Mong đợi.** Ở cả hai bước, có đủ năm đơn, gồm đơn của Customer Demo và Khách VIP Demo.

**AI chạy thử: Đạt.** CSKH và thủ kho đều thấy đủ 5 đơn.

Ảnh tham khảo: [TC-514](anh_chay_thu/TC-514.jpg) [TC-514_2](anh_chay_thu/TC-514_2.jpg)

##### TC-520. Shipper không xem được trang quản lý đơn hàng

Shipper chỉ làm việc trong cổng shipper. Shipper không được thấy mục Đơn hàng trên menu, và gõ thẳng đường dẫn cũng không xem được đơn nào. Thuộc yêu cầu YC-504.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** shipper@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/orders, chờ tải xong.

**Mong đợi.** Ở bước 1, không có mục Đơn hàng. Ở bước 2, không thấy đơn nào.

**AI chạy thử: Đạt.** Menu không có mục Đơn hàng. Gõ đường dẫn thì trang mở ra nhưng ghi "Không tìm thấy đơn hàng nào".

Ảnh tham khảo: [TC-520](anh_chay_thu/TC-520.jpg)

##### TC-511. Số liệu trang Tổng quan khớp với danh sách đơn

Admin nhìn trang Tổng quan để nắm tình hình trong ngày. Các con số ở đây phải khớp với danh sách đơn hàng. Thuộc yêu cầu YC-508.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

**Dữ liệu.** Năm đơn mẫu gồm 2 đơn chờ xử lý, 1 đang giao, 1 hoàn thành 330.000₫, 1 đã huỷ.

**Các bước.**

1. Mở Đơn hàng, đếm số đơn theo từng trạng thái.
2. Mở Tổng quan, chờ tải xong, đọc các ô số liệu.

**Mong đợi.** Ở bước 2, Đơn hàng là 5, Đơn hàng chờ xử lý là 2, Đơn hàng thành công là 1, Doanh thu là 330.000₫. Có biểu đồ doanh thu 7 ngày.

**AI chạy thử: Không đạt.** Danh sách có 2 đơn chờ xử lý nhưng ô Đơn hàng chờ xử lý hiện 0. Đơn hàng 5, thành công 1, doanh thu 330.000₫ đều đúng. Ghi vào BUG-20.

<img src="anh_chay_thu/TC-511.jpg" width="420" alt="TC-511">

##### TC-512. CSKH không thấy doanh thu

Doanh thu chỉ dành cho admin. Trang Tổng quan của CSKH không được có số doanh thu. Thuộc yêu cầu YC-509.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** cskh@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Mở Tổng quan, chờ tải xong.

**Mong đợi.** Ở bước 2, trang Tổng quan mở được nhưng không có ô Doanh thu và không có biểu đồ doanh thu.

**AI chạy thử: Không đạt.** Trang Tổng quan có ô Doanh thu 330.000₫ và biểu đồ doanh thu 7 ngày. Ghi vào BUG-21.

<img src="anh_chay_thu/TC-512.jpg" width="420" alt="TC-512">

##### TC-516. Thủ kho không thấy doanh thu

Doanh thu chỉ dành cho admin. Trang Tổng quan của thủ kho không được có số doanh thu. Thuộc yêu cầu YC-509.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** thukho@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Mở Tổng quan, chờ tải xong.

**Mong đợi.** Ở bước 2, trang Tổng quan mở được nhưng không có ô Doanh thu và không có biểu đồ doanh thu.

**AI chạy thử: Không đạt.** Trang Tổng quan có ô Doanh thu 330.000₫ và biểu đồ doanh thu 7 ngày. Ghi vào BUG-21.

<img src="anh_chay_thu/TC-516.jpg" width="420" alt="TC-516">

##### TC-517. Shipper không thấy doanh thu

Doanh thu chỉ dành cho admin. Trang Tổng quan của shipper không được có số doanh thu. Thuộc yêu cầu YC-509.

**Chuẩn bị.** Trang quản trị chưa đăng nhập.

**Dữ liệu.** shipper@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Mở Tổng quan, chờ tải xong.

**Mong đợi.** Ở bước 2, trang Tổng quan mở được nhưng không có ô Doanh thu và không có biểu đồ doanh thu.

**AI chạy thử: Không đạt.** Trang Tổng quan có ô Doanh thu 330.000₫ và biểu đồ doanh thu 7 ngày. Ghi vào BUG-21.

<img src="anh_chay_thu/TC-517.jpg" width="420" alt="TC-517">

#### Đợt 2, đơn 1, 2, 5

##### TC-506. Admin chuyển đơn sang đang giao rồi hoàn thành

Admin xử lý một đơn từ lúc chờ đến lúc giao xong. Mỗi trạng thái chỉ được hiện nút của bước kế tiếp, đơn đã hoàn thành thì không còn nút nào. Thuộc yêu cầu YC-505.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

**Dữ liệu.** Đơn 1 đang chờ xử lý.

**Các bước.**

1. Mở Đơn hàng, bấm Chi tiết ở đơn 1, xem các nút.
2. Bấm Xác nhận & Giao hàng, sau đó tải lại trang.
3. Mở lại Chi tiết đơn 1, xem các nút, bấm Giao hàng thành công, sau đó tải lại trang.
4. Mở lại Chi tiết đơn 1.

**Mong đợi.** Ở bước 1, chỉ có hai nút Xác nhận & Giao hàng và Hủy đơn, không có nút hoàn thành. Ở bước 2, trang báo "Cập nhật trạng thái thành công!", đơn 1 là Đang giao. Ở bước 3, có hai nút Giao hàng thành công và Hủy đơn. Bấm xong đơn 1 là Hoàn thành. Ở bước 4, không còn nút đổi trạng thái nào.

**AI chạy thử: Đạt.** Các nút hiện đúng theo từng trạng thái. Đơn 1 tới Hoàn thành thì không còn nút đổi trạng thái.

Ảnh tham khảo: [TC-506](anh_chay_thu/TC-506.jpg) [TC-506_3](anh_chay_thu/TC-506_3.jpg)

##### TC-515. Admin huỷ đơn đang chờ xử lý

Admin huỷ một đơn chưa giao. Đơn phải chuyển sang đã huỷ và không còn đổi trạng thái được nữa. Thuộc yêu cầu YC-505.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

**Dữ liệu.** Đơn 5 đang chờ xử lý.

**Các bước.**

1. Mở Đơn hàng, bấm Chi tiết ở đơn 5.
2. Bấm Hủy đơn, sau đó tải lại trang.
3. Mở lại Chi tiết đơn 5.

**Mong đợi.** Ở bước 2, trang báo "Cập nhật trạng thái thành công!", đơn 5 là Đã hủy. Ở bước 3, không còn nút đổi trạng thái nào.

**AI chạy thử: Đạt.** Trang báo "Cập nhật trạng thái thành công!", đơn 5 là Đã hủy và không còn nút đổi trạng thái.

Ảnh tham khảo: [TC-515](anh_chay_thu/TC-515.jpg)

##### TC-507. Không huỷ được đơn đã hoàn thành từ trang mở từ trước

Admin đang mở một đơn thì shipper báo đã giao xong. Nếu admin bấm huỷ trên trang chưa tải lại, hệ thống phải từ chối vì đơn đã hoàn thành. Thuộc yêu cầu YC-505.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt trên trang quản trị.

**Dữ liệu.** Đơn 2 đang giao. Trình duyệt A dùng dang@gmail.com. Trình duyệt B dùng shipper@gmail.com.

**Các bước.**

1. Ở trình duyệt A, mở Đơn hàng, bấm Chi tiết ở đơn 2 và để nguyên.
2. Ở trình duyệt B, mở Shipper Portal, tab Đang đi giao, bấm Đã giao thành công ở đơn 2.
3. Ở trình duyệt A, không tải lại trang, bấm Hủy đơn.
4. Ở trình duyệt A, tải lại trang, xem đơn 2.

**Mong đợi.** Ở bước 2, trang báo giao hàng thành công. Ở bước 3, bị từ chối, trang không báo cập nhật thành công. Ở bước 4, đơn 2 vẫn là Hoàn thành.

**AI chạy thử: Không đạt.** Bước 2 shipper báo giao thành công. Bước 3 admin bấm Hủy đơn thì trang vẫn báo "Cập nhật trạng thái thành công!". Tải lại thì đơn 2 là Đã hủy. Ghi vào BUG-17.

<img src="anh_chay_thu/TC-507_2.jpg" width="420" alt="TC-507_2">

#### Đợt 3, CSKH và thủ kho xử lý đơn

##### TC-518. CSKH chuyển được trạng thái đơn

CSKH cũng được xử lý đơn hàng giống admin. Ca này chuyển một đơn từ chờ xử lý sang đang giao rồi hoàn thành. Thuộc yêu cầu YC-505.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Trang quản trị chưa đăng nhập.

**Dữ liệu.** cskh@gmail.com, mật khẩu 123456. Đơn 1 đang chờ xử lý.

**Các bước.**

1. Đăng nhập trang quản trị bằng cskh@gmail.com, mở Đơn hàng, bấm Chi tiết ở đơn 1.
2. Bấm Xác nhận & Giao hàng, sau đó tải lại trang.
3. Mở lại Chi tiết đơn 1, bấm Giao hàng thành công, sau đó tải lại trang.

**Mong đợi.** Ở bước 1, có hai nút Xác nhận & Giao hàng và Hủy đơn. Ở bước 2, trang báo "Cập nhật trạng thái thành công!", đơn 1 là Đang giao. Ở bước 3, trang báo cập nhật thành công, đơn 1 là Hoàn thành.

**AI chạy thử: Đạt.** Đơn 1 chuyển sang Đang giao rồi Hoàn thành, mỗi lần trang đều báo "Cập nhật trạng thái thành công!".

Ảnh tham khảo: [TC-518](anh_chay_thu/TC-518.jpg)

##### TC-519. Thủ kho chuyển được trạng thái đơn

Thủ kho cũng được xử lý đơn hàng giống admin. Ca này chuyển một đơn từ chờ xử lý sang đang giao rồi hoàn thành. Thuộc yêu cầu YC-505.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Trang quản trị chưa đăng nhập.

**Dữ liệu.** thukho@gmail.com, mật khẩu 123456. Đơn 5 đang chờ xử lý.

**Các bước.**

1. Đăng nhập trang quản trị bằng thukho@gmail.com, mở Đơn hàng, bấm Chi tiết ở đơn 5.
2. Bấm Xác nhận & Giao hàng, sau đó tải lại trang.
3. Mở lại Chi tiết đơn 5, bấm Giao hàng thành công, sau đó tải lại trang.

**Mong đợi.** Ở bước 1, có hai nút Xác nhận & Giao hàng và Hủy đơn. Ở bước 2, trang báo "Cập nhật trạng thái thành công!", đơn 5 là Đang giao. Ở bước 3, trang báo cập nhật thành công, đơn 5 là Hoàn thành.

**AI chạy thử: Đạt.** Đơn 5 chuyển sang Đang giao rồi Hoàn thành, mỗi lần trang đều báo "Cập nhật trạng thái thành công!".

Ảnh tham khảo: [TC-519](anh_chay_thu/TC-519.jpg)

#### Đợt 4, hai shipper

##### TC-508. Hai shipper cùng bấm nhận một đơn thì chỉ một người nhận được

Hai shipper cùng thấy một đơn và cùng bấm nhận. Chỉ người bấm trước nhận được, người sau phải được báo là đơn đã có người nhận. Thuộc yêu cầu YC-506.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt trên trang quản trị.

**Dữ liệu.** Đơn 1. Trình duyệt A dùng shipper@gmail.com. Trình duyệt B dùng shipper2@gmail.com.

**Các bước.**

1. Ở cả hai trình duyệt, mở Shipper Portal, tab Đơn hàng chờ nhận.
2. Ở trình duyệt A, bấm Nhận giao đơn này ở đơn 1.
3. Ở trình duyệt B, không tải lại trang, bấm Nhận giao đơn này ở đơn 1.
4. Ở cả hai trình duyệt, tải lại trang, mở tab Đang đi giao.

**Mong đợi.** Ở bước 1, cả hai đều thấy đơn 1 và đơn 5, kèm người nhận, địa chỉ, tổng tiền. Ở bước 2, trang báo nhận đơn thành công. Ở bước 3, trang báo "Đơn hàng này đã có shipper khác nhận giao từ trước". Ở bước 4, chỉ trình duyệt A có đơn 1.

**AI chạy thử: Đạt.** Shipper thứ nhất nhận được đơn 1. Shipper thứ hai thấy "Đơn hàng này đã có shipper khác nhận giao từ trước" và không có đơn 1.

Ảnh tham khảo: [TC-508_2](anh_chay_thu/TC-508_2.jpg)

##### TC-510. Shipper không hoàn tất được đơn admin vừa huỷ

Admin huỷ một đơn đang giao trong lúc shipper chưa tải lại trang. Shipper bấm đã giao thì phải bị từ chối và đơn vẫn là đã huỷ. Thuộc yêu cầu YC-505 và YC-507.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt trên trang quản trị.

**Dữ liệu.** Đơn 2 đang giao. Trình duyệt A dùng shipper@gmail.com. Trình duyệt B dùng dang@gmail.com.

**Các bước.**

1. Ở trình duyệt A, mở Shipper Portal, tab Đang đi giao và để nguyên.
2. Ở trình duyệt B, mở Đơn hàng, bấm Chi tiết ở đơn 2, bấm Hủy đơn.
3. Ở trình duyệt A, không tải lại trang, bấm Đã giao thành công ở đơn 2.
4. Ở trình duyệt B, tải lại trang, xem đơn 2.

**Mong đợi.** Ở bước 2, trang báo cập nhật thành công, đơn 2 là Đã hủy. Ở bước 3, bị từ chối, trang không báo giao hàng thành công. Ở bước 4, đơn 2 vẫn là Đã hủy.

**AI chạy thử: Không đạt.** Admin huỷ xong, shipper vẫn bấm giao thành công được. Đơn 2 thành Hoàn thành, doanh thu ở Tổng quan tăng từ 330.000₫ lên 660.000₫. Ghi vào BUG-19.

<img src="anh_chay_thu/TC-510.jpg" width="420" alt="TC-510"> <img src="anh_chay_thu/TC-510_2.jpg" width="420" alt="TC-510_2">

#### Đợt 5, khách huỷ, shipper nhận

##### TC-509. Shipper không nhận được đơn khách vừa huỷ

Khách huỷ đơn trong lúc shipper vẫn đang mở danh sách cũ. Shipper bấm nhận thì phải bị từ chối vì đơn đã huỷ. Thuộc yêu cầu YC-506.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

**Dữ liệu.** Đơn 1. Trình duyệt A dùng shipper@gmail.com ở trang quản trị. Trình duyệt B dùng customer@gmail.com ở trang bán hàng.

**Các bước.**

1. Ở trình duyệt A, mở Shipper Portal, tab Đơn hàng chờ nhận và để nguyên.
2. Ở trình duyệt B, mở Đơn hàng, huỷ đơn 1.
3. Ở trình duyệt A, không tải lại trang, bấm Nhận giao đơn này ở đơn 1.
4. Ở trình duyệt B, tải lại trang, xem đơn 1.

**Mong đợi.** Ở bước 2, đơn 1 là Đã hủy. Ở bước 3, bị từ chối, trang không báo nhận đơn thành công. Ở bước 4, đơn 1 vẫn là Đã hủy.

**AI chạy thử: Không đạt.** Khách huỷ xong, shipper vẫn nhận được và trang báo nhận đơn thành công. Phía khách, đơn 1 từ Đã hủy thành Đang giao. Ghi vào BUG-18.

<img src="anh_chay_thu/TC-509.jpg" width="420" alt="TC-509"> <img src="anh_chay_thu/TC-509_2.jpg" width="420" alt="TC-509_2">

#### Đợt 6, hai luồng

##### TC-802. Luồng huỷ đơn: khách huỷ, shipper và admin đều thấy

Khách đổi ý và huỷ đơn đang xử lý. Việc huỷ phải hiện đúng ở trang của khách, trang quản trị và cổng shipper, và không làm thay đổi doanh thu. Thuộc yêu cầu YC-503, YC-506 và YC-508.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

**Dữ liệu.** Đơn 1 đang xử lý. Khách customer@gmail.com ở trang bán hàng. Admin dang@gmail.com và shipper@gmail.com ở trang quản trị.

**Các bước.**

1. Admin mở Tổng quan, ghi lại doanh thu.
2. Khách mở Đơn hàng, bấm Hủy đơn hàng ở đơn 1, đọc câu hỏi, bấm Xác nhận hủy.
3. Khách mở Hồ sơ, chọn Đơn hàng của tôi.
4. Admin mở Đơn hàng xem đơn 1, rồi mở lại Tổng quan. Sau đó đăng xuất.
5. Shipper mở Shipper Portal, tab Đơn hàng chờ nhận.

**Mong đợi.** Ở bước 2, trang hỏi xác nhận trước khi huỷ. Xác nhận xong báo "Đơn hàng đã được hủy", đơn 1 là Đã hủy và không còn nút huỷ. Ở bước 3, đơn 1 cũng là Đã hủy. Ở bước 4, đơn 1 là Đã hủy, doanh thu không đổi so với bước 1. Ở bước 5, không có đơn 1.

**AI chạy thử: Đạt.** Có hộp hỏi xác nhận, huỷ xong báo "Đơn hàng đã được hủy". Trang khách, trang quản trị và cổng shipper đều khớp, doanh thu giữ 330.000₫.

Ảnh tham khảo: [TC-802](anh_chay_thu/TC-802.jpg) [TC-802_2](anh_chay_thu/TC-802_2.jpg)

##### TC-801. Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá

Đây là luồng mua hàng trọn vẹn. Khách đặt hàng, shipper nhận và giao, đơn hoàn thành rồi khách viết đánh giá. Sau mỗi bước, trạng thái đơn phải khớp ở cả phía khách và phía quản trị. Thuộc yêu cầu YC-307, YC-308, YC-506, YC-507 và YC-701.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu, giỏ hàng trống. Dùng hai trình duyệt.

**Dữ liệu.** [QA] Tồn kho & biến thể size L, số lượng 1, giá 300.000₫. Khách customer@gmail.com ở trang bán hàng. Admin dang@gmail.com và shipper@gmail.com ở trang quản trị. Đánh giá 4 sao, nhận xét Vải tốt, đúng mô tả.

**Các bước.**

1. Khách thêm sản phẩm vào giỏ, mở trang thanh toán, chọn COD, bấm Xác nhận Đặt hàng. Ghi lại mã đơn mới.
2. Admin mở Đơn hàng, tìm mã đơn mới. Sau đó đăng xuất.
3. Shipper mở Shipper Portal, tab Đơn hàng chờ nhận, bấm Nhận giao đơn này ở đơn mới.
4. Khách tải lại trang Đơn hàng.
5. Shipper mở tab Đang đi giao, bấm Đã giao thành công.
6. Khách tải lại trang Đơn hàng, mở chi tiết đơn, bấm Viết đánh giá, nhập dữ liệu, gửi.
7. Khách đăng xuất, mở trang sản phẩm vừa mua.

**Mong đợi.** Ở bước 1, trang báo đặt hàng thành công, giỏ trống, đơn mới Đang xử lý, tổng 330.000₫. Ở bước 2, admin thấy đơn mới đang chờ xử lý, tổng 330.000₫. Ở bước 3, trang báo nhận đơn thành công, đơn chuyển sang tab Đang đi giao. Ở bước 4, đơn là Đang giao. Ở bước 5, trang báo giao hàng thành công, đơn rời tab Đang đi giao. Ở bước 6, đơn là Hoàn thành, gửi đánh giá thành công. Ở bước 7, trang sản phẩm hiện đánh giá 4 sao, tên Customer Demo và nhận xét vừa gửi.

**AI chạy thử: Đạt.** Đi hết luồng. Đơn mới 330.000₫ lần lượt là Đang xử lý, Đang giao, Hoàn thành ở cả hai phía. Đánh giá 4 sao hiện ở trang sản phẩm.

Ảnh tham khảo: [TC-801_2](anh_chay_thu/TC-801_2.jpg) [TC-801_4](anh_chay_thu/TC-801_4.jpg)

### 4.5. Nguyễn Phan Anh, cụm C6, C7

| Đợt | Chạy lần lượt | Nạp lại dữ liệu trước đợt |
|---|---|---|
| Đợt 1, VIP | 601, 607, 608, 602, 603, 604, 609, 610, 605, 611 | Có |
| Đợt 2, đánh giá bằng customer@gmail.com | 701, 702, 709, 703 | Không cần |
| Đợt 3, chat | 705, 710, 704, 706, 707, 708, 711 | Không cần |
| Đợt 4, nâng cấp VIP | 606 | Có |
| Đợt 5, luồng VIP | 806 | Có |

#### Đợt 1, VIP

##### TC-601. Khách chưa đăng nhập không xem được khu ưu đãi VIP

Khu ưu đãi chỉ dành cho thành viên VIP. Người chưa đăng nhập chỉ thấy lời mời đăng nhập. Thuộc yêu cầu YC-602.

**Chuẩn bị.** Chưa đăng nhập.

**Các bước.**

1. Mở trang chủ, bấm Special Offers.

**Mong đợi.** Trang bị khoá, có nút mời đăng nhập, không thấy sản phẩm ưu đãi.

**AI chạy thử: Đạt.** Trang bị khoá, có nút Đăng Nhập Để Trở Thành VIP.

Ảnh tham khảo: [TC-601](anh_chay_thu/TC-601.jpg)

##### TC-607. Khách thường không xem được khu ưu đãi VIP

Khu ưu đãi chỉ dành cho thành viên VIP. Khách thường chỉ thấy lời mời nâng cấp. Thuộc yêu cầu YC-602.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com (chưa là VIP).

**Các bước.**

1. Mở trang chủ, bấm Special Offers.

**Mong đợi.** Trang bị khoá, có nút mời nâng cấp VIP, không thấy sản phẩm ưu đãi.

**AI chạy thử: Đạt.** Trang bị khoá, có nút Nâng Cấp VIP Ngay.

Ảnh tham khảo: [TC-607](anh_chay_thu/TC-607.jpg)

##### TC-608. Khách VIP xem được khu ưu đãi và giá VIP

Khách VIP còn hạn được vào khu ưu đãi và thấy giá dành riêng cho mình ở trang sản phẩm. Thuộc yêu cầu YC-602.

**Chuẩn bị.** Đã đăng nhập bằng vip@gmail.com.

**Dữ liệu.** Sản phẩm [QA] Biên VIP 500.000, giá thường 600.000₫, giá VIP 500.000₫.

**Các bước.**

1. Mở trang chủ, bấm Special Offers.
2. Mở sản phẩm [QA] Biên VIP 500.000.

**Mong đợi.** Ở bước 1, thấy khu Thế Giới Ưu Đãi VIP và các sản phẩm ưu đãi. Ở bước 2, giá 600.000₫ bị gạch, giá 500.000₫ nổi bật kèm chữ Giá VIP của bạn.

**AI chạy thử: Đạt.** Vào được khu ưu đãi. Trang sản phẩm ghi 500.000₫ kèm chữ Giá VIP của bạn.

Ảnh tham khảo: [TC-608](anh_chay_thu/TC-608.jpg) [TC-608_2](anh_chay_thu/TC-608_2.jpg)

##### TC-602. VIP hết hạn không còn thấy ưu đãi VIP

Gói VIP của khách đã hết hạn. Khách phải trở về như khách thường, không còn thấy khu ưu đãi và giá VIP. Thuộc yêu cầu YC-603.

**Chuẩn bị.** Chưa đăng nhập. Tài khoản vipexpired@gmail.com đã hết hạn VIP trong dữ liệu mẫu.

**Dữ liệu.** vipexpired@gmail.com với mật khẩu 123456. Sản phẩm [QA] Biên VIP 500.000.

**Các bước.**

1. Đăng nhập, mở trang Hồ sơ, tab Thành viên VIP.
2. Bấm Special Offers.
3. Mở sản phẩm [QA] Biên VIP 500.000.

**Mong đợi.** Ở bước 1, trang cho biết gói VIP đã hết hạn và có nút gia hạn. Ở bước 2, trang ưu đãi bị khoá. Ở bước 3, không có chữ Giá VIP của bạn, giá đang áp dụng là 600.000₫.

**AI chạy thử: Không đạt.** Hồ sơ ghi Thành viên VIP, hạn đến ngày hôm trước, không báo hết hạn và không có nút gia hạn. Special Offers vẫn mở. Trang sản phẩm vẫn có Giá VIP của bạn. Ghi vào BUG-22.

<img src="anh_chay_thu/TC-602.jpg" width="420" alt="TC-602"> <img src="anh_chay_thu/TC-602_2.jpg" width="420" alt="TC-602_2">

##### TC-603. VIP hết hạn đặt hàng theo giá thường

Khách đã hết hạn VIP đặt một sản phẩm có giá VIP. Trang thanh toán và đơn đã đặt đều phải tính giá thường. Thuộc yêu cầu YC-603 và YC-604.

**Chuẩn bị.** Đã đăng nhập bằng vipexpired@gmail.com, giỏ hàng trống.

**Dữ liệu.** [QA] Biên VIP 500.000, giá thường 600.000₫, giá VIP 500.000₫.

**Các bước.**

1. Thêm 1 sản phẩm vào giỏ, mở trang thanh toán từ giỏ hàng, ghi lại tổng thanh toán.
2. Chọn COD, bấm Xác nhận Đặt hàng.
3. Xem tổng tiền đơn mới ở trang Đơn hàng.

**Mong đợi.** Ở bước 1, không có dòng giảm giá VIP, miễn phí vận chuyển, tổng 600.000₫. Ở bước 3, đơn mới có tổng 600.000₫, bằng số ở trang thanh toán.

**AI chạy thử: Không đạt.** Trang thanh toán trừ 100.000₫ ưu đãi VIP, tổng 500.000₫. Đơn đã đặt lại ghi 600.000₫. Ghi vào BUG-22.

<img src="anh_chay_thu/TC-603.jpg" width="420" alt="TC-603"> <img src="anh_chay_thu/TC-603_2.jpg" width="420" alt="TC-603_2">

##### TC-604. Đơn VIP có giá sau ưu đãi ngay dưới 500.000₫ thì tính phí vận chuyển

Với khách VIP, mức 500.000₫ để miễn phí vận chuyển được tính trên giá sau ưu đãi. Ca này thử sản phẩm có giá VIP 499.999₫. Thuộc yêu cầu YC-306 và YC-604.

**Chuẩn bị.** Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

**Dữ liệu.** [QA] Biên VIP 499.999, giá thường 600.000₫, giá VIP 499.999₫.

**Các bước.**

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc ưu đãi VIP, phí vận chuyển và tổng thanh toán.
3. Chọn COD, đặt hàng, xem tổng tiền đơn mới.

**Mong đợi.** Ở bước 2, có dòng giảm 100.001₫ của VIP, phí vận chuyển là 30.000₫, tổng 529.999₫. Ở bước 3, đơn mới cũng có tổng 529.999₫.

**AI chạy thử: Đạt.** Trang thanh toán ghi phí vận chuyển 30.000₫, tổng 529.999₫. Đơn mới cũng 529.999₫.

Ảnh tham khảo: [TC-604](anh_chay_thu/TC-604.jpg) [TC-604_2](anh_chay_thu/TC-604_2.jpg)

##### TC-609. Đơn VIP có giá sau ưu đãi đúng 500.000₫ thì được miễn phí vận chuyển

Với khách VIP, mức 500.000₫ để miễn phí vận chuyển được tính trên giá sau ưu đãi. Ca này thử sản phẩm có giá VIP 500.000₫. Thuộc yêu cầu YC-306 và YC-604.

**Chuẩn bị.** Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

**Dữ liệu.** [QA] Biên VIP 500.000, giá thường 600.000₫, giá VIP 500.000₫.

**Các bước.**

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc ưu đãi VIP, phí vận chuyển và tổng thanh toán.
3. Chọn COD, đặt hàng, xem tổng tiền đơn mới.

**Mong đợi.** Ở bước 2, có dòng giảm 100.000₫ của VIP, miễn phí vận chuyển, tổng 500.000₫. Ở bước 3, đơn mới cũng có tổng 500.000₫.

**AI chạy thử: Đạt.** Trang thanh toán ghi miễn phí vận chuyển, tổng 500.000₫. Đơn mới cũng 500.000₫.

Ảnh tham khảo: [TC-609](anh_chay_thu/TC-609.jpg)

##### TC-610. Đơn VIP có giá sau ưu đãi ngay trên 500.000₫ thì được miễn phí vận chuyển

Với khách VIP, mức 500.000₫ để miễn phí vận chuyển được tính trên giá sau ưu đãi. Ca này thử sản phẩm có giá VIP 500.001₫. Thuộc yêu cầu YC-306 và YC-604.

**Chuẩn bị.** Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

**Dữ liệu.** [QA] Biên VIP 500.001, giá thường 600.000₫, giá VIP 500.001₫.

**Các bước.**

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc ưu đãi VIP, phí vận chuyển và tổng thanh toán.
3. Chọn COD, đặt hàng, xem tổng tiền đơn mới.

**Mong đợi.** Ở bước 2, có dòng giảm 99.999₫ của VIP, miễn phí vận chuyển, tổng 500.001₫. Ở bước 3, đơn mới cũng có tổng 500.001₫.

**AI chạy thử: Đạt.** Trang thanh toán ghi miễn phí vận chuyển, tổng 500.001₫. Đơn mới cũng 500.001₫.

Ảnh tham khảo: [TC-610](anh_chay_thu/TC-610.jpg)

##### TC-605. VIP mua sản phẩm không có giá VIP, tổng thanh toán bằng tổng của đơn

Khách VIP mua sản phẩm không có giá VIP. Số tiền khách thấy lúc thanh toán phải đúng bằng số tiền của đơn. Thuộc yêu cầu YC-604.

**Chuẩn bị.** Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

**Dữ liệu.** [QA] Không có giá VIP, giá 200.000₫.

**Các bước.**

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng, ghi lại tổng thanh toán.
2. Chọn COD, đặt hàng.
3. Xem tổng tiền đơn mới ở trang Đơn hàng.

**Mong đợi.** Ở bước 3, tổng của đơn mới bằng đúng tổng đã ghi ở bước 1.

**AI chạy thử: Không đạt.** Trang thanh toán ghi 210.000₫, đơn mới lại ghi 230.000₫. Ghi vào BUG-23.

<img src="anh_chay_thu/TC-605.jpg" width="420" alt="TC-605"> <img src="anh_chay_thu/TC-605_2.jpg" width="420" alt="TC-605_2">

##### TC-611. VIP mua size có giá riêng, tổng thanh toán bằng tổng của đơn

Khách VIP mua một size có giá khác các size còn lại. Số tiền khách thấy lúc thanh toán phải đúng bằng số tiền của đơn. Thuộc yêu cầu YC-604.

**Chuẩn bị.** Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

**Dữ liệu.** [QA] Tồn kho & biến thể size XL, giá 350.000₫.

**Các bước.**

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng, ghi lại tổng thanh toán.
2. Chọn COD, đặt hàng.
3. Xem tổng tiền đơn mới ở trang Đơn hàng.

**Mong đợi.** Ở bước 3, tổng của đơn mới bằng đúng tổng đã ghi ở bước 1.

**AI chạy thử: Không đạt.** Trang thanh toán ghi 300.000₫, đơn mới lại ghi 345.000₫. Ghi vào BUG-23.

<img src="anh_chay_thu/TC-611.jpg" width="420" alt="TC-611"> <img src="anh_chay_thu/TC-611_2.jpg" width="420" alt="TC-611_2">

#### Đợt 2, đánh giá bằng customer@gmail.com

##### TC-701. Chỉ đơn hoàn thành mới có nút Viết đánh giá

Khách chỉ được đánh giá sau khi đã nhận hàng. Ca này mở bốn đơn ở bốn trạng thái để xem đơn nào có nút đánh giá. Thuộc yêu cầu YC-701.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

**Dữ liệu.** Đơn 1 Đang xử lý, đơn 2 Đang giao, đơn 3 Hoàn thành, đơn 4 Đã hủy.

**Các bước.**

1. Mở trang Đơn hàng, lần lượt mở chi tiết đơn 1, 2, 3, 4.

**Mong đợi.** Ở bước 1, chỉ đơn 3 có nút Viết đánh giá.

**AI chạy thử: Đạt.** Chỉ đơn 3 có nút Viết đánh giá.

Ảnh tham khảo: [TC-701_3](anh_chay_thu/TC-701_3.jpg)

##### TC-702. Không gửi được đánh giá khi để trống nhận xét

Khách chọn sao rồi bấm gửi mà chưa viết nhận xét. Hệ thống phải nhắc nhập nội dung và chưa gửi. Thuộc yêu cầu YC-702.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

**Dữ liệu.** Chọn 4 sao, nhận xét để trống.

**Các bước.**

1. Mở chi tiết đơn 3, bấm Viết đánh giá.
2. Nhập dữ liệu, bấm Gửi đánh giá.

**Mong đợi.** Ở bước 2, trang nhắc nhập nội dung đánh giá, khung đánh giá vẫn mở.

**AI chạy thử: Đạt.** Trang nhắc "Vui lòng nhập nội dung đánh giá", khung đánh giá vẫn mở.

Ảnh tham khảo: [TC-702](anh_chay_thu/TC-702.jpg)

##### TC-709. Không gửi được đánh giá chỉ có khoảng trắng

Khách chỉ gõ dấu cách vào ô nhận xét. Hệ thống phải coi như chưa nhập, nhắc khách và chưa gửi. Thuộc yêu cầu YC-702.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

**Dữ liệu.** Chọn 4 sao, nhận xét là ba dấu cách.

**Các bước.**

1. Mở chi tiết đơn 3, bấm Viết đánh giá.
2. Nhập dữ liệu, bấm Gửi đánh giá.

**Mong đợi.** Ở bước 2, trang nhắc nhập nội dung đánh giá, khung đánh giá vẫn mở.

**AI chạy thử: Đạt.** Trang nhắc "Vui lòng nhập nội dung đánh giá", khung đánh giá vẫn mở.

Ảnh tham khảo: [TC-709](anh_chay_thu/TC-709.jpg)

##### TC-703. Mỗi sản phẩm trong đơn chỉ đánh giá được một lần

Khách đánh giá xong một sản phẩm rồi quay lại đơn đó. Trang phải ghi là đã đánh giá và không cho đánh giá lần nữa. Thuộc yêu cầu YC-702.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

**Dữ liệu.** Đơn 3, 5 sao, nhận xét Vải tốt.

**Các bước.**

1. Mở chi tiết đơn 3, bấm Viết đánh giá, nhập dữ liệu, bấm Gửi đánh giá.
2. Tải lại trang chi tiết đơn 3.

**Mong đợi.** Ở bước 1, trang báo đã gửi đánh giá thành công. Ở bước 2, hiện Đã đánh giá, không còn nút Viết đánh giá.

**AI chạy thử: Đạt.** Trang báo "Cảm ơn bạn đã đánh giá sản phẩm!". Tải lại thì hiện Đã đánh giá, không còn nút Viết đánh giá.

Ảnh tham khảo: [TC-703_2](anh_chay_thu/TC-703_2.jpg)

#### Đợt 3, chat

##### TC-705. Khách chưa đăng nhập được yêu cầu đăng nhập để chat

Người chưa đăng nhập bấm vào nút chat. Hệ thống phải mời đăng nhập trước khi nhắn tin. Thuộc yêu cầu YC-703.

**Chuẩn bị.** Chưa đăng nhập.

**Các bước.**

1. Bấm nút chat ở góc dưới bên phải.

**Mong đợi.** Ở bước 1, khung chat yêu cầu đăng nhập và có đường dẫn tới trang đăng nhập, không có ô nhập tin nhắn.

**AI chạy thử: Đạt.** Khung chat nhắc đăng nhập, có đường dẫn Đăng nhập ngay, không có ô nhập tin.

Ảnh tham khảo: [TC-705](anh_chay_thu/TC-705.jpg)

##### TC-710. Không gửi được tin nhắn chỉ có khoảng trắng

Khách chỉ gõ dấu cách vào ô chat rồi bấm gửi. Tin trống không được gửi đi. Thuộc yêu cầu YC-703.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com.

**Dữ liệu.** Ba dấu cách.

**Các bước.**

1. Bấm nút chat ở góc dưới bên phải.
2. Nhập ba dấu cách, bấm gửi.

**Mong đợi.** Ở bước 2, không có tin nhắn mới trong khung chat.

**AI chạy thử: Đạt.** Không có tin nào được gửi đi.

Ảnh tham khảo: [TC-710](anh_chay_thu/TC-710.jpg)

##### TC-704. Khách gửi tin nhắn hỗ trợ và lịch sử vẫn còn sau khi tải lại

Khách nhắn tin cho bộ phận hỗ trợ. Tin đã gửi phải hiện ngay và vẫn còn sau khi tải lại trang. Thuộc yêu cầu YC-703.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com.

**Dữ liệu.** Tin nhắn Shop ơi, đơn 1 bao giờ giao?

**Các bước.**

1. Bấm nút chat ở góc dưới bên phải.
2. Nhập tin nhắn, bấm gửi.
3. Nhấn F5, mở lại khung chat.

**Mong đợi.** Ở bước 2, tin nhắn hiện trong khung chat kèm giờ gửi. Ở bước 3, tin nhắn vẫn còn.

**AI chạy thử: Đạt.** Tin hiện trong khung chat kèm giờ gửi, tải lại vẫn còn.

Ảnh tham khảo: [TC-704](anh_chay_thu/TC-704.jpg)

##### TC-706. CSKH tìm và trả lời khách, khách nhận được ngay

Hai khách cùng nhắn tin, CSKH tìm đúng một người để trả lời. Khách đang mở khung chat phải thấy câu trả lời mà không cần tải lại trang. Thuộc yêu cầu YC-704 và YC-705.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

**Dữ liệu.** Trình duyệt A dùng cskh@gmail.com ở trang quản trị. Trình duyệt B mở trang bán hàng, dùng vip@gmail.com rồi customer@gmail.com. Câu trả lời là "Chào bạn, đơn 1 đang chờ xử lý."

**Các bước.**

1. Ở trình duyệt B, đăng nhập vip@gmail.com, gửi một tin. Đăng xuất, đăng nhập customer@gmail.com, gửi một tin và để khung chat mở.
2. Ở trình duyệt A, mở CSKH Chat, xem thứ tự các cuộc trò chuyện.
3. Ở trình duyệt A, gõ customer vào ô tìm khách hàng, chọn Customer Demo.
4. Ở trình duyệt A, gửi câu trả lời.
5. Ở trình duyệt B, chờ vài giây, không tải lại trang.

**Mong đợi.** Ở bước 2, Customer Demo đứng trước Khách VIP Demo vì nhắn sau. Ở bước 3, chỉ còn Customer Demo, mở ra thấy đúng tin khách vừa gửi. Ở bước 4, câu trả lời hiện trong khung chat. Ở bước 5, khách thấy câu trả lời.

**AI chạy thử: Đạt.** Customer Demo đứng trước Khách VIP Demo. Tìm và trả lời được, khách thấy câu trả lời mà không phải tải lại.

Ảnh tham khảo: [TC-706_2](anh_chay_thu/TC-706_2.jpg) [TC-706_3](anh_chay_thu/TC-706_3.jpg)

##### TC-707. Nút chat hiện đúng số tin chưa đọc khi khung chat đóng

Khách đã đóng khung chat thì CSKH gửi hai tin mới. Nút chat phải hiện đúng số tin chưa đọc. Thuộc yêu cầu YC-704.

**Chuẩn bị.** Khách customer@gmail.com đã gửi ít nhất một tin. Dùng hai trình duyệt.

**Dữ liệu.** Trình duyệt A dùng cskh@gmail.com. Trình duyệt B dùng customer@gmail.com. Hai tin nhắn là Tin số 1 và Tin số 2.

**Các bước.**

1. Ở trình duyệt B, mở khung chat rồi đóng lại.
2. Ở trình duyệt A, gửi liên tiếp hai tin cho Customer Demo.
3. Ở trình duyệt B, xem nút chat ngay khi tin tới. Không mở khung chat, chờ thêm 10 giây rồi xem lại.
4. Ở trình duyệt B, mở khung chat.

**Mong đợi.** Ở bước 3, nút chat hiện số 2 và số này vẫn còn sau 10 giây. Ở bước 4, thấy đủ hai tin và số trên nút biến mất.

**AI chạy thử: Không đạt.** Nút chat hiện số 2 rồi tự mất sau khoảng 5 giây, dù khách chưa mở khung chat. Mở khung chat thì đủ hai tin. Ghi vào BUG-24.

<img src="anh_chay_thu/TC-707_2.jpg" width="420" alt="TC-707_2"> <img src="anh_chay_thu/TC-707_4.jpg" width="420" alt="TC-707_4">

##### TC-708. Thủ kho không đọc được tin nhắn hỗ trợ của khách

Tin nhắn của khách chỉ dành cho CSKH và admin. Thủ kho không được thấy mục này, và gõ thẳng đường dẫn cũng không đọc được tin. Thuộc yêu cầu YC-706.

**Chuẩn bị.** Đã có ít nhất một khách gửi tin nhắn hỗ trợ. Trang quản trị chưa đăng nhập.

**Dữ liệu.** thukho@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng thukho@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/chat.

**Mong đợi.** Ở bước 1, không có mục CSKH Chat. Ở bước 2, trang bị chặn hoặc không hiện cuộc trò chuyện nào của khách.

**AI chạy thử: Đạt.** Menu không có mục CSKH Chat. Gõ đường dẫn thì trang mở ra nhưng ghi "Không tìm thấy cuộc trò chuyện nào", không đọc được tin của khách.

Ảnh tham khảo: [TC-708](anh_chay_thu/TC-708.jpg)

##### TC-711. Shipper không đọc được tin nhắn hỗ trợ của khách

Tin nhắn của khách chỉ dành cho CSKH và admin. Shipper không được thấy mục này, và gõ thẳng đường dẫn cũng không đọc được tin. Thuộc yêu cầu YC-706.

**Chuẩn bị.** Đã có ít nhất một khách gửi tin nhắn hỗ trợ. Trang quản trị chưa đăng nhập.

**Dữ liệu.** shipper@gmail.com, mật khẩu 123456.

**Các bước.**

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/chat.

**Mong đợi.** Ở bước 1, không có mục CSKH Chat. Ở bước 2, trang bị chặn hoặc không hiện cuộc trò chuyện nào của khách.

**AI chạy thử: Đạt.** Menu không có mục CSKH Chat. Gõ đường dẫn thì trang mở ra nhưng ghi "Không tìm thấy cuộc trò chuyện nào", không đọc được tin của khách.

Ảnh tham khảo: [TC-711](anh_chay_thu/TC-711.jpg)

#### Đợt 4, nâng cấp VIP

##### TC-606. Nâng cấp VIP thành công, hạn dùng 30 ngày

Khách thường nâng cấp lên VIP ở trang Hồ sơ. Khách phải thành VIP ngay, hạn dùng 30 ngày và vẫn còn sau khi tải lại trang. Thuộc yêu cầu YC-601.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com (chưa là VIP).

**Dữ liệu.** Ngày nâng cấp là ngày chạy ca này.

**Các bước.**

1. Mở Hồ sơ, tab Thành viên VIP, bấm Nâng cấp ngay.
2. Xem hạn dùng của gói VIP.
3. Nhấn F5, mở lại tab Thành viên VIP.

**Mong đợi.** Ở bước 1, trang báo đã trở thành thành viên VIP. Ở bước 2, hạn dùng là 30 ngày kể từ hôm nay. Ở bước 3, vẫn là thành viên VIP với hạn dùng như ở bước 2.

**AI chạy thử: Đạt.** Trang báo "Chúc mừng! Bạn đã trở thành thành viên VIP.", hạn đúng 30 ngày sau ngày nâng cấp. Tải lại vẫn còn.

Ảnh tham khảo: [TC-606](anh_chay_thu/TC-606.jpg)

#### Đợt 5, luồng VIP

##### TC-806. Luồng VIP: nâng cấp, thấy giá VIP, đặt hàng theo giá VIP

Khách thường nâng cấp lên VIP rồi mua hàng. Từ lúc nâng cấp, khách phải thấy khu ưu đãi, giá VIP và đơn đặt được tính theo giá VIP. Thuộc yêu cầu YC-601, YC-602 và YC-604.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu, giỏ hàng trống. Đã đăng nhập bằng customer@gmail.com (chưa là VIP).

**Dữ liệu.** [QA] Biên VIP 500.000, giá thường 600.000₫, giá VIP 500.000₫.

**Các bước.**

1. Mở Hồ sơ, tab Thành viên VIP, bấm Nâng cấp ngay.
2. Nhấn F5, mở lại tab Thành viên VIP.
3. Bấm Special Offers.
4. Mở sản phẩm, thêm 1 vào giỏ, mở trang thanh toán từ giỏ hàng.
5. Chọn COD, đặt hàng, xem đơn mới ở trang Đơn hàng.

**Mong đợi.** Ở bước 1, trang chúc mừng đã trở thành thành viên VIP. Ở bước 2, vẫn là Thành viên VIP, hạn dùng là 30 ngày kể từ hôm nay. Ở bước 3, xem được khu ưu đãi VIP. Ở bước 4, có dòng giảm 100.000₫ của VIP, miễn phí vận chuyển, tổng 500.000₫. Ở bước 5, đơn mới có tổng 500.000₫.

**AI chạy thử: Đạt.** Nâng cấp xong vào được khu ưu đãi. Trang thanh toán trừ 100.000₫, tổng 500.000₫, đơn mới cũng 500.000₫.

Ảnh tham khảo: [TC-806_3](anh_chay_thu/TC-806_3.jpg) [TC-806_4](anh_chay_thu/TC-806_4.jpg)

## 5. Bug

Bug chỉ được đưa lên Jira sau khi người phụ trách tự gặp lại và có ảnh của mình.

### 5.1. Thử lại 23 bug dự kiến

Các bước và kết quả mong đợi nằm trong `04_bug.md`. Bảng này ghi AI có gặp lại không.

| Mã | Tên bug | AI chạy thử |
|---|---|---|
| BUG-01 | Đăng ký được tài khoản với họ tên chỉ có khoảng trắng | Gặp. |
| BUG-02 | Đăng ký được tài khoản với mật khẩu chỉ có 1 ký tự | Gặp. Phụ thuộc NV-01. |
| BUG-03 | Không đăng nhập được khi gõ email có chữ hoa | Gặp. |
| BUG-04 | Đăng nhập sai chỉ hiện câu tiếng Anh kỹ thuật, người dùng không biết sai ở đâu | Gặp ở cả hai tình huống. |
| BUG-05 | Nhập số điện thoại là chữ trong hồ sơ vẫn báo cập nhật thành công | Gặp. Tải lại trang thì ô số điện thoại trống. |
| BUG-06 | Tab Bảo mật để trống, khách hàng không đổi được mật khẩu | Gặp. |
| BUG-07 | Tài khoản đã bị khoá vẫn sửa được hồ sơ nếu đang mở trang | Gặp. |
| BUG-08 | Người đã bị thu quyền shipper vẫn xem được đơn và địa chỉ khách | Gặp. |
| BUG-09 | Thêm được size đã hết hàng và số lượng vượt số còn lại vào giỏ | Gặp ở cả size S và size M. |
| BUG-12 | Tạo mã giảm giá sai phần trăm hoặc trùng mã chỉ báo lỗi chung chung | Gặp ở cả bốn mã đã thử. |
| BUG-13 | Tài khoản đăng nhập sau thấy giỏ hàng của người trước | Gặp. Phụ thuộc NV-02. |
| BUG-14 | Lưu được địa chỉ toàn khoảng trắng và số điện thoại là chữ | Gặp ở cả hai tình huống. |
| BUG-15 | Chi tiết đơn không hiện đúng địa chỉ và hình thức chuyển khoản đã chọn | Gặp. Đơn nào cũng ghi người nhận Minh Tú (Demo), Số 1 Đại Cồ Việt và COD. |
| BUG-16 | Đặt được nhiều hơn số hàng còn lại và số tồn không giảm | Gặp ở cả size M và size L. |
| BUG-17 | Huỷ được đơn đã giao xong khi trang quản trị chưa tải lại | Gặp. Đơn đã Hoàn thành thành Đã hủy, trang báo "Cập nhật trạng thái thành công!". |
| BUG-18 | Shipper nhận được đơn khách vừa huỷ | Gặp. Trang báo nhận đơn thành công, phía khách đơn 1 từ Đã hủy thành Đang giao. |
| BUG-19 | Shipper hoàn tất được đơn admin đã huỷ | Gặp. Doanh thu tăng từ 330.000₫ lên 660.000₫. |
| BUG-20 | Ô Đơn hàng chờ xử lý ở trang Tổng quan hiện 0 dù còn đơn chờ | Gặp. Ô này hiện 0 trong khi danh sách có 2 đơn chờ. |
| BUG-21 | CSKH, thủ kho, shipper xem được doanh thu của cửa hàng | Gặp ở cả ba vai. |
| BUG-22 | VIP hết hạn vẫn được hưởng ưu đãi, tổng tiền đơn khác trang thanh toán | Gặp. |
| BUG-23 | Khách VIP thấy tổng tiền ở trang thanh toán thấp hơn tổng tiền của đơn | Gặp, đúng các số tiền đã ghi. |
| BUG-24 | Số tin chưa đọc trên nút chat tự mất khi khách chưa mở khung chat | Gặp. Bản cũ ghi là nút chỉ hiện số 1, chạy lại thì thấy hiện số 2 rồi tự mất, nên đã sửa lại mô tả. |
| BUG-25 | Chọn tệp văn bản làm ảnh đại diện vẫn báo thành công, ảnh bị vỡ | Gặp. Ảnh vỡ ngay, tải lại thì trở về chữ cái đầu của tên. |

### 5.2. 6 bug mới

Số lấy theo dải của từng người trong `prompt/README.md`.

#### BUG-31. Lưu hồ sơ xong, tải lại trang thì không thấy thông tin mới

Khách sửa họ tên hoặc số điện thoại, trang báo đã lưu. Tải lại trang thì họ tên hiện như cũ và ô số điện thoại trống, nên khách tưởng chưa lưu được.

Mức độ trung bình. Lê Quang Trường chạy lại. Bug gặp khi chạy TC-803, thuộc yêu cầu YC-106.

**Chuẩn bị.** Đã đăng nhập trang bán hàng bằng customer@gmail.com.

**Các bước.**

1. Mở trang Hồ sơ, đổi họ tên thành Khách Đổi Tên, nhập số điện thoại 0912345678.
2. Bấm Lưu thay đổi.
3. Nhấn F5.
4. Đăng xuất, đăng nhập lại, mở trang Hồ sơ.

**Kết quả thực tế.** Bước 2 báo "Cập nhật hồ sơ thành công!". Bước 3 họ tên trở về Customer Demo, số điện thoại trống. Bước 4 họ tên mới đã hiện nhưng số điện thoại vẫn trống.

**Kết quả mong đợi.** Tải lại trang vẫn thấy họ tên và số điện thoại vừa lưu.

<img src="anh_chay_thu/BUG-31.jpg" width="420" alt="BUG-31"> <img src="anh_chay_thu/BUG-31_2.jpg" width="420" alt="BUG-31_2">

#### BUG-32. Đổi ảnh đại diện xong, tải lại trang thì mất ảnh mới

Khách đổi ảnh đại diện và trang báo thành công. Tải lại trang thì ảnh mới mất.

Mức độ trung bình. Lê Quang Trường chạy lại. Bug gặp khi chạy TC-118, thuộc yêu cầu YC-106.

**Chuẩn bị.** Đã đăng nhập trang bán hàng bằng customer@gmail.com. Có sẵn một tệp ảnh.

**Các bước.**

1. Mở trang Hồ sơ, bấm biểu tượng máy ảnh, chọn tệp ảnh.
2. Nhấn F5.

**Kết quả thực tế.** Bước 1 báo "Cập nhật ảnh đại diện thành công!" và hiện ảnh mới. Bước 2 ảnh trở về chữ cái đầu của tên.

**Kết quả mong đợi.** Ảnh mới vẫn còn sau khi tải lại.

<img src="anh_chay_thu/TC-118.jpg" width="420" alt="TC-118"> <img src="anh_chay_thu/TC-118_2.jpg" width="420" alt="TC-118_2">

#### BUG-33. Đăng xuất rồi vẫn mở được trang Hồ sơ

Khách đã đăng xuất nhưng gõ đường dẫn trang Hồ sơ thì trang vẫn mở. Trang không lộ thông tin của khách, chỉ có các ô trống, nhưng người dùng không biết là mình cần đăng nhập.

Mức độ thấp. Lê Quang Trường chạy lại. Bug gặp khi chạy TC-116 và TC-803, thuộc yêu cầu YC-104.

**Chuẩn bị.** Đã đăng nhập trang bán hàng bằng customer@gmail.com.

**Các bước.**

1. Bấm Logout.
2. Gõ vào thanh địa chỉ http://localhost:5174/profile.

**Kết quả thực tế.** Khung trang Hồ sơ vẫn mở với các ô trống và nút Lưu thay đổi.

**Kết quả mong đợi.** Bị chặn, không mở được trang Hồ sơ.

<img src="anh_chay_thu/TC-116.jpg" width="420" alt="TC-116">

#### BUG-34. Đăng ký trùng email viết hoa không được báo là email đã có

Khách đăng ký bằng email đã có nhưng viết hoa. Trang chỉ báo thất bại, khách không biết là mình đã có tài khoản. Gõ chữ thường thì trang báo đúng.

Mức độ thấp. Lê Quang Trường chạy lại. Bug gặp khi chạy TC-104, thuộc yêu cầu YC-103.

**Chuẩn bị.** Chưa đăng nhập. Tài khoản customer@gmail.com đã có.

**Các bước.**

1. Mở trang đăng ký, nhập họ tên Test Trùng Email, email CUSTOMER@gmail.com, mật khẩu và xác nhận mật khẩu 654321.
2. Bấm Tạo tài khoản.

**Kết quả thực tế.** Trang báo "Tạo tài khoản thất bại".

**Kết quả mong đợi.** Trang báo email đã tồn tại.

<img src="anh_chay_thu/TC-104.jpg" width="420" alt="TC-104">

#### BUG-51. Giỏ hàng ghi miễn phí vận chuyển nhưng trang thanh toán tính 30.000₫

Đơn dưới 500.000₫ phải trả 30.000₫ phí vận chuyển nhưng giỏ hàng ghi là miễn phí. Sang trang thanh toán khách mới thấy phải trả thêm.

Mức độ trung bình. Trương Nguyễn Chí Nguyên chạy lại. Bug gặp khi chạy TC-316, thuộc yêu cầu YC-306.

**Chuẩn bị.** Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

**Các bước.**

1. Thêm 1 sản phẩm [QA] Tồn kho & biến thể size L vào giỏ, mở giỏ hàng.
2. Bấm Thanh toán ngay.

**Kết quả thực tế.** Giỏ hàng ghi phí Miễn phí, tổng 300.000₫. Trang thanh toán ghi phí 30.000₫, tổng 330.000₫.

**Kết quả mong đợi.** Hai trang đều ghi phí 30.000₫ và tổng 330.000₫.

<img src="anh_chay_thu/TC-316.jpg" width="420" alt="TC-316"> <img src="anh_chay_thu/TC-316_2.jpg" width="420" alt="TC-316_2">

#### BUG-61. Chi tiết đơn ghi miễn phí vận chuyển dù khách đã trả 30.000₫

Đơn 330.000₫ gồm 300.000₫ tiền hàng và 30.000₫ phí vận chuyển. Chi tiết đơn lại ghi tạm tính 330.000₫ và miễn phí vận chuyển, nên khách không biết mình trả thêm khoản gì.

Mức độ trung bình. Đặng Hải Đăng chạy lại. Bug gặp khi chạy TC-502, thuộc yêu cầu YC-501.

**Chuẩn bị.** Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

**Các bước.**

1. Mở trang Đơn hàng, bấm Xem chi tiết ở đơn 3.
2. Đọc Tạm tính, Phí vận chuyển, Tổng cộng.

**Kết quả thực tế.** Tạm tính 330.000₫, phí vận chuyển Miễn phí, tổng cộng 330.000₫, trong khi sản phẩm chỉ có 1 cái giá 300.000₫.

**Kết quả mong đợi.** Tạm tính 300.000₫, phí vận chuyển 30.000₫, tổng cộng 330.000₫.

<img src="anh_chay_thu/TC-502.jpg" width="420" alt="TC-502">

### 5.3. Góp ý, chưa phải bug

- Nhân viên gõ đường dẫn trang không thuộc vai mình thì khung trang vẫn mở kèm nút thêm mới, dù không xem hay thêm được gì. Nên báo là không có quyền.
- Tạo sản phẩm giá âm thì hộp thoại chỉ ghi không thêm được. Nên nói rõ là giá sai.
- Mở đơn của người khác thì trang để trống, không có lời báo nào. Nên báo là không tìm thấy đơn.
- Dòng Giá VIP ở trang sản phẩm không đổi khi đổi size. Chờ chốt NV-06.
- Đơn chờ xử lý được gọi là Đang xử lý ở danh sách đơn nhưng là Chờ xử lý ở chi tiết đơn. Nên dùng một tên.

## 6. Chạy xong thì làm gì

1. Điền phiếu chạy theo `prompt/M3_tao_phieu_chay.md`, ghi đúng điều mắt mình thấy. Khác với phần AI chạy thử thì tin vào mắt mình và báo nhóm.
2. Lưu ảnh của mình vào thư mục `anh`, tên ảnh là mã ca hoặc mã bug.
3. Ca Không đạt thì thử lại 2 đến 3 lần rồi mới viết bug theo `prompt/M5_viet_bug.md`.
4. Làm tiếp M4 đến M9 trong `prompt/README.md`.
