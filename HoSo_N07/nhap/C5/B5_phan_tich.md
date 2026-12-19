---
buoc: B5
cum: C5
nguoi_viet: Đặng Hải Đăng
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# B5 – Phân tích đầu vào, bảng quyết định, chuyển trạng thái – Cụm C5 Vòng đời đơn hàng

Bản nháp này viết từ snapshot Jira lấy lúc 21:00 ngày 19/12/2026 (J-PULL, 259 work item). Căn cứ gồm:
- 17 YC từ YC-501 đến YC-517, LN-501 đến LN-504.
- 17 kịch bản KB-501 đến KB-517 (OMNI-270 đến 306, tổng 31 ca dự kiến).
- Mã backend `orders.js`, `admin.js`, `shipper.js`, `middlewares/auth.js`.
- Mã giao diện `WebAdmin/src/pages/Orders.jsx`, `ShipperPortal.jsx`, `Dashboard.jsx`.
- Seed `MobileApp/backend/supabase/seed_qa.sql`.

Bản này gồm ba phần:
- Mục 1: 8 phân tích đầu vào PT-501 đến PT-508.
- Mục 2: bảng quyết định của 4 kịch bản loại Bảng quyết định.
- Mục 3: bảng chuyển trạng thái đơn hàng dùng chung cho 7 kịch bản loại Chuyển trạng thái.

Mục 2 và mục 3 sẽ được chép vào Description của kịch bản tương ứng khi J-PUSH (hành động "sửa" KB). Mục 4 đề xuất 2 NV mới cho những chuyển mà mã cho phép nhưng CNPM không mô tả.

Kết quả mong đợi lấy theo YC và LN. Chỗ nào chỉ biết hành vi từ mã thì ghi "theo mã" và không dùng để kết luận lỗi. Mọi PT có work type Phân tích đầu vào, Parent là Epic `[C5] Vòng đời đơn hàng` (OMNI-64), Assignee là Đặng Hải Đăng, Labels là `c5`. Mục "Ca tương ứng" điền ở B6, chép lại từ Jira.

## 1. Phân tích đầu vào

### PT-501 – Mã đơn trong đường dẫn và API

- **Summary:** `[PT-501] Mã đơn hàng trong đường dẫn /orders/:id và các API đổi trạng thái`
- **Điều kiện.** Mã đơn `:id` mà customer, nhân viên hoặc shipper đưa vào đường dẫn `/orders/:id`, `PUT /orders/:id/status`, `PUT /admin/orders/:id/status`, `PUT /shipper/orders/:id/claim`, `PUT /shipper/orders/:id/complete`.
- **Miền hợp lệ.** Số nguyên dương, bước 1, là mã một đơn đang có trong CSDL. Sau seed có đơn 1 đến 5 (`seed_qa.sql:162-170`, `setval` = 5).
- **Lớp hợp lệ.**
  - V1: đơn tồn tại và thuộc người gọi (customer).
  - V2: đơn tồn tại, người gọi là nhân viên hoặc shipper được phép.
- **Lớp không hợp lệ.**
  - X1: đơn tồn tại nhưng thuộc người khác (customer mở đơn 5 của vip).
  - X2: số nguyên dương nhưng không có đơn (9999).
  - X3: 0 hoặc số âm.
  - X4: không phải số ("abc").
- **Giá trị biên.**
  - Biên dưới: 0 (dưới, không hợp lệ), 1 (tại), 2 (trên).
  - Biên trên: 4 (dưới), 5 (tại, đơn lớn nhất sau seed), 6 (trên, chưa có đơn nếu chưa đặt thêm).
- **Giá trị đại diện.** 1 (pending của customer), 3 (completed), 5 (đơn của vip), 9999.
- **Kết quả mong đợi theo YC.**
  - Đơn không thuộc mình thì không hiện chi tiết (YC-503) và API hủy trả 403 (YC-505).
  - Đơn không tồn tại khi shipper nhận thì trả 404 (YC-512).
- **Theo mã, chưa có YC.**
  - API hủy của khách trả 404 "Đơn hàng không tồn tại" (`orders.js:257-259`).
  - Shipper nhận hoặc hoàn tất trả 442 (`shipper.js:89`, `shipper.js:135`).
  - API quản trị trả 500 "Không thể cập nhật trạng thái đơn hàng" vì `.single()` lỗi (`admin.js:682-684`).
  - Với X4, ba API trên đi vào cùng nhánh lỗi như X2.
- **Ca tương ứng.** V1 đơn của mình: TC-502, TC-503, TC-509. V2 nhân viên, shipper: TC-515, TC-521, TC-522. X1 đơn của người khác: TC-505, TC-508. X2 đơn 9999: TC-523. X3, X4 và biên 0, 6 chưa có ca, để khám phá. Ngày 19/12/2026 nhóm chốt giữ 31 ca theo giới hạn của B4.
- **Liên kết:** YC-502, YC-503, YC-505, YC-508, YC-512, YC-514.

### PT-502 – Trạng thái khách gửi khi hủy đơn

