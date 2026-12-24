---
buoc: M1
nguoi_viet: Đặng Hải Đăng
nguoi_ra_soat: Nguyễn Phan Anh
trang_thai: NHAP
---

# Test case của Đặng Hải Đăng

Có 22 ca. Trước khi chạy, mở hệ thống, nạp lại dữ liệu mẫu và xoá sản phẩm còn trong giỏ. Mọi tài khoản mẫu có mật khẩu 123456. Trang bán hàng ở http://localhost:5174, trang quản trị ở http://localhost:5173.

## [TC-501] Khách hàng xem danh sách đơn của mình

Khách mở trang Đơn hàng để xem các đơn của mình. Trang phải hiện đủ đơn, đúng trạng thái và không lẫn đơn của người khác.

Yêu cầu liên quan là YC-501. Ca có ưu tiên cao, thiết kế theo luồng chính.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

### Dữ liệu

Đơn 1, 2, 3, 4 của customer. Đơn 5 của khách VIP.

### Các bước

1. Mở trang Đơn hàng.
2. Đọc mã, ngày đặt, trạng thái và tổng tiền của từng đơn.

### Kết quả mong đợi

Ở bước 1, có đúng bốn đơn 1, 2, 3, 4, không có đơn 5. Ở bước 2, đơn 1 Đang xử lý, đơn 2 Đang giao, đơn 3 Hoàn thành, đơn 4 Đã hủy. Mỗi đơn có ngày đặt và tổng tiền 330.000₫.

## [TC-502] Chi tiết đơn hiện đủ thông tin và các dòng tiền cộng đúng

Khách mở chi tiết một đơn để xem đã mua gì và trả bao nhiêu. Thông tin sản phẩm phải đúng và các khoản tiền cộng lại phải bằng tổng cộng.

Yêu cầu liên quan là YC-501. Ca có ưu tiên cao, thiết kế theo luồng chính.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

### Dữ liệu

Đơn 3 gồm [QA] Tồn kho & biến thể size L, giá 300.000₫, số lượng 1, tổng 330.000₫.

### Các bước

1. Mở trang Đơn hàng, bấm Xem chi tiết ở đơn 3.
2. Đọc tên sản phẩm, size, màu, đơn giá, số lượng.
3. Đọc Tạm tính, Phí vận chuyển, Tổng cộng và cộng lại.

### Kết quả mong đợi

Ở bước 2, đúng sản phẩm, size L, đơn giá 300.000₫, số lượng 1. Ở bước 3, tạm tính 300.000₫, phí vận chuyển 30.000₫, tổng cộng 330.000₫.

## [TC-503] Không xem được đơn hàng khi chưa đăng nhập

Đơn hàng có thông tin riêng của khách. Người chưa đăng nhập không được xem, kể cả khi gõ thẳng đường dẫn.

Yêu cầu liên quan là YC-502. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Chưa đăng nhập trang bán hàng.

### Dữ liệu

Đường dẫn trang đơn hàng là http://localhost:5174/orders.

### Các bước

1. Gõ đường dẫn trên vào thanh địa chỉ.

### Kết quả mong đợi

Chuyển tới trang đăng nhập, không thấy đơn nào.

## [TC-504] Không có nút huỷ ở đơn đang giao, đã hoàn thành, đã huỷ

Khách chỉ được huỷ đơn đang xử lý. Với đơn đang giao, đã hoàn thành hoặc đã huỷ thì trang không được hiện nút huỷ.

Yêu cầu liên quan là YC-503. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

### Dữ liệu

Đơn 2 Đang giao, đơn 3 Hoàn thành, đơn 4 Đã hủy.

### Các bước

1. Mở trang Đơn hàng, xem các nút ở đơn 2, 3, 4.
2. Lần lượt mở chi tiết ba đơn này.

### Kết quả mong đợi

Ở bước 1 và 2, không đơn nào có nút Hủy đơn hàng.

## [TC-505] Admin xem đơn của mọi khách và tìm đơn

Admin cần tìm nhanh một đơn trong danh sách. Ca này tìm theo mã đơn và theo tên khách, gõ cả chữ thường lẫn chữ hoa.

Yêu cầu liên quan là YC-504. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Dữ liệu

Từ khoá 3, customer demo, CUSTOMER DEMO.

### Các bước

