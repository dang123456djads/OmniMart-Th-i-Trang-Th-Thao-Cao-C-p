---
buoc: B8
cum: C2
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Hà Doãn Quân (tự rà theo quyết định nhóm)
---

# B8 – Dữ liệu kiểm thử – Cụm C2 (Sản phẩm, danh mục, yêu thích)

## 1. Bộ dữ liệu tái sử dụng từ Jira (không tạo trùng, chỉ thêm liên kết)
- **`[DL-301]` (`OMNI-499`)** – Tài khoản QA khách hàng và địa chỉ mẫu (`customer@gmail.com`, `vip@gmail.com`, mật khẩu `123456`, `seed_qa.sql:29-48`):
  - Liên kết thêm: `DL-301 relates to TC-207, TC-208, TC-209, TC-210, TC-218`
- **`[DL-303]` (`OMNI-501`)** – Sản phẩm đa biến thể và biên tồn kho 0 / 1 / 100 (`[QA] Tồn kho & biến thể`, Size `S`=0, `M`=1, `L`=100, `XL`=350.000đ, `seed_qa.sql:89,109-112`):
  - Liên kết thêm: `DL-303 relates to TC-204, TC-206, TC-207, TC-208`
- **`[DL-501]` (`OMNI-556`)** – Tài khoản nhân viên QA (`dang@gmail.com`, `thukho@gmail.com`, `cskh@gmail.com`, `shipper@gmail.com`, mật khẩu `123456`, `seed_qa.sql:31-35`):
  - Liên kết thêm: `DL-501 relates to TC-211, TC-212, TC-213, TC-214, TC-215, TC-216, TC-217`

---

## 2. Bộ dữ liệu tạo mới (Work type: Bộ dữ liệu — 3 DL)

### [DL-201] Danh mục rỗng `[QA] Danh mục rỗng`, từ khoá tìm kiếm và ID sản phẩm không tồn tại
- **Phải dọn:** `Không` · **Riêng tư:** `Không` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Liên kết:** `DL-201 relates to TC-201, TC-202, TC-203, TC-205`
- **Description:**
  - **Dùng cho ca:** `TC-201`, `TC-202`, `TC-203`, `TC-205`.
  - **Bảng/màn hình:** Bảng `public.categories`, `public.products`; màn hình WebClient `/`, `/categories`, `/product/:id`.
  - **Nội dung:** Danh mục con `[QA] Danh mục rỗng` (`parent_id = 3` – `Phụ kiện`, 0 sản phẩm); 8 sản phẩm `[QA]`; từ khoá tìm kiếm `[QA]` và `khongtontai123`; ID sản phẩm không tồn tại `999999`.
  - **Cách tạo:** Chạy `MobileApp/backend/supabase/seed_qa.sql` khối 4 (`dòng 70-72`, tạo `[QA] Danh mục rỗng`) và khối 5 (`dòng 80-92`, tạo 8 sản phẩm `[QA]`).
  - **Cách dọn:** Không cần dọn (chỉ đọc).
  - **Phụ thuộc thời gian:** Không.

### [DL-202] Dữ liệu tạo và xoá sản phẩm WebAdmin tiền tố `TEST_` và giá âm
- **Phải dọn:** `Có` · **Riêng tư:** `Không` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Liên kết:** `DL-202 relates to TC-211, TC-212, TC-213`
- **Description:**
  - **Dùng cho ca:** `TC-211`, `TC-212`, `TC-213`.
  - **Bảng/màn hình:** Bảng `public.products`; màn hình WebAdmin `/admin/products`.
  - **Nội dung:** Sản phẩm hợp lệ `TEST_SP_01` (`price = 250000`, danh mục `Giày ➔ Giày Sneaker`); sản phẩm không hợp lệ `TEST_SP_NEG` (`price = -10000`).
  - **Cách tạo:** Nhập tay qua modal thêm sản phẩm trên `/admin/products` khi chạy `TC-211` và `TC-212` (tuân thủ tiền tố `TEST_`).
  - **Cách dọn:** Xoá trực tiếp `TEST_SP_01` ở `TC-213`, hoặc chạy lại `seed_qa.sql` (`dòng 23`: `delete from public.products where name like 'TEST\_%' escape '\'`).
  - **Phụ thuộc thời gian:** Không.

### [DL-203] Dữ liệu lọc và tạo danh mục WebAdmin tiền tố `TEST_` và tên rỗng
- **Phải dọn:** `Có` · **Riêng tư:** `Không` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Liên kết:** `DL-203 relates to TC-214, TC-215`
- **Description:**
  - **Dùng cho ca:** `TC-214`, `TC-215`.
  - **Bảng/màn hình:** Bảng `public.categories`; màn hình WebAdmin `/admin/categories`.
  - **Nội dung:** Danh mục sẵn có `Giày Sneaker` (`#6`, từ `seed.sql`); danh mục tạo mới `TEST_DM_01` (mô tả `"Danh mục kiểm thử"`); dữ liệu không hợp lệ `Tên danh mục = ""` (rỗng).
  - **Cách tạo:** Danh mục `#6` có từ `seed.sql`; `TEST_DM_01` nhập tay qua modal `"Thêm danh mục mới"` ở `TC-214`.
  - **Cách dọn:** Xoá tay bản ghi `TEST_DM_01` trong bảng `public.categories` trên Supabase SQL Editor (`delete from public.categories where name like 'TEST\_%' escape '\';`) vì `seed_qa.sql` chưa có câu lệnh dọn bảng `categories`.
  - **Phụ thuộc thời gian:** Không.

---

## 3. Thiếu dữ liệu & Tự rà soát (Prompt R)

### Thiếu dữ liệu trong `seed_qa.sql` (không sửa `seed_qa.sql`)
- `seed_qa.sql` (khối 1, dòng 21–24) có lệnh dọn `TEST_%` cho `users`, `products`, `vouchers` nhưng **chưa có lệnh dọn `categories`** (`TEST_DM_01` sinh ra ở `TC-214`). Đề xuất dọn tay bằng SQL sau buổi chạy L1.

### Tự kiểm & Tự rà soát (5 tiêu chí Prompt R)
- **Phủ TC:** `18/18` TC cụm C2 (`TC-201`..`TC-218`) đều liên kết ≥ 1 bộ dữ liệu (`DL-201`..`DL-203`, `DL-301`, `DL-303`, `DL-501`).
- **Tái sử dụng:** Đã tái sử dụng `DL-301`, `DL-303`, `DL-501` trên Jira, không tạo trùng.
- **Đúng khuôn & D6:** Giá trị `Phải dọn` (`Có`/`Không`), `Riêng tư` (`Không`) khớp D6; mã đúng dải `DL-2xx`; không có nội dung Mobile App.
- **Kết luận tự rà:** `DAT`.
