---
buoc: B2a
cum: C3
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: NHAP
nguoi_ra_soat:
---

# B2a – Hiến chương phiên khám phá cụm C3 (Giỏ hàng & đặt hàng)

> Phạm vi cụm C3 (theo `HoSo_N07/cau_hinh_nhom.md` mục 2 và mục D2 sổ tay): Giỏ hàng (`localStorage` `omnimart_cart`), trang thanh toán, sổ địa chỉ, phí ship, đặt hàng (`/cart`, `/checkout`, `GET/POST /addresses`, `POST /checkout`).
> **Ngoài phạm vi (mục 9.3 & D1 Q1):** Giỏ hàng lưu server (`/cart/*`), nhánh checkout lấy giỏ từ CSDL (`checkout.js:43-66`), sửa/xoá địa chỉ (web không có chức năng), Mobile App.

---

## 1. Danh mục chức năng cụm C3 (rút từ tài liệu & mã nguồn)

| # | Chức năng | Story (mục 9.2) | Mức tin cậy ban đầu | Căn cứ (tài liệu / file:dòng) |
|---|---|---|---|---|
| 1 | Thêm sản phẩm (theo biến thể size/màu) vào giỏ hàng; bắt buộc đăng nhập và chọn đủ size/màu | US-301 | Có tài liệu | CNPM mục 2.1a (tr. 7), mục 5.1 (tr. 22); `WebClient/src/pages/ProductDetail.jsx:57-105`; `WebClient/src/context/CartContext.jsx:22-33` |
| 2 | Lưu giỏ hàng trên `localStorage` (`omnimart_cart`) ở phía WebClient; không tự xoá khi đổi tài khoản | US-301 | Phỏng đoán | `WebClient/src/context/CartContext.jsx:13-20`; mục D7 (`H-18`) |
| 3 | Xem danh sách giỏ hàng, tăng/giảm số lượng (giảm xuống `< 1` tự xoá), xoá từng sản phẩm, tính tạm tính realtime | US-301 | Có tài liệu | CNPM mục 2.1a (tr. 7), mục 5.1 (tr. 22); `WebClient/src/pages/Cart.jsx:48-84`; `WebClient/src/context/CartContext.jsx:35-54` |
| 4 | Trang `/cart` luôn hiển thị cứng `Phí vận chuyển: Miễn phí`; bấm "Thanh toán ngay" chặn khi chưa đăng nhập hoặc giỏ rỗng | US-301 | Phỏng đoán | `WebClient/src/pages/Cart.jsx:17-30, 95-98` |
| 5 | Lấy danh sách địa chỉ giao hàng của người dùng đăng nhập (`GET /addresses`), ưu tiên chọn địa chỉ `is_default` | US-302 | Có tài liệu | README mục Tính năng nổi bật; CNPM mục 2.1a (tr. 7), mục 4.3 (tr. 20); `WebClient/src/pages/Checkout.jsx:62-73`; `MobileApp/backend/src/routes/addresses.js:7-15` |
| 6 | Thêm địa chỉ giao hàng mới ngay trên `/checkout` (`POST /addresses`), bắt buộc đủ `full_name`, `phone`, `address`; địa chỉ đầu tiên tự đặt `is_default = true`; không kiểm định dạng SĐT | US-302 | Phỏng đoán | `WebClient/src/pages/Checkout.jsx:119-145, 200-241`; `MobileApp/backend/src/routes/addresses.js:18-36` |
| 7 | Tính phí vận chuyển: miễn phí (`0₫`) khi tạm tính sau giảm VIP `≥ 500.000₫`, ngược lại `30.000₫` – chỉ tính ở giao diện | US-303 | Phỏng đoán | `WebClient/src/pages/Checkout.jsx:75-85`; mục D7 (`H-04`) |
| 8 | Hiển thị hóa đơn chi tiết trên `/checkout`: tổng giá gốc, giảm VIP (nếu VIP), giảm voucher (nếu áp), phí ship, tổng thanh toán `max(0, subtotalAfterVip + shippingFee - voucherDiscount)` | US-303 | Có tài liệu | README mục Tính năng nổi bật; CNPM mục 5.1 (tr. 22); `WebClient/src/pages/Checkout.jsx:174, 396-434` |
| 9 | Bảo toàn giá phía server: `POST /checkout` đọc giá gốc/VIP từ CSDL, nhưng nhận trực tiếp `shipping_fee` và `discount_amount` từ request body | US-303 | Phỏng đoán | CNPM mục 2.2 (tr. 8 – yêu cầu bảo toàn giá server-side); `MobileApp/backend/src/routes/checkout.js:13-14, 73-137`; mục D7 (`H-01`, `H-18`) |
| 10 | Chọn phương thức thanh toán: `COD` hoặc `Chuyển khoản Ngân hàng` (`bank`, hiện thông tin Techcombank và mã nội dung `OM<6 ký tự cuối user.id>`) | US-304 | Có tài liệu | README mục Tính năng nổi bật; CNPM mục 2.1a (tr. 7); `WebClient/src/pages/Checkout.jsx:276-331` |
| 11 | Đặt hàng (`POST /checkout`): yêu cầu đăng nhập (`authMiddleware`), bắt buộc có `address_id` (thiếu → 400 `"Missing address"`), tạo bản ghi `orders` (`status: pending`), `order_items`, `payments` (`status: pending`), sau đó xoá giỏ hàng và chuyển `/orders` | US-304 | Có tài liệu | CNPM mục 4.3 (tr. 20); `WebClient/src/pages/Checkout.jsx:148-171`; `MobileApp/backend/src/routes/checkout.js:7-20, 140-180` |
| 12 | Đặt hàng không kiểm tra và không trừ tồn kho (`stock`) của biến thể trong `product_variants`; không kiểm lại điều kiện voucher ở server | US-304 | Phỏng đoán | `MobileApp/backend/src/routes/checkout.js:140-175`; mục D7 (`H-02`, `H-03`) |

