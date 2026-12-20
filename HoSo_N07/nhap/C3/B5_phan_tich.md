---
buoc: B5
cum: C3
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# Bản nháp B5 – Phân tích đầu vào, Bảng quyết định & Chuyển trạng thái cụm C3 (Giỏ hàng & đặt hàng)

> Parent chung cho các `PT-xxx`: Epic `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`).
> Assignee: `Chí Nguyên` (Trương Nguyễn Chí Nguyên). Labels: `c3`.
> Dữ liệu biên tham chiếu trực tiếp.

---

## 1. Phân tích đầu vào (6 PT: `PT-301` → `PT-306`)

### PT-301
- **Work type:** Phân tích đầu vào
- **Summary:** `[PT-301] Số lượng sản phẩm trong giỏ hàng (quantity trên trang giỏ hàng)`
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Điều kiện:** Số lượng (`quantity`) của một dòng biến thể sản phẩm khi điều chỉnh bằng nút `-` / `+` trên trang giỏ hàng.
 - **Miền hợp lệ:** Số nguyên dương `≥ 1`, bước nhảy `1` (đơn vị: sản phẩm).
 - **Lớp hợp lệ:**
 - `L1`: `quantity = 1` (biên dưới giữ sản phẩm trong giỏ).
 - `L2`: `quantity ≥ 2` (tăng số lượng bằng nút `+`, tạm tính nhân theo `quantity`).
 - **Lớp không hợp lệ / kích hoạt xoá:**
 - `L3`: `quantity = 0` (bấm `-` khi đang là `1` → `updateQuantity` tự gọi `removeFromCart`, xoá dòng khỏi giỏ theo `LN-303`).
 - `L4`: `quantity < 0` (không nhập tay được qua UI, chỉ xảy ra nếu sửa bộ nhớ trình duyệt hoặc gửi dịch vụ hệ thống trực tiếp).
 - `L5`: `quantity > stock` (UI trang giỏ hàng không chặn tăng vượt tồn kho).
 - **Giá trị biên (biên dưới `1`):** Dưới biên `0` (tự xoá) · Tại biên `1` (giữ dòng) · Trên biên `2` (cộng dồn tạm tính).
 - **Giá trị đại diện:** `0`, `1`, `2`, `3` (dùng `[QA] Tồn kho & biến thể` size `L` giá `300.000₫` và size `XL` giá `350.000₫`).
 - **Ca tương ứng:** *(điền ở B6)*

### PT-302
- **Work type:** Phân tích đầu vào
- **Summary:** `[PT-302] Thông tin địa chỉ giao hàng (full_name, phone, address trên trang thanh toán & chức năng quản lý địa chỉ giao hàng)`
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Điều kiện:** 3 trường bắt buộc khi thêm địa chỉ mới (`full_name`, `phone`, `address`) trên trang thanh toán và chức năng quản lý địa chỉ giao hàng.
 - **Miền hợp lệ:** Chuỗi ký tự khác rỗng (sau khi bỏ khoảng trắng đầu/cuối); `phone` kỳ vọng chuỗi chữ số điện thoại Việt Nam (10 chữ số, bắt đầu bằng `0`).
 - **Lớp hợp lệ:**
 - `L1`: Đủ 3 trường hợp lệ, có tiền tố `TEST_` (VD `TEST_Nguyen Van A`, `0912345678`, `TEST_100 Cau Giay, Ha Noi`).
 - **Lớp không hợp lệ:**
 - `L2`: Thiếu hoặc rỗng 1 trong 3 trường (`""` hoặc bỏ khóa trong dữ liệu phản hồi dịch vụ hệ thống → UI HTML5 `required` chặn, dịch vụ hệ thống trả `từ chối do dữ liệu không hợp lệ`).
 - `L3`: Chuỗi chỉ gồm khoảng trắng (`" "`) → hiện vượt qua kiểm tra (`NV-303`).
 - `L4`: `phone` chứa chữ cái hoặc quá ngắn (`"abc"`, `"12"`) → hiện không có regex chặn (`NV-303`).
 - **Giá trị biên:** Độ dài 0 ký tự (`""`) · 1 ký tự (`"a"`) · 3 khoảng trắng (`" "`) · SĐT 10 số hợp lệ (`"0912345678"`).
 - **Giá trị đại diện:** Hợp lệ (`TEST_Nguyen Van A` / `0912345678` / `TEST_100 Cau Giay, Ha Noi`), thiếu `phone`, toàn khoảng trắng `" "`, SĐT `"abc"` (dùng tài khoản `noaddress@gmail.com`).
 - **Ca tương ứng:** *(điền ở B6)*

