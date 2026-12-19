---
buoc: B4
cum: C4
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Hà Doãn Quân (tự rà theo quyết định nhóm)
---

# B4 – Kịch bản kiểm thử – Cụm C4 (Voucher)

> Đã đối chiếu với `DOC-03` (B3, `DA_DAY_JIRA`, duyệt ngày 19/12/2026).

## 1. Danh sách kịch bản kiểm thử (Work type: Kịch bản)

### [KB-401] Xem danh sách voucher khả dụng, lọc mã hết hạn và sao chép mã trên WebClient
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Kỹ thuật:** `Lớp tương đương`, `Chuyển trạng thái` · **Số ca dự kiến:** `2` (1 ca khách chưa đăng nhập xem `/vouchers` thấy `TODAY` và ẩn `EXPIRED` + 1 ca bấm `"Sao chép"` `VALID10` đổi nút `"Đã lưu"` + toast) · **Ưu tiên kiểm thử:** `Trung bình`
- **Description:**
  - **Tình huống:** Khách chưa đăng nhập mở `http://localhost:5174/vouchers`, kiểm tra hệ thống chỉ hiển thị voucher còn hạn (gồm `TODAY`, ẩn `EXPIRED`) và chức năng sao chép mã hoạt động đúng.
  - **Vai:** Khách chưa đăng nhập (và `customer`).
  - **US và tiêu chí chấp nhận liên quan:** `US-401-AC1`, `US-401-AC2`, `US-401-AC3`, `US-401-AC4`.
  - **YC liên quan:** `YC-401`, `YC-402`.
  - **Lý do chọn kỹ thuật:** Phân loại trạng thái hiệu lực voucher (`Còn hạn` / `Hết hạn hôm nay` / `Đã hết hạn`) bằng `Lớp tương đương` và `Chuyển trạng thái`.

### [KB-402] Áp dụng voucher tại trang thanh toán theo tổ hợp điều kiện (hạn, min_order, max_discount, VIP)
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Kỹ thuật:** `Bảng quyết định`, `Lớp tương đương và giá trị biên` · **Số ca dự kiến:** `6` (1 ca `valid10` chữ thường + 1 ca biên dưới `MIN300` 200k lỗi + 1 ca đúng biên `MIN300` 300k đạt + 1 ca trần `CAP50` trên 500k chặn 50k + 1 ca `PCT100` trên 300k giữ phí ship 30k + 1 ca `VALID10` với tài khoản VIP 500k giảm 50k) · **Ưu tiên kiểm thử:** `Cao`
- **Description:**
  - **Tình huống:** Khách hàng (`customer`, `vip`) áp dụng mã voucher tại `/checkout` với các tổ hợp điều kiện: mã hoa/thường, biên `min_order` (`300,000₫`), trần `max_discount` (`50,000₫`), giảm `100%` (`PCT100`), và tạm tính sau giảm VIP.
  - **Vai:** `customer`, `vip`.
  - **US và tiêu chí chấp nhận liên quan:** `US-402-AC1`, `US-402-AC2`, `US-402-AC3`.
  - **YC liên quan:** `YC-403`, `YC-404`.
  - **Lý do chọn kỹ thuật:** Nhiều điều kiện kết hợp (tồn tại × còn hạn × đủ `min_order` × vượt `max_discount`) phù hợp `Bảng quyết định` và `Giá trị biên`.

### [KB-403] Từ chối voucher không tồn tại, hết hạn, chưa đăng nhập và đầu vào sai kiểu ở `/vouchers/apply` (H-16)
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Kỹ thuật:** `Lớp tương đương`, `Đoán lỗi` · **Số ca dự kiến:** `6` (1 ca `EXPIRED` 400 + 1 ca `KHONGTONTAI` 404 + 1 ca chưa đăng nhập 401 + 1 ca `subtotal` âm H-16 + 1 ca `subtotal` chuỗi H-16 + 1 ca `code` kiểu số `12345` H-16) · **Ưu tiên kiểm thử:** `Cao`
- **Description:**
  - **Tình huống:** Kiểm tra các trường hợp ngoại lệ khi áp mã voucher: mã hết hạn, mã không tồn tại, gọi API không có token (401), và gọi API với `subtotal` âm/`"abc"` hoặc `code` kiểu số (`12345`).
  - **Vai:** `customer`, khách chưa đăng nhập.
  - **US và tiêu chí chấp nhận liên quan:** `US-402-AC3`, `US-402-AC4`, `US-402-AC5`.
  - **YC liên quan:** `YC-402`, `YC-404`, `YC-405` (Phỏng đoán – `NV-402`).
  - **Lý do chọn kỹ thuật:** Lớp không hợp lệ + `Đoán lỗi` theo giả thuyết `H-16` (D7).