---

## 2. Hiến chương phiên khám phá `P-C3-1`

- **Mã phiên:** `P-C3-1`
- **Cụm / Story phủ:** C3 · `US-301` (Quản lý giỏ hàng), `US-302` (Chọn/thêm địa chỉ giao hàng)
- **Thời lượng dự kiến:** 45–60 phút
- **Mục tiêu:** Khám phá hành vi thật của giỏ hàng `localStorage` (`/cart`), phân quyền khi chưa đăng nhập/đổi tài khoản, hành vi lệch giá khi Admin đổi giá sản phẩm (`H-18`), và luồng xem/chọn/thêm địa chỉ trên `/checkout` (`GET/POST /addresses`) kể cả tài khoản chưa có địa chỉ và đầu vào biên/không hợp lệ.
- **Trang / URL cần mở:**
  - WebClient: `http://localhost:5174` (`/`, `/product/:id`, `/cart`, `/checkout`, `/login`)
  - WebAdmin (dùng cho thử nghiệm `H-18` đổi giá): `http://localhost:5173` (`/login`, `/admin/products`)
  - Backend API (kiểm tra phân quyền API địa chỉ): `http://localhost:3000/addresses`
- **Tài khoản seed dùng (mật khẩu `123456`):**
  - Khách chưa đăng nhập (ẩn danh)
  - `customer@gmail.com` (có 2 địa chỉ: 1 mặc định, 1 phụ)
  - `noaddress@gmail.com` (0 địa chỉ)
  - `dang@gmail.com` (admin – đổi giá sản phẩm để thử `H-18`)
