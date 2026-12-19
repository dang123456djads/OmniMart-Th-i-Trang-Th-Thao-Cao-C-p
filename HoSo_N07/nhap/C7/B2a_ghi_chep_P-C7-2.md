---
buoc: B2a
cum: C7
phien: P-C7-2
nguoi_viet: Nguyễn Phan Anh
trang_thai: NHAP
nguoi_ra_soat:
---

# Ghi chép phiên khám phá P-C7-2 – Chat hỗ trợ trực tuyến hai chiều (US-702, US-703)

- **Ngày chạy:** 19/12/2026
- **Môi trường:** WebClient `http://localhost:5174` · WebAdmin `http://localhost:5173` · Backend `http://localhost:3000` · Chrome · Dữ liệu QA trên Supabase
- **Hiến chương tham chiếu:** `HoSo_N07/nhap/C7/B2a_hien_chuong.md` (mục 3)

| Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh (tên tệp trong HoSo_N07/bang_chung/) |
|---|---|---|---|---|
| 19:09 | (Ý tưởng 1) Chưa đăng nhập trên WebClient (`http://localhost:5174/`), bấm nút chat nổi `FloatingChat` | Mở khung `Hỗ trợ OmniMart` / `Tư vấn trực tuyến 24/7`, hiện thông báo `"Vui lòng đăng nhập tài khoản để gửi tin nhắn hỗ trợ tới bộ phận CSKH OmniMart."`, link `"Đăng nhập ngay"` (`href="/login"`), không có ô nhập tin. | – | – |
| 19:11 | (Ý tưởng 2) Đăng nhập `customer@gmail.com`, mở `FloatingChat`, thử nhập `"   "`, sau đó gửi `"TEST_Xin chào CSKH, tôi cần hỏi đơn #1"` và nhấn F5 tải lại trang | Khi chưa có tin hiện `"Chào Customer Demo!"`. Nhập `"   "` nút gửi vẫn `disabled`. Gửi tin hợp lệ lúc `19:15`, tin hiển thị đúng kèm giờ `19:15`. Sau F5 và mở lại khung chat, lịch sử vẫn còn nguyên. | – | – |
| 19:16 | (Ý tưởng 3 & 4) Đăng nhập `cskh@gmail.com` trên WebAdmin (`/admin/chat`), kiểm tra danh sách phiên, tìm `"Customer"`, `"customer"`, `"KhongTonTai"`, chọn phiên `Customer Demo` và gửi phản hồi `"TEST_Chào bạn, đơn #1 đang chờ xử lý"` | Sidebar CSKH có `Tổng quan`, `Đơn hàng`, `CSKH Chat`. Danh sách hiện `Customer Demo` (`19:15`, badge `unread_count = 1`). Tìm `"Customer"` và `"customer"` đều ra `Customer Demo`; `"KhongTonTai"` hiện `"Không tìm thấy cuộc trò chuyện nào"`. Bấm chọn phiên: lịch sử hiện đúng, badge `1` biến mất ngay. Gửi phản hồi xuất hiện lúc `19:18`, preview bên trái cập nhật tương ứng. | – | – |
| 19:19 | (Ý tưởng 5) Trên WebClient (`customer@gmail.com`): (a) kiểm tra polling khi mở khung chat; (b) đóng khung chat, để CSKH gửi thêm 2 tin `"TEST_Tin 2"` và `"TEST_Tin 3"`, đợi > 5s kiểm tra badge chưa đọc trên nút nổi | (a) Phản hồi `"TEST_Chào bạn, đơn #1 đang chờ xử lý"` tự xuất hiện qua polling không cần F5. (b) Khi khung chat **đang đóng**, đợi > 5s **KHÔNG hiện badge số `2`** trên nút nổi. Kiểm tra Network tab thấy WebClient vẫn poll `GET /chat/support/messages/:userId` mỗi 4.5s, làm backend tự đánh dấu `is_read = true` ngay cả khi khách chưa mở khung chat. Khi mở lại khung chat, cả 2 tin đều hiển thị đầy đủ. | Lỗi cơ chế badge chưa đọc phía khách: `FloatingChat` poll `GET /chat/support/messages/:userId` ngay khi đang đóng, còn backend (`chat.js:312-319`) tự động gán `is_read = true` mỗi lần GET nên badge chưa đọc không hiển thị được. | – |
| 19:21 | (Ý tưởng 6 & 7) Đăng nhập `vip@gmail.com` gửi `"TEST_VIP cần hỗ trợ <script>alert(1)</script>"`; đăng nhập `dang@gmail.com` (Admin) mở `/admin/chat` xem thứ tự phiên và trả lời `"TEST_Admin đã tiếp nhận"` | Chuỗi `<script>alert(1)</script>` hiển thị an toàn dạng văn bản ở cả WebClient và WebAdmin, không chạy script. Admin thấy 2 phiên đúng thứ tự mới nhất lên trên (`Khách VIP Demo` `19:21` badge `1`, `Customer Demo` `19:19`), chọn phiên mất badge và gửi `"TEST_Admin đã tiếp nhận"` (`19:22`) thành công; phía `vip@gmail.com` tự nhận qua polling. | – | – |
| 19:23 | (Ý tưởng 9 – UI) Đăng nhập `shipper@gmail.com` trên WebAdmin (`http://localhost:5173`) | Sidebar chỉ có `Tổng quan` và `Shipper Portal`, **không có mục `CSKH Chat`**. *(Chưa kiểm được gõ trực tiếp `/admin/chat` trên trình duyệt do hết thời gian chờ quyền điều hướng).* | – | – |
| 19:26 | (Ý tưởng 8 – API) Dùng token `customer@gmail.com`: (a) `GET /chat/support/messages/<vip_id>`; (b) `POST /chat/support/send` kèm `receiver_id = <vip_id>`; (c) `POST /chat/support/send` với `message: "   "` | (a) HTTP `403`. (b) HTTP `403`. (c) HTTP `400`. | – | – |
| 19:26 | (Ý tưởng 9 & 10 – API) (a) `shipper@gmail.com` và `thukho@gmail.com` gọi `GET /chat/support/sessions`; (b) không token gọi cả 3 endpoint `GET /chat/support/sessions`, `GET /chat/support/messages/:id`, `POST /chat/support/send` | (a) Cả `shipper` và `thukho` đều bị từ chối HTTP `403`. (b) Không token cả 3 endpoint đều bị từ chối HTTP `401`. | – | – |

**Thời lượng thực tế:** 17 phút (`19:09 – 19:26`, ngày 19/12/2026)
