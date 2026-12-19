---
buoc: B2a
cum: C4
nguoi_viet: Hà Doãn Quân
trang_thai: NHAP
nguoi_ra_soat:
---

# B2a – Hiến chương phiên khám phá – Cụm C4 (Voucher)

## 1. Danh sách chức năng cụm C4 (phạm vi Web)

> Loại trừ theo `cau_hinh_nhom.md` mục 9.3 và D1 Q1: Mobile App. (Lưu ý: trên WebAdmin không có giao diện sửa voucher `PUT /admin/vouchers/:id`, chỉ có xem, tạo, xoá).

| # | Chức năng | Story (backlog 9.2) | Mức tin cậy ban đầu | Nguồn căn cứ |
|---|---|---|---|---|
| 1 | Khách (kể cả chưa đăng nhập) xem danh sách voucher còn hạn trên `/vouchers` (`GET /vouchers/list`), hiển thị `% giảm`, `min_order`, `max_discount`, ngày hết hạn, nút "Sao chép" mã | US-401 | Có tài liệu | `README.md` mục Tính năng nổi bật; `BaoCao_OmniMart_CNPM.docx` mục 2.1a; `WebClient/src/pages/Vouchers.jsx:12-36,80-139`; `MobileApp/backend/src/routes/vouchers.js:9-25` |
| 2 | Khách áp mã voucher khi thanh toán tại `/checkout` (`POST /vouchers/apply`, yêu cầu đăng nhập): kiểm mã tồn tại (404), kiểm hết hạn (400), kiểm đơn tối thiểu `min_order` (400), tính giảm giá `Math.floor(subtotal * discount_percent / 100)` có trần `max_discount` | US-402 | Có tài liệu | `README.md` mục Tính năng nổi bật; `BaoCao_OmniMart_CNPM.docx` mục 1.2, 2.1a; `WebClient/src/pages/Checkout.jsx:88-96`; `MobileApp/backend/src/routes/vouchers.js:130-170` |
| 3 | Voucher không được kiểm lại ở server khi đặt hàng `POST /checkout` (giả thuyết H-02) | US-402 | Phỏng đoán | `MobileApp/backend/src/routes/vouchers.js:130-164`; sổ tay mục D7 (H-02) |
| 4 | `POST /vouchers/apply` chấp nhận `code` kiểu số hoặc `subtotal` âm/chuỗi (giả thuyết H-16) | US-402 | Phỏng đoán | `MobileApp/backend/src/routes/vouchers.js:132-165`; sổ tay mục D7 (H-16) |
| 5 | Admin xem danh sách tất cả voucher (cả hết hạn), tạo voucher mới (`POST /admin/vouchers`), xoá voucher (`DELETE /admin/vouchers/:id`) tại `/admin/vouchers` | US-403 | Có tài liệu | `README.md` mục Kiến trúc WebAdmin; `BaoCao_OmniMart_CNPM.docx` mục 2.1b; `WebAdmin/src/pages/Vouchers.jsx:27-72`; `MobileApp/backend/src/routes/admin.js:689-718` |
| 6 | Route `/admin/vouchers` do `admin.js` xử lý trước `vouchers.js` nên `POST /admin/vouchers` không kiểm `% giảm` (0, âm, >100), không kiểm mã trùng hay trường bắt buộc như `vouchers.js:48-75` (giả thuyết H-10) | US-403 | Phỏng đoán | `MobileApp/backend/src/routes/admin.js:698-709`; `MobileApp/backend/src/routes/vouchers.js:46-86`; sổ tay mục D2, D7 (H-10) |
| 7 | Phân quyền quản trị voucher: chỉ `admin` thấy menu "Mã giảm giá" và được gọi `/admin/vouchers*`; `thukho`, `cskh`, `shipper`, `customer`, khách chưa đăng nhập bị chặn | US-403 | Phỏng đoán | `WebAdmin/src/App.jsx:22-26`; `WebAdmin/src/components/Sidebar.jsx:27-44`; `MobileApp/backend/src/routes/admin.js:689,698,711` |

---

## 2. Hiến chương phiên P-C4-1 (WebClient: Xem & Áp dụng Voucher)

