---
buoc: B2b
cum: C7
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B2b – Yêu cầu, Luật nghiệp vụ, Nghi vấn & Phiên khám phá – Cụm C7 (Đánh giá & chat hỗ trợ)

> Parent chung: Epic `[C7] Đánh giá & chat hỗ trợ`. Assignee: `Phan Anh Nguyễn` (Nguyễn Phan Anh). Labels: `c7`.
> Giá trị chọn tuân thủ bảng D6 của `testing-deliverables-workflow-v2.md`; mức tin cậy tuân thủ `HoSo_N07/cau_hinh_nhom.md` mục 4.

---

## 1. Yêu cầu (9 YC: `YC-701` → `YC-709`)

### YC-701
- **Work type:** Yêu cầu
- **Summary:** `[YC-701] Khách hàng gửi đánh giá (1–5 sao, nhận xét) cho sản phẩm từ chi tiết đơn hàng đã hoàn thành và xem hiển thị công khai trên /product/:id`
- **Trường = giá trị:** `Loại YC = Chức năng`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Phát biểu:** Customer mở chi tiết đơn hàng ở trạng thái `completed` (`/orders/:id`), bấm `"Viết đánh giá"`, chọn từ 1 đến 5 sao, nhập nhận xét và gửi (`POST /reviews`) thì trạng thái đổi thành `"Đã đánh giá"`, đồng thời đánh giá và điểm trung bình (`rating`, `rating_count`) hiển thị công khai trên `/product/:id` (`GET /reviews/:productId`).
  - **Luật nghiệp vụ kèm theo:** Nút `"Viết đánh giá"` chỉ hiện khi `order.status === 'completed'` và `!item.reviewed` (`LN-701`); `GET /reviews/:productId` mở công khai cho cả khách chưa đăng nhập.
  - **Cách nhóm biết:** README mục Kiến trúc; CNPM mục 2.1a (tr. 7), mục 4.2 (tr. 19), mục 4.3 (tr. 20); Quan sát `P-C7-1` dòng 1, 3, 4, 9 (`19:03–19:26`); `OrderDetail.jsx:64-87, 167-180`, `ProductDetail.jsx:44-51`, `reviews.js:7-59`.
  - **Điểm còn nghi vấn:** Không có trên luồng chính.

### YC-702
- **Work type:** Yêu cầu
- **Summary:** `[YC-702] Hệ thống từ chối đánh giá thiếu trường, nhận xét rỗng/khoảng trắng, số sao ngoài 1–5, đơn không tồn tại hoặc đánh giá trùng`
- **Trường = giá trị:** `Loại YC = Luật nghiệp vụ`; `Mức tin cậy = Suy ra từ hành vi`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Phát biểu:** Hệ thống từ chối gửi đánh giá khi thiếu `product_id`/`order_id`/`rating`/`comment`, nhận xét rỗng hoặc toàn khoảng trắng, `rating` ngoài khoảng `1–5`, `order_id` không tồn tại, hoặc đánh giá trùng cùng `(user, product, order)` (HTTP `400`).
  - **Luật nghiệp vụ kèm theo:** `LN-701` (`rating` trong `[1, 5]`, duy nhất `(user_id, product_id, order_id)`, nội dung không được rỗng).
  - **Cách nhóm biết:** CNPM mục 4.2 (tr. 19 – `rating 1-5`, `UNIQUE`); Quan sát `P-C7-1` dòng 2, 5, 7 (`19:05–19:26`: UI chặn rỗng và `"   "`, API chặn thiếu trường/`rating 0, 6`/`order 9999`/trùng bằng `400`, riêng API `comment: "   "` vẫn trả `200`); `OrderDetail.jsx:66-69`, `reviews.js:34-37`.
  - **Điểm còn nghi vấn:** `NV-701` (API `POST /reviews` không `trim()` `comment` nên chấp nhận nhận xét `"   "`).