### PT-303
- **Work type:** Phân tích đầu vào
- **Summary:** `[PT-303] Tạm tính sau giảm VIP cho ngưỡng miễn phí vận chuyển lỗi xử lý hệ thống.000₫ (chỉ tính ở giao diện)`
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Điều kiện:** `subtotalAfterVip = cartTotal − vipDiscount` dùng để xác định `shippingFee` trên trang thanh toán. **[ĐÁNH DẤU: Ngưỡng `lỗi xử lý hệ thống.000₫` chỉ tính ở giao diện FE server không tự tính lại → B6 bắt buộc tạo ca kiểm cả giao diện trang thanh toán, trang giỏ hàng và đơn lưu ở server!]**
 - **Miền hợp lệ:** Số tiền nguyên không âm (đơn vị: `₫`, bước nhảy: `1₫`).
 - **Lớp hợp lệ:**
 - `L1`: `0 < subtotalAfterVip < lỗi xử lý hệ thống.000₫` → `shippingFee = 30.000₫`.
 - `L2`: `subtotalAfterVip ≥ lỗi xử lý hệ thống.000₫` → `shippingFee = 0₫` (`Miễn phí`).
 - **Lớp không hợp lệ:**
 - `L3`: `subtotalAfterVip = 0` (giỏ rỗng → không vào được trang thanh toán).
 - `L4`: Giả mạo phí vận chuyển = 0` gửi thẳng chức năng đặt hàng khi `subtotalAfterVip < lỗi xử lý hệ thống.000₫` (``, ``).
 - **Giá trị biên (tại mốc `lỗi xử lý hệ thống.000₫`, bước nhảy `1₫`):**
 - Dưới biên: `499.999₫` → `30.000₫` ship.
 - Tại biên: `lỗi xử lý hệ thống.000₫` → `0₫` ship.
 - Trên biên: `lỗi xử lý hệ thống.001₫` → `0₫` ship.
 - **Giá trị đại diện (từ ):**
 - Khách thường (`customer@gmail.com`): `[QA] Biên ship 499.999` (`499.999₫`), `[QA] Biên ship lỗi xử lý hệ thống.000` (`lỗi xử lý hệ thống.000₫`), `[QA] Biên ship lỗi xử lý hệ thống.001` (`lỗi xử lý hệ thống.001₫`).
 - Khách VIP (`vip@gmail.com`): `[QA] Biên VIP 499.999`, `[QA] Biên VIP lỗi xử lý hệ thống.000`, `[QA] Biên VIP lỗi xử lý hệ thống.001` (đều giá gốc `600.000₫`).
 - **Ca tương ứng:** *(điền ở B6)*

### PT-304
- **Work type:** Phân tích đầu vào
- **Summary:** `[PT-304] Tổng thanh toán cuối cùng và tham số phí vận chuyển, số tiền giảm giá ở chức năng đặt hàng
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Điều kiện:** Công thức `total_price = max(0, items_total + phí vận chuyển − số tiền giảm giá)` trên và cùng tham số phí vận chuyển, số tiền giảm giá, `voucher_code` gửi vào chức năng đặt hàng.
 - **Miền hợp lệ:** Số tiền nguyên `≥ 0` (đơn vị: `₫`, bước nhảy `1₫`); số tiền giảm giá phải tương ứng với `voucher_code` còn hiệu lực và đạt `min_order` trong CSDL; phí vận chuyển phải khớp quy tắc `lỗi xử lý hệ thống.000₫`.
 - **Lớp hợp lệ:**
 - `L1`: `items_total + phí vận chuyển − số tiền giảm giá > 0` (tổng dương bình thường, có hoặc không voucher).
 - `L2`: `items_total − số tiền giảm giá = 0` và phí vận chuyển = 0` (voucher `PCT100` trên đơn `≥ lỗi xử lý hệ thống.000₫` → `total_price = 0₫`).
 - `L3`: `items_total − số tiền giảm giá = 0` và phí vận chuyển = 30.000₫` (`PCT100` trên đơn `< lỗi xử lý hệ thống.000₫` → `total_price = 30.000₫`, `LN-302`).
 - **Lớp không hợp lệ:**
 - `L4`: Giả mạo số tiền giảm giá = 499999`, phí vận chuyển = 0`, `voucher_code = null` (``, `NV-306`).
 - `L5`: Gửi `voucher_code = "EXPIRED"`, số tiền giảm giá = 50000` (``, `NV-306`).
 - `L6`: Tài khoản VIP hết hạn (`vipexpired@gmail.com`) bị lệch giá giữa FE và BE (`NV-304`).
 - **Giá trị biên:** `total_price = 0₫` (`lỗi xử lý hệ thống.000 + 0 − lỗi xử lý hệ thống.000`) · `total_price = 30.000₫` (`499.999 + 30.000 − 499.999`) · `total_price` bị kẹp `max(0,...)` nếu giảm vượt tổng.
 - **Giá trị đại diện:** `[QA] Biên ship lỗi xử lý hệ thống.000` + `PCT100`; `[QA] Biên ship 499.999` + `PCT100`; `[QA] Biên VIP lỗi xử lý hệ thống.000` với `vipexpired@gmail.com`; chức năng đặt hàng với `EXPIRED` và số tiền giảm giá = 499999`.
 - **Ca tương ứng:** *(điền ở B6)*