- **Summary:** `[PT-502] Giá trị status khách gửi lên API hủy đơn`
- **Điều kiện.** Trường `status` trong body `PUT /orders/:id/status` (`orders.js:246-249`).
- **Miền hợp lệ.** Chuỗi, chỉ đúng một giá trị `cancelled`.
- **Lớp hợp lệ.** V1: `"cancelled"`.
- **Lớp không hợp lệ.**
  - X1: trạng thái có thật khác cancelled (`"pending"`, `"shipped"`, `"completed"`, `"paid"`).
  - X2: viết hoa khác (`"Cancelled"`, `"CANCELLED"`).
  - X3: chuỗi rỗng `""`.
  - X4: thiếu trường `status`.
  - X5: sai kiểu (số `1`, `null`).
- **Giá trị biên.** Không có biên số. Biên chuỗi: `"cancelled"` (tại), `"cancelle"` (thiếu một ký tự), `"cancelled "` (thừa khoảng trắng).
- **Giá trị đại diện.** `"cancelled"`, `"completed"`, `""`.
- **Kết quả mong đợi theo YC.** Mọi lớp không hợp lệ bị từ chối 400 "Chỉ được hủy đơn" và đơn giữ nguyên trạng thái (YC-505, Phỏng đoán; `orders.js:247-249` so sánh chuỗi tuyệt đối).
- **Ca tương ứng.** V1 `"cancelled"`: TC-508, TC-509, TC-530. X1 đến X5 chưa có ca, để khám phá, vì B4 đã bỏ ca R2 của KB-505. Ngày 19/12/2026 nhóm chốt giữ 31 ca theo giới hạn của B4.
- **Liên kết:** YC-505.

### PT-503 – Trạng thái nhân viên gửi khi đổi trạng thái đơn

- **Summary:** `[PT-503] Giá trị status nhân viên gửi lên API quản trị đổi trạng thái đơn`
- **Điều kiện.** Trường `status` trong body `PUT /admin/orders/:id/status` (`admin.js:645-651`).
- **Miền hợp lệ.**
  - Theo mã: chuỗi thuộc danh sách `pending`, `shipped`, `completed`, `cancelled`.
  - Theo YC-508: còn phụ thuộc trạng thái hiện tại, xem bảng chuyển trạng thái ở mục 3.
- **Lớp hợp lệ.** V1: một trong bốn giá trị và là bước đi tiếp hợp lệ từ trạng thái hiện tại.
- **Lớp không hợp lệ.**
  - X1: giá trị ngoài danh sách nhưng là trạng thái có trong CHECK của schema (`"paid"`).
  - X2: chuỗi lạ (`"abc"`).
  - X3: viết hoa khác (`"Shipped"`).
  - X4: rỗng hoặc thiếu trường.
  - X5: thuộc danh sách nhưng là bước lùi hoặc bỏ bước (completed về pending, pending thẳng sang completed).
- **Giá trị biên.** Không có biên số.
- **Giá trị đại diện.** `"shipped"` từ pending, `"paid"`, `"pending"` từ completed.
- **Kết quả mong đợi.**
  - X1 đến X4 bị 400 "Trạng thái không hợp lệ" (`admin.js:650-653`).
  - X5 bị từ chối và đơn giữ nguyên (YC-508, Phỏng đoán, NV-506).
- **Ca tương ứng.** V1 bước hợp lệ: TC-512, TC-513, TC-514. X5 bước lùi hoặc bỏ bước: TC-515, TC-516. X1 `"paid"`, X2 `"abc"`, X3 hoa thường, X4 rỗng chưa có ca, để khám phá. Ngày 19/12/2026 nhóm chốt giữ 31 ca theo giới hạn của B4.
- **Liên kết:** YC-507, YC-508.

### PT-504 – Chuỗi tìm kiếm đơn trên WebAdmin

- **Summary:** `[PT-504] Chuỗi tìm kiếm ở trang quản lý đơn hàng`
- **Điều kiện.** Ô tìm kiếm ở `/admin/orders`. Bộ lọc chạy ở giao diện: mã đơn chứa chuỗi tìm, hoặc tên khách chứa chuỗi tìm không phân biệt hoa thường (`Orders.jsx:47-52`).
- **Miền hợp lệ.** Chuỗi bất kỳ, kể cả rỗng.
- **Lớp hợp lệ.**
  - V1: rỗng, hiện mọi đơn.
  - V2: khớp mã đơn (`"3"`).
  - V3: khớp một phần tên khách, chữ thường (`"customer"`, tên seed là "Customer Demo").
  - V4: khớp tên nhưng khác hoa thường (`"Customer"`, `"CUSTOMER"`).
- **Lớp không hợp lệ.**
  - X1: không khớp đơn nào (`"zzz"`), mong đợi bảng ghi "Không tìm thấy đơn hàng nào".
  - X2: tìm theo email (`"customer@gmail.com"`), YC-506 không hứa tìm theo email nên mong đợi không ra kết quả.
