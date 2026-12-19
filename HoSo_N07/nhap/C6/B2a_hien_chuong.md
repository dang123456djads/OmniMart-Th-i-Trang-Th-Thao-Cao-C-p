---
buoc: B2a
cum: C6
nguoi_viet: Nguyễn Phan Anh
trang_thai: NHAP
nguoi_ra_soat:
---

# B2a – Hiến chương phiên khám phá – Cụm C6 (VIP)

> **Phạm vi cụm C6** (`HoSo_N07/cau_hinh_nhom.md` mục 2 & mục D2 sổ tay): Nâng cấp VIP (`/profile`, `POST /user/upgrade-vip`), hiển thị giá và ưu đãi VIP (`/special-offers`, `/product/:id`), tính giá VIP khi thanh toán (`/checkout`, `POST /checkout`).
> **Ngoài phạm vi** (D1 Q1 & mục 9.3): Mobile App, nhánh checkout lấy giỏ từ CSDL (`/cart/*`).
> **Story của cụm** (`cau_hinh_nhom.md` mục 9.2): `US-601`, `US-602`, `US-603` (2 phiên `P-C6-1` + `P-C6-2` chạm đủ cả 3 Story).

---

## 1. Danh sách chức năng cụm C6 (phạm vi Web)

| # | Chức năng | Story | Mức tin cậy ban đầu | Căn cứ (tài liệu / file:dòng) |
|---|---|---|---|---|
| 1 | Xem trạng thái thành viên (Standard / VIP, ngày hết hạn) tại tab "Gói thành viên VIP" trên `/profile` | US-601 | Có tài liệu | CNPM mục 2.1a (tr. 7), mục 5.1 (tr. 22); `WebClient/src/pages/Profile.jsx:207-255` |
| 2 | Customer nâng cấp lên gói VIP 30 ngày (`POST /user/upgrade-vip`), cập nhật `membership_type = 'vip'`, `vip_expire_at` và tạo bản ghi `subscriptions` (`amount: 99000`) | US-601 | Có tài liệu | README mục Tính năng nổi bật; CNPM mục 1.2 (tr. 5), mục 2.1a (tr. 7), mục 4.3 (tr. 20); `Profile.jsx:117-132`, `MobileApp/backend/src/routes/user.js:100-141` |
| 3 | Nâng cấp VIP không qua thanh toán; gọi lại `POST /user/upgrade-vip` khi đang là VIP sẽ ghi đè `vip_expire_at = now + 30 ngày` (mất ngày còn lại – giả thuyết `H-11`) | US-601 | Phỏng đoán | `user.js:105-115`; D7 `H-11` |
| 4 | Phân quyền API `POST /user/upgrade-vip`: yêu cầu JWT hợp lệ (`authMiddleware()`) | US-601 | Phỏng đoán | `user.js:100` (không giới hạn vai, chỉ kiểm đã đăng nhập) |
| 5 | Trang `/special-offers`: mở khoá danh sách ưu đãi & 3 sản phẩm giá VIP cho tài khoản VIP; khoá và hiển thị CTA đăng nhập/nâng cấp cho khách chưa đăng nhập và customer thường | US-602 | Có tài liệu | CNPM mục 2.1a (tr. 7), mục 3.3 (tr. 12); `WebClient/src/pages/SpecialOffers.jsx:12-183` |
| 6 | Trang `/product/:id`: hiển thị nổi bật "Giá VIP của bạn" (gạch ngang giá gốc) cho VIP; hiển thị badge "Giá VIP" mờ cho customer/khách; ẩn badge VIP khi `product.vip_price` là `null` | US-602 | Có tài liệu | CNPM mục 2.1a (tr. 7), mục 5.1 (tr. 22); `WebClient/src/pages/ProductDetail.jsx:213-242` |
| 7 | Kiểm tra hiệu lực VIP hết hạn trên giao diện: `Profile.jsx:208`, `SpecialOffers.jsx:12`, `ProductDetail.jsx:216`, `Checkout.jsx:46` chỉ kiểm `membership_type === 'vip'`, bỏ qua `vip_expire_at` | US-602, US-603 | Phỏng đoán | `Profile.jsx:208`, `SpecialOffers.jsx:12`, `ProductDetail.jsx:216`, `Checkout.jsx:46` |
| 8 | Fallback tính giá VIP khi `vip_price = null`: `/special-offers` tính 50% (`SpecialOffers.jsx:25`), `/checkout` tính 90% (`Checkout.jsx:78`), backend giữ nguyên giá gốc (`checkout.js:121`) | US-602, US-603 | Phỏng đoán | `SpecialOffers.jsx:25`, `Checkout.jsx:78`, `MobileApp/backend/src/routes/checkout.js:116-125` |
| 9 | Tính giá VIP tự động và bảo toàn giá phía server khi đặt hàng (`POST /checkout`), bao gồm kiểm tra `vip_expire_at > now` và tính tỷ lệ giảm VIP cho biến thể có giá khác giá gốc | US-603 | Có tài liệu | README mục Kiến trúc & Tính năng nổi bật; CNPM mục 1.2 (tr. 5), mục 2.2 (tr. 8); `Checkout.jsx:76-85`, `checkout.js:23-31, 97-125` |
| 10 | Ngưỡng miễn phí vận chuyển trên `/checkout` tính trên tạm tính sau giảm VIP (`≥ 500.000₫`), khác với mô tả "Miễn phí vận chuyển toàn quốc" trên trang VIP | US-602, US-603 | Phỏng đoán | `Checkout.jsx:84-85`, `Profile.jsx:247`, `SpecialOffers.jsx:163` |