### PT-305
- **Work type:** Phân tích đầu vào
- **Summary:** `[PT-305] Số lượng đặt hàng so với tồn kho biến thể (product_variants.stock)`
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Điều kiện:** Mối quan hệ giữa số lượng đặt `quantity` và tồn kho `stock` của biến thể tại thời điểm đặt hàng (`YC-312` mức `Phỏng đoán`, ``, `NV-308`).
 - **Miền hợp lệ (kỳ vọng nghiệp vụ):** Số nguyên `1 ≤ quantity ≤ stock` với `stock ≥ 1` (bước nhảy `1`).
 - **Lớp hợp lệ:**
 - `L1`: `stock ≥ 1` và `1 ≤ quantity ≤ stock` (VD size `L` tồn `100`, đặt SL `1`).
 - **Lớp không hợp lệ:**
 - `L2`: `stock = 0` và `quantity = 1` (hết hàng – size `S` tồn `0`).
 - `L3`: `stock = 1` và `quantity = 2` (vượt tồn kho – size `M` tồn `1`).
 - **Giá trị biên:**
 - Biên tồn kho rỗng: `stock = 0` (`quantity = 1`).
 - Biên tại tồn kho `stock = 1`: dưới biên `0` (không đặt) · tại biên `quantity = 1` (hợp lệ) · trên biên `quantity = 2` (vượt tồn).
 - **Giá trị đại diện (từ ):** `[QA] Tồn kho & biến thể` – size `S` (`stock = 0`), size `M` (`stock = 1`), size `L` (`stock = 100`).
 - **Ca tương ứng:** *(điền ở B6)*

### PT-306
- **Work type:** Phân tích đầu vào
- **Summary:** `[PT-306] Thời gian phản hồi dịch vụ hệ thống đặt hàng chức năng đặt hàng (YC-314 Phi chức năng)`
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Điều kiện:** Thời gian phản hồi (ms) của chức năng đặt hàng cho đơn hàng hợp lệ (1–5 sản phẩm) trên môi trường kiểm thử local (`YC-314`).
 - **Miền hợp lệ:** Số thực dương `0 < t ≤ 2.000 ms` (đơn vị: `ms`, lấy trung bình 3 lần đo độc lập).
 - **Lớp hợp lệ:** `t ≤ 2.000 ms` (Đạt ngưỡng hiệu năng).
 - **Lớp không hợp lệ:** `t > 2.000 ms` hoặc timeout / lỗi 5xx (Không đạt ngưỡng).
 - **Giá trị biên (tại ngưỡng `2.000 ms`):** Dưới ngưỡng (`< 2.000 ms`) · Tại ngưỡng (`= 2.000 ms`) · Vượt ngưỡng (`> 2.000 ms`).
 - **Giá trị đại diện:** Đơn 1 sản phẩm `[QA] Biên ship lỗi xử lý hệ thống.000` (COD), đo 3 lần bằng Chrome DevTools Network / PowerShell `Measure-Command`.
 - **Ca tương ứng:** *(điền ở B6)*

