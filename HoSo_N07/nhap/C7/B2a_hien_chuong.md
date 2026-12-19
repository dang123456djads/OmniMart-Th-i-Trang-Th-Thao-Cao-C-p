---
buoc: B2a
cum: C7
nguoi_viet: Nguyễn Phan Anh
trang_thai: NHAP
nguoi_ra_soat:
---

# B2a – Hiến chương phiên khám phá – Cụm C7 (Đánh giá & chat hỗ trợ)

> **Phạm vi cụm C7** (`HoSo_N07/cau_hinh_nhom.md` mục 2 & mục D2 sổ tay): Đánh giá sản phẩm từ chi tiết đơn hàng (`/orders/:id`, `/product/:id`, `POST /reviews`, `GET /reviews/:productId`); Chat hỗ trợ trực tuyến phía khách hàng (`FloatingChat.jsx`, `GET /chat/support/messages/:userId`, `POST /chat/support/send`) và phía CSKH/Admin (`/admin/chat`, `GET /chat/support/sessions`, `GET /chat/support/messages/:userId`, `POST /chat/support/send`).
> **Ngoài phạm vi** (D1 Q1 & mục 9.3): Mobile App; chat theo sản phẩm (`GET /chat/messages/:productId`, `POST /chat/send`, `GET /chat/list` – chỉ Mobile dùng).
> **Story của cụm** (`cau_hinh_nhom.md` mục 9.2): `US-701`, `US-702`, `US-703` (2 phiên `P-C7-1` + `P-C7-2` chạm đủ cả 3 Story).

---

## 1. Danh sách chức năng cụm C7 (phạm vi Web)

| # | Chức năng | Story | Mức tin cậy ban đầu | Căn cứ (tài liệu / file:dòng) |
|---|---|---|---|---|
| 1 | Hiển thị nút "Viết đánh giá" trên chi tiết đơn `/orders/:id` chỉ khi đơn `completed` và sản phẩm chưa được đánh giá; đã đánh giá hiện nhãn "Đã đánh giá" | US-701 | Có tài liệu | CNPM mục 2.1a (tr. 7); `WebClient/src/pages/OrderDetail.jsx:167-180` |
| 2 | Mở modal đánh giá chọn 1–5 sao, nhập nhận xét và gửi `POST /reviews`; cập nhật trạng thái "Đã đánh giá" và hiển thị trên `/product/:id` (`GET /reviews/:productId`) kèm điểm trung bình | US-701 | Có tài liệu | README mục Kiến trúc; CNPM mục 2.1a (tr. 7), mục 4.2 (tr. 19), mục 4.3 (tr. 20); `OrderDetail.jsx:64-87, 309-350`, `ProductDetail.jsx:44-51`, `MobileApp/backend/src/routes/reviews.js:7-59` |
| 3 | Ràng buộc đầu vào & CSDL khi gửi đánh giá: thiếu trường (`product_id`, `order_id`, `rating`, `comment`) → `400 "Missing fields"`; CSDL kiểm `rating` 1–5 và duy nhất `(user, product, order)` | US-701 | Phỏng đoán | `reviews.js:34-37`, `OrderDetail.jsx:66-69`; mục D2 sổ tay |
| 4 | API `POST /reviews` yêu cầu JWT (`authMiddleware()`), nhưng không kiểm trạng thái đơn `completed`, không kiểm đơn thuộc `req.user.id` và không `trim()` `comment` (giả thuyết `H-14`) | US-701 | Phỏng đoán | `reviews.js:31-51`; D7 `H-14` |
| 5 | Khách hàng mở hộp chat nổi `FloatingChat` trên WebClient để xem lịch sử (`GET /chat/support/messages/:userId`) và gửi tin nhắn hỗ trợ (`POST /chat/support/send`, `receiver_id: null`) | US-702 | Có tài liệu | README mục Tính năng nổi bật; CNPM mục 1.2 (tr. 5), mục 2.1a (tr. 7), mục 4.3 (tr. 20); `WebClient/src/components/FloatingChat.jsx:23-89`, `MobileApp/backend/src/routes/chat.js:284-360` |
| 6 | Khách chưa đăng nhập mở `FloatingChat` thấy thông báo yêu cầu đăng nhập kèm link `/login` và không có ô nhập; tin nhắn rỗng/khoảng trắng bị chặn ở UI và API (`400`) | US-702 | Phỏng đoán | `FloatingChat.jsx:68, 130-135, 194`, `chat.js:336-338` |
| 7 | Cơ chế polling tự động (2s khi mở / 4.5s khi đóng) và đếm tin chưa đọc (`unreadCount`) trên `FloatingChat` | US-702 | Có tài liệu | README mục Tính năng nổi bật; CNPM mục 2.2 (tr. 9); `FloatingChat.jsx:29-63` |
| 8 | Phân quyền API chat phía khách: chỉ chính `userId` (hoặc `admin`/`cskh`) xem được `GET /chat/support/messages/:userId` (khác → `403`); customer không được truyền `receiver_id` khi gọi `POST /chat/support/send` (`403`) | US-702 | Phỏng đoán | `chat.js:290-296, 343-347` |
| 9 | CSKH/Admin xem danh sách phiên chat (`GET /chat/support/sessions`), lọc tìm theo tên khách, xem badge `unread_count`, mở hội thoại (tự đánh dấu đã đọc `is_read = true`) và gửi phản hồi (`POST /chat/support/send` kèm `receiver_id`) tại `/admin/chat` | US-703 | Có tài liệu | README mục Tính năng nổi bật; CNPM mục 2.1b (tr. 8), mục 4.3 (tr. 21), mục 5.2 (tr. 23); `WebAdmin/src/pages/ChatSupport.jsx:28-127`, `chat.js:206-360` |
| 10 | Phân quyền trang & API CSKH chat: `GET /chat/support/sessions` chỉ cho `admin` và `cskh` (`403` với vai khác); kiểm tra `shipper`/`thukho` gõ trực tiếp `/admin/chat` | US-703 | Phỏng đoán | `chat.js:206`, `WebAdmin/src/App.jsx:23-26` |