---

## 2. Hiến chương phiên `P-C6-1` – Nâng cấp VIP và Hiển thị ưu đãi/giá VIP (`US-601`, `US-602`)

- **Thời lượng dự kiến:** 45–60 phút.
- **Mục tiêu:** Khám phá đầy đủ luồng nâng cấp gói VIP từ `/profile`, hành vi gia hạn lại (`H-11`), hiển thị trang `/special-offers` và `/product/:id` cho 4 nhóm đối tượng (khách chưa đăng nhập, customer thường, VIP còn hạn, VIP hết hạn) và kiểm tra phân quyền API `POST /user/upgrade-vip`.
- **Trang / URL cần mở:**
  - WebClient: `http://localhost:5174/profile`, `http://localhost:5174/special-offers`, `http://localhost:5174/product/:id`, `http://localhost:5174/login`
  - Backend API: `http://localhost:3000/user/upgrade-vip`, `http://localhost:3000/user/profile`
- **Tài khoản seed dùng** (mật khẩu `123456`, đã reset bằng `seed_qa.sql`):
  - Chưa đăng nhập (ẩn danh / xoá `localStorage`)
  - `customer@gmail.com` (customer thường, `membership_type = 'normal'`)
  - `vip@gmail.com` (VIP còn hạn 30 ngày)
  - `vipexpired@gmail.com` (VIP hết hạn 1 ngày)
  - `shipper@gmail.com` (vai nhân viên – thử phân quyền API nâng VIP)
- **Dữ liệu seed dùng:**
  - `[QA] Biên VIP 500.000` (giá gốc `600.000₫`, `vip_price = 500.000₫`)
  - `[QA] Tồn kho & biến thể` (giá gốc `300.000₫`, `vip_price = 270.000₫`, biến thể XL giá `350.000₫`)
  - `[QA] Không có giá VIP` (giá gốc `200.000₫`, `vip_price = null`)
