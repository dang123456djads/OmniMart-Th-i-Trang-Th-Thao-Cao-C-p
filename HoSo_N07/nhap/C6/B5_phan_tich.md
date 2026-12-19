---
buoc: B5
cum: C6
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B5 – Phân tích đầu vào, Bảng quyết định & Chuyển trạng thái – Cụm C6 (VIP)

> Parent chung: Epic `[C6] VIP` (`OMNI-65`). Assignee: `Phan Anh Nguyễn`. Labels: `c6`.

---

## 1. Phân tích đầu vào (3 PT: `PT-601` → `PT-603`)

### PT-601
- **Work type:** Phân tích đầu vào
- **Summary:** `[PT-601] Tạm tính sau giảm VIP cho ngưỡng miễn phí vận chuyển 500.000₫`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP` (`OMNI-65`)
- **Labels:** `c6`
- **Liên kết:** `relates to` `YC-606`, `YC-609`
- **Description:**
  - **Điều kiện:** Tạm tính sau giảm VIP (`subtotalAfterVip`) quyết định phí vận chuyển trên `/checkout` (`Checkout.jsx:84-85`: `≥ 500.000₫` → `0₫`, `< 500.000₫` → `30.000₫`). **[ĐÁNH DẤU B6: ngưỡng phí ship chỉ tính ở giao diện `Checkout.jsx:85`, cần tạo ca kiểm cả hiển thị `/checkout` và `total_price`/`shipping_fee` lưu ở server!]**
  - **Miền hợp lệ:** Số nguyên dương, đơn vị VNĐ, bước nhảy `1₫`, ngưỡng `500.000₫`.
  - **Lớp hợp lệ:**
    - `LH-1`: `0 < subtotalAfterVip < 500.000` (tính phí ship `30.000₫`).
    - `LH-2`: `subtotalAfterVip ≥ 500.000` (miễn phí ship `0₫`).
  - **Lớp không hợp lệ:**
    - `LKH-1`: Tạm tính `≤ 0` / giỏ hàng rỗng (chuyển về `/cart` hoặc `400`).
    - `LKH-2`: Phí ship `shipping_fee` gửi lệch từ client API (đã phủ bởi C3 `H-01`).
  - **Giá trị biên (3 điểm quanh biên `500.000₫`, dùng dữ liệu `seed_qa.sql`):**
    - Dưới biên: `499.999₫` (`[QA] Biên VIP 499.999`, gốc `600.000₫`).
    - Tại biên: `500.000₫` (`[QA] Biên VIP 500.000`, gốc `600.000₫`).
    - Trên biên: `500.001₫` (`[QA] Biên VIP 500.001`, gốc `600.000₫`).
  - **Giá trị đại diện:** `499.999₫` (thu `30.000₫`), `500.000₫` (`0₫`), `500.001₫` (`0₫`), `500.000₫ + VALID10` (giảm `50.000₫`, vẫn `0₫` ship).
  - **Ca tương ứng:** *(điền ở B6)*

### PT-602
- **Work type:** Phân tích đầu vào
- **Summary:** `[PT-602] Trạng thái thành viên VIP (membership_type, vip_expire_at) và phiên đăng nhập`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP` (`OMNI-65`)
- **Labels:** `c6`
- **Liên kết:** `relates to` `YC-601`, `YC-603`, `YC-605`
- **Description:**
  - **Điều kiện:** Quyền hưởng đặc quyền VIP và nâng cấp/gia hạn VIP phụ thuộc vào JWT đăng nhập, `role`, `membership_type` (`normal` / `vip`) và `vip_expire_at` so với thời điểm hiện tại.
  - **Miền hợp lệ:** `membership_type ∈ {'normal', 'vip'}`, `vip_expire_at` dạng ISO timestamp (UTC).
  - **Lớp hợp lệ:**
    - `LH-1`: `customer` gói Standard (`membership_type = 'normal'`, `vip_expire_at = null` – `customer@gmail.com`).
    - `LH-2`: `customer` VIP còn hạn (`membership_type = 'vip'`, `vip_expire_at > now` – `vip@gmail.com`, `+30 ngày`).
    - `LH-3`: `customer` VIP đã hết hạn (`membership_type = 'vip'`, `vip_expire_at < now` – `vipexpired@gmail.com`, `-1 ngày`).
  - **Lớp không hợp lệ:**
    - `LKH-1`: Khách chưa đăng nhập (không có JWT token).
    - `LKH-2`: Tài khoản vai không phải `customer` (`shipper@gmail.com`) gọi `POST /user/upgrade-vip`.
  - **Giá trị biên:**
    - `vip_expire_at = now - 1 ngày` (`vipexpired@gmail.com` – vừa hết hạn).
    - `vip_expire_at = now + 30 ngày` (`vip@gmail.com` – còn hạn).
  - **Giá trị đại diện:** `customer@gmail.com`, `vip@gmail.com`, `vipexpired@gmail.com`, `shipper@gmail.com`, ẩn danh.
  - **Ca tương ứng:** *(điền ở B6)*