---

## 2. Hiến chương phiên `P-C7-1` – Đánh giá sản phẩm từ chi tiết đơn hàng (`US-701`)

- **Thời lượng dự kiến:** 45–60 phút.
- **Mục tiêu:** Khám phá đầy đủ luồng đánh giá sản phẩm trên `/orders/:id` và hiển thị đánh giá trên `/product/:id`, kiểm tra ràng buộc đầu vào, trùng lặp, biên số sao, giả thuyết `H-14` (đánh giá đơn chưa hoàn thành) và phân quyền API `/reviews`.
- **Trang / URL cần mở:**
  - WebClient: `http://localhost:5174/orders`, `http://localhost:5174/orders/1`, `http://localhost:5174/orders/2`, `http://localhost:5174/orders/3`, `http://localhost:5174/orders/4`, `http://localhost:5174/product/:id`
  - Backend API: `http://localhost:3000/reviews`, `http://localhost:3000/reviews/:productId`
- **Tài khoản seed dùng** (mật khẩu `123456`, đã reset bằng `seed_qa.sql`):
  - Chưa đăng nhập
  - `customer@gmail.com` (có 4 đơn mẫu: `#1` pending, `#2` shipped, `#3` completed, `#4` cancelled – đều mua `[QA] Tồn kho & biến thể`)
  - `vip@gmail.com` (có đơn `#5` pending)
- **Dữ liệu seed dùng:**
  - Đơn `#1` (pending), `#2` (shipped), `#3` (completed), `#4` (cancelled) của `customer@gmail.com`; đơn `#5` (pending) của `vip@gmail.com`
  - Sản phẩm `[QA] Tồn kho & biến thể` (ban đầu `rating = 0`, `rating_count = 0`)