- **Ý tưởng thử cụ thể (10 ý tưởng):**
  1. **(US-602 – Chưa đăng nhập)** Chưa đăng nhập, mở `/special-offers`: kiểm tra trạng thái khoá, danh sách đặc quyền mô tả, bấm nút `"Đăng Nhập Để Trở Thành VIP"` có chuyển sang `/login` không.
  2. **(US-602 – Chưa đăng nhập)** Chưa đăng nhập, mở `/product/:id` của `[QA] Biên VIP 500.000` và `[QA] Không có giá VIP`: quan sát cách hiển thị giá gốc và badge `"Giá VIP"`.
  3. **(US-602 – Customer thường)** Đăng nhập `customer@gmail.com`, mở `/special-offers`: kiểm tra trạng thái khoá và bấm `"Nâng Cấp VIP Ngay (99K/Tháng)"` có dẫn về `/profile` không.
  4. **(US-601 – Luồng chính nâng cấp VIP)** Với `customer@gmail.com`, vào `/profile` → tab `"Gói thành viên VIP"`: ghi nhận trạng thái trước khi nâng (`Gói Standard`), bấm `"Nâng cấp ngay"` → kiểm tra toast, ngày hết hạn mới (`hôm nay + 30 ngày`), xem có bước thanh toán không (`H-11`), tải lại trang (F5) và gọi `GET /user/profile` kiểm tra dữ liệu lưu trên server.
  5. **(US-602 – Sau khi nâng VIP)** Tiếp tục với `customer@gmail.com` vừa nâng VIP, mở `/special-offers` và `/product/:id` của `[QA] Biên VIP 500.000`: xác nhận khu vực VIP đã mở khoá, giá gốc gạch ngang và hiện `"Giá VIP của bạn"`.
  6. **(US-601 – Giả thuyết `H-11` nâng cấp lại khi đang là VIP)** Đăng nhập `vip@gmail.com`, ghi lại `vip_expire_at` hiện tại qua `GET /user/profile` (và kiểm tra tab VIP trên `/profile` có hiện nút nâng cấp/gia hạn không). Gọi API `POST /user/upgrade-vip` với token `vip@gmail.com` → so sánh `vip_expire_at` mới với cũ (có bị ghi đè thành `now + 30 ngày` thay vì cộng dồn không?).
  7. **(US-602 – VIP hết hạn trên `/profile` & `/special-offers`)** Đăng nhập `vipexpired@gmail.com`: mở `/profile` tab VIP (có hiện ngày hết hạn đã qua và có nút gia hạn không?) và mở `/special-offers` (có bị khoá không hay vẫn mở khoá?).
  8. **(US-602 – VIP hết hạn trên `/product/:id`)** Với `vipexpired@gmail.com`, mở `/product/:id` của `[QA] Biên VIP 500.000`: kiểm tra có bị hiển thị nhầm `"Giá VIP của bạn"` không.
  9. **(US-602 – Sản phẩm không có `vip_price` & biến thể lệch giá)** Với `vip@gmail.com`, mở `[QA] Không có giá VIP` (`200.000₫`, `vip_price = null`) và `[QA] Tồn kho & biến thể` chọn size `XL` (`350.000₫`): quan sát giá hiển thị trên `/product/:id` và đối chiếu nếu xuất hiện trên `/special-offers`.
  10. **(US-601 – Phân quyền & biên API)** Gọi `POST /user/upgrade-vip`: (a) không có token → mong đợi `401`; (b) với token `shipper@gmail.com` (vai không phải customer) → quan sát có bị chặn hay cho nâng VIP luôn; (c) với body rỗng `{}` hoặc `plan` tuỳ ý.
- **Điều cần ghi lại:**
  - Trạng thái UI trước/sau nâng VIP, giá trị `membership_type` & `vip_expire_at` từ API, hành vi của `vipexpired@gmail.com` trên cả 3 trang, mã HTTP và JSON phản hồi của các lệnh API.
  - Chụp ảnh lưu vào `HoSo_N07/bang_chung/P-C6-1_01.png`, `P-C6-1_02.png`… cho các màn hình quan trọng và điểm bất thường.

---

## 3. Hiến chương phiên `P-C6-2` – Giá VIP khi thanh toán & Bảo toàn giá phía server (`US-602`, `US-603`)

