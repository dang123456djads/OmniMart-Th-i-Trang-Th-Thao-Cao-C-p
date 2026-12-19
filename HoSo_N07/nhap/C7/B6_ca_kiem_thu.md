---
buoc: B6
cum: C7
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B6 – Ca kiểm thử hộp đen – Cụm C7 (Đánh giá & chat hỗ trợ)

> Parent chung: Epic `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`). Assignee: `Phan Anh Nguyễn`. Labels: `c7`.
> Kết quả mong đợi lấy từ `YC-701`–`YC-709` và `LN-701`–`LN-703`, **không** lấy theo hành vi sai hiện tại của mã.

---

## 1. Danh sách Ca kiểm thử (15 TC: `TC-701` → `TC-715`)

### TC-701
- **Summary:** `[TC-701] Customer gửi đánh giá 4 sao từ đơn completed (#3) và xem hiển thị công khai trên /product/28`
- **Trường:** `Loại ca = Luồng chính`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-701`, `YC-701`, `PT-701`, `PT-702`, `US-701`
- **Description:**
  - **AC phủ:** `US-701-AC1`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đơn `#3` của `customer@gmail.com` ở trạng thái `completed` (`[QA] Tồn kho & biến thể`, `/product/28`).
  - **Dữ liệu:** `rating = 4`, `comment = "TEST_Chất lượng vải tốt, đúng mô tả"`.
  - **Bước:** 1. Đăng nhập `customer@gmail.com` / `123456` tại `http://localhost:5174/login`. 2. Mở `http://localhost:5174/orders/3`, bấm `"Viết đánh giá"`. 3. Chọn 4 sao, nhập nhận xét, bấm `"Gửi đánh giá"`. 4. Đăng xuất và mở `http://localhost:5174/product/28`.
  - **Kết quả mong đợi:** Toast `"Cảm ơn bạn đã đánh giá sản phẩm!"`, nút đổi sang `"Đã đánh giá"`; trên `/product/28` (kể cả chưa đăng nhập) hiện `4.0`, `(1 đánh giá)`, tên `Customer Demo` và nhận xét vừa gửi (`YC-701`, `LN-701`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-702
- **Summary:** `[TC-702] Giao diện modal đánh giá chặn nhận xét rỗng và toàn khoảng trắng`
- **Trường:** `Loại ca = Lớp tương đương không hợp lệ`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-702`, `YC-702`, `PT-702`, `US-701`
- **Description:**
  - **AC phủ:** `US-701-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com`, mở modal `"Viết đánh giá"` trên `http://localhost:5174/orders/3`.
  - **Dữ liệu:** `comment = ""` và `comment = "   "`.
  - **Bước:** 1. Để trống ô nhận xét, bấm `"Gửi đánh giá"`. 2. Nhập `"   "`, bấm `"Gửi đánh giá"`.
  - **Kết quả mong đợi:** Cả 2 lần đều bị chặn, hiện toast `"Vui lòng nhập nội dung đánh giá"`, modal giữ nguyên mở (`YC-702`, `LN-701`).
  - **Hậu điều kiện cần dọn:** Không có.

### TC-703
- **Summary:** `[TC-703] API POST /reviews từ chối thiếu trường và nhận xét toàn khoảng trắng (NV-701)`
- **Trường:** `Loại ca = Lớp tương đương không hợp lệ`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-702`, `YC-702`, `PT-702`, `US-701`
- **Description:**
  - **AC phủ:** `US-701-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; token `customer@gmail.com`.
  - **Dữ liệu:** Thiếu `comment`; `comment = "   "`.
  - **Bước:** 1. Gọi PowerShell `POST http://localhost:3000/reviews` với `{"product_id":28,"order_id":3,"rating":5}`. 2. Gọi `POST http://localhost:3000/reviews` với `{"product_id":28,"order_id":3,"rating":5,"comment":"   "}`.
  - **Kết quả mong đợi:** Cả 2 request đều bị từ chối với HTTP `400` (`YC-702`, `LN-701`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-704
- **Summary:** `[TC-704] API POST /reviews từ chối số sao ngoài biên rating = 0 và rating = 6`
- **Trường:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-702`, `YC-702`, `PT-701`, `US-701`
- **Description:**
  - **AC phủ:** `US-701-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; token `customer@gmail.com`.
  - **Dữ liệu:** `rating = 0` và `rating = 6` (đơn `#3`, sản phẩm `28`).
  - **Bước:** 1. Gọi `POST http://localhost:3000/reviews` với `rating: 0`. 2. Gọi `POST http://localhost:3000/reviews` với `rating: 6`.
  - **Kết quả mong đợi:** Cả 2 request đều bị từ chối với HTTP `400` (`YC-702`, `LN-701`).
  - **Hậu điều kiện cần dọn:** Không có.

### TC-705
- **Summary:** `[TC-705] API POST /reviews từ chối đánh giá trùng (user, product, order) và order_id không tồn tại`
- **Trường:** `Loại ca = Lớp tương đương không hợp lệ`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-702`, `YC-702`, `PT-702`, `US-701`
- **Description:**
  - **AC phủ:** `US-701-AC2`, `US-701-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql` và hoàn tất `TC-701` (đơn `#3` đã đánh giá).
  - **Dữ liệu:** Trùng `order_id = 3, product_id = 28`; không tồn tại `order_id = 9999`.
  - **Bước:** 1. Gọi `POST http://localhost:3000/reviews` lần 2 cho `order_id: 3, product_id: 28`. 2. Gọi `POST http://localhost:3000/reviews` cho `order_id: 9999`.
  - **Kết quả mong đợi:** Cả 2 request đều bị từ chối HTTP `400` (`YC-702`, `LN-701`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-706
- **Summary:** `[TC-706] Giao diện /orders/:id ẩn nút Viết đánh giá ở đơn pending, shipped và cancelled`
- **Trường:** `Loại ca = Chuyển trạng thái`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-703`, `YC-701`, `PT-702`, `US-701`
- **Description:**
  - **AC phủ:** `US-701-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com`.
  - **Dữ liệu:** Đơn `#1` (`pending`), `#2` (`shipped`), `#4` (`cancelled`).
  - **Bước:** 1. Lần lượt mở `http://localhost:5174/orders/1`, `/orders/2`, `/orders/4`.
  - **Kết quả mong đợi:** Không có trang nào hiển thị nút `"Viết đánh giá"` (`YC-701`, `LN-701`).
  - **Hậu điều kiện cần dọn:** Không có.

### TC-707
- **Summary:** `[TC-707] API POST /reviews từ chối đánh giá sản phẩm thuộc đơn pending (H-14 / NV-702)`
- **Trường:** `Loại ca = Ngoại lệ`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-703`, `YC-703`, `PT-702`, `US-701`
- **Description:**
  - **AC phủ:** `US-701-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; token `customer@gmail.com`; đơn `#1` ở trạng thái `pending`.
  - **Dữ liệu:** `{"product_id":28,"order_id":1,"rating":5,"comment":"TEST_H14"}`.
  - **Bước:** 1. Gọi PowerShell `POST http://localhost:3000/reviews` bằng token `customer@gmail.com` với dữ liệu trên.
  - **Kết quả mong đợi:** Backend từ chối với HTTP `400` vì đơn `#1` chưa hoàn thành (`YC-703`, `LN-701`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-708
- **Summary:** `[TC-708] Phân quyền API POST /reviews: chặn chưa đăng nhập (401), IDOR đơn #5 và vai shipper (NV-703)`
- **Trường:** `Loại ca = Bảng quyết định`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-703`, `YC-703`, `PT-702`, `US-701`
- **Description:**
  - **AC phủ:** `US-701-AC5`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đơn `#5` thuộc `vip@gmail.com`; đơn `#3` thuộc `customer@gmail.com`.
  - **Dữ liệu:** Không token; token `customer@gmail.com` đánh giá đơn `#5`; token `shipper@gmail.com` đánh giá đơn `#3`.
  - **Bước:** 1. Gọi `POST /reviews` không token. 2. Gọi `POST /reviews` bằng token `customer` cho `order_id: 5`. 3. Gọi `POST /reviews` bằng token `shipper` cho `order_id: 3`.
  - **Kết quả mong đợi:** (1) HTTP `401`; (2) HTTP `403`; (3) HTTP `403` (`YC-703`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-709
- **Summary:** `[TC-709] Customer gửi tin nhắn hỗ trợ gồm thẻ script qua FloatingChat, hiển thị an toàn và giữ sau F5`
- **Trường:** `Loại ca = Luồng chính`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-704`, `YC-704`, `PT-703`, `US-702`
- **Description:**
  - **AC phủ:** `US-702-AC1`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` tại `http://localhost:5174/`.
  - **Dữ liệu:** `"TEST_Xin chào CSKH <script>alert(1)</script>"`.
  - **Bước:** 1. Bấm nút chat nổi góc dưới phải. 2. Nhập tin nhắn và bấm gửi. 3. Nhấn F5 tải lại trang và mở lại `FloatingChat`.
  - **Kết quả mong đợi:** Không thực thi alert XSS; tin nhắn hiển thị nguyên văn dạng text kèm giờ gửi; sau F5 lịch sử vẫn giữ nguyên (`YC-704`, `LN-702`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-710
- **Summary:** `[TC-710] Chặn gửi tin nhắn rỗng và toàn khoảng trắng trên FloatingChat và API POST /chat/support/send`
- **Trường:** `Loại ca = Lớp tương đương không hợp lệ`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-704`, `YC-704`, `PT-703`, `US-702`
- **Description:**
  - **AC phủ:** `US-702-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com`.
  - **Dữ liệu:** `""` và `"   "`.
  - **Bước:** 1. Mở `FloatingChat`, để trống và nhập `"   "` kiểm tra nút gửi. 2. Gọi API `POST http://localhost:3000/chat/support/send` với `{"receiver_id":null,"message":"   "}`.
  - **Kết quả mong đợi:** Nút gửi trên UI bị vô hiệu hoá (`disabled`); API trả HTTP `400 "Tin nhắn không được để trống"` (`YC-704`, `LN-702`).
  - **Hậu điều kiện cần dọn:** Không có.

### TC-711
- **Summary:** `[TC-711] FloatingChat tự nhận phản hồi qua polling khi mở và hiển thị badge số tin chưa đọc khi đóng (NV-704)`
- **Trường:** `Loại ca = Luồng chính`; `Ưu tiên kiểm thử = Trung bình`; `Tự động hoá được = Không`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-704`, `YC-705`, `US-702`
- **Description:**
  - **AC phủ:** `US-702-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; 2 trình duyệt: `customer@gmail.com` (`5174`) và `cskh@gmail.com` (`5173/admin/chat`); khách đã gửi 1 tin mở phiên.
  - **Dữ liệu:** `"TEST_Tin 1"`, `"TEST_Tin 2"`, `"TEST_Tin 3"`.
  - **Bước:** 1. Mở `FloatingChat`, từ `/admin/chat` CSKH gửi `"TEST_Tin 1"` → đợi 3 giây. 2. Đóng `FloatingChat`, CSKH gửi tiếp `"TEST_Tin 2"` và `"TEST_Tin 3"` → đợi 5 giây quan sát nút nổi. 3. Bấm mở `FloatingChat`.
  - **Kết quả mong đợi:** Bước 1 tin tự hiện không cần F5; Bước 2 nút nổi hiện badge số `2`; Bước 3 mở khung chat thì badge biến mất và thấy đủ 2 tin (`YC-705`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-712
- **Summary:** `[TC-712] Phân quyền chat phía khách: chưa đăng nhập (401), customer đọc tin người khác (403) và gửi kèm receiver_id (403)`
- **Trường:** `Loại ca = Bảng quyết định`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-705`, `YC-706`, `US-702`
- **Description:**
  - **AC phủ:** `US-702-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; xoá `localStorage` cho bước 1; token `customer@gmail.com` và `id` của `vip@gmail.com`.
  - **Dữ liệu:** Không token; `GET /chat/support/messages/<vip_id>`; `POST /chat/support/send` kèm `receiver_id: <vip_id>`.
  - **Bước:** 1. Chưa đăng nhập mở `FloatingChat` trên `http://localhost:5174/` và gọi 2 API không token. 2. Dùng token `customer` gọi `GET /chat/support/messages/<vip_id>`. 3. Dùng token `customer` gọi `POST /chat/support/send` với `receiver_id = <vip_id>`.
  - **Kết quả mong đợi:** (1) UI hiện yêu cầu đăng nhập + link `/login`, API trả `401`; (2) HTTP `403`; (3) HTTP `403` (`YC-706`, `LN-703`).
  - **Hậu điều kiện cần dọn:** Không có.

### TC-713
- **Summary:** `[TC-713] CSKH/Admin xem phiên chat trên /admin/chat, tìm kiếm không phân biệt hoa thường và chọn phiên xoá badge`
- **Trường:** `Loại ca = Luồng chính`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-706`, `YC-707`, `PT-703`, `US-703`
- **Description:**
  - **AC phủ:** `US-703-AC1`, `US-703-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; `customer@gmail.com` gửi 1 tin trước, `vip@gmail.com` gửi 1 tin sau.
  - **Dữ liệu:** Từ khoá `"Customer"`, `"customer"`, `"KhongTonTai"`.
  - **Bước:** 1. Đăng nhập `cskh@gmail.com` tại `http://localhost:5173/login`, mở `/admin/chat`. 2. Kiểm tra thứ tự phiên và badge `unread_count`. 3. Nhập lần lượt `"Customer"`, `"customer"`, `"KhongTonTai"` vào ô `"Tìm khách hàng..."`. 4. Xoá tìm kiếm, bấm chọn phiên `Customer Demo`.
  - **Kết quả mong đợi:** `Khách VIP Demo` đứng trên `Customer Demo`, mỗi phiên có badge `1`; tìm `"Customer"`/`"customer"` ra `Customer Demo`, `"KhongTonTai"` báo `"Không tìm thấy cuộc trò chuyện nào"`; chọn phiên thì tải lịch sử và mất badge (`YC-707`, `LN-702`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-714
- **Summary:** `[TC-714] CSKH/Admin gửi phản hồi cho khách trên /admin/chat, chặn gửi rỗng và đồng bộ sang FloatingChat`
- **Trường:** `Loại ca = Luồng chính`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-706`, `YC-708`, `PT-703`, `US-703`
- **Description:**
  - **AC phủ:** `US-703-AC2`, `US-703-AC3`
  - **Tiền điều kiện:** Tiếp nối `TC-713`, đang mở phiên `Customer Demo` trên `/admin/chat` (bằng `cskh@gmail.com` hoặc `dang@gmail.com`).
  - **Dữ liệu:** `"   "` (không hợp lệ); `"TEST_Chào bạn, đơn #1 đang chờ xử lý"` (hợp lệ).
  - **Bước:** 1. Nhập `"   "` vào ô chat, kiểm tra nút gửi. 2. Nhập `"TEST_Chào bạn, đơn #1 đang chờ xử lý"` và bấm gửi. 3. Kiểm tra `FloatingChat` của `customer@gmail.com`.
  - **Kết quả mong đợi:** Tin khoảng trắng không gửi được; tin hợp lệ hiện ngay trong khung chat, cập nhật preview phiên bên trái và xuất hiện bên `FloatingChat` của khách (`YC-708`, `LN-702`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-715
- **Summary:** `[TC-715] Phân quyền /admin/chat: ẩn Sidebar và chặn 403 cho shipper/thukho, 401 khi chưa đăng nhập`
- **Trường:** `Loại ca = Bảng quyết định`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-706`, `YC-709`, `US-703`
- **Description:**
  - **AC phủ:** `US-703-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; tài khoản `shipper@gmail.com`, `thukho@gmail.com`.
  - **Dữ liệu:** Không token; token `shipper`; token `thukho`.
  - **Bước:** 1. Đăng nhập `shipper@gmail.com` tại `http://localhost:5173/login`, kiểm tra Sidebar. 2. Gọi `GET http://localhost:3000/chat/support/sessions` lần lượt không token, bằng token `shipper` và bằng token `thukho`.
  - **Kết quả mong đợi:** Sidebar của `shipper` không có mục `CSKH Chat`; API trả `401` khi không token và `403` cho cả `shipper` và `thukho` (`YC-709`, `LN-703`).
  - **Hậu điều kiện cần dọn:** Không có.

---

## 2. Cập nhật "Ca tương ứng" cho PT (hành động sửa PT trên Jira)
- `PT-701` (`OMNI-561`): `TC-701`, `TC-704`
- `PT-702` (`OMNI-562`): `TC-701`, `TC-702`, `TC-703`, `TC-705`, `TC-706`, `TC-707`, `TC-708`
- `PT-703` (`OMNI-564`): `TC-709`, `TC-710`, `TC-713`, `TC-714`

## 3. Bảng phủ AC → TC (13/13 AC = 100%)
- `US-701-AC1`: `TC-701` · `US-701-AC2`: `TC-702`, `TC-703`, `TC-704`, `TC-705` · `US-701-AC3`: `TC-705` · `US-701-AC4`: `TC-706`, `TC-707` · `US-701-AC5`: `TC-708`
- `US-702-AC1`: `TC-709` · `US-702-AC2`: `TC-711` · `US-702-AC3`: `TC-710` · `US-702-AC4`: `TC-712`
- `US-703-AC1`: `TC-713` · `US-703-AC2`: `TC-714` · `US-703-AC3`: `TC-713`, `TC-714` · `US-703-AC4`: `TC-715`

**Tổng số TC cụm C7:** `15` TC (`14` Cao, `1` Trung bình; `8` Tự động hoá được = Có, `7` Không). Tự kiểm: Đạt 100%.
