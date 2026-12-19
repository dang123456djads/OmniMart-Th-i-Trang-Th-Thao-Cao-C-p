---
buoc: B8
cum: C3
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# Bản nháp B8 – Dữ liệu kiểm thử cụm C3 (Giỏ hàng & đặt hàng)

> Work type: `Bộ dữ liệu` (không có Parent theo bảng D3).
> Assignee: `Chí Nguyên` (Trương Nguyễn Chí Nguyên). Labels: `c3`.
> Kiểm tra trên Jira `OMNI` (19/12/2026): chưa có `Bộ dữ liệu` nào của cụm khác nên tạo mới theo dải `DL-301` → `DL-306`.

---

## 1. Danh sách Bộ dữ liệu (6 DL: `DL-301` → `DL-306`)

### DL-301
- **Work type:** Bộ dữ liệu
- **Summary:** `[DL-301] Tài khoản QA khách hàng và địa chỉ mẫu (customer, noaddress, vip, vipexpired)`
- **Trường = giá trị:** `Phải dọn = Có`; `Riêng tư = Có – đã ẩn danh`; `Assignee = Chí Nguyên`
- **Parent:** —
- **Labels:** `c3`
- **Liên kết (`relates to`):** `TC-301`, `TC-302`, `TC-303`, `TC-304`, `TC-306`, `TC-307`, `TC-308`, `TC-309`, `TC-311`, `TC-312`, `TC-313`, `TC-314`, `TC-315`, `TC-316`, `TC-317`, `TC-318`, `TC-319`, `TC-320`, `TC-321`, `TC-322`, `TC-323`, `TC-325`
- **Description:**
  - **Dùng cho ca:** `TC-301`–`TC-304`, `TC-306`–`TC-309`, `TC-311`–`TC-323`, `TC-325`.
  - **Bảng / màn hình:** `public.users`, `public.addresses` · WebClient `/login`, `/checkout`.
  - **Nội dung:** Tài khoản (mật khẩu chung `123456`): `customer@gmail.com` (2 địa chỉ: `12 Nguyễn Trãi…` mặc định, `96A Trần Phú…` phụ), `noaddress@gmail.com` (0 địa chỉ), `vip@gmail.com` (VIP còn 30 ngày, 1 địa chỉ mặc định), `vipexpired@gmail.com` (VIP hết hạn 1 ngày, 1 địa chỉ mặc định).
  - **Cách tạo:** Chạy `OmniMart_BTL-main/MobileApp/backend/supabase/seed_qa.sql` mục 2 (dòng 28–50) và mục 3 (dòng 55–68) trên Supabase SQL Editor.
  - **Cách dọn:** Chạy lại `seed_qa.sql` sau buổi chạy để khôi phục bảng `addresses`, `orders`, `users` về trạng thái chuẩn.
  - **Phụ thuộc thời gian:** `vip@gmail.com` có `vip_expire_at = now() + interval '30 days'`; `vipexpired@gmail.com` có `vip_expire_at = now() - interval '1 day'` → chạy lại `seed_qa.sql` trước mỗi buổi chạy.

### DL-302
- **Work type:** Bộ dữ liệu
- **Summary:** `[DL-302] Sản phẩm biên phí vận chuyển 500.000₫ cho khách thường và khách VIP`
- **Trường = giá trị:** `Phải dọn = Không`; `Riêng tư = Không`; `Assignee = Chí Nguyên`
- **Parent:** —
- **Labels:** `c3`
- **Liên kết (`relates to`):** `TC-311`, `TC-312`, `TC-313`, `TC-314`, `TC-315`, `TC-316`, `TC-317`, `TC-318`, `TC-319`, `TC-320`, `TC-321`, `TC-325`
- **Description:**
  - **Dùng cho ca:** `TC-311`–`TC-321`, `TC-325`.
  - **Bảng / màn hình:** `public.products`, `public.product_variants` · WebClient `/`, `/product/:id`, `/cart`, `/checkout`.
  - **Nội dung:** `[QA] Biên ship 499.999` (`499.999₫`), `[QA] Biên ship 500.000` (`500.000₫`), `[QA] Biên ship 500.001` (`500.001₫`), `[QA] Biên VIP 499.999` (gốc `600.000₫`, VIP `499.999₫`), `[QA] Biên VIP 500.000` (gốc `600.000₫`, VIP `500.000₫`), `[QA] Biên VIP 500.001` (gốc `600.000₫`, VIP `500.001₫`) — mỗi SP có 1 biến thể `M`, tồn kho `100`.
  - **Cách tạo:** Chạy `seed_qa.sql` mục 5 (dòng 80–118).
  - **Cách dọn:** Không cần dọn (dữ liệu seed tĩnh; chạy lại `seed_qa.sql` sẽ dọn các đơn hàng phát sinh).
  - **Phụ thuộc thời gian:** Không.