- **Ý tưởng thử cụ thể (10 ý tưởng):**
  1. **(US-701 – Điều kiện hiển thị nút đánh giá theo trạng thái đơn)** Đăng nhập `customer@gmail.com`, lần lượt mở `/orders/1` (pending), `/orders/2` (shipped), `/orders/4` (cancelled) và `/orders/3` (completed): xác nhận chỉ đơn `#3` (completed) hiển thị nút `"Viết đánh giá"`.
  2. **(US-701 – Validate nội dung trống trên UI)** Mở modal `"Viết đánh giá"` ở đơn `#3`: thử bấm `"Gửi đánh giá"` khi để trống và khi nhập toàn khoảng trắng `"   "` → kiểm tra thông báo lỗi `"Vui lòng nhập nội dung đánh giá"`.
  3. **(US-701 – Luồng chính gửi đánh giá)** Trên đơn `#3`, chọn số sao (VD `4` sao), nhập nội dung `"TEST_Chất lượng vải tốt, đúng mô tả"`, bấm `"Gửi đánh giá"` → kiểm tra toast `"Cảm ơn bạn đã đánh giá sản phẩm!"`, nút chuyển sang `"Đã đánh giá"`.
  4. **(US-701 – Hiển thị đánh giá & cập nhật điểm trung bình)** Mở trang chi tiết sản phẩm `[QA] Tồn kho & biến thể` (`/product/:id`) ở cả trạng thái đã đăng nhập và chưa đăng nhập (`GET /reviews/:productId` public): kiểm tra đánh giá vừa gửi xuất hiện đúng tên người dùng, số sao, nội dung và `rating` / `rating_count` cập nhật.
  5. **(US-701 – Đánh giá trùng lặp qua API)** Dùng token `customer@gmail.com` gọi lại `POST /reviews` cho cùng `order_id: 3` và cùng `product_id` → kiểm tra CSDL có chặn trùng và trả `400` không.
  6. **(US-701 – Giả thuyết `H-14`: đánh giá đơn chưa hoàn thành qua API)** Dùng token `customer@gmail.com` gọi `POST /reviews` cho đơn `#1` (`pending`) và đơn `#4` (`cancelled`) với `rating: 5`, `comment: "TEST_H14"` → quan sát hệ thống có cho gửi thành công không.
  7. **(US-701 – Biên & dữ liệu không hợp lệ qua API)** Gọi `POST /reviews` (có token `customer@gmail.com`): (a) thiếu `comment` hoặc thiếu `rating` → `400 "Missing fields"`; (b) `comment: "   "` (toàn khoảng trắng – backend có chặn không?); (c) `rating: 0` và `rating: 6` (ngoài biên 1–5); (d) `order_id: 9999` không tồn tại.
  8. **(US-701 – Phân quyền: đánh giá đơn của người khác – IDOR)** Dùng token `customer@gmail.com` gọi `POST /reviews` với `order_id: 5` (đơn của `vip@gmail.com`) → kiểm tra backend có chặn không hay vẫn lưu đánh giá.
  9. **(US-701 – Phân quyền: chưa đăng nhập)** Gọi `POST /reviews` không có token → mong đợi `401`; gọi `GET /reviews/:productId` không có token → mong đợi `200` (public).
  10. **(US-701 – Vai nhân viên gọi API đánh giá)** Gọi `POST /reviews` bằng token `shipper@gmail.com` cho đơn `#3` → kiểm tra backend có giới hạn vai không.
- **Điều cần ghi lại:**
  - Giao diện nút đánh giá trên từng trạng thái đơn, giá trị `rating` / `rating_count` trước và sau đánh giá, mã HTTP và JSON trả về cho từng ca API (`H-14`, trùng lặp, biên sao, IDOR, `401`).
  - Chụp ảnh lưu vào `HoSo_N07/bang_chung/P-C7-1_01.png`, `P-C7-1_02.png`…

---

## 3. Hiến chương phiên `P-C7-2` – Chat hỗ trợ trực tuyến hai chiều (`US-702`, `US-703`)