### YC-703
- **Work type:** Yêu cầu
- **Summary:** `[YC-703] API POST /reviews chỉ cho phép chủ đơn hàng (vai customer) đánh giá đơn hàng đã hoàn thành của chính mình và chặn chưa đăng nhập (401)`
- **Trường = giá trị:** `Loại YC = Bảo mật và phân quyền`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Phát biểu:** Khách chưa đăng nhập gọi `POST /reviews` bị từ chối với HTTP `401`; chỉ chính `customer` sở hữu đơn hàng ở trạng thái `completed` mới được gửi đánh giá cho sản phẩm trong đơn đó (từ chối đơn chưa hoàn thành, đơn của người khác và vai không phải `customer`).
  - **Luật nghiệp vụ kèm theo:** `order_id` dùng để xác minh người mua đã mua và nhận hàng (`LN-701`).
  - **Cách nhóm biết:** CNPM mục 2.1a (tr. 7 – *"Đánh giá sản phẩm sau khi nhận hàng"*), mục 4.2 (tr. 19 – *"order_id – Đơn hàng liên quan để xác minh đã mua"*), mục 4.3 (tr. 20 – phân quyền `Customer`); Quan sát `P-C7-1` dòng 6, 8, 9 (`19:26`: không token → `401`; đơn `#6` pending → `200`; đơn `#5` của VIP → `200`; `shipper` đánh giá đơn `#3` → `200`); `reviews.js:31-51`.
  - **Điểm còn nghi vấn:** `NV-702` (`H-14` – đánh giá được đơn `pending`), `NV-703` (IDOR đánh giá đơn người khác & vai `shipper` gọi được `POST /reviews`).

### YC-704
- **Work type:** Yêu cầu
- **Summary:** `[YC-704] Khách đã đăng nhập mở FloatingChat trên WebClient để gửi tin nhắn hỗ trợ và xem lịch sử hội thoại lưu bền vững`
- **Trường = giá trị:** `Loại YC = Chức năng`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Phát biểu:** Customer/VIP đã đăng nhập bấm nút chat nổi trên WebClient để xem lời chào hoặc lịch sử trò chuyện (`GET /chat/support/messages/:userId`), gửi tin nhắn tới kênh hỗ trợ (`POST /chat/support/send`, `receiver_id: null`), chặn gửi tin rỗng/khoảng trắng (UI disable nút, API trả `400`), hiển thị văn bản an toàn không thực thi HTML/script và giữ nguyên lịch sử sau khi F5.
  - **Luật nghiệp vụ kèm theo:** `LN-702` (tin nhắn sau `trim()` không được rỗng; nội dung hiển thị dạng text an toàn).
  - **Cách nhóm biết:** README mục Tính năng nổi bật; CNPM mục 1.2 (tr. 5), mục 2.1a (tr. 7), mục 4.3 (tr. 20); Quan sát `P-C7-2` dòng 2, 5, 7 (`19:11–19:26`); `FloatingChat.jsx:23-197`, `chat.js:284-360`.
  - **Điểm còn nghi vấn:** Không có trên luồng gửi/lưu lịch sử.

