---
buoc: B5
cum: C7
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B5 – Phân tích đầu vào, Bảng quyết định & Chuyển trạng thái – Cụm C7 (Đánh giá & chat hỗ trợ)

> Parent chung: Epic `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`). Assignee: `Phan Anh Nguyễn`. Labels: `c7`.

---

## 1. Phân tích đầu vào (3 PT: `PT-701` → `PT-703`)

### PT-701
- **Work type:** Phân tích đầu vào
- **Summary:** `[PT-701] Số sao đánh giá sản phẩm (rating trong miền 1–5)`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`)
- **Labels:** `c7`
- **Liên kết:** `relates to` `YC-701`, `YC-702`
- **Description:**
 - **Điều kiện:** Trường `rating` khi gửi chức năng đánh giá sản phẩm (ràng buộc `CHECK (rating >= 1 AND rating <= 5)` trong CSDL và 5 nút chọn sao trên ).
 - **Miền hợp lệ:** Số nguyên trong `[1, 5]`, bước nhảy `1`.
 - **Lớp hợp lệ:** `LH-1`: `rating ∈ {1, 2, 3, 4, 5}`.
 - **Lớp không hợp lệ:**
 - `LKH-1`: `rating < 1` (VD `0`, `-1`).
 - `LKH-2`: `rating > 5` (VD `6`).
 - `LKH-3`: Thiếu `rating` / `null` (`từ chối do dữ liệu không hợp lệ`).
 - **Giá trị biên (3 điểm mỗi biên):**
 - Biên dưới (`1`): `0` (không hợp lệ), `1` (hợp lệ), `2` (hợp lệ).
 - Biên trên (`5`): `4` (hợp lệ), `5` (hợp lệ), `6` (không hợp lệ).
 - **Giá trị đại diện:** `4` (luồng chính UI), `0` và `6` (ngoài biên dịch vụ hệ thống), `null` (thiếu trường).
 - **Ca tương ứng:** *(điền ở B6)*

### PT-702
- **Work type:** Phân tích đầu vào
- **Summary:** `[PT-702] Nội dung nhận xét (comment) và mã đơn hàng (order_id) khi gửi đánh giá`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`)
- **Labels:** `c7`
- **Liên kết:** `relates to` `YC-701`, `YC-702`, `YC-703`
- **Description:**
 - **Điều kiện:** Trường `comment` và `order_id` gửi qua modal trang chi tiết đơn hàng và chức năng đánh giá sản phẩm.
 - **Miền hợp lệ:** `comment` là chuỗi có ký tự khác khoảng trắng (`comment.trim.length > 0`); `order_id` là mã đơn hàng `completed` thuộc `req.user.id` và chưa từng được đánh giá cho `(user_id, product_id, order_id)`.
 - **Lớp hợp lệ:**
 - `LH-1`: `comment` tiếng Việt hợp lệ + đơn `#3` (`completed`, thuộc `customer@gmail.com`, chưa đánh giá).
 - **Lớp không hợp lệ:**
 - `LKH-1`: `comment = ""` hoặc thiếu trường `comment`.
 - `LKH-2`: `comment = " "` (toàn khoảng trắng – UI chặn, dịch vụ hệ thống hiện không `trim` – `NV-701`).
 - `LKH-3`: Đánh giá trùng cùng `(user, product, order)` trên đơn `#3`.
 - `LKH-4`: `order_id = 9999` không tồn tại.
 - `LKH-5`: `order_id` ở trạng thái chưa hoàn thành (đơn `#1` `pending` – `` / `NV-702`).
 - `LKH-6`: `order_id = 5` thuộc `vip@gmail.com` (không phải chủ đơn – `NV-703`).
 - **Giá trị biên:** Chuỗi `""` (độ dài 0), `" "` (chỉ khoảng trắng), `order_id = 9999`.
 - **Giá trị đại diện:** `"TEST_Chất lượng vải tốt, đúng mô tả"`, `""`, `" "`, `order_id = 3, 1, 5, 9999`.
 - **Ca tương ứng:** *(điền ở B6)*