- **Thời lượng dự kiến:** 45–60 phút.
- **Mục tiêu:** Khám phá luồng gửi/nhận tin nhắn hai chiều giữa Khách hàng (`FloatingChat` trên WebClient) và CSKH/Admin (`/admin/chat` trên WebAdmin), cơ chế polling, đếm tin chưa đọc, tìm kiếm phiên, biên nội dung tin nhắn và phân quyền API `/chat/support/*`.
- **Trang / URL cần mở:**
  - WebClient: `http://localhost:5174/` (component `FloatingChat` góc dưới phải)
  - WebAdmin: `http://localhost:5173/admin/chat` (dùng trình duyệt thứ 2 hoặc cửa sổ ẩn danh để chạy song song với WebClient)
  - Backend API: `http://localhost:3000/chat/support/sessions`, `http://localhost:3000/chat/support/messages/:userId`, `http://localhost:3000/chat/support/send`
- **Tài khoản seed dùng** (mật khẩu `123456`, reset lại `seed_qa.sql` trước phiên):
  - Chưa đăng nhập
  - `customer@gmail.com` và `vip@gmail.com` (2 khách hàng khác nhau để kiểm tra tách phiên & phân quyền IDOR)
  - `cskh@gmail.com` (CSKH)
  - `dang@gmail.com` (Admin)
  - `shipper@gmail.com`, `thukho@gmail.com` (vai không có quyền CSKH Chat)
- **Dữ liệu seed dùng:**
  - Bảng `chat_messages` rỗng sau khi chạy `seed_qa.sql` (dễ quan sát trạng thái trống ban đầu, bộ đếm chưa đọc và thứ tự phiên).
- **Ý tưởng thử cụ thể (10 ý tưởng):**
  1. **(US-702 – Chưa đăng nhập)** Chưa đăng nhập trên WebClient, bấm nút chat nổi góc dưới phải: xác nhận hiện thông báo yêu cầu đăng nhập, link `"Đăng nhập ngay"` trỏ `/login` và không có ô nhập tin nhắn.
  2. **(US-702 – Khách gửi tin nhắn đầu tiên & biên rỗng)** Đăng nhập `customer@gmail.com`, mở `FloatingChat` (quan sát lời chào khi chưa có tin nhắn). Thử gửi tin rỗng và toàn khoảng trắng `"   "` (nút gửi có bị vô hiệu hoá không?). Gửi tin hợp lệ `"TEST_Xin chào CSKH, tôi cần hỏi đơn #1"` → kiểm tra tin xuất hiện bên phải kèm giờ gửi, F5 tải lại vẫn còn lịch sử.
  3. **(US-703 – CSKH xem danh sách phiên & tìm kiếm)** Đăng nhập `cskh@gmail.com` trên WebAdmin, vào `/admin/chat`: kiểm tra phiên của `Customer Demo` xuất hiện với tin nhắn cuối và badge `unread_count = 1`. Thử tìm kiếm theo tên `"Customer"`, `"customer"`, `"KhongTonTai"`.
  4. **(US-703 – CSKH đọc tin & trả lời)** Trên `/admin/chat`, bấm chọn phiên `Customer Demo`: kiểm tra lịch sử hiển thị đúng, badge `unread_count` có về `0` sau khi tải lại/polling không. Thử gửi rỗng/khoảng trắng, rồi gửi phản hồi `"TEST_Chào bạn, đơn #1 đang chờ xử lý"`.
  5. **(US-702 – Polling & badge chưa đọc phía khách)** Trên WebClient (`customer@gmail.com`): (a) khi đang mở khung chat, kiểm tra phản hồi của CSKH tự xuất hiện sau ~2 giây không cần F5; (b) đóng khung chat, để CSKH gửi thêm 2 tin mới → đợi ~5 giây xem badge `unreadCount = 2` có hiện trên nút nổi không, bấm mở khung chat xem badge có mất không.
  6. **(US-703 – Nhiều khách hàng & Admin trả lời)** Đăng nhập `vip@gmail.com` gửi 1 tin nhắn hỗ trợ (`"TEST_VIP cần hỗ trợ"`). Đăng nhập `dang@gmail.com` (Admin) vào `/admin/chat`: kiểm tra hiện cả 2 phiên (`Khách VIP Demo` lên đầu theo `last_message_at`), Admin trả lời được cho `vip@gmail.com`.
  7. **(US-702 – Biên nội dung tin nhắn)** Thử gửi tin nhắn có ký tự đặc biệt/HTML (`<script>alert(1)</script>`, emoji, tiếng Việt có dấu) và tin nhắn dài (~1.000 ký tự): kiểm tra hiển thị có bị vỡ khung hay thực thi mã không.
  8. **(US-702 – Phân quyền API phía khách)** Dùng token `customer@gmail.com`: (a) gọi `GET /chat/support/messages/<id của vip>` → mong đợi `403 "Forbidden"`; (b) gọi `POST /chat/support/send` có truyền `receiver_id: "<id của vip>"` → mong đợi `403 "Bạn không có quyền gửi phản hồi hỗ trợ"`; (c) gọi `POST /chat/support/send` với `message: "   "` → mong đợi `400 "Tin nhắn không được để trống"`.
  9. **(US-703 – Phân quyền vai nhân viên không phải CSKH/Admin)** Đăng nhập `shipper@gmail.com` (và/hoặc `thukho@gmail.com`) trên WebAdmin: kiểm tra Sidebar không có mục `CSKH Chat`, thử gõ trực tiếp `/admin/chat` (quan sát UI & console 403) và gọi API `GET /chat/support/sessions` → mong đợi `403`.
  10. **(US-702, US-703 – Chưa đăng nhập gọi API)** Gọi không có token tới cả 3 endpoint `GET /chat/support/sessions`, `GET /chat/support/messages/<id>`, `POST /chat/support/send` → mong đợi đều trả `401`.
