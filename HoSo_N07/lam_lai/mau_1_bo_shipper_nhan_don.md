# Bộ mẫu: Shipper nhận đơn giao

Đây là một bộ đầy đủ cho một chức năng, đi từ user story, use case, yêu cầu tới ca kiểm tra và bug. Yêu cầu, ca và bug lấy nguyên từ bộ 121 ca của nhóm. Đoạn mô tả user story và cả use case là phần viết mới.

US-503 nói shipper muốn gì. UC-503 kể shipper làm từng bước ra sao. YC-506 nêu điều hệ thống phải đảm bảo. TC-508 và TC-509 kiểm lại hai ngoại lệ của use case. BUG-18 là lỗi gặp khi chạy TC-509.

## 1. User Story

### US-503. Là shipper, tôi muốn nhận và hoàn tất đơn giao

Shipper tự chọn đơn đang chờ để đi giao, sau đó báo lại khi đã giao xong. Mỗi đơn chỉ có một người giao, nên hai shipper không được cùng nhận một đơn.

## 2. Use Case

### UC-503. Shipper nhận đơn giao

Người thực hiện là shipper. Use case này thuộc US-503.

**Mục đích.** Shipper nhận một đơn đang chờ và trở thành người giao đơn đó.

**Điều kiện trước.** Shipper đã đăng nhập trang quản trị. Có ít nhất một đơn đang chờ và chưa có shipper nào nhận.

**Luồng chính**

1. Shipper mở Shipper Portal, chọn tab Đơn hàng chờ nhận.
2. Trang hiện các đơn đang chờ, kèm người nhận, địa chỉ và tổng tiền.
3. Shipper bấm Nhận giao đơn này ở đơn muốn giao.
4. Trang báo nhận đơn thành công.
5. Đơn chuyển sang tab Đang đi giao của shipper. Khách thấy đơn là Đang giao.

**Ngoại lệ 1, đơn đã có người nhận.** Ở bước 3, một shipper khác đã nhận đơn trước. Trang báo "Đơn hàng này đã có shipper khác nhận giao từ trước". Đơn vẫn thuộc về người nhận trước.

**Ngoại lệ 2, đơn đã bị huỷ.** Ở bước 3, khách đã huỷ đơn trong lúc shipper chưa tải lại trang. Trang từ chối và đơn vẫn là Đã hủy.

**Kết quả sau cùng.** Đơn là Đang giao và chỉ một shipper giữ đơn. Nếu gặp ngoại lệ thì trạng thái đơn không đổi.

## 3. Yêu cầu

### YC-506. Shipper nhận đơn đang chờ

Shipper thấy các đơn chờ nhận kèm người nhận, địa chỉ, tổng tiền. Mỗi đơn chỉ một shipper nhận được. Đơn đã huỷ thì không nhận được.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-508](https://nhom6dacntt.atlassian.net/browse/N7-39) Hai shipper cùng bấm nhận một đơn thì chỉ một người nhận được
- [TC-509](https://nhom6dacntt.atlassian.net/browse/N7-40) Shipper không nhận được đơn khách vừa huỷ
- [TC-801](https://nhom6dacntt.atlassian.net/browse/N7-41) Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá
- [TC-802](https://nhom6dacntt.atlassian.net/browse/N7-20) Luồng huỷ đơn: khách huỷ, shipper và admin đều thấy

## 4. Ca kiểm tra

Luồng chính của use case được kiểm trong TC-801, là luồng mua hàng trọn vẹn. TC-802 kiểm đơn khách huỷ không còn hiện ở danh sách chờ nhận. Dưới đây là hai ca kiểm hai ngoại lệ.

### [TC-508] Hai shipper cùng bấm nhận một đơn thì chỉ một người nhận được

Hai shipper cùng thấy một đơn và cùng bấm nhận. Chỉ người bấm trước nhận được, người sau phải được báo là đơn đã có người nhận.

Yêu cầu liên quan là YC-506. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt trên trang quản trị.

#### Dữ liệu

Đơn 1. Trình duyệt A dùng shipper@gmail.com. Trình duyệt B dùng shipper2@gmail.com.

#### Các bước

1. Ở cả hai trình duyệt, mở Shipper Portal, tab Đơn hàng chờ nhận.
2. Ở trình duyệt A, bấm Nhận giao đơn này ở đơn 1.
3. Ở trình duyệt B, không tải lại trang, bấm Nhận giao đơn này ở đơn 1.
4. Ở cả hai trình duyệt, tải lại trang, mở tab Đang đi giao.

#### Kết quả mong đợi

Ở bước 1, cả hai đều thấy đơn 1 và đơn 5, kèm người nhận, địa chỉ, tổng tiền. Ở bước 2, trang báo nhận đơn thành công. Ở bước 3, trang báo "Đơn hàng này đã có shipper khác nhận giao từ trước". Ở bước 4, chỉ trình duyệt A có đơn 1.

### [TC-509] Shipper không nhận được đơn khách vừa huỷ

Khách huỷ đơn trong lúc shipper vẫn đang mở danh sách cũ. Shipper bấm nhận thì phải bị từ chối vì đơn đã huỷ.

Yêu cầu liên quan là YC-506. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

#### Dữ liệu

Đơn 1. Trình duyệt A dùng shipper@gmail.com ở trang quản trị. Trình duyệt B dùng customer@gmail.com ở trang bán hàng.

#### Các bước

1. Ở trình duyệt A, mở Shipper Portal, tab Đơn hàng chờ nhận và để nguyên.
2. Ở trình duyệt B, mở Đơn hàng, huỷ đơn 1.
3. Ở trình duyệt A, không tải lại trang, bấm Nhận giao đơn này ở đơn 1.
4. Ở trình duyệt B, tải lại trang, xem đơn 1.

#### Kết quả mong đợi

Ở bước 2, đơn 1 là Đã hủy. Ở bước 3, bị từ chối, trang không báo nhận đơn thành công. Ở bước 4, đơn 1 vẫn là Đã hủy.

## 5. Bug

### [BUG-18] Shipper nhận được đơn khách vừa huỷ

Khách đã huỷ đơn nhưng shipper vẫn nhận được từ danh sách mở từ trước. Shipper sẽ đi giao một đơn mà khách không còn muốn nhận.

Mức độ cao. Bug được tìm thấy khi chạy TC-509, thuộc yêu cầu YC-506.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

#### Các bước

1. Ở trình duyệt A, shipper mở tab Đơn hàng chờ nhận và để nguyên.
2. Ở trình duyệt B, khách customer@gmail.com huỷ đơn 1.
3. Ở trình duyệt A, không tải lại trang, bấm Nhận giao đơn này ở đơn 1.
4. Ở trình duyệt B, tải lại trang Đơn hàng.

#### Kết quả thực tế

Trang báo nhận đơn thành công. Phía khách, đơn 1 từ Đã hủy thành Đang giao.

#### Kết quả mong đợi

Bị từ chối, đơn 1 vẫn là Đã hủy.