1. Mở Đơn hàng.
2. Gõ 3 vào ô tìm kiếm.
3. Xoá từ khoá, gõ customer demo.
4. Xoá từ khoá, gõ CUSTOMER DEMO.

### Kết quả mong đợi

Ở bước 1, có đủ năm đơn, gồm đơn của Customer Demo và Khách VIP Demo. Ở bước 2, chỉ còn đơn 3. Ở bước 3 và 4, đều ra đúng bốn đơn 1, 2, 3, 4.

## [TC-506] Admin chuyển đơn sang đang giao rồi hoàn thành

Admin xử lý một đơn từ lúc chờ đến lúc giao xong. Mỗi trạng thái chỉ được hiện nút của bước kế tiếp, đơn đã hoàn thành thì không còn nút nào.

Yêu cầu liên quan là YC-505. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Dữ liệu

Đơn 1 đang chờ xử lý.

### Các bước

1. Mở Đơn hàng, bấm Chi tiết ở đơn 1, xem các nút.
2. Bấm Xác nhận & Giao hàng, sau đó tải lại trang.
3. Mở lại Chi tiết đơn 1, xem các nút, bấm Giao hàng thành công, sau đó tải lại trang.
4. Mở lại Chi tiết đơn 1.

### Kết quả mong đợi

Ở bước 1, chỉ có hai nút Xác nhận & Giao hàng và Hủy đơn, không có nút hoàn thành. Ở bước 2, trang báo "Cập nhật trạng thái thành công!", đơn 1 là Đang giao. Ở bước 3, có hai nút Giao hàng thành công và Hủy đơn. Bấm xong đơn 1 là Hoàn thành. Ở bước 4, không còn nút đổi trạng thái nào.

## [TC-507] Không huỷ được đơn đã hoàn thành từ trang mở từ trước

Admin đang mở một đơn thì shipper báo đã giao xong. Nếu admin bấm huỷ trên trang chưa tải lại, hệ thống phải từ chối vì đơn đã hoàn thành.

Yêu cầu liên quan là YC-505. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt trên trang quản trị.

### Dữ liệu

Đơn 2 đang giao. Trình duyệt A dùng dang@gmail.com. Trình duyệt B dùng shipper@gmail.com.

### Các bước

1. Ở trình duyệt A, mở Đơn hàng, bấm Chi tiết ở đơn 2 và để nguyên.
2. Ở trình duyệt B, mở Shipper Portal, tab Đang đi giao, bấm Đã giao thành công ở đơn 2.
3. Ở trình duyệt A, không tải lại trang, bấm Hủy đơn.
4. Ở trình duyệt A, tải lại trang, xem đơn 2.

### Kết quả mong đợi

Ở bước 2, trang báo giao hàng thành công. Ở bước 3, bị từ chối, trang không báo cập nhật thành công. Ở bước 4, đơn 2 vẫn là Hoàn thành.

## [TC-508] Hai shipper cùng bấm nhận một đơn thì chỉ một người nhận được

Hai shipper cùng thấy một đơn và cùng bấm nhận. Chỉ người bấm trước nhận được, người sau phải được báo là đơn đã có người nhận.

Yêu cầu liên quan là YC-506. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt trên trang quản trị.

### Dữ liệu

Đơn 1. Trình duyệt A dùng shipper@gmail.com. Trình duyệt B dùng shipper2@gmail.com.

### Các bước

1. Ở cả hai trình duyệt, mở Shipper Portal, tab Đơn hàng chờ nhận.
2. Ở trình duyệt A, bấm Nhận giao đơn này ở đơn 1.
3. Ở trình duyệt B, không tải lại trang, bấm Nhận giao đơn này ở đơn 1.
4. Ở cả hai trình duyệt, tải lại trang, mở tab Đang đi giao.

### Kết quả mong đợi

Ở bước 1, cả hai đều thấy đơn 1 và đơn 5, kèm người nhận, địa chỉ, tổng tiền. Ở bước 2, trang báo nhận đơn thành công. Ở bước 3, trang báo "Đơn hàng này đã có shipper khác nhận giao từ trước". Ở bước 4, chỉ trình duyệt A có đơn 1.

## [TC-509] Shipper không nhận được đơn khách vừa huỷ

Khách huỷ đơn trong lúc shipper vẫn đang mở danh sách cũ. Shipper bấm nhận thì phải bị từ chối vì đơn đã huỷ.