- **Giá trị biên.** Độ dài chuỗi: 0 (rỗng), 1 (`"3"`), 2 (`"3 "` có khoảng trắng thừa, mong đợi CHƯA CÓ CĂN CỨ).
- **Giá trị đại diện.** `""`, `"3"`, `"customer"`, `"Customer"`, `"zzz"`.
- **Lưu ý.** `"1"` khớp mọi mã đơn có chữ số 1 (1, 10, 11…), vì bộ lọc dùng "chứa" chứ không so bằng. Sau seed chỉ có đơn 1 đến 5 nên chưa thấy. Đây là hành vi theo mã, YC-506 không nói rõ.
- **Ca tương ứng.** V1, V2: TC-510. V3, V4: TC-511. X1 không khớp và X2 email chưa có ca, để khám phá. Ngày 19/12/2026 nhóm chốt giữ 31 ca theo giới hạn của B4.
- **Liên kết:** YC-506.

### PT-505 – Token và vai của người gọi API đơn hàng

- **Summary:** `[PT-505] Header Authorization và vai người gọi các API đơn hàng`
- **Điều kiện.** Header `Authorization: Bearer <token>` gửi tới `/orders`, `/admin/orders`, `/admin/dashboard`, `/shipper/*`. Middleware xử lý ở `middlewares/auth.js:8-23`.
- **Miền hợp lệ.** Token JWT do `/auth/login` cấp, chưa hết hạn 7 ngày, vai nằm trong danh sách vai của API.
- **Lớp hợp lệ.** V1: token đúng, vai được phép (bảng vai ở mục 2.3 và 2.4).
- **Lớp không hợp lệ.**
  - X1: thiếu header, mong đợi 401 "Unauthorized".
  - X2: header có nhưng token sai hoặc bị sửa, mong đợi 401 "Invalid token".
  - X3: token đúng nhưng vai không được phép, mong đợi 403 "Forbidden".
- **Giá trị biên.** Thời hạn token 7 ngày (D2). Không kiểm ở bản này vì không đổi được giờ máy chủ, ghi vào câu hỏi số 3.
- **Giá trị đại diện.** Token của customer, cskh, shipper, admin; chuỗi `"Bearer abc"`.
- **Kết quả mong đợi theo YC.** YC-503, YC-505, YC-509, YC-515, YC-517.
- **Ca tương ứng.** V1 token đúng, vai được phép: phần lớn các ca của C5. X3 vai không được phép: TC-517, TC-518, TC-527. X1 thiếu header và X2 token sai chưa có ca, để khám phá, vì B4 đã bỏ ca 401. Ngày 19/12/2026 nhóm chốt giữ 31 ca theo giới hạn của B4.
- **Liên kết:** YC-503, YC-505, YC-509, YC-515, YC-517.

### PT-506 – Số đơn chờ xử lý trên dashboard

- **Summary:** `[PT-506] Số đơn pending hiển thị ở ô Đơn hàng chờ xử lý`
- **Điều kiện.** Ô "Đơn hàng chờ xử lý" ở `/admin` (`Dashboard.jsx:140`), lấy từ `pendingOrders` (`admin.js:31`, `admin.js:70`).
- **Miền hợp lệ.** Số nguyên ≥ 0, bước 1, bằng số đơn có status pending.
- **Lớp hợp lệ.**
  - V1: không có đơn pending, ô ghi 0.
  - V2: có ít nhất 1 đơn pending, ô ghi đúng số đó.
- **Lớp không hợp lệ.** Không có, vì đây là số do hệ thống tính.
- **Giá trị biên.** Biên 0 có ba điểm:
  - dưới: không tạo được.
  - tại: 0, sau khi đơn 1 bị hủy và đơn 5 được nhận.
  - trên: 1, sau khi chỉ hủy đơn 1.
- **Giá trị đại diện.** 2 (ngay sau seed: đơn 1 và đơn 5).
- **Kết quả mong đợi theo YC.** Ô bằng số đơn pending hiện có (YC-516). NV-515 ghi ô này luôn là 0. Mã đọc `.length` của kết quả `head: true`, không có danh sách.
- **Ca tương ứng.** Giá trị 2: TC-529. Giá trị 1, trên biên 0: TC-530. Giá trị 0, tại biên, chưa có ca, để khám phá. Ngày 19/12/2026 nhóm chốt giữ 31 ca theo giới hạn của B4.
- **Liên kết:** YC-516.

### PT-507 – Doanh thu trên dashboard

- **Summary:** `[PT-507] Giá trị ô Doanh thu theo các đơn đã hoàn thành`
- **Điều kiện.** Ô "Doanh thu" ở `/admin` hiển thị `totalRevenue`, là tổng `total_price` của đơn có status completed (`admin.js:30`, `admin.js:35`, `Dashboard.jsx:72`).
- **Miền hợp lệ.** Số tiền VND ≥ 0, bước 1.
- **Lớp hợp lệ.**
  - V1: đơn completed được cộng.
  - V2: đơn pending, shipped, cancelled không được cộng.