### YC-705
- **Work type:** Yêu cầu
- **Summary:** `[YC-705] Hộp chat FloatingChat tự động cập nhật tin nhắn mới qua polling và hiển thị badge số tin chưa đọc khi đóng khung chat`
- **Trường = giá trị:** `Loại YC = Giao diện`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Trung bình`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Phát biểu:** Khi CSKH/Admin gửi phản hồi, `FloatingChat` tự động hiển thị tin nhắn mới qua polling mà không cần tải lại trang; khi khung chat đang đóng, nút chat nổi hiển thị badge đếm số tin nhắn chưa đọc từ CSKH và xoá badge khi khách mở khung chat.
  - **Luật nghiệp vụ kèm theo:** Polling chu kỳ 2 giây khi mở và 4.5 giây khi đóng (`FloatingChat.jsx:52-57`).
  - **Cách nhóm biết:** README mục Tính năng nổi bật; CNPM mục 2.2 (tr. 9 – *Polling mechanism cho Live Chat CSKH*); Quan sát `P-C7-2` dòng 4 (`19:19`: khi mở chat polling hoạt động tốt, nhưng khi đóng chat badge số `2` không hiện); `FloatingChat.jsx:23-63`, `chat.js:312-319`.
  - **Điểm còn nghi vấn:** `NV-704` (polling ngầm khi đóng chat gọi `GET /chat/support/messages/:userId` làm server tự đánh dấu `is_read = true`, khiến badge chưa đọc không hiện).

### YC-706
- **Work type:** Yêu cầu
- **Summary:** `[YC-706] Khách chưa đăng nhập không gửi được chat hỗ trợ; customer không xem được hội thoại của người khác và không gửi phản hồi với receiver_id`
- **Trường = giá trị:** `Loại YC = Bảo mật và phân quyền`; `Mức tin cậy = Suy ra từ hành vi`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Phát biểu:** Khách chưa đăng nhập mở `FloatingChat` chỉ thấy thông báo yêu cầu đăng nhập kèm link `/login`, và gọi API chat không token bị `401`. Customer gọi `GET /chat/support/messages/:userId` của người khác bị `403`, gọi `POST /chat/support/send` kèm `receiver_id` khác `null` bị `403`.
  - **Luật nghiệp vụ kèm theo:** `LN-703` (mỗi khách hàng chỉ đọc hội thoại của chính mình và chỉ gửi với `receiver_id: null`).
  - **Cách nhóm biết:** CNPM mục 2.2 (tr. 8 – JWT + RBAC); Quan sát `P-C7-2` dòng 1, 7, 8 (`19:09`, `19:26`: UI chưa đăng nhập ẩn ô nhập; không token → `401`; customer đọc tin của VIP → `403`; customer gửi kèm `receiver_id` → `403`); `FloatingChat.jsx:130-135`, `chat.js:290-296, 343-347`.
  - **Điểm còn nghi vấn:** Không có.

### YC-707
- **Work type:** Yêu cầu
- **Summary:** `[YC-707] CSKH và Admin xem danh sách phiên chat hỗ trợ, lọc tìm theo tên khách hàng và theo dõi số tin chưa đọc tại /admin/chat`
- **Trường = giá trị:** `Loại YC = Chức năng`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Phát biểu:** CSKH hoặc Admin mở `/admin/chat` thấy danh sách hội thoại của các khách hàng (`GET /chat/support/sessions`) sắp xếp theo thời gian tin mới nhất giảm dần, hiển thị tin nhắn cuối và badge `unread_count`; ô tìm kiếm lọc phiên theo tên khách hàng không phân biệt hoa thường.
  - **Luật nghiệp vụ kèm theo:** Khi chọn một phiên, backend tự đánh dấu các tin chưa đọc từ khách là `is_read = true` và badge chưa đọc biến mất (`LN-702`).
  - **Cách nhóm biết:** CNPM mục 2.1b (tr. 8), mục 4.3 (tr. 21), mục 5.2 (tr. 23); Quan sát `P-C7-2` dòng 3, 5 (`19:16–19:22`: CSKH tìm `"Customer"`/`"customer"`/`"KhongTonTai"`, Admin thấy đủ 2 phiên theo thứ tự mới nhất lên trên); `ChatSupport.jsx:28-127`, `chat.js:206-281`.
  - **Điểm còn nghi vấn:** Không có.

### YC-708
- **Work type:** Yêu cầu
- **Summary:** `[YC-708] CSKH và Admin gửi phản hồi trực tiếp cho khách hàng đang chọn trên /admin/chat`
- **Trường = giá trị:** `Loại YC = Chức năng`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Phát biểu:** CSKH hoặc Admin chọn một phiên khách hàng trên `/admin/chat`, nhập nội dung phản hồi và gửi (`POST /chat/support/send` kèm `receiver_id = customer_id`) thì tin nhắn hiển thị ngay trong khung chat, cập nhật tin nhắn cuối ở danh sách phiên và đồng bộ sang `FloatingChat` của khách hàng đó.
  - **Luật nghiệp vụ kèm theo:** `LN-702` (không gửi tin rỗng/khoảng trắng).
  - **Cách nhóm biết:** README mục Tính năng nổi bật; CNPM mục 2.1b (tr. 8), mục 5.2 (tr. 23); Quan sát `P-C7-2` dòng 3, 4, 5 (`19:18–19:22`, cả `cskh@gmail.com` và `dang@gmail.com` gửi phản hồi thành công); `ChatSupport.jsx:95-119`, `chat.js:330-360`.
  - **Điểm còn nghi vấn:** Không có.

### YC-709
- **Work type:** Yêu cầu
- **Summary:** `[YC-709] Chỉ Admin và CSKH được gọi GET /chat/support/sessions và thấy mục CSKH Chat trên WebAdmin`
- **Trường = giá trị:** `Loại YC = Bảo mật và phân quyền`; `Mức tin cậy = Đã kiểm chứng`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Phát biểu:** Chỉ vai `admin` và `cskh` thấy mục `"CSKH Chat"` trên Sidebar WebAdmin và gọi được `GET /chat/support/sessions`; các vai khác (`shipper`, `thukho`, `customer`) gọi API bị từ chối HTTP `403`, không có token bị từ chối HTTP `401`.
  - **Luật nghiệp vụ kèm theo:** `LN-703` (`authMiddleware(["admin", "cskh"])` tại `chat.js:206`).
  - **Cách nhóm biết:** CNPM mục 4.3 (tr. 21 – `Admin/CSKH`); Quan sát `P-C7-2` dòng 6, 8 (`19:23–19:26`: Sidebar của `shipper` không có `CSKH Chat`; thử lặp có chủ đích cả 2 vai `shipper` và `thukho` gọi `GET /chat/support/sessions` đều bị `403`, không token bị `401`); `chat.js:206`, `WebAdmin/src/App.jsx:23-26`.
  - **Điểm còn nghi vấn:** `NV-705` (chưa kiểm gõ trực tiếp URL `/admin/chat` bằng tài khoản `shipper`/`thukho` trên trình duyệt; mã `App.jsx:23-26` chỉ chặn theo 4 vai chung nên nhiều khả năng vẫn mở khung trang rỗng).

---

## 2. Luật nghiệp vụ (3 LN: `LN-701` → `LN-703`)

### LN-701
- **Work type:** Luật nghiệp vụ
- **Summary:** `[LN-701] Quy tắc gửi đánh giá sản phẩm (trạng thái đơn, biên 1–5 sao, không trùng, đủ trường)`
- **Trường = giá trị:** `Số lần thử lại = 1`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Luật:** Trên giao diện, chỉ đơn `completed` chưa đánh giá mới hiện nút `"Viết đánh giá"`. Ở CSDL, `rating` nằm trong `[1, 5]`, duy nhất theo `(user_id, product_id, order_id)`, bắt buộc có `product_id`, `order_id`, `rating`, `comment`.
  - **Phép thử đã làm:** Kiểm UI trên đơn `#1–#4, #6` (`P-C7-1` dòng 1), gửi 4 sao đơn `#3` (dòng 3), thử trùng, thiếu trường, `rating 0/6`, `order_id 9999`, `H-14` đơn `#6` pending và `comment: "   "` qua API (dòng 5–7).
  - **Số lần thử lại:** 1
  - **YC liên quan:** `YC-701`, `YC-702`, `YC-703`