- **Điều cần ghi lại:**
  - Trạng thái rỗng, thời gian phản hồi polling thực tế, hành vi badge chưa đọc hai phía, kết quả tìm kiếm, hiển thị ký tự đặc biệt, mã HTTP và JSON phản hồi các ca phân quyền (`401`/`403`/`400`).
  - Chụp ảnh lưu vào `HoSo_N07/bang_chung/P-C7-2_01.png`, `P-C7-2_02.png`…

---

## 4. Tự kiểm & Nguồn đã đọc

| # | Tiêu chí kiểm tra (Prompt B2a & D5) | Kết quả |
|---|---|---|
| 1 | Phủ đủ mọi Story của cụm C7 (`US-701`, `US-702`, `US-703`) qua 2 phiên | Đạt |
| 2 | Mỗi chức năng có mức tin cậy ban đầu (`Có tài liệu` / `Phỏng đoán`) kèm nguồn | Đạt |
| 3 | Chạm giả thuyết `H-14` và đầy đủ biên, ngoại lệ, phân quyền (`401`/`403`/IDOR) | Đạt |
| 4 | Không đưa Mobile App hay chức năng mục 9.3 (đã loại `/chat/messages/:productId`, `/chat/send`, `/chat/list`) | Đạt |
| 5 | Đã tạo sẵn 2 tệp ghi chép trống `B2a_ghi_chep_P-C7-1.md`, `B2a_ghi_chep_P-C7-2.md` | Đạt |

**Nguồn đã đọc:** `HoSo_N07/cau_hinh_nhom.md`, `testing-deliverables-workflow-v2.md` (A3, B2a, D2, D5, D7), `OmniMart_BTL-main/README.md`, `OmniMart_BTL-main/BaoCao_OmniMart_CNPM.docx` (mục 1.2, 2.1a, 2.1b, 2.2, 4.2, 4.3, 5.2), `reviews.js`, `chat.js`, `OrderDetail.jsx`, `ProductDetail.jsx`, `FloatingChat.jsx`, `ChatSupport.jsx`, `WebAdmin/src/App.jsx`, `seed_qa.sql`.

**Câu hỏi cần chốt:** Không có ở bước B2a (sau khi chạy thật 2 phiên, các phát hiện như `H-14` hay hành vi polling/phân quyền sẽ tổng hợp thành `YC-7xx` và `NV-7xx` ở B2b).