- **Lớp không hợp lệ.** Không có, vì đây là số do hệ thống tính.
- **Giá trị biên.** Số đơn completed:
  - 0: doanh thu 0₫. Cần dọn dữ liệu, chưa làm ở L1.
  - 1: ngay sau seed, đơn 3, doanh thu 330,000₫.
  - 2: sau khi hoàn tất thêm đơn 1, doanh thu 660,000₫.
- **Giá trị đại diện.** 330,000₫ sau seed. Hủy đơn 1 thì vẫn 330,000₫.
- **Kết quả mong đợi theo YC.** YC-516 và US-506-AC3. NV-516: chưa rõ ô này phải là doanh thu hôm nay hay tổng.
- **Ca tương ứng.** 1 đơn completed (330,000₫): TC-529, TC-530. 0 và 2 đơn completed chưa có ca, để khám phá. Ngày 19/12/2026 nhóm chốt giữ 31 ca theo giới hạn của B4.
- **Liên kết:** YC-516.

### PT-508 – Điều kiện để đơn hiện ở cổng shipper

- **Summary:** `[PT-508] Trạng thái đơn và người nhận quyết định đơn hiện ở tab nào của cổng shipper`
- **Điều kiện.** Hai thuộc tính của đơn là `status` và `shipper_id`. Tab "Đơn hàng chờ nhận" lấy `status = pending` và `shipper_id` rỗng (`shipper.js:29-30`). Tab "Đang đi giao" lấy `status = shipped` và `shipper_id` = người gọi (`shipper.js:61-62`).
- **Miền hợp lệ.** `status` thuộc năm giá trị của schema; `shipper_id` rỗng hoặc là một shipper.
- **Lớp tương đương.**

| Lớp | status | shipper_id | Tab chờ nhận | Tab đang giao của người gọi | Dữ liệu |
|---|---|---|---|---|---|
| L1 | pending | rỗng | Hiện | Không | Đơn 1, đơn 5 sau seed |
| L2 | pending | có | Không | Không | Đơn 3 sau khi admin đưa về pending (P-C5-2 dòng 10) |
| L3 | shipped | người gọi | Không | Hiện | Đơn 2 với shipper |
| L4 | shipped | shipper khác | Không | Không | Đơn 2 với shipper2 |
| L5 | shipped | rỗng | Không | Không | Đơn admin bấm "Xác nhận & Giao hàng" (NV-518 đề xuất) |
| L6 | completed hoặc cancelled | bất kỳ | Không | Không | Đơn 3, đơn 4 |

- **Kết quả mong đợi theo YC.** L1 hiện ở tab chờ nhận, L3 hiện ở tab đang giao, mọi lớp khác không hiện (YC-510). L2 và L5 không nằm trong YC-510, dẫn tới NV-506 và NV-518.
- **Ca tương ứng.** L1, L3, L6: TC-519. L2: TC-526. L3 khi hoàn tất: TC-524. L4 shipper khác và L5 shipped chưa có shipper chưa có ca, để khám phá. Ngày 19/12/2026 nhóm chốt giữ 31 ca theo giới hạn của B4.
- **Liên kết:** YC-510.

## 2. Bảng quyết định

Mỗi bảng ghi đủ luật trước, sau đó là bảng đã gộp. Ký hiệu: Đ là đúng, S là sai, "–" là không xét.

### 2.1 KB-503 – Xem chi tiết đơn (OMNI-280)

Điều kiện: C1 đã đăng nhập; C2 là chủ đơn. Bảng đầy đủ có 2² = 4 luật.

| Luật | C1 | C2 | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|
| R1 | S | – | Chuyển về `/login` | YC-503, P-C5-1 dòng 1 |
| R2 | Đ | S | Không hiện chi tiết đơn | YC-503, P-C5-1 dòng 6 |
| R3 | Đ | Đ | Hiện chi tiết đơn (phủ ở KB-502) | YC-502 |

Số luật trước 4, sau 3. Lý do gộp: khi chưa đăng nhập thì C2 không xét được, nên hai luật (S, Đ) và (S, S) gộp làm R1.

### 2.2 KB-505 – API hủy đơn (OMNI-282)

Điều kiện theo thứ tự mã xét (`orders.js:243-266`): C1 có token hợp lệ; C2 `status` gửi lên là `cancelled`; C3 đơn tồn tại; C4 người gọi là chủ đơn; C5 đơn đang pending hoặc paid. Bảng đầy đủ có 2⁵ = 32 luật.

| Luật | C1 | C2 | C3 | C4 | C5 | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|
| R1 | S | – | – | – | – | 401 | YC-505, `auth.js:11` |
| R2 | Đ | S | – | – | – | 400 "Chỉ được hủy đơn" | YC-505 |
| R3 | Đ | Đ | S | – | – | 404 "Đơn hàng không tồn tại" | Theo mã `orders.js:257-259`, YC chưa nêu |
| R4 | Đ | Đ | Đ | S | – | 403 "Không phải đơn hàng của bạn" | YC-505, US-502-AC3 |
| R5 | Đ | Đ | Đ | Đ | S | 400 "Chỉ hủy được đơn đang chờ xử lý hoặc đã thanh toán" | LN-501 |
| R6 | Đ | Đ | Đ | Đ | Đ | Đơn và thanh toán sang cancelled, báo "Đơn hàng đã được hủy" | LN-501, phủ ở KB-504 |