### LN-702
- **Work type:** Luật nghiệp vụ
- **Summary:** `[LN-702] Quy tắc gửi, đọc và sắp xếp phiên chat hỗ trợ`
- **Trường = giá trị:** `Số lần thử lại = 2`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Luật:** Tin nhắn gửi lên `POST /chat/support/send` sau `trim()` không được rỗng (`400`); danh sách phiên `/admin/chat` sắp theo `last_message_at` giảm dần; mở phiên tự đánh dấu `is_read = true` cho tin từ phía đối diện.
  - **Phép thử đã làm:** Thử gửi tin rỗng/khoảng trắng ở cả UI và API (`P-C7-2` dòng 2, 7); thử 2 phiên khách (`Customer Demo`, `Khách VIP Demo`) với cả CSKH và Admin xác nhận thứ tự và xoá badge chưa đọc khi mở phiên (dòng 3, 5).
  - **Số lần thử lại:** 2
  - **YC liên quan:** `YC-704`, `YC-707`, `YC-708`

### LN-703
- **Work type:** Luật nghiệp vụ
- **Summary:** `[LN-703] Ma trận phân quyền API chat hỗ trợ (/chat/support/*)`
- **Trường = giá trị:** `Số lần thử lại = 2`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Luật:** Mọi API `/chat/support/*` yêu cầu JWT (`401`); `GET /chat/support/sessions` chỉ cho `admin`/`cskh` (`403`); `GET /chat/support/messages/:userId` chỉ cho `admin`/`cskh` hoặc chính `userId` (`403`); `POST /chat/support/send` có `receiver_id` khác `null` chỉ cho `admin`/`cskh` (`403`).
  - **Phép thử đã làm:** Thử `401` cho cả 3 endpoint, `403` cho `shipper` và `thukho` ở `/sessions`, `403` cho `customer` đọc tin của `vip` và gửi kèm `receiver_id` (`P-C7-2` dòng 7–8).
  - **Số lần thử lại:** 2
  - **YC liên quan:** `YC-706`, `YC-709`

