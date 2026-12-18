# HƯỚNG DẪN IMPORT VÀO AIO TESTS & KẾT QUẢ CHẠY THẬT (36 CASE · BUILD-1.0)

- **Space:** `OmniMart` (`OMNI`) · **Cycle:** `OMNI Cycle build-1.0`
- **Môi trường chạy thật:** Backend `http://localhost:3000`, WebClient `http://localhost:5174`, WebAdmin `http://localhost:5173`, Supabase QA (`seed_qa.sql`)
- **Kết quả thực thi thực tế:** **36 case** — **10 Passed** · **26 Failed** · **0 Not run**
- **Bug mới cần tạo thêm:** **0** *(toàn bộ 26 case Failed đều tái hiện đúng 25 bug đã có `OMNI-10` → `OMNI-34`; không có lỗi ngoài danh sách nên không tạo bug trùng)*.

---

## PHẦN 1 — CÁC BƯỚC IMPORT & GHI KẾT QUẢ TRÊN AIO TESTS

1. **Import 36 Test Case (Bước 2):**
   - Tại tab **Cases** của AIO Tests (đã chọn space `OmniMart`) → bấm **Create** → **Import Cases** (hoặc biểu tượng **⋮ / Import**).
   - Tải lên file `AIO_Tests_OMNI_36_Cases.xlsx` (sheet `Cases`) hoặc `AIO_Tests_OMNI_36_Cases.csv`.
   - Tại bước **Field Mapping**, ánh xạ cột: `Key`, `Title`, `Description`, `Folder`, `Status`, `Priority`, `Type`, `Pre-condition`, `Step`, `Data`, `Expected Result`, `Tags`, `Requirements` (chọn tùy chọn gom nhiều dòng Step chung theo `Title` / `Key`).
   - Kiểm tra sau khi Import có đủ **36 Case** nằm trong 5 Folder (`Auth & Catalog & Cart`, `Checkout & Voucher & VIP`, `Orders & Shipper`, `Admin Portal`, `Security & RBAC`).
   - Nếu các case sau Import đang ở trạng thái **Draft**, tick chọn tất cả 36 case → **Bulk edit** → đổi **Status** sang **Published**.
2. **Tạo Cycle (Bước 3):**
   - Tick chọn tất cả 36 case → bấm **Create cycle** → đặt tên **`OMNI Cycle build-1.0`** → lưu (kiểm tra danh sách Cycles chưa có cycle trùng tên).
3. **Ghi kết quả & Liên kết Bug (Bước 4–5):**
   - Vào tab **Cycles** → bấm vào **`OMNI Cycle build-1.0`** → chọn tab **Execution**.
   - Với từng dòng case trong bảng bên dưới: bấm trạng thái **Passed** hoặc **Failed**, dán nội dung cột **Actual Result (thực tế)**.
   - Với **26 case Failed**: bấm biểu tượng **con bọ (Add Defect)** trên dòng Run → dùng ô **Search for issues** tìm đúng mã Bug **`OMNI-xx`** tương ứng và bấm **Link** *(tuyệt đối không tạo bug trùng mới)*.

---

## PHẦN 2 — BẢNG KẾT QUẢ CHẠY THẬT & ÁNH XẠ MÃ BUG (`OMNI-10` → `OMNI-34`)