- **Dữ liệu seed dùng (`seed_qa.sql`):**
  - Sản phẩm `[QA] Tồn kho & biến thể` (giá 300.000đ, biến thể S/M/L tồn 0/1/100, XL giá 350.000đ)
  - Sản phẩm `[QA] Biên ship 499.999` (499.999đ)
  - Địa chỉ mẫu của `customer@gmail.com` (2 địa chỉ) và `noaddress@gmail.com` (0 địa chỉ)
- **Ý tưởng thử cụ thể (10 ý tưởng):**
  1. *(Phân quyền – US-301)* Chưa đăng nhập: vào `/cart` (trống), thử vào trực tiếp `/checkout` → quan sát có bị chuyển về `/login` và hiển thị thông báo gì; mở trang chi tiết 1 sản phẩm bấm "Thêm vào giỏ" → quan sát phản hồi.
  2. *(Luồng chính – US-301)* Đăng nhập `customer@gmail.com`, thêm 2 biến thể khác nhau của `[QA] Tồn kho & biến thể` (size L giá 300.000đ và size XL giá 350.000đ) vào giỏ → mở `/cart` kiểm tra tách dòng theo biến thể, giá từng dòng, tạm tính, và nhãn `Phí vận chuyển` trên `/cart` (xem có hiện cứng `Miễn phí` dù `< 500.000đ` không).
  3. *(Biên số lượng – US-301)* Trên `/cart`, bấm `+` tăng số lượng lên 3, tải lại trang (F5) xem `localStorage` có giữ nguyên không; bấm `-` giảm từ 1 xuống 0 xem sản phẩm có bị xoá khỏi giỏ không; bấm nút thùng rác xoá hẳn sản phẩm còn lại để về trạng thái giỏ trống.
  4. *(Trạng thái đổi tài khoản – US-301)* Khi đang có 1 sản phẩm trong giỏ ở tài khoản `customer@gmail.com`, đăng xuất rồi đăng nhập `noaddress@gmail.com` → mở `/cart` xem giỏ hàng cũ trong `localStorage` có còn nguyên không.
  5. *(Giả thuyết H-18 – US-301 & US-303)* Thêm `[QA] Biên ship 499.999` vào giỏ bằng `customer@gmail.com` (lưu giá 499.999đ trong `localStorage`). Mở tab WebAdmin đăng nhập `dang@gmail.com` đổi giá sản phẩm đó (hoặc biến thể) thành `600.000đ`. Quay lại WebClient mở `/cart` và `/checkout` (không thêm lại), bấm đặt hàng → so sánh tổng tiền hiển thị trên `/checkout` với tổng tiền lưu trong đơn hàng trên WebAdmin (`/admin/orders`). *(Nhớ reset `seed_qa.sql` sau thử nghiệm này hoặc làm cuối phiên).*
  6. *(Luồng chính – US-302)* Đăng nhập `customer@gmail.com` (có 2 địa chỉ), mở `/checkout` → quan sát địa chỉ mặc định (`12 Nguyễn Trãi…`) có được tự chọn không; bấm chuyển sang địa chỉ phụ (`96A Trần Phú…`) xem khung viền/trạng thái chọn có đổi không.
  7. *(Tài khoản không có địa chỉ – US-302)* Đăng nhập `noaddress@gmail.com`, thêm 1 sản phẩm vào giỏ, mở `/checkout` → quan sát thông báo khi danh sách địa chỉ trống; bấm ngay "Xác nhận Đặt hàng" khi chưa có địa chỉ xem báo lỗi gì.
  8. *(Thêm địa chỉ mới – US-302)* Với `noaddress@gmail.com`, bấm "Thêm địa chỉ mới", nhập hợp lệ (`TEST_Nguyen Van A`, `0912345678`, `TEST_100 Cau Giay, Ha Noi`) → bấm "Lưu địa chỉ" → quan sát địa chỉ mới có tự gắn badge `Mặc định` và được tự chọn luôn không; F5 trang `/checkout` xem địa chỉ có còn lưu từ server không.
  9. *(Đầu vào không hợp lệ / biên – US-302)* Bấm "Thêm địa chỉ mới", thử: (a) để trống 1 trong 3 ô; (b) nhập toàn khoảng trắng `"   "`; (c) nhập SĐT sai định dạng như `"abc"` hoặc `"12"` → quan sát giao diện và API `POST /addresses` chấp nhận hay từ chối.
  10. *(Phân quyền API – US-302)* Mở PowerShell gọi `GET http://localhost:3000/addresses` và `POST http://localhost:3000/addresses` **không kèm token** (và thử `POST` thiếu trường `phone` có token) → ghi nhận mã HTTP và thông báo trả về.