Số luật trước 32, sau 6. Lý do gộp: mã dừng ở điều kiện sai đầu tiên, nên mọi tổ hợp phía sau một điều kiện sai cho cùng kết quả. Sau khi rút gọn ở B4, KB-505 chạy R4 và R5. R1, R2, R3 ghi lại để làm khám phá.

### 2.3 KB-509 – Phân quyền quản lý đơn (OMNI-286)

Điều kiện: vai người dùng, một điều kiện nhiều giá trị. Hành động xét: A1 vào được WebAdmin; A2 thấy menu "Đơn hàng"; A3 `GET /admin/orders` được chấp nhận; A4 `PUT /admin/orders/:id/status` được chấp nhận.

| Luật | Vai | A1 | A2 | A3 | A4 | Căn cứ |
|---|---|---|---|---|---|---|
| R1 | admin, cskh, thukho | Có | Có | Có | Có | YC-509, `admin.js:512`, `admin.js:645` |
| R2 | shipper | Có | Không | 403 | 403 | YC-509, P-C5-1 dòng 13, 14 |
| R3 | customer | Không, ở lại `/login` | – | 403 | 403 | YC-509, `WebAdmin/src/App.jsx:23-26` |

Số luật trước 5 (một luật mỗi vai), sau 3. Lý do gộp: admin, cskh, thukho cho cùng kết quả ở cả bốn hành động. KB-509 chạy R2 và R3. R1 đã có ở KB-506 (admin) và KB-517 (cskh, thukho vào WebAdmin).

### 2.4 KB-515 – Phân quyền cổng shipper (OMNI-304)

Điều kiện: C1 vai thuộc nhóm shipper hoặc admin (`shipper.js:7`), chia ba giá trị: shipper, admin, vai khác; C2 người gọi là người đã nhận đơn (`shipper.js:138`). Hành động xét là hoàn tất đơn, kèm việc thấy menu "Shipper Portal" và gọi `GET /shipper/orders/pending`. Bảng đầy đủ có 3 × 2 = 6 luật.

| Luật | C1 | C2 | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|
| R1 | vai khác (cskh, thukho, customer) | – | Không thấy menu; mọi API `/shipper/*` trả 403 | YC-515, P-C5-2 dòng 18, 19 |
| R2 | shipper | Đ | Hoàn tất được (phủ ở KB-513) | LN-504 |
| R3 | shipper | S | 403 "Bạn không có quyền xử lý đơn hàng này" | YC-515, P-C5-2 dòng 9 |
| R4 | admin | – | Theo mã hoàn tất được mọi đơn; kỳ vọng chờ nhóm chốt (NV-514) | `shipper.js:138` |

Số luật trước 6, sau 4. Lý do gộp: với vai khác, C2 không xét được vì middleware chặn trước; với admin, mã bỏ qua C2. KB-515 chạy R1 và R3.

## 3. Bảng chuyển trạng thái đơn hàng

### 3.1 Trạng thái và sự kiện

Trạng thái: pending, paid, shipped, completed, cancelled (CHECK của schema, D2).

| Mã | Sự kiện | Ai | Đường gọi |
|---|---|---|---|
| E1 | Khách hủy | customer chủ đơn | Nút "Hủy đơn hàng" hoặc `PUT /orders/:id/status` |
| E2 | Xác nhận giao | admin, cskh, thukho | Nút "Xác nhận & Giao hàng" hoặc API quản trị với `shipped` |
| E3 | Giao xong (quản trị) | admin, cskh, thukho | Nút "Giao hàng thành công" hoặc API quản trị với `completed` |
| E4 | Hủy (quản trị) | admin, cskh, thukho | Nút "Hủy đơn" hoặc API quản trị với `cancelled` |
| E5 | Shipper nhận [guard: đơn chưa có shipper] | shipper, admin | Nút "Nhận giao đơn này" hoặc `PUT /shipper/orders/:id/claim` |
| E6 | Shipper hoàn tất [guard: người gọi là người nhận hoặc admin] | shipper, admin | Nút "Đã giao thành công" hoặc `PUT /shipper/orders/:id/complete` |
| E7 | Đưa về chờ xử lý | admin, cskh, thukho | Chỉ qua API quản trị với `pending`, giao diện không có nút |

Không có sự kiện "khách xác nhận nhận hàng" vì sự kiện này chỉ có trên mobile (ngoài phạm vi).

### 3.2 Bảng trạng thái × sự kiện

Mỗi ô ghi trạng thái đích theo YC/LN, hoặc "KHL" (không hợp lệ: hệ thống phải từ chối và giữ nguyên trạng thái). Chữ trong ngoặc là hành vi theo mã khi khác kỳ vọng.

