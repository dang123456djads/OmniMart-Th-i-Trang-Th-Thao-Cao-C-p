---
buoc: B8
cum: C4
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Hà Doãn Quân (tự rà theo quyết định nhóm)
---

# B8 – Dữ liệu kiểm thử – Cụm C4 (Voucher)

## 1. Bộ dữ liệu tái sử dụng từ Jira (không tạo trùng, chỉ thêm liên kết)
- **`[DL-301]` (`OMNI-499`)** – Tài khoản QA khách hàng và địa chỉ mẫu (`customer@gmail.com`, `vip@gmail.com`, mật khẩu `123456`, `seed_qa.sql:29-48`):
  - Liên kết thêm: `DL-301 relates to TC-403, TC-404, TC-405, TC-406, TC-407, TC-408, TC-409, TC-410, TC-412, TC-413, TC-414, TC-420`
- **`[DL-302]` (`OMNI-500`)** – Sản phẩm biên phí vận chuyển 500.000₫ cho khách thường và khách VIP (`[QA] Biên ship 500.000`, `[QA] Biên VIP 500.000`, `seed_qa.sql:84,87`):
  - Liên kết thêm: `DL-302 relates to TC-406, TC-408`
- **`[DL-303]` (`OMNI-501`)** – Sản phẩm đa biến thể và biên tồn kho (`[QA] Tồn kho & biến thể` Size `L` giá `300.000₫`, `seed_qa.sql:89,111`):
  - Liên kết thêm: `DL-303 relates to TC-403, TC-405, TC-407`
- **`[DL-304]` (`OMNI-502`)** – Bộ mã giảm giá QA (`VALID10`, `EXPIRED`, `PCT100`, `seed_qa.sql:137,140,144`):
  - Liên kết thêm: `DL-304 relates to TC-401, TC-402, TC-403, TC-407, TC-408, TC-409, TC-411, TC-418`
- **`[DL-501]` (`OMNI-556`)** – Tài khoản nhân viên QA (`dang@gmail.com`, `thukho@gmail.com`, `cskh@gmail.com`, `shipper@gmail.com`, mật khẩu `123456`, `seed_qa.sql:31-35`):
  - Liên kết thêm: `DL-501 relates to TC-415, TC-416, TC-417, TC-418, TC-419, TC-420`

---

## 2. Bộ dữ liệu tạo mới (Work type: Bộ dữ liệu — 3 DL)

### [DL-401] Bộ voucher biên `MIN300`, `CAP50`, `TODAY`, mã `KHONGTONTAI` và SP `[QA] Không có giá VIP` (200.000₫)
- **Phải dọn:** `Không` · **Riêng tư:** `Không` · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Liên kết:** `DL-401 relates to TC-401, TC-404, TC-405, TC-406, TC-410`
- **Description:**
  - **Dùng cho ca:** `TC-401`, `TC-404`, `TC-405`, `TC-406`, `TC-410`.
  - **Bảng/màn hình:** Bảng `public.vouchers`, `public.products`; màn hình WebClient `/vouchers`, `/checkout`.
  - **Nội dung:** `MIN300` (10%, `min_order = 300000`), `CAP50` (20%, `max_discount = 50000`), `TODAY` (10%, hết hạn 23:59:59 hôm nay giờ VN), mã không tồn tại `KHONGTONTAI`, và sản phẩm `[QA] Không có giá VIP` (`price = 200000` dùng cho biên dưới `min_order`).
  - **Cách tạo:** Chạy `MobileApp/backend/supabase/seed_qa.sql` khối 5 (`dòng 90, 113`) và khối 6 (`dòng 135-149`).
  - **Cách dọn:** Không cần dọn (chỉ đọc; xoá giỏ localStorage sau khi thử `/checkout`).
  - **Phụ thuộc thời gian:** Có — `TODAY` hết hạn lúc `23:59:59` ngày chạy seed theo múi giờ `Asia/Ho_Chi_Minh` (`seed_qa.sql:141-143`); bắt buộc chạy lại `seed_qa.sql` trong ngày thực thi L1.