---

## 3. Nghi vấn (5 NV: `NV-701` → `NV-705`)

### NV-701
- **Work type:** Nghi vấn
- **Summary:** `[NV-701] API POST /reviews chấp nhận nội dung đánh giá toàn khoảng trắng ("   ")`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Điểm chưa rõ:** Giao diện chặn `comment = "   "` (`P-C7-1` dòng 2), nhưng gọi trực tiếp `POST /reviews` với `comment: "   "` lại trả HTTP `200` và lưu vào CSDL (`review.id = 4`, `P-C7-1` dòng 7).
  - **Vì sao:** `reviews.js:35` chỉ kiểm `!comment` mà không gọi `!comment.trim()` như `OrderDetail.jsx:66`.
  - **Cách xử lý:** Đưa vào TC lớp không hợp lệ ở B6 để báo lỗi ở B11.
  - **Ảnh hưởng:** Cho phép tạo đánh giá rác trống nội dung hiển thị lên trang sản phẩm.
  - **YC liên quan:** `YC-702`

### NV-702
- **Work type:** Nghi vấn
- **Summary:** `[NV-702] API POST /reviews cho phép đánh giá sản phẩm khi đơn hàng chưa hoàn thành (H-14)`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Điểm chưa rõ:** Gọi `POST /reviews` cho đơn `#6` đang ở trạng thái `pending` trả HTTP `200` (`review.id = 3`, `P-C7-1` dòng 6).
  - **Vì sao:** `reviews.js:31-51` không truy vấn bảng `orders` để kiểm tra `status === 'completed'`.
  - **Cách xử lý:** Thiết kế TC ưu tiên Cao ở B6 để làm căn cứ báo lỗi ở B11 (căn cứ `YC-703` mức `Có tài liệu`).
  - **Ảnh hưởng:** Khách có thể đánh giá khống sản phẩm khi chưa từng nhận hàng hoặc đơn đã bị huỷ.
  - **YC liên quan:** `YC-703`