| Trạng thái \ Sự kiện | E1 | E2 | E3 | E4 | E5 | E6 | E7 |
|---|---|---|---|---|---|---|---|
| pending | cancelled (LN-501) | shipped (LN-502) | KHL (mã: completed, NV-513 tương tự) | cancelled (LN-502) | shipped, gán shipper (LN-503); đã có shipper thì 400 | KHL (mã: completed, NV-513) | không đổi |
| paid | cancelled (LN-501) | CHƯA CÓ CĂN CỨ | CHƯA CÓ CĂN CỨ | CHƯA CÓ CĂN CỨ | CHƯA CÓ CĂN CỨ | CHƯA CÓ CĂN CỨ | CHƯA CÓ CĂN CỨ |
| shipped | KHL, 400 (LN-501) | KHL | completed (LN-502) | cancelled (LN-502) | KHL, 400 nếu đã có shipper (LN-503); chưa có shipper thì CHƯA CÓ CĂN CỨ (mã: gán shipper, NV-518) | completed, cả thanh toán (LN-504) | KHL (mã: pending, NV-506) |
| completed | KHL, 400 (LN-501) | KHL (mã: shipped, NV-506) | KHL | KHL (mã: cancelled, NV-506) | KHL (YC-512; mã: shipped nếu chưa có shipper) | KHL (YC-514; mã: completed lại) | KHL (mã: pending, H-09, NV-506) |
| cancelled | KHL, 400 (LN-501) | KHL (mã: shipped, NV-506) | KHL (mã: completed, NV-506) | KHL | KHL (YC-512; mã: shipped, H-05, NV-510) | KHL (YC-514; mã: completed, NV-512) | KHL (mã: pending, NV-506) |

Trạng thái paid không tạo được trên web: seed không có đơn paid và API quản trị không nhận `paid` (`admin.js:650`). Cả hàng paid chỉ ghi để đủ bảng, không sinh ca.

### 3.3 Chuyển hợp lệ và kịch bản phủ

| Chuyển hợp lệ | KB phủ |
|---|---|
| pending –E1→ cancelled | KB-504 |
| pending –E2→ shipped | KB-507 ca 1 |
| shipped –E3→ completed | KB-507 ca 1 |
| pending –E4→ cancelled | KB-507 ca 2 |
| shipped –E4→ cancelled | KB-507 ca 3 |
| pending –E5→ shipped | KB-511 |
| shipped –E6→ completed | KB-513 |
| paid –E1→ cancelled | Không phủ, không tạo được dữ liệu (câu hỏi số 2 của B4) |

7 trên 7 chuyển hợp lệ tạo được dữ liệu đều có KB. Tiêu chí phủ 0-switch đạt cho phần làm được trên web.

### 3.4 Chuyển không hợp lệ quan trọng và kịch bản phủ

| Ô | KB phủ | Vì sao quan trọng |
|---|---|---|
| shipped, completed, cancelled × E1 (giao diện) | KB-504 ca 2 | Khách không được hủy đơn đã đi tiếp |
| shipped × E1 (API) | KB-505 R5 | Chặn ở server, không chỉ ẩn nút |
| pending × E5 khi đơn đã có shipper | KB-511 ca 2 | Mỗi đơn một shipper |
| completed × E7 | KB-508 ca 1 | H-09, đã quan sát ở P-C5-2 |
| pending × E3 qua API | KB-508 ca 2 | Bỏ qua bước giao hàng |
| cancelled × E5 | KB-512 ca 1 | H-05, đơn đã hủy bị đem đi giao |
| cancelled × E6 | KB-514 ca 1 | NV-512, ảnh hưởng doanh thu và đánh giá |
| pending × E6 | KB-514 ca 2 | H-06 |
| shipped × E6 khi không phải người nhận | KB-515 R3 | Phân quyền giữa các shipper |

Bảng có 20 ô KHL (không tính hàng paid), 8 ô đã có ca. Còn 12 ô KHL không có ca ở L1, ví dụ cancelled × E2 hay completed × E4. Các ô này cùng nguyên nhân với NV-506 (`admin.js:645-658` không xét trạng thái cũ), nên một ca ở KB-508 đủ đại diện.

### 3.5 Phần chép vào Description từng KB khi J-PUSH

- **KB-504 (OMNI-281):**
  - Chép hàng E1 của bảng 3.2.
  - Chép dòng pending –E1→ cancelled.
  - Chép ô shipped, completed, cancelled × E1.
- **KB-507 (OMNI-284):**
  - Chép cột E2, E3, E4 của bảng 3.2.
  - Chép bốn chuyển hợp lệ ở 3.3 kèm số ca.
- **KB-508 (OMNI-285):**
  - Chép cột E3 và E7 của bảng 3.2.
  - Chép hai ô completed × E7 và pending × E3.