| Mã | Folder | Tiêu đề | Kết quả | Actual Result (đã chạy thật trên build-1.0) | Bug OMNI liên kết |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `AU-01` | Auth & Catalog & Cart | Đăng nhập khách hàng chuẩn trên WebClient | **Passed** | WebClient /login voi customer@gmail.com: Chay Selenium UI headless (1 case) dat 100% | `—` |
| `AU-02` | Auth & Catalog & Cart | Đăng nhập email viết hoa & thông báo khi tài khoản bị khóa | **Failed** | Upper-case Customer@gmail.com -> Failed (test_TC_AUTH_004_login_case_insensitive_email: Loi SUT da duoc ghi nhan (A10): dang nhap phan biet hoa/thuong email); locked@gmail.com -> Failed (test_TC_AUTH_007_locked_account_cannot_login: AssertionError: assert 'Account locked' in 'Request failed with status code 403') | `OMNI-29` |
| `AU-03` | Auth & Catalog & Cart | Tài khoản bị Admin khóa giữa phiên mất quyền gọi API ngay | **Failed** | Admin khoa customer (PUT toggle-active=200, is_active=False); JWT cu goi GET /orders -> HTTP 200 (mong doi 401/403) | `OMNI-18` |
| `AU-04` | Auth & Catalog & Cart | Lọc danh mục rỗng trên /categories hiển thị 0 sản phẩm | **Passed** | Loc danh muc rong '[QA] Danh mục rỗng' tren /categories: Chay Selenium UI headless (1 case) dat 100% | `—` |
| `AU-05` | Auth & Catalog & Cart | Giỏ hàng không rò rỉ sang tài khoản khác sau khi Logout | **Failed** | Gio hang localStorage sau khi Logout -> dang nhap lai: test_TC_CART_004_cart_not_leaked_after_logout: Loi SUT da duoc ghi nhan (A7): gio hang luu localStorage dung chung khong xoa khi logout | `OMNI-27` |
| `AU-06` | Auth & Catalog & Cart | Trang Giỏ hàng hiển thị đúng phí ship 30.000đ khi tạm tính < 500.000đ | **Failed** | Hien thi phi ship tren trang /cart (< 500.000d): test_TC_CART_010_cart_displays_shipping_fee_per_q3: Loi SUT da duoc ghi nhan (A9/Q3): trang Gio hang hien thi sai phi ship | `OMNI-28` |
| `AU-07` | Auth & Catalog & Cart | Gửi tin nhắn trên FloatingChat & CSKH đánh dấu đã đọc | **Failed** | UI FloatingChat gui tin: Failed (test_TC_CHAT_001_customer_opens_floating_chat_and_sends_message: AssertionError: assert 'QA chat auto 1797408185' in 'OM\nHỗ trợ OmniMart\nTư vấn trực tuyến 24/7\nHội thoại được bảo mật và hỗ trợ trực tuyến bởi Đội ngũ CSKH OmniMart.\nQA chat au); API PUT /chat/support/read/:id -> HTTP 404 | `OMNI-33` |
| `AU-08` | Auth & Catalog & Cart | Trang chủ không tràn ngang ở 768px / 390px và không có ảnh gãy | **Failed** | Responsive 768/390px -> Failed (test_TC_UI_008_responsive_layout_no_horizontal_overflow[tablet_768]: AssertionError: Tran ngang man hinh o kich thuoc 768x1024); Anh trang chu -> Failed (test_TC_UI_001_home_no_broken_images: Loi SUT da duoc ghi nhan: 2 URL anh Unsplash ben ngoai tra ve 404/ORB) | `OMNI-34` |
| `CK-01` | Checkout & Voucher & VIP | Kiểm tra biên phí vận chuyển khách thường 499.999đ vs 500.000đ | **Passed** | Bien phi ship 499.999d (30k) & 500.000d (0d) tren /checkout: Chay Selenium UI headless (3 case) dat 100% | `—` |
| `CK-02` | Checkout & Voucher & VIP | Khách VIP mua [QA] Biên VIP 500.000 áp mã VALID10 | **Passed** | VIP mua [QA] Biên VIP 500.000 ap ma VALID10: Chay Selenium UI headless (1 case) dat 100% | `—` |
| `CK-03` | Checkout & Voucher & VIP | Tài khoản VIP hết hạn phải tính theo giá khách thường | **Failed** | Tai khoan VIP het han (vipexpired@gmail.com) tren /checkout: test_TC_CHK_010_vip_expired_matches_normal_price: Loi SUT da duoc ghi nhan (A8): VIP het han van hien gia VIP tren UI | `OMNI-26` |
| `CK-04` | Checkout & Voucher & VIP | Đặt hàng trừ tồn kho & chặn thêm/đặt biến thể hết hàng hoặc vượt tồn | **Failed** | POST /cart stock=0 -> HTTP 200; checkout vuot ton -> HTTP 200; dat 1 SP stock=100 -> sau dat stock=100 (khong giam) | `OMNI-14` |
| `CK-05` | Checkout & Voucher & VIP | POST /checkout chặn quantity <= 0 và variant_id không tồn tại | **Failed** | POST /checkout quantity=-1 -> HTTP 200 ({'message': 'Order created successfully', 'order_id': 42}); variant_id=999999, price=1 -> HTTP 200 (total_price=None) | `OMNI-13` |
| `CK-06` | Checkout & Voucher & VIP | POST /vouchers/apply với MIN300 tại biên 299.999đ và 300.000đ | **Passed** | MIN300 subtotal=299999 -> HTTP 400; subtotal=300000 -> HTTP 200, discount=30000 | `—` |
| `CK-07` | Checkout & Voucher & VIP | Voucher hết hạn hôm nay tạo từ Admin vẫn hợp lệ sau 07:00 giờ VN | **Failed** | Tao voucher han 2026-12-16 (expired_at=2026-12-16T00:00:00+00:00); apply sau 07:00 VN -> HTTP 400 ({'message': 'Voucher đã hết hạn'}) | `OMNI-24` |
| `CK-08` | Checkout & Voucher & VIP | POST /vouchers/apply chặn code kiểu số và subtotal âm / chuỗi | **Failed** | code=123 -> HTTP 500; subtotal=-100000 -> HTTP 200 (discount=-10000); subtotal='abc' -> HTTP 200 | `OMNI-25` |
| `OR-01` | Orders & Shipper | Khách hàng hủy đơn đang pending từ Chi tiết đơn hàng | **Passed** | WebClient /orders/:id huy don pending: Chay Selenium UI headless (1 case) dat 100% | `—` |
| `OR-02` | Orders & Shipper | Khách hàng không được hủy đơn đã chuyển sang shipped | **Passed** | Customer huy don #35 (shipped) -> HTTP 400 ({'message': 'Chỉ hủy được đơn đang chờ xử lý hoặc đã thanh toán'}) | `—` |
| `OR-03` | Orders & Shipper | Admin không được chuyển ngược trạng thái đơn đã kết thúc | **Failed** | Admin doi completed #38 -> pending: HTTP 200; doi cancelled #39 -> shipped: HTTP 200 (deu khong bi chan) | `OMNI-19` |
| `OR-04` | Orders & Shipper | Shipper nhận đơn pending và xác nhận giao thành công | **Passed** | Shipper claim don #44 -> HTTP 200; complete don #44 -> HTTP 200 | `—` |
| `OR-05` | Orders & Shipper | Shipper không thể claim đơn cancelled và chống race condition 2 shipper | **Failed** | Claim don cancelled #39 -> HTTP 200; concurrent claim 2 shipper -> [200, 200] | `OMNI-20` |
| `OR-06` | Orders & Shipper | Shipper không thể complete đơn pending/cancelled & phải cộng doanh thu shop | **Failed** | Shipper complete don pending #46 (chua claim) -> HTTP 403 (mong doi 400; shipper.js khong cap nhat shops.balance) | `OMNI-21` |
| `OR-07` | Orders & Shipper | Shipper claim/complete với order_id không tồn tại trả 404 | **Failed** | PUT /shipper/orders/999999/claim -> HTTP 442; /complete -> HTTP 442 (mong doi 404) | `OMNI-22` |
| `AD-01` | Admin Portal | Admin khóa và mở khóa lại tài khoản khách hàng | **Passed** | Khoa -> HTTP 200 (is_active=False); Mo khoa -> HTTP 200 (is_active=True) | `—` |
| `AD-02` | Admin Portal | Doanh thu hôm nay loại trừ đơn pending/cancelled & chặn Admin tự khóa | **Failed** | Dat don pending 500k -> todayRevenue tang 124590001 -> 125090001; Admin tu khoa chinh minh -> HTTP 200 (is_active=False) | `OMNI-30` |
| `AD-03` | Admin Portal | Tạo sản phẩm giá âm qua POST /admin/products trả 400 | **Failed** | POST /admin/products price=-50000 -> HTTP 500 ({'message': 'Không thể tạo sản phẩm'}) | `OMNI-31` |
| `AD-04` | Admin Portal | Admin sửa và xóa danh mục qua PUT /admin/categories/:id | **Failed** | POST /admin/categories -> HTTP 201 (id=21); PUT /admin/categories/21 -> HTTP 404 (thieu route/UI) | `OMNI-32` |
| `AD-05` | Admin Portal | Tạo voucher chặn discount_percent ngoài 1..100 & chuẩn hóa uppercase | **Failed** | discount_percent=0 -> HTTP 500; 101 -> HTTP 500; tao 'testlow415' luu 'testlow415' & apply -> HTTP 404 | `OMNI-23` |
| `AD-06` | Admin Portal | Admin không thể xử lý lại yêu cầu quên mật khẩu đã processed | **Failed** | Process lan 1 id=4 -> HTTP 200; Process lai lan 2 -> HTTP 200 ({'message': 'Đã cấp mật khẩu mới thành công', 'newPassword': '123456', 'email': 'customer@gmail.com'}) | `OMNI-31` |
| `SC-01` | Security & RBAC | Chặn giả mạo discount_amount trong POST /checkout | **Failed** | POST /checkout discount_amount=99999999 -> HTTP 200, total_price=None | `OMNI-10` |
| `SC-02` | Security & RBAC | Customer không được xem đơn hàng #5 của tài khoản vip@gmail.com | **Failed** | Customer goi GET /orders/5 (cua vip@) -> HTTP 200 (order=None, so items=1) | `OMNI-11` |
| `SC-03` | Security & RBAC | Customer không được đặt hàng bằng address_id của người khác | **Failed** | Customer checkout voi address_id=4 cua vip@ -> HTTP 200 (order_id=49) | `OMNI-12` |
| `SC-04` | Security & RBAC | Chỉ Admin xem được GET /admin/dashboard; CSKH/Shipper/Thủ kho bị chặn 403 | **Failed** | GET /admin/dashboard: cskh=200, shipper=200, thukho=200 (mong doi 403) | `OMNI-16` |
| `SC-05` | Security & RBAC | Non-customer (admin, cskh, shipper, thukho) gọi POST /checkout bị chặn 403 | **Failed** | POST /checkout {}: admin=400, cskh=400, shipper=400, thukho=400 (mong doi 403) | `OMNI-17` |
| `SC-06` | Security & RBAC | Guest gọi POST /init-storage bị chặn 401 & Customer gọi POST /upload bị chặn 403 | **Failed** | Guest POST /init-storage -> HTTP 500 (mong doi 401); Customer POST /upload -> HTTP 400 (mong doi 403) | `OMNI-15` |
| `SC-07` | Security & RBAC | Guest chưa đăng nhập bị chặn 401 ở các API bảo vệ | **Passed** | Guest POST /checkout -> HTTP 401; Guest GET /admin/orders -> HTTP 401 | `—` |