- **Điều cần ghi lại:**
  - Số tiền, thông báo toast/alert, URL điều hướng, mã HTTP API thực tế cho từng thao tác.
  - Ảnh chụp màn hình các điểm đáng chú ý lưu vào `HoSo_N07/bang_chung/` dạng `P-C3-1_01.png`, `P-C3-1_02.png`…
  - Thời lượng thực tế ở cuối tệp `HoSo_N07/nhap/C3/B2a_ghi_chep_P-C3-1.md`.

---

## 3. Hiến chương phiên khám phá `P-C3-2`

- **Mã phiên:** `P-C3-2`
- **Cụm / Story phủ:** C3 · `US-303` (Phí ship & tổng tiền), `US-304` (Đặt hàng thành công hoặc bị từ chối đúng lý do)
- **Thời lượng dự kiến:** 45–60 phút
- **Mục tiêu:** Khám phá quy tắc tính phí ship quanh biên `500.000₫` cho khách thường & khách VIP (`H-04`), lệch tính giá VIP hết hạn giữa UI và server, đặt hàng COD vs chuyển khoản, đặt hàng khi tồn kho bằng 0 hoặc vượt tồn (`H-03`), và gọi API `POST /checkout` với tham số giả mạo/thiếu dữ liệu/không đăng nhập (`H-01`, `H-02`).
- **Trang / URL cần mở:**
  - WebClient: `http://localhost:5174` (`/product/:id`, `/cart`, `/checkout`, `/orders`, `/orders/:id`)
  - WebAdmin (đối chiếu tổng tiền đơn đã lưu): `http://localhost:5173/admin/orders`
  - Backend API (PowerShell `Invoke-RestMethod`): `http://localhost:3000/checkout`, `http://localhost:3000/auth/login`
- **Tài khoản seed dùng (mật khẩu `123456`):**
  - `customer@gmail.com` (khách thường, có địa chỉ mặc định)
  - `vip@gmail.com` (VIP còn 30 ngày, có địa chỉ mặc định)
  - `vipexpired@gmail.com` (VIP hết hạn 1 ngày, có địa chỉ mặc định)
  - `dang@gmail.com` (admin – xem đơn trên WebAdmin)
- **Dữ liệu seed dùng (`seed_qa.sql` – chạy lại `seed_qa.sql` trước khi bắt đầu phiên):**
  - `[QA] Biên ship 499.999`, `[QA] Biên ship 500.000`, `[QA] Biên ship 500.001`
  - `[QA] Biên VIP 499.999`, `[QA] Biên VIP 500.000`, `[QA] Biên VIP 500.001`
  - `[QA] Tồn kho & biến thể` (size S tồn `0`, size M tồn `1`, size L tồn `100`)
  - Voucher `VALID10` (10%), `PCT100` (100%)