- **Mã phiên:** `P-C4-1`
- **Thời lượng dự kiến:** 45–60 phút
- **Story bao phủ:** `US-401`, `US-402`
- **Mục tiêu:** Khám phá trang danh sách voucher (`/vouchers`) và luồng áp dụng voucher tại `/checkout` với đầy đủ các trường hợp hợp lệ, biên `min_order`, trần `max_discount`, hết hạn, mã sai, phân quyền chưa đăng nhập, và kiểm chứng giả thuyết H-02, H-16.
- **Trang / URL cần mở:**
  - `http://localhost:5174/vouchers`
  - `http://localhost:5174/checkout`
  - Backend API `http://localhost:3000/vouchers/apply` (cho ý tưởng thử H-16)
- **Tài khoản seed dùng (mật khẩu `123456`):**
  - Khách chưa đăng nhập (xem `/vouchers` và thử gọi `/vouchers/apply`)
  - `customer@gmail.com` (`customer`)
  - `vip@gmail.com` (`customer`, VIP còn 30 ngày)
- **Dữ liệu seed dùng (`seed_qa.sql`):**
  - Voucher QA: `VALID10` (10%), `MIN300` (10%, đơn tối thiểu 300.000đ), `CAP50` (20%, giảm tối đa 50.000đ), `EXPIRED` (hết hạn hôm qua), `TODAY` (hết hạn 23:59:59 hôm nay giờ VN), `PCT100` (100%)
  - Sản phẩm QA: `[QA] Không có giá VIP` (200.000đ — dưới `min_order` 300.000đ), `[QA] Tồn kho & biến thể` (300.000đ — đúng biên `min_order`, size L tồn 100), `[QA] Biên ship 500.000` (500.000đ — test trần `CAP50` 20% = 100.000đ → chặn còn 50.000đ)
- **Ý tưởng thử cụ thể (10 ý tưởng):**
  1. **(US-401 – Xem danh sách chưa đăng nhập)** Khi **chưa đăng nhập**, mở `http://localhost:5174/vouchers` → kiểm tra hiển thị 5 mã còn hạn (`VALID10`, `MIN300`, `CAP50`, `TODAY`, `PCT100`) và **không** hiển thị `EXPIRED`.
  2. **(US-401 – Sao chép mã)** Bấm nút "Sao chép" trên thẻ `VALID10` → quan sát trạng thái nút đổi thành "Đã lưu" trong 2 giây, toast hiện "Đã sao chép mã: VALID10", dán thử vào ô văn bản xem đúng `VALID10` không.
  3. **(US-402 – Áp mã hợp lệ & không phân biệt hoa thường)** Đăng nhập `customer@gmail.com`, thêm `[QA] Tồn kho & biến thể` (300.000đ) vào giỏ, mở `/checkout`, nhập `valid10` (chữ thường) và `  VALID10  ` (có khoảng trắng đầu/cuối) → quan sát số tiền giảm `30.000₫` và tổng tiền.
  4. **(US-402 – Biên `min_order`)** Dùng `MIN300` (tối thiểu 300.000đ) với 2 giỏ: (a) `[QA] Không có giá VIP` = 200.000đ (< 300.000đ) → quan sát thông báo lỗi; (b) `[QA] Tồn kho & biến thể` = 300.000đ (= 300.000đ) → quan sát có được giảm 30.000đ không.
  5. **(US-402 – Trần `max_discount`)** Dùng `CAP50` (20%, tối đa 50.000đ) với giỏ 200.000đ (20% = 40.000đ < 50.000đ) và giỏ 500.000đ (20% = 100.000đ → phải chặn còn 50.000đ).
  6. **(US-402 – Giảm 100%)** Áp `PCT100` trên giỏ 300.000đ → quan sát số tiền giảm, phí ship (30.000đ) và tổng thanh toán cuối cùng.
  7. **(US-402 – Mã hết hạn / không tồn tại / rỗng)** Tại `/checkout`, lần lượt nhập `EXPIRED`, `KHONGTONTAI`, để trống ô mã rồi bấm Áp dụng → ghi nguyên văn thông báo lỗi từng trường hợp.
  8. **(US-402 – Thay đổi mã / thay đổi giỏ & H-02)** Áp `VALID10` trên `/checkout`, sau đó thử đổi sang mã `CAP50`; kiểm tra xem có nút gỡ voucher không, và nếu áp `TODAY` hoặc gửi đơn khi voucher đã bị admin xoá giữa chừng thì `POST /checkout` có kiểm lại không (giả thuyết H-02).
  9. **(US-402 – Phân quyền `/vouchers/apply`)** Khi chưa đăng nhập, gọi `POST http://localhost:3000/vouchers/apply` với `{ "code": "VALID10", "subtotal": 300000 }` không có token → quan sát mã HTTP 401.
  10. **(US-402 – Giả thuyết H-16)** Dùng token `customer@gmail.com` gọi `POST http://localhost:3000/vouchers/apply` với các đầu vào dị biệt: `subtotal = -100000`, `subtotal = 0`, `subtotal = "abc"`, `code = 12345` → quan sát phản hồi (mã HTTP, `discount_amount`).