### PT-603
- **Work type:** Phân tích đầu vào
- **Summary:** `[PT-603] Giá sản phẩm, giá VIP (vip_price) và giá biến thể khi tính tiền`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP` (`OMNI-65`)
- **Labels:** `c6`
- **Liên kết:** `relates to` `YC-604`, `YC-607`, `YC-608`
- **Description:**
  - **Điều kiện:** Giá VIP hiển thị trên `/product/:id`, `/checkout` và tính lưu ở `POST /checkout` phụ thuộc vào `product.price`, `product.vip_price` và `product_variants.price`.
  - **Miền hợp lệ:** `price > 0`, `vip_price = null` hoặc `0 < vip_price ≤ price`, `variant.price > 0` (đơn vị VNĐ, bước `1₫`).
  - **Lớp hợp lệ:**
    - `LH-1`: Sản phẩm có `vip_price` và `variant.price = product.price` (`[QA] Biên VIP 500.000`: `600.000₫ / 500.000₫`).
    - `LH-2`: Sản phẩm không có `vip_price` (`vip_price = null`, `[QA] Không có giá VIP`: `200.000₫`).
    - `LH-3`: Biến thể có giá khác giá gốc (`[QA] Tồn kho & biến thể` size `XL`: `variant.price = 350.000₫`, `product.price = 300.000₫`, `vip_price = 270.000₫`).
  - **Lớp không hợp lệ:**
    - `LKH-1`: Request API `POST /checkout` gửi giả mạo `item.price = 100.000₫` thấp hơn giá CSDL.
  - **Giá trị biên:** `vip_price = null`; `variant.price > product.price` (`350.000₫ > 300.000₫`).
  - **Giá trị đại diện:** `[QA] Biên VIP 500.000`, `[QA] Không có giá VIP`, `[QA] Tồn kho & biến thể` (size XL), payload giả mạo `price: 100000`.
  - **Ca tương ứng:** *(điền ở B6)*

---

## 2. Bảng quyết định (bổ sung vào Description của `KB-602`, `KB-603`, `KB-606`)

### Bảng quyết định cho `KB-602` (`OMNI-545`) – Phân quyền `POST /user/upgrade-vip`
- **Số luật trước gộp:** `2 × 2 = 4` luật → **Sau gộp:** `3` luật (khi không có JWT thì vai trò không xét `—`).

| Điều kiện / Hành động | L1 | L2 | L3 |
|---|---|---|---|
| Có JWT hợp lệ | Không | Có | Có |
| Vai là `customer` | — | Không (`shipper`) | Có |
| **Kết quả mong đợi** | `401 Unauthorized` | `403 Forbidden` (chặn vai không phải customer) | `200`, nâng VIP 30 ngày, không trả trường `password` |

### Bảng quyết định cho `KB-603` (`OMNI-546`) – `/special-offers` & `/product/:id`
- **Số luật trước gộp:** `3 × 2 = 6` luật → **Sau gộp:** `4` luật (khi chưa đăng nhập hoặc customer thường thì `/special-offers` đều khoá bất kể `vip_price`).

| Điều kiện / Hành động | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| Trạng thái người dùng | Chưa đăng nhập | Customer thường | VIP còn hạn | VIP còn hạn |
| Sản phẩm có `vip_price` | Có | Có | Có | `null` |
| **`/special-offers`** | Khoá → nút `/login` | Khoá → nút `/profile` | Mở khoá | Mở khoá |
| **`/product/:id`** | Giá gốc + badge mờ `Giá VIP` | Giá gốc + badge mờ `Giá VIP` | Giá gốc gạch ngang + `Giá VIP của bạn` | Chỉ giá gốc, không badge VIP |

### Bảng quyết định cho `KB-606` (`OMNI-549`) – Nhất quán & bảo toàn giá trên `/checkout` / `POST /checkout`
- **Số luật trước gộp:** `2 × 2 × 2 = 8` luật → **Sau gộp:** `5` luật (chưa đăng nhập không xét VIP/sản phẩm).

| Điều kiện / Hành động | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Đã đăng nhập (JWT) | Không | Có | Có | Có | Có |
| VIP còn hạn | — | Không (`customer`) | Có (`vip`) | Có (`vip`) | Bất kỳ (gửi giả `price`) |
| Loại sản phẩm / Payload | — | SP có `vip_price` | `vip_price = null` | Biến thể `350k ≠ 300k` | API gửi `price = 100.000₫` |
| **Kết quả mong đợi** | Redirect `/login` / `401` | Không giảm VIP, lưu giá gốc | FE và BE khớp nhất quán | FE và BE khớp nhất quán | Server bỏ qua giá client, tính theo giá CSDL |

---

## 3. Bảng chuyển trạng thái (bổ sung vào Description của `KB-601` và `KB-604`)

### Chuyển trạng thái vòng đời thành viên VIP (`KB-601` `OMNI-544`, `KB-604` `OMNI-547`)

| Trạng thái hiện tại | Sự kiện: `POST /user/upgrade-vip` | Sự kiện: Quá `vip_expire_at` | Sự kiện: Mở `/special-offers` | Sự kiện: Đặt hàng `/checkout` |
|---|---|---|---|---|
| `Chưa đăng nhập` | Không hợp lệ (`401`) | — | Khoá → `/login` | Không hợp lệ (`401` / `/login`) |
| `Standard` (`normal`) | → `VIP còn hạn` (`+30 ngày`) | — | Khoá → `/profile` | Tính giá gốc |
| `VIP còn hạn` | → `VIP còn hạn` *(mã ghi đè `+30 ngày` mất ngày còn lại – `NV-601`)* | → `VIP hết hạn` | Mở khoá | Tính giá VIP |
| `VIP hết hạn` | → `VIP còn hạn` (`+30 ngày`, phải có nút gia hạn trên `/profile`) | — | Khoá *(mã vẫn mở – `NV-603`)* | Tính giá gốc nhất quán FE–BE *(mã lệch `+100k` – `NV-603`)* |

---

## 4. Tự kiểm
- Mỗi điều kiện đầu vào quan trọng cụm C6 có `PT-601`–`PT-603`, dùng đúng dữ liệu `[QA]` trong `seed_qa.sql`.
- Đã đánh dấu rõ `PT-601` (phí ship chỉ tính ở FE `Checkout.jsx:85`) để B6 kiểm cả FE và BE.
- Đủ bảng quyết định (trước/sau gộp) cho `KB-602`, `KB-603`, `KB-606` và bảng chuyển trạng thái cho `KB-601`, `KB-604`.
- Không có nội dung Mobile App hay mục 9.3.