- **Ý tưởng thử cụ thể (11 ý tưởng):**
  1. *(Biên phí ship khách thường – H-04, US-303)* Đăng nhập `customer@gmail.com`, lần lượt đưa riêng từng sản phẩm `[QA] Biên ship 499.999` → `500.000` → `500.001` vào giỏ và mở `/checkout` → ghi lại chính xác `Phí vận chuyển` và `Tổng thanh toán` ở cả 3 mốc (`499.999` = 30.000₫? `500.000` = 0₫? `500.001` = 0₫?).
  2. *(Biên phí ship khách VIP – H-04, US-303)* Đăng nhập `vip@gmail.com`, lần lượt thử `[QA] Biên VIP 499.999` → `500.000` → `500.001` trên `/checkout` → kiểm tra phí ship tính theo tạm tính **sau giảm VIP** hay theo giá gốc `600.000₫`.
  3. *(Biên tổng tiền = 0 với voucher 100% – US-303)* Với `customer@gmail.com`, đưa `[QA] Biên ship 500.000` vào giỏ, trên `/checkout` áp mã `PCT100` (giảm 100%) → quan sát `Tổng thanh toán` có về `0₫` không; thử với `[QA] Biên ship 499.999` + `PCT100` xem tổng còn `30.000₫` (phí ship) hay `0₫`.
  4. *(Trạng thái VIP hết hạn – US-303 & US-304)* Đăng nhập `vipexpired@gmail.com`, thêm `[QA] Biên VIP 500.000` (giá gốc 600.000đ, giá VIP 500.000đ) vào giỏ, mở `/checkout` → quan sát giao diện có vẫn hiện giảm VIP không; bấm đặt hàng rồi mở `/orders` (hoặc WebAdmin `/admin/orders`) đối chiếu tổng tiền thực tế server lưu (`600.000đ` hay `500.000đ`?).
  5. *(Luồng chính COD – US-304)* Đăng nhập `customer@gmail.com`, thêm `[QA] Biên ship 500.000` (SL 1), chọn địa chỉ mặc định, chọn thanh toán `COD`, bấm "Xác nhận Đặt hàng" → quan sát toast thành công, chuyển trang `/orders`, giỏ hàng đã bị xoá rỗng chưa, trạng thái đơn mới (`pending`) và tổng tiền đúng `500.000₫` chưa.
  6. *(Luồng thay thế Chuyển khoản ngân hàng – US-304)* Chọn phương thức `Chuyển khoản Ngân hàng` trên `/checkout` → kiểm tra khối thông tin Techcombank, STK, mã nội dung `OM...` có hiện đầy đủ; bấm đặt hàng → kiểm tra đơn mới tạo trong `/orders` và trên WebAdmin xem `payment_method` và `status` lưu là gì.
  7. *(Giả thuyết H-03 – Tồn kho = 0, US-304)* Đăng nhập `customer@gmail.com`, chọn `[QA] Tồn kho & biến thể` **size S (tồn kho = 0)** → thử thêm vào giỏ và bấm "Xác nhận Đặt hàng" → quan sát hệ thống có cho đặt thành công không.
  8. *(Giả thuyết H-03 – Vượt tồn kho = 1, US-304)* Chọn `[QA] Tồn kho & biến thể` **size M (tồn kho = 1)** với số lượng **2** → đặt hàng → kiểm tra đơn có tạo thành công không và quay lại xem tồn kho của size M trên WebAdmin (`/admin/products`) có bị trừ hay vẫn là `1`.
  9. *(Giả thuyết H-01 – Giả mạo phí ship & giảm giá qua API, US-303 & US-304)* Dùng PowerShell lấy token của `customer@gmail.com` rồi gọi `POST http://localhost:3000/checkout` với sản phẩm `[QA] Biên ship 499.999` nhưng cố tình truyền `shipping_fee: 0` và `discount_amount: 499999` (không cần voucher thật) → kiểm tra mã HTTP trả về và mở WebAdmin `/admin/orders` xem `total_price` đơn vừa tạo có bị thành `0` không.
  10. *(Giả thuyết H-02 – Không kiểm lại voucher khi checkout, US-304)* Qua API `POST /checkout` (có token `customer@gmail.com`), truyền `voucher_code: "EXPIRED"` và `discount_amount: 50000` → quan sát server có từ chối mã hết hạn hay vẫn tạo đơn thành công.
  11. *(Phân quyền & thiếu dữ liệu bắt buộc qua API – US-304)* Gọi `POST http://localhost:3000/checkout`: (a) không kèm token → kiểm tra có trả `401` không; (b) có token nhưng bỏ `address_id` → kiểm tra có trả `400 "Missing address"` không; (c) có token, có `address_id`, truyền `items: []` → kiểm tra có trả `400 "Cart is empty"` không.