- **Điều cần ghi lại:** Danh sách voucher hiển thị, số tiền giảm thực tế, nguyên văn thông báo lỗi, mã HTTP trả về cho H-02/H-16, chụp ảnh `P-C4-1_01.png`… lưu vào `HoSo_N07/bang_chung/`.

---

## 3. Hiến chương phiên P-C4-2 (WebAdmin: Quản lý Voucher & Phân quyền)

- **Mã phiên:** `P-C4-2`
- **Thời lượng dự kiến:** 45–60 phút
- **Story bao phủ:** `US-403`
- **Mục tiêu:** Khám phá trang quản lý voucher (`/admin/vouchers`) với vai `admin`, kiểm tra tạo/xoá voucher hợp lệ và biên/không hợp lệ (giả thuyết H-10), đồng thời kiểm tra phân quyền với `thukho`, `cskh`, `shipper`, `customer`.
- **Trang / URL cần mở:**
  - `http://localhost:5173/login`
  - `http://localhost:5173/admin/vouchers`
  - `http://localhost:5174/vouchers` (đối chiếu sau khi tạo/xoá)
- **Tài khoản seed dùng (mật khẩu `123456`):**
  - `dang@gmail.com` (`admin`)
  - `thukho@gmail.com` (`thukho`)
  - `cskh@gmail.com` (`cskh`)
  - `shipper@gmail.com` (`shipper`)
  - `customer@gmail.com` (`customer`)
- **Dữ liệu seed dùng (`seed_qa.sql`):**
  - 6 voucher QA sẵn có (`VALID10`, `MIN300`, `CAP50`, `EXPIRED`, `TODAY`, `PCT100`).
  - Voucher tạo mới trong phiên đặt mã có tiền tố `TEST_` (VD `TEST_V15`, `TEST_V150`).
- **Ý tưởng thử cụ thể (9 ý tưởng):**
  1. **(US-403 – Xem danh sách Admin)** Đăng nhập `dang@gmail.com`, mở `http://localhost:5173/admin/vouchers` → kiểm tra có hiện đủ cả 6 voucher QA (bao gồm cả `EXPIRED`) và đúng các thông số `min_order`, `max_discount`, ngày hết hạn không.
  2. **(US-403 – Tạo voucher hợp lệ)** Bấm "Thêm mã mới", tạo `TEST_V15` (giảm `15%`, tối đa `40000`, đơn tối thiểu `200000`, hạn ngày tương lai) → kiểm tra xuất hiện trên WebAdmin và trên WebClient `/vouchers`.
  3. **(US-403 – Giả thuyết H-10: `% giảm` ngoài biên)** Thử tạo voucher `TEST_V150` với `discount_percent = 150`, `TEST_V0` với `discount_percent = 0`, và `TEST_VNEG` với `discount_percent = -10` → quan sát trình duyệt/backend có chặn không hay tạo thành công vào CSDL.
  4. **(US-403 – Giả thuyết H-10: Mã trùng & chữ thường)** Thử tạo voucher có mã trùng `VALID10` hoặc viết thường `test_lower` → quan sát hệ thống báo lỗi gì (500 Server error hay thông báo rõ ràng) và có tự viết hoa mã không.
  5. **(US-403 – Biên ngày hết hạn & giá trị âm)** Thử tạo `TEST_PAST` với ngày hết hạn trong quá khứ, và `TEST_MINNEG` với `min_order = -50000`, `max_discount = -10000` → quan sát phản hồi và kiểm tra `TEST_PAST` có bị ẩn ở WebClient `/vouchers` không.
  6. **(US-403 – Xoá voucher)** Bấm nút xoá trên `TEST_V15`: (a) bấm Cancel ở hộp thoại confirm → mã vẫn còn; (b) bấm OK → mã biến mất khỏi WebAdmin và WebClient `/vouchers`.
  7. **(US-403 – Kiểm tra không có chức năng Sửa)** Quan sát thẻ voucher trên `/admin/vouchers` xác nhận chỉ có nút Xoá, không có nút Sửa (đối chiếu CNPM mục 2.1b ghi "Chỉnh sửa và xóa voucher").
  8. **(US-403 – Phân quyền nhân viên không phải Admin)** Đăng nhập `thukho@gmail.com`, `cskh@gmail.com`, `shipper@gmail.com`: kiểm tra Sidebar không có mục "Mã giảm giá"; gõ thẳng URL `http://localhost:5173/admin/vouchers` → quan sát UI và mã HTTP từ `GET /admin/vouchers` (403).
  9. **(US-403 – Phân quyền `customer`)** Dùng token `customer@gmail.com` gọi thử `GET/POST/DELETE http://localhost:3000/admin/vouchers` → quan sát mã HTTP 403.
