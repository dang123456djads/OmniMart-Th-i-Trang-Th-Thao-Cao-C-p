---
buoc: B2a
cum: C5
nguoi_viet: Đặng Hải Đăng
trang_thai: NHAP
nguoi_ra_soat:
---

# Ghi chép phiên P-C5-2

Ngày: 19/12/2026
Giờ bắt đầu: 17:43:12
Giờ kết thúc: 17:58:33
Commit hệ thống: 66e748a (mã sản phẩm OmniMart_BTL-main không đổi kể từ 5ef5280)

Dữ liệu đầu phiên: chạy lại seed_qa.sql trong SQL Editor của Supabase lúc 17:43:05. Bản chạy bỏ các dòng chú thích và truy vấn kiểm tra ở mục 8, thay bằng một truy vấn xem năm đơn. Kết quả đúng hiến chương: đơn 1 và đơn 5 pending chưa có shipper, đơn 2 shipped và đơn 3 completed gắn shipper@gmail.com, đơn 4 cancelled chưa có shipper.

Cách chạy: WebAdmin lưu token trong localStorage nên hai tab cùng địa chỉ dùng chung một phiên đăng nhập. Thay cho cửa sổ ẩn danh, phiên dùng http://localhost:5173 cho shipper và http://[::1]:5173 cho tài khoản thứ hai (shipper2, rồi admin, cskh). WebClient mở ở http://localhost:5174 bằng customer. Các lệnh API chạy bằng Invoke-RestMethod trong PowerShell theo quyết định Q13 ở DOC-00. Token không chép vào tệp này. Hai dòng ở ý 8 ghi khoảng giờ vì không ghi giờ riêng từng thao tác, giờ 17:43:52 và 17:44:40 lấy theo updated_at của đơn trên server.
| Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh (tên tệp trong HoSo_N07/bang_chung/) |
|---|---|---|---|---|
| 17:43:30 | Ý 1. Đăng nhập shipper, mở /admin/shipper, tab "Đơn hàng chờ nhận". | Có hai đơn: #1 (Customer Demo, 0900000005, 12 Nguyễn Trãi, Thanh Xuân, Hà Nội, 330,000₫, COD) và #5 (Khách VIP Demo, 0900000006, 1 Lê Duẩn, Quận 1, TP. Hồ Chí Minh, 300,000₫, COD). Đơn 4 không hiện. Góc trên ghi "2 đơn khả dụng". | – | – |
| 17:43:39 | Ý 2. Mở tab "Đang đi giao". | Chỉ có đơn #2 với nút "Đã giao thành công". Không có đơn 3. Góc trên đổi thành "1 đơn khả dụng". | Dòng "đơn khả dụng" đổi theo tab đang mở, không rõ nó đếm gì. | – |
| 17:43:52 | Ý 3. Shipper bấm "Nhận giao đơn này" ở đơn 1. | Hiện "Bạn đã nhận giao đơn hàng thành công! Hãy chuẩn bị đi giao.". Đơn 1 rời tab chờ nhận, tab này còn đơn 5. | – | – |
| 17:44:18 | Ý 3. Đăng nhập dang ở tab thứ hai, mở /admin/orders. | Đơn 1 ghi "Đang giao" và nằm cuối danh sách (#2, #3, #4, #5, #1). | Thứ tự danh sách đổi sau khi đơn được cập nhật. | – |
| 17:44:34 | Ý 4. Đăng nhập shipper2 ở tab thứ hai, mở tab chờ nhận. | Chỉ có đơn 5, đơn 1 không còn. | – | – |
| 17:44:40 | Ý 4 (H-07). Cả hai trang đang hiện đơn 5, bấm "Nhận giao đơn này" ở trang shipper rồi trang shipper2, cách nhau dưới một giây. | Trang shipper2 hiện "Bạn đã nhận giao đơn hàng thành công! Hãy chuẩn bị đi giao.". Trang shipper hiện "Đơn hàng này đã có shipper khác nhận giao từ trước" nhưng đơn 5 và nút nhận vẫn nằm trên trang. Kiểm qua API admin lúc 17:45:04: đơn 5 shipped, chỉ gắn shipper2. | Chỉ thử một lần nên chưa kết luận được H-07. Sau khi báo lỗi, trang không tải lại danh sách. | P-C5-2_01.png (trang shipper2 sau khi nhận) |
| 17:45:18 | Ý 5. Shipper vào tab đang giao (có #2 và #1), bấm "Đã giao thành công" ở đơn 1. | Hiện "Tuyệt vời! Đã cập nhật giao hàng thành công.". Tab đang giao còn đơn 2. | – | – |
| 17:45:36 | Ý 5. Xem đơn 1 ở customer (/orders trên WebClient) và ở admin. | Customer thấy đơn 1 "Hoàn thành", thứ tự #2, #3, #4, #1. Admin (API lúc 17:45:36, giao diện /admin/orders lúc mở trước 17:46:42) thấy đơn 1 completed, thanh toán completed. | Ở P-C5-1, /orders xếp #1 đầu tiên. Nay đơn vừa cập nhật lại xuống cuối, nên danh sách có thể không xếp "mới nhất trước". | – |
| 17:45:49 | Ý 6. Shipper2 xem tab đang giao, rồi gọi API hoàn tất đơn 2. | Giao diện chỉ có đơn 5, không có cách bấm hoàn tất đơn 2. API trả 403, "Bạn không có quyền xử lý đơn hàng này". | – | – |
| 17:45:56 | Ý 7 (H-09). Admin gọi API đổi đơn 3 (completed) về pending. | Trả "Cập nhật trạng thái đơn hàng thành công!". Đơn 3 thành pending nhưng vẫn gắn shipper cũ và payment_status vẫn completed. | Backend cho lùi trạng thái từ completed về pending. | – |
| 17:46:14 | Ý 7. Tải lại trang shipper và trang shipper2. | Shipper: tab chờ nhận 0 đơn, tab đang giao chỉ có đơn 2. Shipper2: tab chờ nhận 0 đơn. Đơn 3 không hiện ở tab nào của hai shipper. | Đơn pending vẫn gắn shipper thì không shipper nào thấy để nhận hay giao. | – |
| 17:46:42 | Ý 8. Chuyển tab thứ hai sang dang, mở chi tiết đơn 2 (Đang giao) ở /admin/orders. | Có hai nút "Giao hàng thành công" và "Hủy đơn". Bấm "Hủy đơn": hộp alert "Cập nhật trạng thái thành công!" (trình duyệt chặn hộp thoại, đọc lại trong console), trạng thái đổi thành "ĐÃ HỦY". | – | P-C5-2_02.png |
| 17:46:42 đến 17:47:15 | Ý 8. Xem trang shipper cũ (chưa tải lại) và mở tab mới tải lại /admin/shipper. | Trang cũ vẫn hiện đơn 2 với nút "Đã giao thành công". Tab tải lại: tab đang giao 0 đơn, ghi "Bạn chưa nhận giao đơn hàng nào". | – | – |
| trước 17:47:15 | Ý 8. Trên trang cũ, bấm "Đã giao thành công" ở đơn 2. | Hiện "Tuyệt vời! Đã cập nhật giao hàng thành công.". API admin lúc 17:47:15: đơn 2 completed, thanh toán completed. | Đơn đã hủy vẫn được shipper hoàn tất. | P-C5-2_03.png |
| 17:47:36 | Ý 9 (H-08). Shipper gọi API nhận đơn 9999. | Mã 442, "Đơn hàng không tồn tại". | Mã 442 không phải mã HTTP chuẩn, đơn không tồn tại thường trả 404. | – |
| 17:47:41 | Ý 9 (H-05). Shipper gọi API nhận đơn 4 (cancelled). | Trả "Nhận giao đơn hàng thành công!". Đơn 4 thành shipped, payment_status vẫn cancelled. | Đơn đã hủy vẫn nhận được và quay lại trạng thái đang giao. | – |
| 17:48:05 | Ý 10. Đăng nhập cskh ở tab thứ hai. | Menu có Tổng quan, Đơn hàng, CSKH Chat. Dashboard: Doanh thu 660,000₫, Đơn hàng 5, "Đơn hàng chờ xử lý" 0, "Đơn hàng thành công" 2. | Ô chờ xử lý ghi 0 trong khi đơn 3 đang pending. Doanh thu gồm cả đơn 2 vốn đã bị hủy. | – |
| 17:48:22 | Ý 10. Cskh gõ thẳng /admin/shipper. | Trang "Cổng thông tin Shipper" vẫn mở, hiện "Không thể tải danh sách đơn hàng. Vui lòng thử lại.", console ghi 403. Phần thân trang vẫn ghi "Không có đơn hàng nào chờ giao. Tất cả đơn hàng hiện đã được các shipper khác đảm nhận.". | Backend chặn đúng, nhưng giao diện không chặn đường dẫn và hiện thêm thông báo trống dễ gây hiểu nhầm. | P-C5-2_04.png |
| 17:48:41 | Ý 10. Cskh bấm tab "Đang đi giao". | Lại hiện "Không thể tải danh sách đơn hàng. Vui lòng thử lại." và "Bạn chưa nhận giao đơn hàng nào". | – | – |
| 17:49:24 | Ý 11. Đăng nhập dang, bấm "Shipper Portal" trong menu. | Admin vào được, nhưng cả tab chờ nhận và tab đang giao đều trống, vì không còn đơn pending nào chưa có shipper. Không thử nhận được trên giao diện. | – | – |
| 17:49:47 | Ý 11. Admin gọi API nhận đơn 3 (pending, đã gắn shipper). | Mã 400, "Đơn hàng này đã có shipper khác nhận giao từ trước". | – | – |
| 17:50:08 | Ý 11. Admin gọi API hoàn tất đơn 5 (đang giao, của shipper2). | Trả "Đơn hàng đã được đánh dấu giao thành công!", đơn 5 completed, vẫn gắn shipper2. | Admin hoàn tất được đơn của shipper khác. Chưa rõ đây là quyền cố ý hay không. | – |
| 17:50:35 | Quan sát thêm. Customer tải lại /orders. | Thứ tự #1, #3, #2, #4. Đơn 3 "Đang xử lý" và có nút "Hủy đơn hàng". Đơn 2 "Hoàn thành". Đơn 4 "Đang giao". | Khách thấy đơn đã hủy (đơn 4) thành đang giao. Đơn 3 đã thanh toán xong vẫn có nút hủy. | P-C5-2_05.png |
| 17:51:05 | Quan sát thêm. Customer mở /orders/4. | Trạng thái "Đang giao". Thông tin nhận hàng ghi "Minh Tú (Demo)", "Số 1 Đại Cồ Việt, Hai Bà Trưng, Hà Nội", "090 123 4567". Phương thức "Thanh toán khi nhận hàng (COD)". | Seed ghi đơn 4 giao tới 12 Nguyễn Trãi và trả bằng banking. Mã trang có ghi cứng các dòng này (OrderDetail.jsx:214-226, mức Phỏng đoán). | P-C5-2_06.png |
| 17:51:43 | Quan sát thêm. Shipper tải lại, mở tab đang giao. | Có đơn #4 (12 Nguyễn Trãi, Tổng tiền thu 330,000₫), hình thức "BANKING" nhưng nhãn bên cạnh ghi "Thu hộ COD". | Đơn đã hủy quay lại tay shipper. Đơn chuyển khoản vẫn ghi thu hộ COD và tổng tiền cần thu. | P-C5-2_07.png |
| 17:52:24 | Quan sát thêm. Admin mở /admin (dashboard). | Phải chờ hơn 6 giây ở "Đang tải dữ liệu...". Doanh thu 960,000₫, Đơn hàng 5, "Đơn hàng chờ xử lý" 0, "Đơn hàng thành công" 3. Trục biểu đồ chỉ ghi Thứ 2, 3, 4, 5, 7. | Doanh thu và số đơn thành công tính cả đơn 2 vốn đã bị hủy. Ô chờ xử lý vẫn 0 dù đơn 3 pending. | P-C5-2_08.png |
| 17:52:54 | Quan sát thêm. Admin mở chi tiết đơn 3 (pending, còn gắn shipper). | Ghi "CHỜ XỬ LÝ", có nút "Xác nhận & Giao hàng" và "Hủy đơn". Không có dòng nào cho biết đơn đang gắn shipper. Không bấm nút. | – | – |
| 17:53:22 | Quan sát thêm. Customer mở /orders/2. | Ghi "Đã hoàn thành" và có nút "Viết đánh giá". | Khách đánh giá được đơn mà admin đã hủy. | – |
| 17:53:45 | Quan sát thêm. Customer mở /profile, tab "Đơn hàng của tôi". | Thứ tự #1, #3, #2, #4. Đơn 3 ghi "Chờ xử lý" và có nút "Hủy đơn hàng". | Cùng một đơn, /orders ghi "Đang xử lý" còn /profile ghi "Chờ xử lý". | – |
| 17:54:34 | Quan sát thêm. Đăng nhập lại shipper2, mở hai tab. | Cả hai tab trống, tab đang giao ghi "Bạn chưa nhận giao đơn hàng nào". | Shipper2 không được báo việc admin đã hoàn tất hộ đơn 5, và không có chỗ xem đơn đã giao. | – |
| 17:54:59 | Quan sát thêm. Shipper2 mở Tổng quan. | Thấy "Doanh thu 960,000₫", Đơn hàng 5, chờ xử lý 0, thành công 3. | Chưa rõ shipper có được xem doanh thu hay không. | – |
| 17:55:37 | Quan sát thêm. Shipper gọi API hoàn tất đơn 3 (pending, còn gắn shipper). | Trả "Đơn hàng đã được đánh dấu giao thành công!", đơn 3 completed. | Đơn nhảy thẳng từ pending sang completed, không qua shipped. | – |
| 17:56:03 | Quan sát thêm. Customer tải lại /orders. | Thứ tự #1, #2, #4, #3. Đơn 3 "Hoàn thành". | – | – |
| 17:58:00 | Trạng thái cuối qua API admin. | Đơn 1, 2, 3, 5 completed (thanh toán completed). Đơn 4 shipped, thanh toán cancelled, gắn shipper. | – | – |

Thời lượng thực tế: 15 phút 21 giây (17:43:12 đến 17:58:33)

Ghi chú: sau phiên, dữ liệu không còn đúng seed (đơn 4 đang shipped). Cần chạy lại seed_qa.sql trước phiên hoặc lượt chạy kế tiếp.