- **KB-511 (OMNI-288):** chép cột E5 hàng pending, kèm guard "chưa có shipper".
- **KB-512 (OMNI-289):** chép cột E5 hàng completed và cancelled, kèm PT-501 lớp X2 cho đơn 9999.
- **KB-513 (OMNI-292):** chép ô shipped × E6.
- **KB-514 (OMNI-303):** chép cột E6 hàng pending và cancelled.
- **KB-503, KB-505, KB-509, KB-515:** chép bảng ở mục 2.1 đến 2.4, gồm bảng sau gộp và dòng "số luật trước/sau, lý do gộp".

## 4. Nghi vấn mới đề xuất

Theo B5, chuyển mà mã cho phép nhưng CNPM không mô tả thì thêm NV, không kết luận lỗi.

### NV-518 – Đơn quản trị xác nhận giao không gắn shipper

- **Summary:** `[NV-518] Nhân viên bấm Xác nhận & Giao hàng thì đơn sang đang giao mà không có shipper nào`
- **Điểm chưa rõ.** Nút "Xác nhận & Giao hàng" chỉ đổi `status` sang shipped (`Orders.jsx:207`, `admin.js:655`), không gán `shipper_id`. Đơn đó không hiện ở tab chờ nhận (chỉ lấy pending) và không hiện ở tab đang giao của shipper nào (lọc theo `shipper_id`, `shipper.js:61`). Ngược lại, shipper gọi thẳng API nhận đơn này thì được, vì mã chỉ chặn đơn đã có shipper (`shipper.js:92-94`).
- **Vì sao.** CNPM tả hai luồng riêng: quản trị đổi trạng thái, và shipper nhận rồi giao. Tài liệu không nói hai luồng gặp nhau thế nào.
- **Cách xử lý.** Hỏi nhóm luồng nào là chính. Trước khi chốt, KB-507 chỉ kiểm theo YC-507 hiện tại.
- **Ảnh hưởng.** Đơn đang giao mà không ai phụ trách; shipper không thấy đơn để giao.
- **YC liên quan.** YC-507, YC-510, YC-511.

### NV-519 – Quản trị hoàn tất đơn không đổi trạng thái thanh toán

- **Summary:** `[NV-519] Nhân viên bấm Giao hàng thành công thì thanh toán vẫn ở trạng thái chờ`
- **Điểm chưa rõ.** API quản trị chỉ đổi `payment_status` khi trạng thái mới là cancelled (`admin.js:655-658`, `admin.js:670-675`). Khi đổi sang completed, thanh toán vẫn pending. Đường của shipper thì đổi cả đơn và thanh toán sang completed (`shipper.js:144-159`).
- **Vì sao.** Hai đường hoàn tất cùng một đơn cho kết quả thanh toán khác nhau. LN-504 chỉ nói về đường của shipper.
- **Cách xử lý.** KB-507 ca 1 ghi lại trạng thái thanh toán sau khi bấm "Giao hàng thành công", chỉ ghi quan sát. Hỏi nhóm có cần YC về thanh toán khi quản trị hoàn tất không.
- **Ảnh hưởng.** Đơn đã giao xong mà thanh toán ghi chưa thu. Cổng shipper ghi "Thu hộ COD" theo `payment_status` (`ShipperPortal.jsx:229`).
- **YC liên quan.** YC-507, YC-513.

## 5. Chỗ chỉ chặn ở giao diện

C5 không có ngưỡng tiền chỉ tính ở giao diện như phí ship ở `Checkout.jsx:85`. Nhưng có bốn chỗ chỉ chặn bằng cách ẩn nút, còn server không chặn. Khi viết B6, các chỗ này cần ca kiểm cả giao diện lẫn API:

| Chỗ chặn ở giao diện | Server | KB |
|---|---|---|
| Nút hủy của khách chỉ hiện ở pending, paid (`OrderDetail.jsx:229`, `OrderHistory.jsx:110`) | Có chặn (`orders.js:261-267`) | KB-504 (giao diện), KB-505 (API) |
| Nút đổi trạng thái quản trị theo luồng (`Orders.jsx:206-213`) | Không chặn (`admin.js:645-658`) | KB-507 (giao diện), KB-508 (API) |
| Tab chờ nhận chỉ liệt kê pending (`shipper.js:29`) | Nhận đơn không kiểm trạng thái (`shipper.js:77-100`) | KB-510 (giao diện), KB-512 (API) |
| Nút hoàn tất chỉ ở tab đang giao (`ShipperPortal.jsx`) | Hoàn tất không kiểm trạng thái (`shipper.js:123-138`) | KB-513 (giao diện), KB-514 (API) |

## 6. Tự kiểm