### [KB-404] Admin xem, tạo voucher hợp lệ, kiểm tra biên `% giảm`/trùng mã (H-10) và xoá voucher
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Kỹ thuật:** `Lớp tương đương và giá trị biên`, `Đoán lỗi` · **Số ca dự kiến:** `4` (1 ca tạo `TEST_V15` hợp lệ + xoá sau confirm; 1 ca biên dưới `% giảm = 0`; 1 ca biên trên `% giảm = 150`; 1 ca tạo mã trùng `VALID10`) · **Ưu tiên kiểm thử:** `Cao`
- **Description:**
  - **Tình huống:** `admin` mở `/admin/vouchers` xem cả mã hết hạn (`EXPIRED`), tạo và xoá voucher `TEST_V15`, và kiểm tra xử lý đầu vào không hợp lệ (`discount_percent = 0`, `150`, mã trùng `VALID10` – giả thuyết `H-10`).
  - **Vai:** `admin`.
  - **US và tiêu chí chấp nhận liên quan:** `US-403-AC1`, `US-403-AC2`, `US-403-AC3`.
  - **YC liên quan:** `YC-406`, `YC-407`.
  - **Lý do chọn kỹ thuật:** Miền số `1..100` dùng `Giá trị biên` (`0`, `1`, `100`, `150`) kết hợp `Đoán lỗi` theo `H-10`.

### [KB-405] Phân quyền quản trị voucher chỉ cho phép Admin trên WebAdmin và API
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Kỹ thuật:** `Bảng quyết định` · **Số ca dự kiến:** `2` (1 ca `thukho` không thấy menu và gõ thẳng `/admin/vouchers` bị API trả 403 + 1 ca `cskh`/`shipper`/`customer` gọi `GET /admin/vouchers` nhận 403) · **Ưu tiên kiểm thử:** `Cao`
- **Description:**
  - **Tình huống:** Kiểm tra phân quyền truy cập `/admin/vouchers` và API `/admin/vouchers*` đối với các vai không phải `admin` (`thukho`, `cskh`, `shipper`, `customer`).
  - **Vai:** `thukho`, `cskh`, `shipper`, `customer`.
  - **US và tiêu chí chấp nhận liên quan:** `US-403-AC4`.
  - **YC liên quan:** `YC-408`.
  - **Lý do chọn kỹ thuật:** Tổ hợp vai trò × hành động truy cập UI/API dùng `Bảng quyết định`.

---

## 2. Liên kết cần tạo trên Jira
- `KB-401` `relates to` `US-401`, `YC-401`, `YC-402`
- `KB-402` `relates to` `US-402`, `YC-403`, `YC-404`
- `KB-403` `relates to` `US-402`, `YC-402`, `YC-404`, `YC-405`
- `KB-404` `relates to` `US-403`, `YC-406`, `YC-407`
- `KB-405` `relates to` `US-403`, `YC-408`

---

## 3. Bảng phủ YC → KB và US → AC → KB

### Phủ YC → KB (8/8 YC)
| YC | KB phủ |
|---|---|
| YC-401 | KB-401 |
| YC-402 | KB-401, KB-403 |
| YC-403 | KB-402 |
| YC-404 | KB-402, KB-403 |
| YC-405 | KB-403 |
| YC-406 | KB-404 |
| YC-407 | KB-404 |
| YC-408 | KB-405 |

### Phủ US → AC → KB (13/13 AC)
| US | AC | KB phủ |
|---|---|---|
| US-401 | AC1, AC2, AC3, AC4 | KB-401 |
| US-402 | AC1, AC2 · AC3 · AC4, AC5 | KB-402 · KB-402, KB-403 · KB-403 |
| US-403 | AC1, AC2, AC3 · AC4 | KB-404 · KB-405 |

---

## 4. Tổng số ca dự kiến & Tự kiểm
- **Tổng số ca dự kiến cụm C4:** `2 + 6 + 6 + 4 + 2 = 20` ca kiểm thử (khớp đúng 20 TC ở `B6_ca_kiem_thu.md`).
- **Tự kiểm:** 8/8 YC và 13/13 AC đều có KB phủ; không có nội dung Mobile App; đã đối chiếu `DOC-03 mục 5`.
