---
buoc: B6
cum: C6
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B6 – Ca kiểm thử hộp đen – Cụm C6 (VIP)

> Parent chung: Epic `[C6] VIP` (`OMNI-65`). Assignee: `Phan Anh Nguyễn`. Labels: `c6`.
> Kết quả mong đợi lấy từ `YC-601`–`YC-609` và `LN-601`–`LN-603`, **không** lấy theo hành vi sai hiện tại của mã.

---

## 1. Danh sách Ca kiểm thử (15 TC: `TC-601` → `TC-615`)

### TC-601
- **Summary:** `[TC-601] Nâng cấp customer thường lên VIP 30 ngày trên /profile và giữ trạng thái sau F5`
- **Trường:** `Loại ca = Luồng chính`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-601`, `YC-601`, `PT-602`, `US-601`
- **Description:**
  - **AC phủ:** `US-601-AC1`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; tài khoản `customer@gmail.com` / `123456` (`membership_type = 'normal'`).
  - **Dữ liệu:** Gói 1 tháng (`POST /user/upgrade-vip`).
  - **Bước:** 1. Đăng nhập `customer@gmail.com` tại `http://localhost:5174/login`. 2. Mở `http://localhost:5174/profile` → chọn tab `"Thành viên VIP"`. 3. Bấm nút `"Nâng cấp ngay"`. 4. Nhấn F5 tải lại trang và mở lại tab `"Thành viên VIP"`.
  - **Kết quả mong đợi:** Hiện toast `"Chúc mừng! Bạn đã trở thành thành viên VIP."`; trạng thái đổi thành `"Thành viên VIP"`, hạn sử dụng bằng `ngày hiện tại + 30 ngày`; sau F5 vẫn giữ nguyên trạng thái VIP (`YC-601`, `LN-601`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql` để đưa `customer@gmail.com` về `normal`.

### TC-602
- **Summary:** `[TC-602] Gọi POST /user/upgrade-vip khi đang là VIP kiểm tra cộng dồn thời hạn (H-11)`
- **Trường:** `Loại ca = Ngoại lệ`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-601`, `YC-601`, `PT-602`, `US-601`
- **Description:**
  - **AC phủ:** `US-601-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; tài khoản `vip@gmail.com` / `123456` (còn 30 ngày VIP).
  - **Dữ liệu:** Body `{"plan":"Gói 1 tháng"}`.
  - **Bước:** 1. Chạy PowerShell đăng nhập lấy token: `$t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType "application/json" -Body '{"email":"vip@gmail.com","password":"123456"}').token`. 2. Gọi `Invoke-RestMethod -Uri http://localhost:3000/user/profile -Headers @{Authorization="Bearer $t"}` ghi lại `vip_expire_at` cũ. 3. Gọi `Invoke-RestMethod -Method Post -Uri http://localhost:3000/user/upgrade-vip -Headers @{Authorization="Bearer $t"} -ContentType "application/json" -Body '{"plan":"Gói 1 tháng"}'`.
  - **Kết quả mong đợi:** HTTP `200`, thời hạn VIP được cộng thêm 30 ngày từ hạn cũ (không làm mất số ngày còn lại) và không gây lỗi server (`YC-601`, `LN-601`; ghi nhận nghi vấn `NV-601`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-603
- **Summary:** `[TC-603] Kiểm tra phân quyền và ẩn trường password của API POST /user/upgrade-vip`
- **Trường:** `Loại ca = Ngoại lệ`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-602`, `YC-602`, `PT-602`, `US-601`
- **Description:**
  - **AC phủ:** `US-601-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; tài khoản `shipper@gmail.com` / `123456`, `customer@gmail.com` / `123456`.
  - **Dữ liệu:** Không token; token `shipper`; token `customer`.
  - **Bước:** 1. Gọi không token: `Invoke-RestMethod -Method Post -Uri http://localhost:3000/user/upgrade-vip -ContentType "application/json" -Body '{}'`. 2. Lấy token `shipper@gmail.com`, gọi `POST http://localhost:3000/user/upgrade-vip`. 3. Lấy token `customer@gmail.com`, gọi `POST http://localhost:3000/user/upgrade-vip` và kiểm tra các khoá trong `response.user`.
  - **Kết quả mong đợi:** (1) Không token trả HTTP `401`; (2) Vai `shipper` bị từ chối HTTP `403`; (3) Phản hồi của `customer` trả `200` và **không** chứa trường `password` (`YC-602`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-604
- **Summary:** `[TC-604] VIP còn hạn mở khoá /special-offers và thấy nổi bật Giá VIP của bạn trên /product/26`
- **Trường:** `Loại ca = Luồng chính`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-603`, `YC-603`, `YC-604`, `PT-602`, `PT-603`, `US-602`
- **Description:**
  - **AC phủ:** `US-602-AC1`, `US-602-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; tài khoản `vip@gmail.com` / `123456`.
  - **Dữ liệu:** Sản phẩm `[QA] Biên VIP 500.000` (`/product/26`, gốc `600.000₫`, VIP `500.000₫`).
  - **Bước:** 1. Đăng nhập `vip@gmail.com` tại `http://localhost:5174/login`. 2. Mở `http://localhost:5174/special-offers`. 3. Mở `http://localhost:5174/product/26`.
  - **Kết quả mong đợi:** `/special-offers` mở khoá tiêu đề `"Thế Giới Ưu Đãi VIP"` kèm 3 sản phẩm ưu đãi; `/product/26` gạch ngang `600,000₫` và hiển thị nổi bật `500,000₫` kèm nhãn `"Giá VIP của bạn"` (`YC-603`, `YC-604`, `LN-602`).
  - **Hậu điều kiện cần dọn:** Không có.

### TC-605
- **Summary:** `[TC-605] VIP còn hạn xem sản phẩm không có vip_price (/product/29) ẩn badge VIP`
- **Trường:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Trung bình`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-603`, `YC-604`, `PT-603`, `US-602`
- **Description:**
  - **AC phủ:** `US-602-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `vip@gmail.com` / `123456`.
  - **Dữ liệu:** Sản phẩm `[QA] Không có giá VIP` (`/product/29`, `price = 200.000₫`, `vip_price = null`).
  - **Bước:** 1. Mở `http://localhost:5174/product/29`.
  - **Kết quả mong đợi:** Chỉ hiển thị giá gốc `200,000₫` không gạch ngang; không hiển thị nhãn `"Giá VIP của bạn"` hay `"Giá VIP"` (`YC-604`).
  - **Hậu điều kiện cần dọn:** Không có.

### TC-606
- **Summary:** `[TC-606] Khách chưa đăng nhập và customer thường bị khoá /special-offers và chuyển đúng trang CTA`
- **Trường:** `Loại ca = Bảng quyết định`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-603`, `YC-603`, `PT-602`, `US-602`
- **Description:**
  - **AC phủ:** `US-602-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; xoá `localStorage` trước bước 1.
  - **Dữ liệu:** Chưa đăng nhập; `customer@gmail.com` / `123456`.
  - **Bước:** 1. Khi chưa đăng nhập, mở `http://localhost:5174/special-offers`, bấm `"Đăng Nhập Để Trở Thành VIP"`. 2. Đăng nhập `customer@gmail.com`, mở lại `http://localhost:5174/special-offers`, bấm `"Nâng Cấp VIP Ngay (99K/Tháng)"`.
  - **Kết quả mong đợi:** Cả 2 trường hợp đều hiển thị màn hình khoá `"Khu Vực Ưu Đãi Độc Quyền VIP"`; bước 1 chuyển về `/login`, bước 2 chuyển về `/profile` (`YC-603`).
  - **Hậu điều kiện cần dọn:** Không có.

### TC-607
- **Summary:** `[TC-607] Tài khoản VIP hết hạn mất đặc quyền trên /profile, /special-offers và /product/26`
- **Trường:** `Loại ca = Chuyển trạng thái`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-604`, `YC-605`, `PT-602`, `US-602`
- **Description:**
  - **AC phủ:** `US-602-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; tài khoản `vipexpired@gmail.com` / `123456` (`vip_expire_at = hôm qua`).
  - **Dữ liệu:** `/profile`, `/special-offers`, `/product/26`.
  - **Bước:** 1. Đăng nhập `vipexpired@gmail.com` tại `http://localhost:5174/login`. 2. Mở `http://localhost:5174/profile` tab VIP. 3. Mở `http://localhost:5174/special-offers`. 4. Mở `http://localhost:5174/product/26`.
  - **Kết quả mong đợi:** `/profile` báo hết hạn và hiện nút gia hạn; `/special-offers` bị khoá; `/product/26` không hiện nhãn `"Giá VIP của bạn"` (`YC-605`, `LN-602`).
  - **Hậu điều kiện cần dọn:** Không có.

### TC-608
- **Summary:** `[TC-608] Tài khoản VIP hết hạn đặt hàng trên /checkout tính giá gốc nhất quán FE và server`
- **Trường:** `Loại ca = Chuyển trạng thái`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-604`, `YC-605`, `YC-607`, `PT-602`, `US-603`
- **Description:**
  - **AC phủ:** `US-603-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `vipexpired@gmail.com` / `123456`.
  - **Dữ liệu:** `[QA] Biên VIP 500.000` (`/product/26`, giá gốc `600.000₫`).
  - **Bước:** 1. Thêm `/product/26` vào giỏ hàng → mở `/cart` → bấm `"Thanh toán ngay"`. 2. Ghi nhận `Tổng thanh toán` trên `/checkout`. 3. Bấm `"Xác nhận Đặt hàng"` (COD) và xem tổng tiền đơn mới tạo trên `http://localhost:5174/orders`.
  - **Kết quả mong đợi:** Cả `/checkout` và đơn lưu trên `/orders` đều không áp giảm VIP và cùng hiển thị `600,000₫` (`YC-605`, `YC-607`, `LN-602`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-609
- **Summary:** `[TC-609] VIP đặt sản phẩm biên dưới 499.999₫ trên /checkout tính phí ship 30.000₫ khớp server`
- **Trường:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-605`, `YC-609`, `PT-601`, `US-603`
- **Description:**
  - **AC phủ:** `US-603-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `vip@gmail.com` / `123456`.
  - **Dữ liệu:** `[QA] Biên VIP 499.999` (giá gốc `600.000₫`, VIP `499.999₫`).
  - **Bước:** 1. Thêm `[QA] Biên VIP 499.999` vào giỏ → mở `/cart` → bấm `"Thanh toán ngay"`. 2. Kiểm tra các dòng tiền trên `/checkout` và bấm `"Xác nhận Đặt hàng"` (COD). 3. Kiểm tra tổng đơn trên `/orders`.
  - **Kết quả mong đợi:** `/checkout` hiển thị `Đặc quyền VIP: -100,001₫`, `Phí vận chuyển: 30,000₫`, `Tổng thanh toán: 529,999₫`; đơn lưu trên `/orders` khớp `529,999₫` (`YC-609`, `LN-603`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-610
- **Summary:** `[TC-610] VIP đặt sản phẩm tại biên 500.000₫ trên /checkout miễn phí ship khớp server`
- **Trường:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-605`, `YC-606`, `YC-609`, `PT-601`, `US-603`
- **Description:**
  - **AC phủ:** `US-603-AC1`, `US-603-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `vip@gmail.com` / `123456`.
  - **Dữ liệu:** `[QA] Biên VIP 500.000` (giá gốc `600.000₫`, VIP `500.000₫`).
  - **Bước:** 1. Thêm `[QA] Biên VIP 500.000` vào giỏ → mở `/cart` → bấm `"Thanh toán ngay"`. 2. Kiểm tra `/checkout` và bấm `"Xác nhận Đặt hàng"` (COD). 3. Kiểm tra tổng đơn trên `/orders`.
  - **Kết quả mong đợi:** `/checkout` hiển thị `Đặc quyền VIP: -100,000₫`, `Phí vận chuyển: Miễn phí`, `Tổng thanh toán: 500,000₫`; đơn lưu trên `/orders` khớp `500,000₫` (`YC-606`, `YC-609`, `LN-603`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-611
- **Summary:** `[TC-611] VIP đặt sản phẩm trên biên 500.001₫ trên /checkout miễn phí ship khớp server`
- **Trường:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-605`, `YC-609`, `PT-601`, `US-603`
- **Description:**
  - **AC phủ:** `US-603-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `vip@gmail.com` / `123456`.
  - **Dữ liệu:** `[QA] Biên VIP 500.001` (giá gốc `600.000₫`, VIP `500.001₫`).
  - **Bước:** 1. Thêm `[QA] Biên VIP 500.001` vào giỏ → mở `/cart` → bấm `"Thanh toán ngay"`. 2. Kiểm tra `/checkout` và bấm `"Xác nhận Đặt hàng"` (COD). 3. Kiểm tra tổng đơn trên `/orders`.
  - **Kết quả mong đợi:** `/checkout` hiển thị `Đặc quyền VIP: -99,999₫`, `Phí vận chuyển: Miễn phí`, `Tổng thanh toán: 500,001₫`; đơn lưu trên `/orders` khớp `500,001₫` (`YC-609`, `LN-603`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-612
- **Summary:** `[TC-612] VIP áp voucher VALID10 trên [QA] Biên VIP 500.000 tính giảm trên sau VIP khớp server`
- **Trường:** `Loại ca = Luồng thay thế`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-605`, `YC-606`, `PT-601`, `US-603`
- **Description:**
  - **AC phủ:** `US-603-AC1`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `vip@gmail.com` / `123456`.
  - **Dữ liệu:** `[QA] Biên VIP 500.000` + voucher `VALID10` (giảm 10%).
  - **Bước:** 1. Thêm `[QA] Biên VIP 500.000` vào giỏ → vào `/checkout`. 2. Nhập mã `VALID10` vào ô voucher → bấm `"Áp dụng"`. 3. Bấm `"Xác nhận Đặt hàng"` (COD) và kiểm tra `/orders`.
  - **Kết quả mong đợi:** Giảm VIP `-100,000₫`, giảm voucher `-50,000₫` (10% của `500.000₫`), phí ship `Miễn phí`, tổng `450,000₫`; đơn lưu trên `/orders` khớp `450,000₫` (`YC-606`, `LN-603`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-613
- **Summary:** `[TC-613] VIP mua sản phẩm không có vip_price đối chiếu tổng /checkout với đơn lưu server`
- **Trường:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-606`, `YC-607`, `PT-603`, `US-603`
- **Description:**
  - **AC phủ:** `US-603-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `vip@gmail.com` / `123456`.
  - **Dữ liệu:** `[QA] Không có giá VIP` (`/product/29`, `price = 200.000₫`, `vip_price = null`).
  - **Bước:** 1. Thêm `/product/29` vào giỏ → mở `/checkout`, ghi nhận `Tổng thanh toán`. 2. Bấm `"Xác nhận Đặt hàng"` (COD) → mở `/orders` đối chiếu tổng tiền đơn mới tạo.
  - **Kết quả mong đợi:** Tổng tiền hiển thị trên `/checkout` phải khớp chính xác với `total_price` lưu trên server (`YC-607`, `LN-603`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-614
- **Summary:** `[TC-614] VIP mua biến thể XL giá 350.000₫ đối chiếu tổng /checkout với đơn lưu server`
- **Trường:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-606`, `YC-607`, `PT-603`, `US-603`
- **Description:**
  - **AC phủ:** `US-603-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `vip@gmail.com` / `123456`.
  - **Dữ liệu:** `[QA] Tồn kho & biến thể` (`/product/28`), chọn size `XL` (`variant.price = 350.000₫`, `product.price = 300.000₫`, `vip_price = 270.000₫`).
  - **Bước:** 1. Mở `/product/28`, chọn size `XL`, thêm vào giỏ → mở `/checkout`, ghi nhận `Tổng thanh toán`. 2. Bấm `"Xác nhận Đặt hàng"` (COD) → mở `/orders` đối chiếu tổng tiền đơn mới tạo.
  - **Kết quả mong đợi:** Tổng tiền hiển thị trên `/checkout` phải khớp chính xác với `total_price` lưu trên server (`345,000₫` = `350,000 × 0.9 + 30,000`, `YC-607`, `LN-603`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-615
- **Summary:** `[TC-615] Kiểm tra bảo toàn giá server (giả mạo item.price), customer thường không giảm VIP và chặn chưa đăng nhập`
- **Trường:** `Loại ca = Bảng quyết định`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Phan Anh Nguyễn`
- **Liên kết:** `KB-606`, `YC-608`, `PT-603`, `US-603`
- **Description:**
  - **AC phủ:** `US-603-AC5`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; `customer@gmail.com` / `123456`.
  - **Dữ liệu:** Không token; payload giả mạo `price: 100000` cho sản phẩm `id=26` (`600.000₫`).
  - **Bước:** 1. Chưa đăng nhập gọi `Invoke-RestMethod -Method Post -Uri http://localhost:3000/checkout -ContentType "application/json" -Body '{"address_id":1,"items":[]}'`. 2. Đăng nhập `customer@gmail.com`, gọi `POST http://localhost:3000/checkout` với `items: [{"original_id":26,"price":100000,"quantity":1}]`, sau đó gọi `GET http://localhost:3000/orders/<order_id>`.
  - **Kết quả mong đợi:** (1) Không token trả `401`; (2) Server bỏ qua giá client `100.000₫`, không áp giảm VIP cho customer thường và lưu `total_price = 600000` (`YC-608`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

---

## 2. Cập nhật "Ca tương ứng" cho PT (hành động sửa PT trên Jira)
- `PT-601` (`OMNI-558`): `TC-609`, `TC-610`, `TC-611`, `TC-612`
- `PT-602` (`OMNI-559`): `TC-601`, `TC-602`, `TC-603`, `TC-604`, `TC-606`, `TC-607`, `TC-608`
- `PT-603` (`OMNI-560`): `TC-604`, `TC-605`, `TC-613`, `TC-614`, `TC-615`

## 3. Bảng phủ AC → TC (12/12 AC = 100%)
- `US-601-AC1`: `TC-601` · `US-601-AC2`: `TC-602` · `US-601-AC3`: `TC-603`
- `US-602-AC1`: `TC-604` · `US-602-AC2`: `TC-604`, `TC-605` · `US-602-AC3`: `TC-607` · `US-602-AC4`: `TC-606`
- `US-603-AC1`: `TC-610`, `TC-612` · `US-603-AC2`: `TC-609`, `TC-610`, `TC-611` · `US-603-AC3`: `TC-613`, `TC-614` · `US-603-AC4`: `TC-608` · `US-603-AC5`: `TC-615`

**Tổng số TC cụm C6:** `15` TC (`14` Cao, `1` Trung bình; `12` Tự động hoá được = Có, `3` Không). Tự kiểm: Đạt 100%.