### NV-703
- **Work type:** Nghi vấn
- **Summary:** `[NV-703] Lỗ hổng IDOR và thiếu kiểm vai ở POST /reviews: đánh giá được đơn của người khác và shipper gọi được API`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Điểm chưa rõ:** `customer@gmail.com` gửi đánh giá cho đơn `#5` của `vip@gmail.com` thành công (`review.id = 7`); `shipper@gmail.com` gửi đánh giá cho đơn `#3` của `customer@gmail.com` thành công (`review.id = 8`, `P-C7-1` dòng 8).
  - **Vì sao:** `reviews.js:31-51` dùng `authMiddleware()` không giới hạn vai `customer` và không kiểm tra `orders.user_id === req.user.id` hay sản phẩm có thuộc `order_items` của đơn đó không.
  - **Cách xử lý:** Thiết kế TC bảo mật API ưu tiên Cao ở B6 để báo lỗi mức Cao/Nghiêm trọng ở B11 (căn cứ `YC-703` mức `Có tài liệu`).
  - **Ảnh hưởng:** Bất kỳ tài khoản nào cũng có thể spam đánh giá giả mạo bằng mã đơn hàng của người khác.
  - **YC liên quan:** `YC-703`

### NV-704
- **Work type:** Nghi vấn
- **Summary:** `[NV-704] Nút FloatingChat không hiển thị badge số tin chưa đọc khi khách đang đóng khung chat`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Điểm chưa rõ:** Khi `customer@gmail.com` đóng khung `FloatingChat` và CSKH gửi thêm 2 tin (`"TEST_Tin 2"`, `"TEST_Tin 3"`), đợi hơn 5 giây nút chat nổi không hiện badge số `2` (`P-C7-2` dòng 4).
  - **Vì sao:** `FloatingChat.jsx:52-57` gọi polling `GET /chat/support/messages/:userId` mỗi 4.5 giây ngay cả khi `isOpen === false`; trong khi backend `chat.js:312-319` tự động cập nhật `is_read = true` mỗi lần API này được gọi, làm mất trạng thái chưa đọc trước khi người dùng mở khung chat.
  - **Cách xử lý:** Thiết kế TC polling & thông báo chưa đọc ở B6 để báo lỗi ở B11 (căn cứ `YC-705`).
  - **Ảnh hưởng:** Khách hàng bỏ lỡ phản hồi của CSKH khi đang thu gọn khung chat.
  - **YC liên quan:** `YC-705`

### NV-705
- **Work type:** Nghi vấn
- **Summary:** `[NV-705] Chưa kiểm thử điều hướng trực tiếp /admin/chat trên trình duyệt bằng vai shipper/thukho và chưa chụp ảnh tĩnh cho B2a`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Điểm chưa rõ:** Đã xác nhận `shipper` và `thukho` bị chặn HTTP `403` ở `GET /chat/support/sessions` và Sidebar `shipper` ẩn mục `CSKH Chat` (`P-C7-2` dòng 6, 8), nhưng chưa kiểm hành vi giao diện khi gõ thẳng URL `/admin/chat` (do quá thời gian chờ quyền điều hướng). Ngoài ra ảnh bằng chứng tĩnh sẽ chụp bổ sung khi thực thi B10.
  - **Vì sao:** `WebAdmin/src/App.jsx:23-26` dùng `allowedRoles` chung cho 4 vai nhân viên, tương tự `NV-507` (cụm C5) và `NV-205` (cụm C2).
  - **Cách xử lý:** Đưa ca truy cập trực tiếp `/admin/chat` bằng `shipper`/`thukho` vào B6 để kiểm chứng ở B10.
  - **Ảnh hưởng:** Khả năng mở khung trang rỗng khi gõ trực tiếp URL dù backend đã chặn `403`.
  - **YC liên quan:** `YC-709`

