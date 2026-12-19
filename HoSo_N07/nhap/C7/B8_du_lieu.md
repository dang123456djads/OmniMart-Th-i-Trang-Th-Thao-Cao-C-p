---
buoc: B8
cum: C7
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Bỏ qua theo yêu cầu chủ nhóm
---

# B8 – Dữ liệu kiểm thử – Cụm C7 (Đánh giá & chat hỗ trợ)

> Parent chung: Epic `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`). Assignee: `Phan Anh Nguyễn`. Labels: `c7`.
> Tuân thủ tái sử dụng `Bộ dữ liệu` đã có trên Jira (`DL-301`, `DL-303`, `DL-501`, `DL-502`) và chỉ tạo mới 2 bộ dữ liệu đặc thù cụm C7 (`DL-701`, `DL-702`). KHÔNG sửa `seed_qa.sql`.

---

## 1. Bộ dữ liệu tái sử dụng từ các cụm khác (chỉ thêm liên kết `relates to`)

| Mã DL | Jira key | Nội dung tái sử dụng cho C7 | Liên kết tới TC cụm C7 |
|---|---|---|---|
| `DL-301` | `OMNI-499` | Tài khoản `customer@gmail.com` và `vip@gmail.com` (`seed_qa.sql:36-37`) | `TC-701`, `TC-702`, `TC-703`, `TC-704`, `TC-705`, `TC-706`, `TC-707`, `TC-708`, `TC-709`, `TC-710`, `TC-711`, `TC-712`, `TC-713`, `TC-714` |
| `DL-303` | `OMNI-501` | Sản phẩm `[QA] Tồn kho & biến thể` (`/product/28`, có `rating = 0, rating_count = 0` sau seed, `seed_qa.sql:89, 129-130`) | `TC-701`, `TC-703`, `TC-704`, `TC-705`, `TC-707`, `TC-708` |
| `DL-501` | `OMNI-556` | Tài khoản nhân viên `cskh@gmail.com`, `dang@gmail.com`, `shipper@gmail.com`, `thukho@gmail.com` (`seed_qa.sql:31-35`) | `TC-708`, `TC-711`, `TC-713`, `TC-714`, `TC-715` |
| `DL-502` | `OMNI-557` | 5 đơn hàng mẫu: `#1` (`pending`), `#2` (`shipped`), `#3` (`completed`), `#4` (`cancelled`) của `customer`; `#5` (`pending`) của `vip` (`seed_qa.sql:154-179`) | `TC-701`, `TC-702`, `TC-703`, `TC-704`, `TC-705`, `TC-706`, `TC-707`, `TC-708` |

---

## 2. Bộ dữ liệu tạo mới cụm C7 (2 DL: `DL-701`, `DL-702`)

### DL-701
- **Work type:** Bộ dữ liệu
- **Summary:** `[DL-701] Bộ dữ liệu và payload API kiểm thử đánh giá sản phẩm (POST /reviews, hợp lệ và biên/lỗi)`
- **Trường:** `Phải dọn = Có`; `Riêng tư = Không`; `Assignee = Phan Anh Nguyễn`; `Parent = OMNI-66`; `Labels = c7`
- **Liên kết (`relates to`):** `TC-701`, `TC-702`, `TC-703`, `TC-704`, `TC-705`, `TC-707`, `TC-708`
- **Description:**
  - **Dùng cho ca:** `TC-701`, `TC-702`, `TC-703`, `TC-704`, `TC-705`, `TC-707`, `TC-708`.
  - **Bảng / màn hình:** `/orders/:id` (modal Viết đánh giá), `/product/28`, `POST /reviews`, bảng `reviews` và `products` (`rating`, `rating_count`).
  - **Nội dung (giá trị cụ thể):**
    - Hợp lệ (`TC-701`): `{"product_id":28,"order_id":3,"rating":4,"comment":"TEST_Chất lượng vải tốt, đúng mô tả"}`.
    - Nhận xét rỗng / khoảng trắng (`TC-702`, `TC-703`): `comment = ""`, `comment = "   "`, và payload thiếu trường `comment`: `{"product_id":28,"order_id":3,"rating":5}`.
    - Số sao ngoài biên (`TC-704`): `rating = 0` và `rating = 6` trên `product_id = 28, order_id = 3`.
    - Đánh giá trùng & đơn không tồn tại (`TC-705`): gửi lại `(product_id = 28, order_id = 3)` sau `TC-701`; `order_id = 9999`.
    - Đơn chưa hoàn thành H-14 (`TC-707`): `{"product_id":28,"order_id":1,"rating":5,"comment":"TEST_H14"}`.
    - Phân quyền & IDOR (`TC-708`): không token; token `customer` gửi `order_id = 5` (đơn của `vip`); token `shipper` gửi `order_id = 3`.
  - **Cách tạo:** Chạy `seed_qa.sql` (khối 1 dòng 16–19 xoá sạch `reviews`; khối 5 dòng 129–130 reset `rating = 0, rating_count = 0`; khối 7 dòng 154–179 tạo đơn `#1`..`#5`). Nhập tay trên modal `/orders/3` hoặc gửi qua PowerShell `Invoke-RestMethod` tới `POST http://localhost:3000/reviews`.
  - **Cách dọn:** Chạy lại `seed_qa.sql` để `truncate public.reviews` và đặt lại `rating = 0, rating_count = 0` trên các sản phẩm `[QA]`.
  - **Phụ thuộc thời gian:** Không phụ thuộc thời gian; chỉ phụ thuộc thứ tự chạy `TC-705` sau `TC-701` (để kiểm tra đánh giá trùng).