- **Thời lượng dự kiến:** 45–60 phút.
- **Mục tiêu:** Khám phá tính toán giá VIP, giảm giá VIP, phí ship sau VIP trên `/checkout` và đối chiếu với tổng tiền lưu thực tế trên server (`POST /checkout` → `/orders` / `GET /orders/:id`) cho VIP còn hạn, VIP hết hạn, customer thường, sản phẩm không có `vip_price` và biến thể có giá khác giá gốc.
- **Trang / URL cần mở:**
  - WebClient: `http://localhost:5174/product/:id`, `http://localhost:5174/cart`, `http://localhost:5174/checkout`, `http://localhost:5174/orders`
  - WebAdmin (đối chiếu đơn lưu nếu cần): `http://localhost:5173/admin/orders`
  - Backend API: `http://localhost:3000/checkout`, `http://localhost:3000/orders/:id`
- **Tài khoản seed dùng** (mật khẩu `123456`, reset lại `seed_qa.sql` trước phiên):
  - `vip@gmail.com` (VIP còn 30 ngày)
  - `vipexpired@gmail.com` (VIP hết hạn 1 ngày)
  - `customer@gmail.com` (customer thường)
- **Dữ liệu seed dùng:**
  - `[QA] Biên VIP 499.999`, `[QA] Biên VIP 500.000`, `[QA] Biên VIP 500.001` (giá gốc `600.000₫`)
  - `[QA] Không có giá VIP` (giá gốc `200.000₫`, `vip_price = null`)
  - `[QA] Tồn kho & biến thể` size `L` (`300.000₫`) và size `XL` (`350.000₫`, `product.vip_price = 270.000₫`)
  - Voucher `VALID10` (giảm 10%)
- **Ý tưởng thử cụ thể (9 ý tưởng):**
  1. **(US-603 – Biên giá VIP & phí ship)** Đăng nhập `vip@gmail.com`, lần lượt đưa `[QA] Biên VIP 499.999`, `[QA] Biên VIP 500.000`, `[QA] Biên VIP 500.001` vào giỏ và mở `/checkout`: đối chiếu dòng `Tổng giá gốc`, `Đặc quyền VIP`, `Phí vận chuyển` (`30.000₫` vs `Miễn phí`) và `Tổng thanh toán`. Ghi nhận mâu thuẫn (nếu có) với mô tả `"Miễn phí vận chuyển toàn quốc"` ở trang VIP.
  2. **(US-603 – Đặt hàng VIP thành công & đối chiếu server)** Với `vip@gmail.com`, đặt hàng `[QA] Biên VIP 500.000` (COD): kiểm tra tổng tiền trên `/checkout` (`500.000₫`) có khớp với đơn lưu trên `/orders` và `GET /orders/:id` không.
  3. **(US-603 – VIP + Voucher kết hợp)** Với `vip@gmail.com`, thêm `[QA] Biên VIP 500.000` và áp voucher `VALID10` trên `/checkout`: kiểm tra voucher tính 10% trên `500.000₫` (sau giảm VIP) hay `600.000₫` (giá gốc), đặt hàng và kiểm tra tổng tiền lưu trên server.
  4. **(US-603 – Sản phẩm không có `vip_price`: FE vs BE)** Với `vip@gmail.com`, thêm `[QA] Không có giá VIP` (`200.000₫`, `vip_price = null`) vào giỏ, mở `/checkout` (quan sát FE có tự giảm 10% còn `180.000₫` + ship `30.000₫` = `210.000₫` không?) rồi bấm đặt hàng → đối chiếu tổng tiền lưu trên server (`230.000₫` hay `210.000₫`?).
  5. **(US-603 – Biến thể có giá khác giá gốc: FE vs BE)** Với `vip@gmail.com`, thêm `[QA] Tồn kho & biến thể` size `XL` (biến thể `350.000₫`, sản phẩm gốc `300.000₫`, `vip_price = 270.000₫`) vào giỏ, mở `/checkout` (FE tính giảm bao nhiêu?) rồi đặt hàng → đối chiếu tổng tiền lưu trên server (server tính theo tỷ lệ `350.000 × 0.9 = 315.000₫`).
  6. **(US-602, US-603 – VIP hết hạn khi thanh toán)** Đăng nhập `vipexpired@gmail.com`, thêm `[QA] Biên VIP 500.000` vào giỏ, mở `/checkout` (có hiển thị giảm VIP `500.000₫` không?) rồi bấm đặt hàng → đối chiếu đơn lưu trên `/orders` và `GET /orders/:id` (server có tính giá gốc `600.000₫` không?).
  7. **(US-603 – Customer thường không được giảm VIP)** Đăng nhập `customer@gmail.com`, thêm `[QA] Biên VIP 500.000` vào giỏ, mở `/checkout`: xác nhận không có dòng `Đặc quyền VIP`, giá gốc `600.000₫`, miễn phí ship, đặt hàng lưu đúng `600.000₫`.
  8. **(US-603 – Bảo toàn giá VIP phía server bằng API)** Dùng token `customer@gmail.com` gọi `POST /checkout` với `items` giả mạo giá thấp (VD gửi `price: 100000` cho `[QA] Biên VIP 500.000`) → kiểm tra `GET /orders/:id` xem server có bỏ qua giá client và lấy đúng giá gốc `600.000₫` từ CSDL không.
  9. **(US-603 – Phân quyền chưa đăng nhập)** Gọi `POST /checkout` không có token và truy cập trực tiếp `/checkout` khi chưa đăng nhập → xác nhận bị chặn (`401` / chuyển `/login`).