### DL-303
- **Work type:** Bộ dữ liệu
- **Summary:** `[DL-303] Sản phẩm đa biến thể và biên tồn kho 0 / 1 / 100 ([QA] Tồn kho & biến thể)`
- **Trường = giá trị:** `Phải dọn = Có`; `Riêng tư = Không`; `Assignee = Chí Nguyên`
- **Parent:** —
- **Labels:** `c3`
- **Liên kết (`relates to`):** `TC-301`, `TC-302`, `TC-303`, `TC-304`, `TC-305`, `TC-323`
- **Description:**
  - **Dùng cho ca:** `TC-301`–`TC-305`, `TC-323`.
  - **Bảng / màn hình:** `public.products`, `public.product_variants` · WebClient `/product/:id`, `/cart`, `/checkout` · WebAdmin `/admin/products`.
  - **Nội dung:** Sản phẩm `[QA] Tồn kho & biến thể` (giá gốc `300.000₫`, VIP `270.000₫`) gồm 4 biến thể màu `Đỏ`: size `S` (`300.000₫`, tồn `0`), size `M` (`300.000₫`, tồn `1`), size `L` (`300.000₫`, tồn `100`), size `XL` (`350.000₫`, tồn `100`).
  - **Cách tạo:** Chạy `seed_qa.sql` mục 5 (dòng 89, 108–111, 121–125).
  - **Cách dọn:** Chạy lại `seed_qa.sql` để khôi phục tồn kho chuẩn `0 / 1 / 100` và xoá giỏ `omnimart_cart`.
  - **Phụ thuộc thời gian:** Không.

### DL-304
- **Work type:** Bộ dữ liệu
- **Summary:** `[DL-304] Bộ mã giảm giá QA dùng cho thanh toán (PCT100, EXPIRED, VALID10)`
- **Trường = giá trị:** `Phải dọn = Không`; `Riêng tư = Không`; `Assignee = Chí Nguyên`
- **Parent:** —
- **Labels:** `c3`
- **Liên kết (`relates to`):** `TC-316`, `TC-319`
- **Description:**
  - **Dùng cho ca:** `TC-316`, `TC-319`.
  - **Bảng / màn hình:** `public.vouchers` · WebClient `/checkout` · API `POST /vouchers/apply`, `POST /checkout`.
  - **Nội dung:** `PCT100` (giảm `100%`, không giới hạn `max_discount`/`min_order`, còn hạn 1 năm); `EXPIRED` (giảm `10%`, hết hạn 1 ngày trước); `VALID10` (giảm `10%`, còn hạn 1 năm).
  - **Cách tạo:** Chạy `seed_qa.sql` mục 6 (dòng 135–149).
  - **Cách dọn:** Không cần dọn.
  - **Phụ thuộc thời gian:** `EXPIRED` tính theo `now() - interval '1 day'`, `PCT100`/`VALID10` theo `now() + interval '1 year'` → chạy lại `seed_qa.sql` trước buổi chạy.

### DL-305
- **Work type:** Bộ dữ liệu
- **Summary:** `[DL-305] Bộ dữ liệu nhập địa chỉ giao hàng hợp lệ và không hợp lệ (tiền tố TEST_)`
- **Trường = giá trị:** `Phải dọn = Có`; `Riêng tư = Có – đã ẩn danh`; `Assignee = Chí Nguyên`
- **Parent:** —
- **Labels:** `c3`
- **Liên kết (`relates to`):** `TC-307`, `TC-308`, `TC-309`
- **Description:**
  - **Dùng cho ca:** `TC-307`, `TC-308`, `TC-309`.
  - **Bảng / màn hình:** `public.addresses` · WebClient `/checkout` (form `"Thêm địa chỉ mới"`) · API `POST /addresses`.
  - **Nội dung:**
    - Hợp lệ: `full_name = "TEST_Nguyen Van A"`, `phone = "0912345678"`, `address = "TEST_100 Cau Giay, Ha Noi"`.
    - Thiếu trường: `full_name = "TEST_NoPhone"`, `address = "TEST_HN"` (bỏ trống `phone`).
    - Toàn khoảng trắng: `full_name = "   "`, `phone = "   "`, `address = "   "`.
    - SĐT sai định dạng: `full_name = "TEST_InvalidPhone"`, `phone = "abc"`, `address = "TEST_Addr"`.
  - **Cách tạo:** Nhập tay trực tiếp trên form `/checkout` hoặc truyền qua JSON body `POST /addresses` (toàn bộ dùng tiền tố `TEST_` và thông tin giả lập).
  - **Cách dọn:** Chạy lại `seed_qa.sql` mục 3 (dòng 55–57 tự xoá toàn bộ địa chỉ của `customer`, `vip`, `vipexpired`, `noaddress` rồi nạp lại chuẩn).
  - **Phụ thuộc thời gian:** Không.