### DL-702
- **Work type:** Bộ dữ liệu
- **Summary:** `[DL-702] Bộ dữ liệu tin nhắn chat hỗ trợ (tiền tố TEST_, payload XSS, khoảng trắng và từ khoá tìm kiếm)`
- **Trường:** `Phải dọn = Có`; `Riêng tư = Không`; `Assignee = Phan Anh Nguyễn`; `Parent = OMNI-66`; `Labels = c7`
- **Liên kết (`relates to`):** `TC-709`, `TC-710`, `TC-711`, `TC-712`, `TC-713`, `TC-714`, `TC-715`
- **Description:**
  - **Dùng cho ca:** `TC-709`, `TC-710`, `TC-711`, `TC-712`, `TC-713`, `TC-714`, `TC-715`.
  - **Bảng / màn hình:** `FloatingChat` (`http://localhost:5174`), `/admin/chat` (`http://localhost:5173`), `GET /chat/support/sessions`, `GET /chat/support/messages/:customerId`, `POST /chat/support/send`, bảng `messages`.
  - **Nội dung (giá trị cụ thể):**
    - Tin nhắn có thẻ XSS (`TC-709`): `"TEST_Xin chào CSKH <script>alert(1)</script>"`.
    - Tin nhắn rỗng / khoảng trắng (`TC-710`, `TC-714`): `""`, `"   "`, body API `{"receiver_id":null,"message":"   "}`.
    - Tin nhắn polling / badge (`TC-711`): `"TEST_Tin 1"`, `"TEST_Tin 2"`, `"TEST_Tin 3"`.
    - Tin nhắn phản hồi CSKH (`TC-714`): `"TEST_Chào bạn, đơn #1 đang chờ xử lý"`.
    - Từ khoá tìm kiếm phiên (`TC-713`): `"Customer"`, `"customer"`, `"KhongTonTai"`.
    - Phân quyền & IDOR (`TC-712`, `TC-715`): không token; token `customer` gọi `GET /chat/support/messages/<vip_id>` và `POST /chat/support/send` kèm `receiver_id: <vip_id>`; token `shipper` và `thukho` gọi `GET /chat/support/sessions`.
  - **Cách tạo:** Chạy `seed_qa.sql` (khối 1 dòng 16–19 xoá sạch `messages`). Với `TC-711`, `TC-713`, `TC-714`, gửi sẵn 1 tin tiền tố `TEST_` từ `customer@gmail.com` (và 1 tin sau từ `vip@gmail.com` cho `TC-713`) bằng `FloatingChat` hoặc `POST /chat/support/send`.
  - **Cách dọn:** Chạy lại `seed_qa.sql` để `truncate public.messages` xoá toàn bộ tin nhắn `TEST_`.
  - **Phụ thuộc thời gian:** Không phụ thuộc ngày/giờ lịch; `TC-711` cần quan sát chu kỳ polling 3–5 giây và `TC-713` cần `vip@gmail.com` gửi tin sau `customer@gmail.com` để kiểm tra thứ tự mới nhất lên đầu.

---

## 3. Thiếu dữ liệu
- **Thiếu phiên chat hỗ trợ có sẵn trong `seed_qa.sql`:** Khối 1 (`seed_qa.sql:16-19`) `truncate` toàn bộ bảng `public.messages` và không chèn tin nhắn mẫu nào. Do đó, trước khi chạy `TC-711`, `TC-713`, `TC-714`, người thực thi cần tạo nhanh 1 tin nhắn từ `customer@gmail.com` (và 1 tin từ `vip@gmail.com` cho `TC-713`) với tiền tố `TEST_` qua `FloatingChat` hoặc `POST /chat/support/send` (KHÔNG sửa `seed_qa.sql`).