---

## 2. Bảng quyết định & Chuyển trạng thái bổ sung vào Kịch bản (`KB`)

### Sửa Description cho `KB-308` (`OMNI-362`) – Bảng quyết định tính tổng thanh toán
- **Số luật đầy đủ:** `3` (loại thành viên: Thường / VIP còn hạn / VIP hết hạn) × `2` (tạm tính sau VIP: `< 500k` / `≥ 500k`) × `3` (voucher: Không / `VALID10` / `PCT100`) = **`18` luật**.
- **Số luật sau gộp:** **`6` luật** (gộp các tổ hợp khách Thường và VIP còn hạn có cùng quy tắc cộng ship/trừ voucher; tách riêng VIP hết hạn để đối chiếu lệch FE/BE `NV-304` và 2 biên `PCT100` của `LN-302`).

| Luật | Thành viên | Tạm tính sau VIP | Voucher | Phí ship | Tổng thanh toán mong đợi | Ghi chú |
|---|---|---|---|---|---|---|
| R1 | Thường | `< lỗi xử lý hệ thống.000₫` | Không | `30.000₫` | `tạm tính + 30.000₫` | Kiểm cả FE & BE |
| R2 | Thường / VIP còn hạn | `≥ lỗi xử lý hệ thống.000₫` | `VALID10` (10%) | `0₫` | `tạm tính sau VIP − giảm 10%` | Luồng tổ hợp chuẩn |
| R3 | Thường | `≥ lỗi xử lý hệ thống.000₫` (`lỗi xử lý hệ thống.000₫`) | `PCT100` (100%) | `0₫` | `0₫` | Biên tổng `= 0₫` (`LN-302`) |
| R4 | Thường | `< lỗi xử lý hệ thống.000₫` (`499.999₫`) | `PCT100` (100%) | `30.000₫` | `30.000₫` | Voucher không giảm ship (`LN-302`) |
| R5 | VIP còn hạn | `< lỗi xử lý hệ thống.000₫` (`499.999₫` sau VIP) | Không | `30.000₫` | `529.999₫` | Biên ship sau VIP (`LN-301`) |
| R6 | VIP hết hạn (`vipexpired`) | `600.000₫` gốc (không được giảm VIP) | Không | `0₫` | FE và BE phải khớp `600.000₫` | Kiểm lỗi lệch `NV-304` |

### Sửa Description cho `KB-310` (`OMNI-364`) – Bảng quyết định điều kiện đặt hàng
- **Số luật đầy đủ:** `2` (đăng nhập: Có/Không) × `2` (giỏ hàng: Có hàng/Rỗng) × `2` (địa chỉ: Đã chọn/Chưa chọn) × `2` (phương thức: `CODtrang chủbank`) = **`16` luật**.
- **Số luật sau gộp:** **`5` luật** (gộp vì: chưa đăng nhập chặn ngay không xét điều kiện sau [8 → 1]; giỏ rỗng hoặc thiếu địa chỉ đều từ chối không phụ thuộc phương thức COD/bank [6 → 2]; giữ đủ 2 nhánh thành công COD và bank).

| Luật | Đã đăng nhập | Giỏ có hàng | Có địa chỉ | Phương thức | Kết quả mong đợi |
|---|---|---|---|---|---|
| R1 | Không | — | — | — | Chặn vào trang thanh toán (chuyển trang đăng nhập); dịch vụ hệ thống trả `từ chối do chưa đăng nhập chưa đăng nhập` |
| R2 | Có | Không (rỗng) | — | — | UI chuyển trang giỏ hàng; dịch vụ hệ thống `items: []` trả `400 Cart is empty` |
| R3 | Có | Có | Không | — | UI toast `"Vui lòng chọn hoặc thêm địa chỉ nhận hàng"`; dịch vụ hệ thống trả `400 Missing address` |
| R4 | Có | Có | Có | `COD` | Tạo đơn `pending` (`payment_method = cod`), xoá giỏ, chuyển trang danh sách đơn hàng |
| R5 | Có | Có | Có | `bank` | Hiện thông tin Techcombank + `OM...`, tạo đơn `pending` (`payment_method = bank`), xoá giỏ |