### [DL-402] Bộ payload API dị biệt kiểm thử `POST /vouchers/apply` (H-16 và 401)
- **Phải dọn:** `Không` · **Riêng tư:** `Không` · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Liên kết:** `DL-402 relates to TC-411, TC-412, TC-413, TC-414`
- **Description:**
  - **Dùng cho ca:** `TC-411`, `TC-412`, `TC-413`, `TC-414`.
  - **Bảng/màn hình:** Endpoint `POST http://localhost:3000/vouchers/apply`.
  - **Nội dung:**
    - Không kèm header `Authorization` với `{"code":"VALID10","subtotal":300000}` (`TC-411`)
    - Token `customer@gmail.com` + `{"code":"VALID10","subtotal":-100000}` (`TC-412`)
    - Token `customer@gmail.com` + `{"code":"VALID10","subtotal":"abc"}` (`TC-413`)
    - Token `customer@gmail.com` + `{"code":12345,"subtotal":300000}` (`TC-414`)
  - **Cách tạo:** Truyền trực tiếp qua lệnh PowerShell `Invoke-RestMethod` ghi trong các ca `TC-411`..`TC-414`.
  - **Cách dọn:** Không cần dọn (API chỉ đọc, không ghi CSDL).
  - **Phụ thuộc thời gian:** Không.

### [DL-403] Dữ liệu tạo và xoá voucher WebAdmin tiền tố `TEST_` và biên `% giảm` (`0%`, `150%`) (H-10)
- **Phải dọn:** `Có` · **Riêng tư:** `Không` · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Liên kết:** `DL-403 relates to TC-415, TC-416, TC-417, TC-418`
- **Description:**
  - **Dùng cho ca:** `TC-415`, `TC-416`, `TC-417`, `TC-418`.
  - **Bảng/màn hình:** Bảng `public.vouchers`; màn hình WebAdmin `/admin/vouchers`.
  - **Nội dung:**
    - Hợp lệ: `TEST_V15` (`15%`, `max_discount = 40000`, `min_order = 200000`, `expired_at = 2027-12-31`)
    - Biên dưới: `TEST_V0` (`0%`, `expired_at = 2027-12-31`)
    - Biên trên: `TEST_V150` (`150%`, `expired_at = 2027-12-31`)
    - Trùng mã: `VALID10` (`10%`, `expired_at = 2027-12-31`)
  - **Cách tạo:** Nhập tay qua modal `"Thêm mã mới"` trên `/admin/vouchers` khi chạy `TC-415`..`TC-418`.
  - **Cách dọn:** Xoá `TEST_V15` ở bước 4 của `TC-415`, hoặc chạy lại `seed_qa.sql` (`dòng 24`: `delete from public.vouchers where code like 'TEST\_%' escape '\'`).
  - **Phụ thuộc thời gian:** Ngày `expired_at = 2027-12-31` là ngày tương lai cố định.

---

## 3. Thiếu dữ liệu & Tự rà soát (Prompt R)

### Thiếu dữ liệu trong `seed_qa.sql`
- Không thiếu (tất cả 6 voucher QA và sản phẩm biên đều đã có sẵn trong `seed_qa.sql`).

### Tự kiểm & Tự rà soát (5 tiêu chí Prompt R)
- **Phủ TC:** `20/20` TC cụm C4 (`TC-401`..`TC-420`) đều liên kết ≥ 1 bộ dữ liệu (`DL-401`..`DL-403`, `DL-301`..`DL-304`, `DL-501`).
- **Tái sử dụng:** Đã tái sử dụng `DL-301`..`DL-304`, `DL-501` trên Jira, không tạo trùng.
- **Đúng khuôn & D6:** Giá trị `Phải dọn` (`Có`/`Không`), `Riêng tư` (`Không`) khớp D6; mã đúng dải `DL-4xx`; nêu rõ phụ thuộc thời gian của `TODAY`; không có nội dung Mobile App.
- **Kết luận tự rà:** `DAT`.