---

## 4. Phiên khám phá (2 phiên: `P-C7-1`, `P-C7-2`)

### P-C7-1
- **Work type:** Phiên khám phá
- **Summary:** `[P-C7-1] Khám phá Đánh giá sản phẩm từ chi tiết đơn hàng (US-701)`
- **Trường = giá trị:** `Ngày = 2026-12-19`; `Thời lượng phút = 23`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Hiến chương:** `HoSo_N07/nhap/C7/B2a_hien_chuong.md` mục 2. Phủ `US-701` trên WebClient (`/orders/:id`, `/product/:id`) và API `/reviews`, `/reviews/:productId`.
  - **Thời lượng thực tế:** 23 phút (`19:03 – 19:26`, ngày 19/12/2026).
  - **Phát hiện chính:** (1) UI chỉ hiện nút đánh giá ở đơn `completed`, chặn nhận xét rỗng/khoảng trắng, gửi 4 sao thành công và hiển thị công khai trên `/product/28` (`4.0`, `1 đánh giá`); (2) API chặn trùng, thiếu trường, `rating 0/6`, `order 9999` (`400`) và không token (`401`); (3) Phát hiện 3 lỗ hổng API `POST /reviews`: đánh giá được đơn `pending` (`H-14`), chấp nhận `comment: "   "`, và IDOR/thiếu kiểm vai (đánh giá được đơn của người khác và `shipper` gửi được đánh giá).
  - **YC / NV sinh ra:** `YC-701`–`YC-703`; `LN-701`; `NV-701`–`NV-703`.