- **Điều cần ghi lại:** Mọi alert/thông báo, mã HTTP trả về cho H-10 (tạo 150%, 0%, trùng mã), sự khác nhau giữa CNPM và giao diện thật (không có nút Sửa), chụp ảnh `P-C4-2_01.png`… lưu vào `HoSo_N07/bang_chung/`.

---

## 4. Tự kiểm & Câu hỏi cần chốt

### Bảng tự kiểm (theo mục B2a sổ tay)
| Tiêu chí | Đạt / Chưa | Ghi chú |
|---|---|---|
| Đọc đủ README, CNPM, route backend, trang web, `seed_qa.sql`, D7 | Đạt | Đã trích nguồn cụ thể cho từng mục |
| Loại trừ Mobile App và chức năng mục 9.3 | Đạt | Chỉ nằm trong phạm vi WebClient/WebAdmin |
| 2 phiên khám phá phủ hết mọi Story của cụm C4 (`US-401`..`US-403`) | Đạt | `P-C4-1`: US-401, 402 · `P-C4-2`: US-403 |
| Mỗi phiên 45–60 phút, có 8–12 ý tưởng thử cụ thể | Đạt | `P-C4-1`: 10 ý tưởng · `P-C4-2`: 9 ý tưởng |
| Đã tạo sẵn 2 tệp ghi chép trống `B2a_ghi_chep_P-C4-1.md`, `B2a_ghi_chep_P-C4-2.md` | Đạt | `trang_thai: NHAP` |

### Nguồn đã đọc
- `OmniMart_BTL-main/README.md`
- `OmniMart_BTL-main/BaoCao_OmniMart_CNPM.docx` (mục 1.2, 2.1a, 2.1b)
- `OmniMart_BTL-main/MobileApp/backend/supabase/seed_qa.sql`
- `OmniMart_BTL-main/MobileApp/backend/src/routes/vouchers.js`, `admin.js`
- `OmniMart_BTL-main/WebClient/src/pages/Vouchers.jsx`, `pages/Checkout.jsx`
- `OmniMart_BTL-main/WebAdmin/src/App.jsx`, `components/Sidebar.jsx`, `pages/Vouchers.jsx`

### Câu hỏi cần chốt
1. Báo cáo CNPM mục 2.1b ghi Admin có chức năng "Chỉnh sửa và xóa voucher" và `vouchers.js:89` có `PUT /admin/vouchers/:id`, nhưng giao diện `WebAdmin/src/pages/Vouchers.jsx` không có nút Sửa và `admin.js` không định nghĩa `PUT /admin/vouchers/:id`. Cần xác nhận ở B2b đây là **Nghi vấn (NV)** hay **Yêu cầu bị thiếu trên Web**.
2. Trong `P-C4-1`, `Checkout.jsx` dùng `subtotal` để gọi `/vouchers/apply`: cần kiểm tra với tài khoản `vip@gmail.com` xem `subtotal` gửi lên là tổng trước VIP hay sau VIP để ghi nhận chính xác ở B2b.