Yêu cầu liên quan là YC-506. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

### Dữ liệu

Đơn 1. Trình duyệt A dùng shipper@gmail.com ở trang quản trị. Trình duyệt B dùng customer@gmail.com ở trang bán hàng.

### Các bước

1. Ở trình duyệt A, mở Shipper Portal, tab Đơn hàng chờ nhận và để nguyên.
2. Ở trình duyệt B, mở Đơn hàng, huỷ đơn 1.
3. Ở trình duyệt A, không tải lại trang, bấm Nhận giao đơn này ở đơn 1.
4. Ở trình duyệt B, tải lại trang, xem đơn 1.

### Kết quả mong đợi

Ở bước 2, đơn 1 là Đã hủy. Ở bước 3, bị từ chối, trang không báo nhận đơn thành công. Ở bước 4, đơn 1 vẫn là Đã hủy.

## [TC-510] Shipper không hoàn tất được đơn admin vừa huỷ

Admin huỷ một đơn đang giao trong lúc shipper chưa tải lại trang. Shipper bấm đã giao thì phải bị từ chối và đơn vẫn là đã huỷ.

Yêu cầu liên quan là YC-505 và YC-507. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt trên trang quản trị.

### Dữ liệu

Đơn 2 đang giao. Trình duyệt A dùng shipper@gmail.com. Trình duyệt B dùng dang@gmail.com.

### Các bước

1. Ở trình duyệt A, mở Shipper Portal, tab Đang đi giao và để nguyên.
2. Ở trình duyệt B, mở Đơn hàng, bấm Chi tiết ở đơn 2, bấm Hủy đơn.
3. Ở trình duyệt A, không tải lại trang, bấm Đã giao thành công ở đơn 2.
4. Ở trình duyệt B, tải lại trang, xem đơn 2.

### Kết quả mong đợi

Ở bước 2, trang báo cập nhật thành công, đơn 2 là Đã hủy. Ở bước 3, bị từ chối, trang không báo giao hàng thành công. Ở bước 4, đơn 2 vẫn là Đã hủy.

## [TC-511] Số liệu trang Tổng quan khớp với danh sách đơn

Admin nhìn trang Tổng quan để nắm tình hình trong ngày. Các con số ở đây phải khớp với danh sách đơn hàng.

Yêu cầu liên quan là YC-508. Ca có ưu tiên trung bình, thiết kế theo luồng chính.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Dữ liệu

Năm đơn mẫu gồm 2 đơn chờ xử lý, 1 đang giao, 1 hoàn thành 330.000₫, 1 đã huỷ.

### Các bước

1. Mở Đơn hàng, đếm số đơn theo từng trạng thái.
2. Mở Tổng quan, chờ tải xong, đọc các ô số liệu.

### Kết quả mong đợi

Ở bước 2, Đơn hàng là 5, Đơn hàng chờ xử lý là 2, Đơn hàng thành công là 1, Doanh thu là 330.000₫. Có biểu đồ doanh thu 7 ngày.

## [TC-512] CSKH không thấy doanh thu

Doanh thu chỉ dành cho admin. Trang Tổng quan của CSKH không được có số doanh thu.

Yêu cầu liên quan là YC-509. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

cskh@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Mở Tổng quan, chờ tải xong.

### Kết quả mong đợi

Ở bước 2, trang Tổng quan mở được nhưng không có ô Doanh thu và không có biểu đồ doanh thu.

## [TC-513] Không xem được đơn hàng của người khác

Đơn hàng có thông tin riêng của khách. Khách khác không được xem, kể cả khi gõ thẳng đường dẫn.

Yêu cầu liên quan là YC-502. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

### Dữ liệu

Đơn 5 thuộc khách VIP. Đường dẫn là http://localhost:5174/orders/5.

### Các bước

1. Gõ đường dẫn trên vào thanh địa chỉ.

### Kết quả mong đợi

Không thấy sản phẩm, trạng thái và tổng tiền của đơn 5.

## [TC-514] CSKH và thủ kho xem được đơn của mọi khách

CSKH và thủ kho cũng xử lý đơn nên phải thấy đơn của mọi khách, giống admin.

Yêu cầu liên quan là YC-504. Ca có ưu tiên trung bình, thiết kế theo phân quyền.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Trang quản trị chưa đăng nhập.