### P-C7-2
- **Work type:** Phiên khám phá
- **Summary:** `[P-C7-2] Khám phá Chat hỗ trợ trực tuyến hai chiều (US-702, US-703)`
- **Trường = giá trị:** `Ngày = 2026-12-19`; `Thời lượng phút = 17`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ`
- **Labels:** `c7`
- **Description:**
  - **Hiến chương:** `HoSo_N07/nhap/C7/B2a_hien_chuong.md` mục 3. Phủ `US-702` và `US-703` trên WebClient (`FloatingChat`), WebAdmin (`/admin/chat`) và API `/chat/support/*`.
  - **Thời lượng thực tế:** 17 phút (`19:09 – 19:26`, ngày 19/12/2026).
  - **Phát hiện chính:** (1) Chat hai chiều giữa khách (`customer`, `vip`) và `cskh`/`admin` hoạt động, tìm kiếm không phân biệt hoa thường, hiển thị an toàn chuỗi `<script>alert(1)</script>`, phân quyền API `401`/`403`/`400` hoạt động đúng; (2) Phát hiện lỗi thật ở badge chưa đọc của `FloatingChat`: polling ngầm khi đóng khung chat làm backend tự đánh dấu `is_read = true` nên badge chưa đọc không hiển thị.
  - **YC / NV sinh ra:** `YC-704`–`YC-709`; `LN-702`, `LN-703`; `NV-704`, `NV-705`.

---

## 5. Liên kết cần tạo trên Jira

| Nguồn | Loại liên kết | Đích |
|---|---|---|
| `YC-701`, `YC-702`, `YC-703` | `relates to` | `P-C7-1` |
| `YC-704`, `YC-705`, `YC-706`, `YC-707`, `YC-708`, `YC-709` | `relates to` | `P-C7-2` |
| `LN-701` | `relates to` | `YC-701`, `YC-702`, `YC-703` |
| `LN-702` | `relates to` | `YC-704`, `YC-707`, `YC-708` |
| `LN-703` | `relates to` | `YC-706`, `YC-709` |
| `NV-701` | `relates to` | `YC-702` |
| `NV-702` | `relates to` | `YC-703` |
| `NV-703` | `relates to` | `YC-703` |
| `NV-704` | `relates to` | `YC-705` |
| `NV-705` | `relates to` | `YC-709` |

---

## 6. Thống kê, tự kiểm & câu hỏi cần chốt

### Thống kê cụm C7 (9 YC, 3 LN, 5 NV, 2 Phiên)
- **Theo Loại YC:** Chức năng: `4` (`YC-701`, `YC-704`, `YC-707`, `YC-708`) · Luật nghiệp vụ: `1` (`YC-702`) · Bảo mật và phân quyền: `3` (`YC-703`, `YC-706`, `YC-709`) · Giao diện: `1` (`YC-705`) · Phi chức năng: `0`.
- **Theo Mức tin cậy:** Có tài liệu: `6` (`YC-701`, `YC-703`, `YC-704`, `YC-705`, `YC-707`, `YC-708`) · Đã kiểm chứng: `1` (`YC-709`) · Suy ra từ hành vi: `2` (`YC-702`, `YC-706`) · Phỏng đoán: `0`.
- **Theo Ưu tiên kiểm thử:** Cao: `8` · Trung bình: `1` (`YC-705`) · Thấp: `0`.

### Bảng tự kiểm

| # | Tiêu chí kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đúng hệ mã cụm C7 (`YC-701…`, `LN-701…`, `NV-701…`, `P-C7-1/2`) và giá trị chọn D6 | Đạt | Đã đối chiếu A3, D3, D6 |
| 2 | Mọi YC có đủ 4 phần Description và mức tin cậy đúng `cau_hinh_nhom.md` mục 4 | Đạt | Không nâng mức khống |
| 3 | Cả 3 Story cụm C7 (`US-701`–`US-703`) đều có ≥ 1 YC `Bảo mật và phân quyền` | Đạt | `YC-703` (US-701), `YC-706` (US-702), `YC-709` (US-703) |
| 4 | Không có nội dung Mobile App và mục 9.3 (chat sản phẩm `/chat/messages/:productId`, `/chat/send`, `/chat/list`) | Đạt | Đã loại hoàn toàn |
| 5 | Phiên khám phá có `Ngày` (ISO), `Thời lượng phút`, phát hiện chính & YC/NV sinh ra | Đạt | `2026-12-19`, 23 phút & 17 phút |
| 6 | Có đầy đủ bảng liên kết mục 5 | Đạt | Khớp toàn bộ mã |

### Nguồn đã đọc
- `HoSo_N07/cau_hinh_nhom.md`, `HoSo_N07/jira/jira_config.md`, `testing-deliverables-workflow-v2.md` (A3, B2b, D2, D5, D6, D7)
- `HoSo_N07/nhap/C7/B2a_hien_chuong.md`, `B2a_ghi_chep_P-C7-1.md`, `B2a_ghi_chep_P-C7-2.md`
- `OmniMart_BTL-main/README.md`, `OmniMart_BTL-main/BaoCao_OmniMart_CNPM.docx`
- `reviews.js`, `chat.js`, `OrderDetail.jsx`, `ProductDetail.jsx`, `FloatingChat.jsx`, `ChatSupport.jsx`, `WebAdmin/src/App.jsx`, `seed_qa.sql`

### Câu hỏi cần chốt
1. **YC Phi chức năng cho chat thời gian thực (polling):** CNPM mục 2.2 (tr. 9) nêu cơ chế Polling và `FloatingChat.jsx:53` / `ChatSupport.jsx:85` đặt chu kỳ 2–4.5 giây; nhóm có muốn chốt 1 YC `Phi chức năng` về độ trễ cập nhật tin nhắn (VD ≤ 5 giây trong môi trường local) ở B2d không?
2. **Đơn `cancelled` trên UI đánh giá:** Do CSDL tại thời điểm chạy phiên `P-C7-1` không còn đơn ở trạng thái `cancelled` (đã thay đổi từ lượt trước), nhánh UI đơn `cancelled` sẽ được kiểm lại sau khi reset `seed_qa.sql` ở B10.