- **Điều cần ghi lại:**
  - Số tiền hiển thị trên `/cart`, `/checkout` và số tiền thực tế lưu trong đơn hàng (`GET /orders/:id` / `/orders`) ở từng ca, nhất là ca lệch giá giữa FE và BE (ý tưởng 4, 5, 6).
  - Chụp ảnh lưu vào `HoSo_N07/bang_chung/P-C6-2_01.png`, `P-C6-2_02.png`…

---

## 4. Tự kiểm & Nguồn đã đọc

| # | Tiêu chí kiểm tra (Prompt B2a & D5) | Kết quả |
|---|---|---|
| 1 | Phủ đủ mọi Story của cụm C6 (`US-601`, `US-602`, `US-603`) qua 2 phiên | Đạt |
| 2 | Mỗi chức năng có mức tin cậy ban đầu (`Có tài liệu` / `Phỏng đoán`) kèm nguồn | Đạt |
| 3 | Chạm giả thuyết `H-11` và các biên/phân quyền/lệch FE–BE | Đạt |
| 4 | Không đưa Mobile App hay chức năng mục 9.3 | Đạt |
| 5 | Đã tạo sẵn 2 tệp ghi chép trống `B2a_ghi_chep_P-C6-1.md`, `B2a_ghi_chep_P-C6-2.md` | Đạt |

**Nguồn đã đọc:** `HoSo_N07/cau_hinh_nhom.md`, `testing-deliverables-workflow-v2.md` (A3, B2a, D2, D5, D7), `OmniMart_BTL-main/README.md`, `OmniMart_BTL-main/BaoCao_OmniMart_CNPM.docx` (mục 1.2, 2.1a, 2.2, 3.3, 4.2, 4.3, 5.1), `user.js`, `checkout.js`, `Profile.jsx`, `SpecialOffers.jsx`, `ProductDetail.jsx`, `Checkout.jsx`, `seed_qa.sql`.

**Câu hỏi cần chốt:** Không có ở bước B2a (các điểm bất thường về `H-11`, VIP hết hạn và công thức fallback `vip_price = null` sẽ chuyển thành `NV-6xx` sau khi quan sát thật ở B2b).