### Dữ liệu

cskh@gmail.com và thukho@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com, mở Đơn hàng.
2. Đăng xuất, đăng nhập bằng thukho@gmail.com, mở Đơn hàng.

### Kết quả mong đợi

Ở cả hai bước, có đủ năm đơn, gồm đơn của Customer Demo và Khách VIP Demo.

## [TC-515] Admin huỷ đơn đang chờ xử lý

Admin huỷ một đơn chưa giao. Đơn phải chuyển sang đã huỷ và không còn đổi trạng thái được nữa.

Yêu cầu liên quan là YC-505. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

### Dữ liệu

Đơn 5 đang chờ xử lý.

### Các bước

1. Mở Đơn hàng, bấm Chi tiết ở đơn 5.
2. Bấm Hủy đơn, sau đó tải lại trang.
3. Mở lại Chi tiết đơn 5.

### Kết quả mong đợi

Ở bước 2, trang báo "Cập nhật trạng thái thành công!", đơn 5 là Đã hủy. Ở bước 3, không còn nút đổi trạng thái nào.

## [TC-516] Thủ kho không thấy doanh thu

Doanh thu chỉ dành cho admin. Trang Tổng quan của thủ kho không được có số doanh thu.

Yêu cầu liên quan là YC-509. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

thukho@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Mở Tổng quan, chờ tải xong.

### Kết quả mong đợi

Ở bước 2, trang Tổng quan mở được nhưng không có ô Doanh thu và không có biểu đồ doanh thu.

## [TC-517] Shipper không thấy doanh thu

Doanh thu chỉ dành cho admin. Trang Tổng quan của shipper không được có số doanh thu.

Yêu cầu liên quan là YC-509. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

shipper@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Mở Tổng quan, chờ tải xong.

### Kết quả mong đợi

Ở bước 2, trang Tổng quan mở được nhưng không có ô Doanh thu và không có biểu đồ doanh thu.

## [TC-518] CSKH chuyển được trạng thái đơn

CSKH cũng được xử lý đơn hàng giống admin. Ca này chuyển một đơn từ chờ xử lý sang đang giao rồi hoàn thành.

Yêu cầu liên quan là YC-505. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Trang quản trị chưa đăng nhập.

### Dữ liệu

cskh@gmail.com, mật khẩu 123456. Đơn 1 đang chờ xử lý.

### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com, mở Đơn hàng, bấm Chi tiết ở đơn 1.
2. Bấm Xác nhận & Giao hàng, sau đó tải lại trang.
3. Mở lại Chi tiết đơn 1, bấm Giao hàng thành công, sau đó tải lại trang.

### Kết quả mong đợi

Ở bước 1, có hai nút Xác nhận & Giao hàng và Hủy đơn. Ở bước 2, trang báo "Cập nhật trạng thái thành công!", đơn 1 là Đang giao. Ở bước 3, trang báo cập nhật thành công, đơn 1 là Hoàn thành.

## [TC-519] Thủ kho chuyển được trạng thái đơn

Thủ kho cũng được xử lý đơn hàng giống admin. Ca này chuyển một đơn từ chờ xử lý sang đang giao rồi hoàn thành.

Yêu cầu liên quan là YC-505. Ca có ưu tiên cao, thiết kế theo phân quyền.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Trang quản trị chưa đăng nhập.

### Dữ liệu

thukho@gmail.com, mật khẩu 123456. Đơn 5 đang chờ xử lý.

### Các bước

1. Đăng nhập trang quản trị bằng thukho@gmail.com, mở Đơn hàng, bấm Chi tiết ở đơn 5.
2. Bấm Xác nhận & Giao hàng, sau đó tải lại trang.
3. Mở lại Chi tiết đơn 5, bấm Giao hàng thành công, sau đó tải lại trang.

### Kết quả mong đợi

Ở bước 1, có hai nút Xác nhận & Giao hàng và Hủy đơn. Ở bước 2, trang báo "Cập nhật trạng thái thành công!", đơn 5 là Đang giao. Ở bước 3, trang báo cập nhật thành công, đơn 5 là Hoàn thành.

## [TC-520] Shipper không xem được trang quản lý đơn hàng

Shipper chỉ làm việc trong cổng shipper. Shipper không được thấy mục Đơn hàng trên menu, và gõ thẳng đường dẫn cũng không xem được đơn nào.