- **Điều cần ghi lại:**
  - Số tiền hiển thị trên `/checkout` so với số tiền lưu trong đơn ở `/orders` và `/admin/orders`.
  - Mã HTTP và JSON trả về từ PowerShell cho các ca gọi API (ý tưởng 9, 10, 11).
  - Ảnh chụp màn hình lưu vào `HoSo_N07/bang_chung/` dạng `P-C3-2_01.png`, `P-C3-2_02.png`…
  - Thời lượng thực tế ở cuối tệp `HoSo_N07/nhap/C3/B2a_ghi_chep_P-C3-2.md`.

---

## Tự kiểm cuối bản nháp (theo Prompt B2a & D5 mục 12)

| # | Tiêu chí kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đã đọc đủ README, CNPM, route backend & trang web C3, `seed_qa.sql`, giả thuyết D7 | Đạt | Có trích dẫn `file:dòng` và mục tài liệu |
| 2 | Bỏ chức năng chỉ có trên Mobile App và mục 9.3 (`/cart/*`, sửa/xoá địa chỉ, nhánh DB cart) | Đạt | Đã ghi rõ ở phần đầu |
| 3 | Mỗi chức năng gắn Story thuộc backlog mục 9.2 và mức tin cậy ban đầu (`Có tài liệu` / `Phỏng đoán`) | Đạt | Đủ 12 dòng chức năng |
| 4 | Hai phiên `P-C3-1` và `P-C3-2` cộng lại phủ đủ 4 Story của C3 (`US-301` → `US-304`) | Đạt | `P-C3-1`: US-301, US-302 · `P-C3-2`: US-303, US-304 |
| 5 | Mỗi phiên dài 45–60 phút, có 8–12 ý tưởng thử (biên, sai định dạng, sai vai/phân quyền, sai trạng thái, D7) | Đạt | `P-C3-1`: 10 ý tưởng · `P-C3-2`: 11 ý tưởng |
| 6 | Đã tạo 2 tệp ghi chép trống `B2a_ghi_chep_P-C3-1.md`, `B2a_ghi_chep_P-C3-2.md` với `trang_thai: NHAP` | Đạt | Sẵn sàng cho bước làm tay |

### Nguồn đã đọc
- `HoSo_N07/toi.local.md`, `HoSo_N07/cau_hinh_nhom.md` (mục 1, 2, 4, 9)
- `testing-deliverables-workflow-v2.md` (mục B2a, D1, D2, D5, D7)
- `OmniMart_BTL-main/README.md`
- `OmniMart_BTL-main/BaoCao_OmniMart_CNPM.docx` (mục 2.1a, 2.2, 4.3, 5.1)
- `OmniMart_BTL-main/WebClient/src/context/CartContext.jsx`
- `OmniMart_BTL-main/WebClient/src/pages/Cart.jsx`
- `OmniMart_BTL-main/WebClient/src/pages/Checkout.jsx`
- `OmniMart_BTL-main/WebClient/src/pages/ProductDetail.jsx`
- `OmniMart_BTL-main/MobileApp/backend/src/routes/checkout.js`
- `OmniMart_BTL-main/MobileApp/backend/src/routes/addresses.js`
- `OmniMart_BTL-main/MobileApp/backend/supabase/seed_qa.sql`

### Câu hỏi cần chốt
- Không có ở bước B2a (các nghi vấn thực tế sẽ được ghi nhận trực tiếp trong quá trình chạy tay `P-C3-1` và `P-C3-2` để đưa vào B2b).