### DL-306
- **Work type:** Bộ dữ liệu
- **Summary:** `[DL-306] Bộ payload API kiểm thử phân quyền, giả mạo giá và hiệu năng (/addresses, /checkout)`
- **Trường = giá trị:** `Phải dọn = Có`; `Riêng tư = Không`; `Assignee = Chí Nguyên`
- **Parent:** —
- **Labels:** `c3`
- **Liên kết (`relates to`):** `TC-308`, `TC-310`, `TC-318`, `TC-319`, `TC-322`, `TC-324`, `TC-325`
- **Description:**
  - **Dùng cho ca:** `TC-308`, `TC-310`, `TC-318`, `TC-319`, `TC-322`, `TC-324`, `TC-325`.
  - **Bảng / màn hình:** API `GET/POST /addresses`, `POST /checkout`, `GET /orders/:id` · `public.orders`, `public.order_items`, `public.payments`.
  - **Nội dung:**
    - Không token (`Authorization` trống) cho `GET/POST /addresses` và `POST /checkout`.
    - Thiếu `address_id` (`{"payment_method":"cod","items":[]}`) và giỏ rỗng (`{"address_id":<id>,"payment_method":"cod","items":[]}`).
    - Giả mạo `H-01`: `shipping_fee = 0`, `discount_amount = 499999`, `voucher_code = null` cho `[QA] Biên ship 499.999`.
    - Voucher hết hạn `H-02`: `voucher_code = "EXPIRED"`, `discount_amount = 50000`, `shipping_fee = 30000`.
    - Payload chuẩn đo hiệu năng 3 lần (`TC-325`): `[QA] Biên ship 500.000`, `shipping_fee = 0`, `discount_amount = 0`.
  - **Cách tạo:** Chạy trực tiếp các lệnh PowerShell `Invoke-RestMethod` ghi sẵn trong Description của từng TC.
  - **Cách dọn:** Chạy lại `seed_qa.sql` để xoá các đơn hàng phát sinh và reset `orders.id` về `1..5`.
  - **Phụ thuộc thời gian:** Phụ thuộc thời hạn của `EXPIRED` trong `seed_qa.sql` (chạy lại seed trước buổi chạy).

---

## 2. Mục "Thiếu dữ liệu"
- **Không có.** Toàn bộ 25 ca kiểm thử của cụm C3 (`TC-301` → `TC-325`) đều dùng trực tiếp dữ liệu có sẵn trong `seed_qa.sql` kết hợp dữ liệu nhập tay có tiền tố `TEST_` và payload API; không cần sửa `seed_qa.sql`.

---

## 3. Tự kiểm (theo Prompt B8 & D5 mục 12)

| # | Tiêu chí kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Mọi TC của cụm C3 (`25/25 TC`, `TC-301` → `TC-325`) đều liên kết ít nhất 1 `DL` | Đạt | Tổng 52 liên kết `DL relates to TC` |
| 2 | Mỗi `DL` có đúng giá trị `Phải dọn`, `Riêng tư` theo D6 và đủ 6 mục Description | Đạt | Đã đối chiếu D6 |
| 3 | Dữ liệu nhập tay dùng tiền tố `TEST_`, không chứa thông tin cá nhân thật; không sửa `seed_qa.sql` | Đạt | Đã kiểm |

### Nguồn đã đọc
- `HoSo_N07/nhap/C3/B6_ca_kiem_thu.md`, `OmniMart_BTL-main/MobileApp/backend/supabase/seed_qa.sql`, `testing-deliverables-workflow-v2.md` (mục B8, D3, D5, D6).

### Câu hỏi cần chốt
- Không có.