### Sửa Description cho `KB-302` (`OMNI-356`) – Bảng chuyển trạng thái giỏ hàng giỏ hàng lưu trên trình duyệt

| Trạng thái nguồn | Sự kiện | Trạng thái đích | Ghi chú |
|---|---|---|---|
| `Rỗng` | Thêm biến thể sản phẩm (đã đăng nhập) | `Có hàng` | Lưu vào giỏ hàng lưu trên trình duyệt, badge tăng |
| `Rỗng` | Mở trang thanh toán trực tiếp | `Rỗng` (chuyển trang giỏ hàng) | Không cho thanh toán |
| `Có hàng` | Nhấn F5 tải lại trang | `Có hàng` | Giữ nguyên số lượng và tổng tiền |
| `Có hàng` | Tăng/giảm SL (SL mới `≥ 1`) | `Có hàng` | Cập nhật tạm tính tức thì |
| `Có hàng` (1 dòng, SL = 1) | Bấm `-` giảm SL xuống `0` hoặc bấm thùng rác | `Rỗng` | Tự xoá dòng (`LN-303`) |
| `Có hàng` | Đặt hàng thành công (chức năng đặt hàng 200) | `Rỗng` | Gọi `clearCart` |
| `Có hàng` | Đăng xuất rồi đăng nhập tài khoản khác | `Có hàng` *(hiện trạng mã)* | Mã hiện không xoá giỏ hàng lưu trên trình duyệt – đã ghi nhận nghi vấn `NV-301` |

---

## 3. Liên kết cần tạo trên Jira

| Nguồn (`PT`) | Loại liên kết | Đích (`YC`) |
|---|---|---|
| `PT-301` | `relates to` | `YC-301` |
| `PT-302` | `relates to` | `YC-305` |
| `PT-303` | `relates to` | `YC-307` |
| `PT-304` | `relates to` | `YC-308`, `YC-309` |
| `PT-305` | `relates to` | `YC-312` |
| `PT-306` | `relates to` | `YC-314` |

*(Tổng thao tác J-PUSH: 6 tạo `PT` + 7 liên kết `PT → YC` + 3 sửa Description của `KB-302`, `KB-308`, `KB-310` = **16 thao tác**).*

---

## 4. Tự kiểm (theo Prompt B5 & D5 mục 12)

| # | Tiêu chí kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Mỗi điều kiện đầu vào quan trọng của C3 có 1 `PT` đủ 7 mục (Điều kiện, Miền, Lớp hợp lệ, Lớp không hợp lệ, Biên 3 điểm, Đại diện, Ca tương ứng) | Đạt | `PT-301` → `PT-306` |
| 2 | Sử dụng dữ liệu biên sẵn trong (`499.999/lỗi xử lý hệ thống.000/lỗi xử lý hệ thống.001`, tồn kho `0/1/100`, `PCT100`, `EXPIRED`) | Đạt | Đã trích đúng tên SP & voucher QA |
| 3 | Đánh dấu rõ ngưỡng chỉ có ở giao diện để B6 tạo ca kiểm cả FE và BE | Đạt | Ghi đậm trong `PT-303` |
| 4 | KB dùng Bảng quyết định (`KB-308`, `KB-310`) có số luật đầy đủ → sau gộp + lý do gộp; KB dùng Chuyển trạng thái (`KB-302`) có bảng trạng thái × sự kiện | Đạt | Mục 2 |
| 5 | Không có nội dung Mobile App hoặc mục 9.3 | Đạt | Đã kiểm tra |

### Nguồn đã đọc
- `HoSo_N07/nhap/C3/B2b_yeu_cau.md`, `B4_kich_ban.md`
- 
- 
- 
- `testing-deliverables-workflow-v2.md` (mục B5, D2, D3, D5)

### Câu hỏi cần chốt
- Không có.