| Tiêu chí ("Xong khi" của B5 và QUY TẮC CHUNG) | Kết quả |
|---|---|
| Mỗi điều kiện đầu vào quan trọng có PT | Đạt, 8 PT: mã đơn, status khách, status quản trị, tìm kiếm, token và vai, số đơn chờ, doanh thu, điều kiện hiện đơn ở cổng shipper |
| PT có miền, lớp hợp lệ, lớp không hợp lệ mỗi lớp một dòng, biên 3 điểm, đại diện, ca tương ứng để trống | Đạt. PT-502, 503, 505, 508 không có biên số và có ghi rõ |
| PT liên kết tới YC | Đạt |
| KB loại Bảng quyết định có bảng đủ luật và bảng gộp, ghi số luật trước/sau và lý do | Đạt, 4 KB: 503, 505, 509, 515 |
| KB loại Chuyển trạng thái có bảng trạng thái × sự kiện | Đạt, bảng chung 3.2 cho 7 KB, phần chép riêng ở 3.5 |
| Phủ mọi chuyển hợp lệ và các chuyển không hợp lệ quan trọng | Đạt 7/7 chuyển làm được trên web; 9 nhóm ô KHL quan trọng có KB |
| Không có sự kiện xác nhận nhận hàng của khách | Đạt |
| Chuyển mã cho phép mà CNPM không tả thì thêm NV, không kết luận lỗi | Đạt, NV-518, NV-519 |
| Dùng dữ liệu seed | Đạt: đơn 1 đến 5, tài khoản seed |
| Mọi khẳng định có nguồn | Đạt, chỗ không có căn cứ ghi "CHƯA CÓ CĂN CỨ" |
| Không có nội dung Mobile App | Đạt |
| PT và phần sửa KB đã có trên Jira | Chưa, chờ rà soát và J-PUSH |

## 7. Nguồn đã đọc

- Snapshot Jira `HoSo_N07/jira/snapshot/latest/` lấy 21:00 ngày 19/12/2026.
- `HoSo_N07/nhap/C5/B4_kich_ban.md` (DA_DAY_JIRA).
- Sổ tay mục B5, D2, D3, D5, D6, D7.
- Slide Bài 3, phần Kiểm thử chuyển trạng thái (ISTQB CTFL v4.0 mục 4.2.4).
- Mã backend, đường dẫn gốc `MobileApp/backend/src/`:
  - `routes/orders.js:8-20, 60-110, 243-286`
  - `routes/admin.js:9-73, 505-540, 640-685`
  - `routes/shipper.js:1-170`
  - `middlewares/auth.js:1-25`
- Mã giao diện, đường dẫn gốc `WebAdmin/src/pages/`:
  - `Orders.jsx:40-55, 200-216`
  - `ShipperPortal.jsx:18-42, 115-151, 229`
  - `Dashboard.jsx:72, 140`
- Seed `MobileApp/backend/supabase/seed_qa.sql:29-63, 155-186`.

## 8. Câu hỏi cần chốt

1. **NV-518 và NV-519.** Cần nhóm xác nhận có tạo hai NV mới này trên Jira không. Nếu đồng ý, J-PUSH sẽ tạo chúng cùng lúc với các PT.
2. **Mã đơn không phải số.** Với `"abc"` ở PT-501 lớp X4, chưa có căn cứ nào nói mã lỗi mong đợi là 400 hay 404. Đề xuất ghi kết quả mong đợi là "bị từ chối, đơn không đổi" và không xét mã số.
3. **Thời hạn token 7 ngày.** Biên này ở PT-505 không kiểm được nếu không sửa đồng hồ máy chủ. Đề xuất để ngoài phạm vi L1.
4. **Hàng paid trong bảng chuyển trạng thái.** Vẫn chờ câu hỏi số 2 của B4: bỏ hẳn, hay nhờ người giữ seed thêm một đơn paid.

## 9. Đã đẩy lên Jira

J-PUSH lúc 21:02 ngày 19/12/2026, Đăng đồng ý trong chat. Việc đồng ý này cũng chốt câu hỏi số 1: tạo NV-518 và NV-519.

| Mã | Khoá | Mã | Khoá |
|---|---|---|---|
| PT-501 | OMNI-324 | PT-506 | OMNI-329 |
| PT-502 | OMNI-325 | PT-507 | OMNI-330 |
| PT-503 | OMNI-326 | PT-508 | OMNI-331 |
| PT-504 | OMNI-327 | NV-518 | OMNI-332 |
| PT-505 | OMNI-328 | NV-519 | OMNI-333 |

Có 23 liên kết relates to từ PT và NV tới YC. Description của 11 kịch bản KB-503, 504, 505, 507, 508, 509, 511, 512, 513, 514, 515 được thêm mục "Phân tích B5"; phần cũ giữ nguyên. Ở KB-505, mục mới ghi rõ bảng tăng từ 4 lên 5 điều kiện (thêm "đơn tồn tại"), thay cho con số 16 luật gộp còn 5 ghi ở B4.

## Lịch sử sửa

- 19/12/2026 20:58: viết nháp, CHO_RA_SOAT. Sửa số dòng trích dẫn sau khi đối chiếu mã.
- 19/12/2026 21:00: Đăng bỏ qua rà soát, DAT.
- 19/12/2026 21:02: J-PUSH 44 thao tác, DA_DAY_JIRA.
- 19/12/2026: Chép mục "Ca tương ứng" của PT-501 đến PT-508 từ Jira (đã sửa ở J-PUSH B6) về bản nháp cho khớp.