### PT-703
- **Work type:** Phân tích đầu vào
- **Summary:** `[PT-703] Nội dung tin nhắn hỗ trợ (message) và từ khoá tìm kiếm phiên chat`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`)
- **Labels:** `c7`
- **Liên kết:** `relates to` `YC-704`, `YC-707`, `YC-708`
- **Description:**
 - **Điều kiện:** Tin nhắn gửi qua hộp chat hỗ trợ nổi, trang hỗ trợ chat CSKH và chức năng chat hỗ trợ trực tuyến; ô tìm kiếm tên khách hàng trên trang hỗ trợ chat CSKH.
 - **Miền hợp lệ:** `message.trim.length > 0`; từ khoá tìm kiếm là chuỗi bất kỳ so khớp không phân biệt hoa thường.
 - **Lớp hợp lệ:**
 - `LH-1`: Tin nhắn văn bản tiếng Việt thông thường (`"TEST_Xin chào CSKH, tôi cần hỏi đơn #1"`).
 - `LH-2`: Tin nhắn chứa ký tự đặc biệt / thẻ HTML (`"TEST_VIP cần hỗ trợ <script>alert(1)< chức năng tương ứng>"` – phải hiển thị text an toàn, không thực thi XSS).
 - `LH-3`: Từ khoá khớp tên khách không phân biệt hoa thường (`"Customer"`, `"customer"`).
 - `LH-4`: Từ khoá không khớp phiên nào (`"KhongTonTai"` → `"Không tìm thấy cuộc trò chuyện nào"`).
 - **Lớp không hợp lệ:**
 - `LKH-1`: `message = ""` (UI vô hiệu hoá nút gửi, dịch vụ hệ thống `400`).
 - `LKH-2`: `message = " "` toàn khoảng trắng (UI vô hiệu hoá nút gửi, dịch vụ hệ thống `từ chối do dữ liệu không hợp lệ`).
 - **Giá trị biên:** Chuỗi rỗng `""`, chuỗi khoảng trắng `" "`, chuỗi chứa `<script>`.
 - **Giá trị đại diện:** `"TEST_Xin chào CSKH, tôi cần hỏi đơn #1"`, `"TEST_VIP cần hỗ trợ <script>alert(1)< chức năng tương ứng>"`, `" "`, `"Customer"`, `"customer"`, `"KhongTonTai"`.
 - **Ca tương ứng:** *(điền ở B6)*

---

## 2. Bảng quyết định & Chuyển trạng thái (bổ sung vào Description của `KB-703`, `KB-705`, `KB-706`)

### Bảng chuyển trạng thái & quyết định cho `KB-703` (`OMNI-552`) – Điều kiện đánh giá đơn hàng
- **Trạng thái đơn hàng × Hành động đánh giá:**

| Trạng thái đơn | UI trang chi tiết đơn hàng (nút "Viết đánh giá") | chức năng đánh giá sản phẩm (kỳ vọng theo `YC-703`) | Hành vi hiện tại của mã |
|---|---|---|---|
| `pending` | Không hiện | Từ chối (`400`) | Chấp nhận (`200` – `` / `NV-702`) |
| `paid` | Không hiện | Từ chối (`400`) | Chấp nhận (`200` – chưa kiểm trạng thái) |
| `shipped` | Không hiện | Từ chối (`400`) | Chấp nhận (`200` – chưa kiểm trạng thái) |
| `cancelled` | Không hiện | Từ chối (`400`) | Chấp nhận (`200` – chưa kiểm trạng thái) |
| `completed` (chưa đánh giá) | Hiện nút `"Viết đánh giá"` | Cho phép (`200`), chuyển `"Đã đánh giá"` | Cho phép (`200`) |
| `completed` (đã đánh giá) | Hiện nhãn `"Đã đánh giá"` | Từ chối trùng (`400`) | Từ chối (`400`) |

- **Bảng quyết định phân quyền chức năng đánh giá sản phẩm (8 luật trước gộp → 4 luật sau gộp):**

| Điều kiện / Hành động | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| Có phiên đăng nhập hợp lệ | Không | Có | Có | Có |
| Vai là `customer` và là chủ đơn | — | Không (`shipper` / đơn `#5` của VIP) | Có | Có |
| Đơn ở trạng thái `completed` | — | — | Không (`pending`) | Có |
| **Kết quả mong đợi** | `từ chối do chưa đăng nhập` | `từ chối do không đủ quyền` *(mã hiện trả `200` – `NV-703`)* | `400` *(mã hiện trả `200` – `NV-702`)* | `200 Review submitted` |

### Bảng quyết định cho `KB-705` (`OMNI-554`) – Phân quyền chat phía khách
- **Số luật trước gộp:** `2 × 2 × 2 = 8` luật → **Sau gộp:** `4` luật.

| Điều kiện / Hành động | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| Đã đăng nhập (phiên đăng nhập) | Không | Có (`customer`) | Có (`customer`) | Có (`customer`) |
| Đọc dịch vụ nghiệp vụ tương ứng của chính mình | — | Không (`vip_id`) | Có | Có |
| Gửi dịch vụ nghiệp vụ tương ứng với `receiver_id = null` | — | — | Không (truyền `vip_id`) | Có (`null`) |
| **Kết quả mong đợi** | UI hiện link trang đăng nhập; dịch vụ hệ thống `từ chối do chưa đăng nhập` | `từ chối do không đủ quyền không đủ quyền truy cập` | `từ chối do không đủ quyền` (không có quyền phản hồi) | `200`, gửi/đọc thành công |

### Bảng quyết định cho `KB-706` (`OMNI-555`) – Phân quyền trang hỗ trợ chat CSKH & chức năng chat hỗ trợ trực tuyến
- **Số luật trước gộp:** `2 × 2 = 4` luật → **Sau gộp:** `3` luật.

| Điều kiện / Hành động | L1 | L2 | L3 |
|---|---|---|---|
| Đã đăng nhập (phiên đăng nhập) | Không | Có | Có |
| Vai thuộc `admin` / `cskh` | — | Không (`shipper`, `thukho`, `customer`) | Có (`cskh`, `admin`) |
| **Kết quả mong đợi** | `từ chối do chưa đăng nhập` | Sidebar ẩn `CSKH Chat`; dịch vụ hệ thống `từ chối do không đủ quyền` | Mở trang hỗ trợ chat CSKH, xem phiên & phản hồi (`200`) |

---

## 3. Tự kiểm
- Mỗi điều kiện đầu vào quan trọng cụm C7 có `PT-701`–`PT-703`, dùng đúng dữ liệu.
- Đủ bảng quyết định và bảng chuyển trạng thái cho `KB-703`, `KB-705`, `KB-706`.
- Không có nội dung Mobile App hay chat theo sản phẩm (mục 9.3).