Yêu cầu liên quan là YC-504. Ca có ưu tiên trung bình, thiết kế theo phân quyền.

### Chuẩn bị

Trang quản trị chưa đăng nhập.

### Dữ liệu

shipper@gmail.com, mật khẩu 123456.

### Các bước

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/orders, chờ tải xong.

### Kết quả mong đợi

Ở bước 1, không có mục Đơn hàng. Ở bước 2, không thấy đơn nào.

## [TC-801] Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá

Đây là luồng mua hàng trọn vẹn. Khách đặt hàng, shipper nhận và giao, đơn hoàn thành rồi khách viết đánh giá. Sau mỗi bước, trạng thái đơn phải khớp ở cả phía khách và phía quản trị.

Yêu cầu liên quan là YC-307, YC-308, YC-506, YC-507 và YC-701. Ca có ưu tiên cao, thiết kế theo luồng hệ thống.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu, giỏ hàng trống. Dùng hai trình duyệt.

### Dữ liệu

[QA] Tồn kho & biến thể size L, số lượng 1, giá 300.000₫. Khách customer@gmail.com ở trang bán hàng. Admin dang@gmail.com và shipper@gmail.com ở trang quản trị. Đánh giá 4 sao, nhận xét Vải tốt, đúng mô tả.

### Các bước

1. Khách thêm sản phẩm vào giỏ, mở trang thanh toán, chọn COD, bấm Xác nhận Đặt hàng. Ghi lại mã đơn mới.
2. Admin mở Đơn hàng, tìm mã đơn mới. Sau đó đăng xuất.
3. Shipper mở Shipper Portal, tab Đơn hàng chờ nhận, bấm Nhận giao đơn này ở đơn mới.
4. Khách tải lại trang Đơn hàng.
5. Shipper mở tab Đang đi giao, bấm Đã giao thành công.
6. Khách tải lại trang Đơn hàng, mở chi tiết đơn, bấm Viết đánh giá, nhập dữ liệu, gửi.
7. Khách đăng xuất, mở trang sản phẩm vừa mua.

### Kết quả mong đợi

Ở bước 1, trang báo đặt hàng thành công, giỏ trống, đơn mới Đang xử lý, tổng 330.000₫. Ở bước 2, admin thấy đơn mới đang chờ xử lý, tổng 330.000₫. Ở bước 3, trang báo nhận đơn thành công, đơn chuyển sang tab Đang đi giao. Ở bước 4, đơn là Đang giao.

Ở bước 5, trang báo giao hàng thành công, đơn rời tab Đang đi giao. Ở bước 6, đơn là Hoàn thành, gửi đánh giá thành công. Ở bước 7, trang sản phẩm hiện đánh giá 4 sao, tên Customer Demo và nhận xét vừa gửi.

## [TC-802] Luồng huỷ đơn: khách huỷ, shipper và admin đều thấy

Khách đổi ý và huỷ đơn đang xử lý. Việc huỷ phải hiện đúng ở trang của khách, trang quản trị và cổng shipper, và không làm thay đổi doanh thu.

Yêu cầu liên quan là YC-503, YC-506 và YC-508. Ca có ưu tiên cao, thiết kế theo luồng hệ thống.

### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

### Dữ liệu

Đơn 1 đang xử lý. Khách customer@gmail.com ở trang bán hàng. Admin dang@gmail.com và shipper@gmail.com ở trang quản trị.

### Các bước

1. Admin mở Tổng quan, ghi lại doanh thu.
2. Khách mở Đơn hàng, bấm Hủy đơn hàng ở đơn 1, đọc câu hỏi, bấm Xác nhận hủy.
3. Khách mở Hồ sơ, chọn Đơn hàng của tôi.
4. Admin mở Đơn hàng xem đơn 1, rồi mở lại Tổng quan. Sau đó đăng xuất.
5. Shipper mở Shipper Portal, tab Đơn hàng chờ nhận.

### Kết quả mong đợi

Ở bước 2, trang hỏi xác nhận trước khi huỷ. Xác nhận xong báo "Đơn hàng đã được hủy", đơn 1 là Đã hủy và không còn nút huỷ. Ở bước 3, đơn 1 cũng là Đã hủy. Ở bước 4, đơn 1 là Đã hủy, doanh thu không đổi so với bước 1. Ở bước 5, không có đơn 1.

