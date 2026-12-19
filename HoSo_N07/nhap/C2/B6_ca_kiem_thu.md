---
buoc: B6
cum: C2
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Hà Doãn Quân (tự rà theo quyết định nhóm)
---

# B6 – Ca kiểm thử hộp đen – Cụm C2 (Sản phẩm, danh mục, yêu thích)

> Đã đối chiếu với `DOC-03` (B3, `DA_DAY_JIRA`, duyệt ngày 19/12/2026). Khớp 18/18 ca dự kiến của `B4_kich_ban.md`.

## 1. Danh sách ca kiểm thử (Work type: Ca kiểm thử — 18 TC)

### [TC-201] Tìm kiếm và lọc danh mục trên trang chủ khi chưa đăng nhập
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Luồng chính` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-201, YC-201, YC-203, PT-201, US-201`
- **Description:**
  - **AC phủ:** `US-201-AC1`, `US-201-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; chưa đăng nhập trên WebClient.
  - **Dữ liệu:** Từ khoá `[QA]`.
  - **Bước:**
    1. Mở `http://localhost:5174/`.
    2. Quan sát thanh danh mục và số lượng sản phẩm hiển thị ban đầu.
    3. Nhập `[QA]` vào ô tìm kiếm (`placeholder="Search..."`).
  - **Kết quả mong đợi:** Trang mở công khai không chuyển hướng `/login` (`YC-203`); hiển thị 4 danh mục (`All`, `Giày`, `Quần áo`, `Phụ kiện`), tối đa 20 sản phẩm ban đầu + nút `Xem thêm sản phẩm`; sau khi nhập `[QA]` lọc đúng 8 sản phẩm `[QA]` (`YC-201`, `LN-201`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-202] Tìm kiếm từ khoá không tồn tại trên trang chủ
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Ngoại lệ` · **Ưu tiên kiểm thử:** `Thấp` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-201, YC-201, PT-201, US-201`
- **Description:**
  - **AC phủ:** `US-201-AC1`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đang ở `http://localhost:5174/`.
  - **Dữ liệu:** Từ khoá `khongtontai123`.
  - **Bước:**
    1. Mở `http://localhost:5174/`.
    2. Nhập `khongtontai123` vào ô tìm kiếm `Search...`.
  - **Kết quả mong đợi:** Không hiển thị thẻ sản phẩm nào trong lưới; ghi nhận việc thiếu thông báo trạng thái rỗng theo `NV-201` (`YC-201`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-203] Bật/tắt lọc danh mục con và kiểm tra danh mục rỗng trên `/categories`
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Biên` · **Ưu tiên kiểm thử:** `Trung bình` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-201, YC-202, YC-203, PT-201, US-201`
- **Description:**
  - **AC phủ:** `US-201-AC2`, `US-201-AC3`, `US-201-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; chưa đăng nhập.
  - **Dữ liệu:** Danh mục cha `Phụ kiện`, danh mục con `[QA] Danh mục rỗng`.
  - **Bước:**
    1. Mở `http://localhost:5174/categories`.
    2. Bấm danh mục cha `Phụ kiện` ở sidebar.
    3. Bấm chip `[QA] Danh mục rỗng` lần 1.
    4. Bấm chip `[QA] Danh mục rỗng` lần 2.
  - **Kết quả mong đợi:** Lần 1 chip đổi sang `Đang chọn ✓`, hiện `0 sản phẩm` và thông báo `"Hiện chưa có sản phẩm nào thuộc mục này"`; lần 2 bỏ lọc, quay lại tất cả sản phẩm của `Phụ kiện` (`5 sản phẩm`) (`YC-202`, `LN-201`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-204] Xem chi tiết sản phẩm và chuyển biến thể có giá khác (`XL`)
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Luồng chính` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-202, YC-204, PT-202, US-202`
- **Description:**
  - **AC phủ:** `US-202-AC1`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`.
  - **Dữ liệu:** Sản phẩm `[QA] Tồn kho & biến thể` (Size `L` giá `300,000₫`, Size `XL` giá `350,000₫`).
  - **Bước:**
    1. Mở `http://localhost:5174/`, tìm `[QA] Tồn kho & biến thể` và bấm mở trang chi tiết (`/product/:id`).
    2. Chọn Size `L`, quan sát giá hiển thị.
    3. Chọn Size `XL`, quan sát giá hiển thị.
  - **Kết quả mong đợi:** Size `L` hiển thị `300,000₫`, khi chuyển sang Size `XL` giá cập nhật đúng thành `350,000₫`; hiển thị đủ thông tin mô tả, ảnh và khu vực đánh giá (`YC-204`, `LN-202`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-205] Truy cập chi tiết sản phẩm với ID không tồn tại (`/product/999999`)
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Ngoại lệ` · **Ưu tiên kiểm thử:** `Trung bình` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-202, YC-204, US-202`
- **Description:**
  - **AC phủ:** `US-202-AC2`
  - **Tiền điều kiện:** Hệ thống đang chạy.
  - **Dữ liệu:** `id = 999999`.
  - **Bước:**
    1. Mở trực tiếp `http://localhost:5174/product/999999`.
    2. Quan sát màn hình và bấm nút `"Quay lại trang chủ"`.
  - **Kết quả mong đợi:** API `GET /products/999999` trả HTTP `404`; trang hiển thị `"Không thể tải thông tin sản phẩm. Vui lòng thử lại sau."` cùng nút `"Quay lại trang chủ"`; bấm nút quay về `http://localhost:5174/` (`YC-204`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-206] Khách chưa đăng nhập bấm mua trên trang chi tiết sản phẩm bị chặn
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Ngoại lệ` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-202, YC-203, US-202`
- **Description:**
  - **AC phủ:** `US-202-AC4`
  - **Tiền điều kiện:** Chưa đăng nhập (đã xoá `omnimart_token` trong localStorage).
  - **Dữ liệu:** Sản phẩm `[QA] Tồn kho & biến thể`.
  - **Bước:**
    1. Mở trang chi tiết `[QA] Tồn kho & biến thể` trên `http://localhost:5174/`.
    2. Bấm nút `"Đăng nhập để mua hàng"`.
  - **Kết quả mong đợi:** Hiện alert `"Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!"` và trình duyệt chuyển hướng sang `http://localhost:5174/login` (`YC-203`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-207] Kiểm tra chặn thêm vào giỏ biến thể hết hàng (`stock = 0`, Size `S`) (H-15)
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Biên` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-203, YC-205, PT-202, US-202`
- **Description:**
  - **AC phủ:** `US-202-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456` trên `http://localhost:5174/login`; giỏ hàng trống.
  - **Dữ liệu:** `[QA] Tồn kho & biến thể` — Size `S` (`stock = 0`), số lượng `1`.
  - **Bước:**
    1. Mở chi tiết `[QA] Tồn kho & biến thể`.
    2. Chọn Size `S` (`stock = 0`) và bấm `"Thêm vào giỏ hàng"`.
  - **Kết quả mong đợi:** Hệ thống hiển thị tồn kho bằng `0` và vô hiệu hoá hoặc chặn không cho thêm biến thể hết hàng vào giỏ (`YC-205`, `LN-202`) (căn cứ Phỏng đoán – `NV-202`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng trong localStorage.

### [TC-208] Kiểm tra chặn tăng số lượng mua vượt tồn kho (`stock = 1`, Size `M`) (H-15)
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Biên` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-203, YC-205, PT-202, US-202`
- **Description:**
  - **AC phủ:** `US-202-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456` trên `http://localhost:5174/login`; giỏ hàng trống.
  - **Dữ liệu:** `[QA] Tồn kho & biến thể` — Size `M` (`stock = 1`), số lượng thử `3`.
  - **Bước:**
    1. Mở chi tiết `[QA] Tồn kho & biến thể`.
    2. Chọn Size `M` (`stock = 1`), bấm `+` tăng số lượng lên `3` rồi bấm `"Thêm vào giỏ hàng"`.
  - **Kết quả mong đợi:** Hệ thống hiển thị tồn kho `1` và không cho tăng số lượng vượt quá `1` khi thêm vào giỏ (`YC-205`, `LN-202`) (căn cứ Phỏng đoán – `NV-202`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng trong localStorage.

### [TC-209] Customer xem tab Danh sách yêu thích khi rỗng tại `/profile`
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Luồng chính` · **Ưu tiên kiểm thử:** `Trung bình` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-204, YC-206, US-203`
- **Description:**
  - **AC phủ:** `US-203-AC1`, `US-203-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql` (bảng `favorites` rỗng); đăng nhập `customer@gmail.com` / `123456`.
  - **Dữ liệu:** Tài khoản `customer@gmail.com`.
  - **Bước:**
    1. Mở `http://localhost:5174/profile`.
    2. Bấm chuyển sang tab `Danh sách yêu thích`.
  - **Kết quả mong đợi:** Gọi `GET /favorites` thành công (200), hiển thị tiêu đề `"Danh sách yêu thích"` và thông báo `"Chưa có sản phẩm yêu thích"` (`YC-206`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-210] Chặn gọi API `GET /favorites` khi chưa đăng nhập
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Ngoại lệ` · **Ưu tiên kiểm thử:** `Trung bình` · **Tự động hoá được:** `Không`
- **Liên kết:** `relates to KB-204, YC-207, US-203`
- **Description:**
  - **AC phủ:** `US-203-AC3`
  - **Tiền điều kiện:** Backend chạy tại `http://localhost:3000`.
  - **Dữ liệu:** Không kèm header `Authorization`.
  - **Bước:**
    1. Chạy lệnh PowerShell:
       `try { Invoke-RestMethod -Uri "http://localhost:3000/favorites" -Method Get } catch { $_.Exception.Response.StatusCode.value__ }`
  - **Kết quả mong đợi:** Backend trả HTTP `401` (`YC-207`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-211] Admin tạo sản phẩm hợp lệ trên WebAdmin (`/admin/products`)
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Luồng chính` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-205, YC-208, PT-203, US-204`
- **Description:**
  - **AC phủ:** `US-204-AC1`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/login`.
  - **Dữ liệu:** Tên `TEST_SP_01`, giá `250000`, danh mục `Giày ➔ Giày Sneaker`.
  - **Bước:**
    1. Mở `http://localhost:5173/admin/products`.
    2. Bấm nút thêm sản phẩm, nhập tên `TEST_SP_01`, giá `250000`, chọn danh mục `Giày ➔ Giày Sneaker`, bấm lưu.
  - **Kết quả mong đợi:** API `POST /admin/products` trả HTTP `201`, hiện alert `"Thêm sản phẩm thành công!"`, `TEST_SP_01` (`250,000₫`) xuất hiện đầu danh sách (`YC-208`, `LN-203`).
  - **Hậu điều kiện cần dọn:** Dùng làm đầu vào cho `TC-213` hoặc chạy lại `seed_qa.sql`.

### [TC-212] Từ chối tạo sản phẩm với giá âm (`-10000`) trên WebAdmin
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Lớp tương đương không hợp lệ` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-205, YC-208, PT-203, US-204`
- **Description:**
  - **AC phủ:** `US-204-AC3`
  - **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/admin/products`.
  - **Dữ liệu:** Tên `TEST_SP_NEG`, giá `-10000`.
  - **Bước:**
    1. Mở modal thêm sản phẩm trên `http://localhost:5173/admin/products`.
    2. Nhập tên `TEST_SP_NEG`, giá `-10000`, bấm lưu.
  - **Kết quả mong đợi:** Hệ thống từ chối tạo sản phẩm, trả lỗi đầu vào không hợp lệ (HTTP `400` kèm thông báo rõ ràng) và không thêm `TEST_SP_NEG` vào danh sách (`YC-208`, `LN-203`, `NV-203`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-213] Kiểm tra chuyển trạng thái xoá sản phẩm 2 bước trên WebAdmin
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Chuyển trạng thái` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-205, YC-208, US-204`
- **Description:**
  - **AC phủ:** `US-204-AC2`
  - **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456`; đã có sản phẩm `TEST_SP_01` (từ `TC-211`).
  - **Dữ liệu:** Sản phẩm `TEST_SP_01`.
  - **Bước:**
    1. Tại `http://localhost:5173/admin/products`, trên thẻ `TEST_SP_01`, bấm `"Gỡ bỏ"` lần 1 rồi chờ quá 3 giây không bấm.
    2. Bấm `"Gỡ bỏ"` lần 1 (đổi thành `"Xác nhận xóa?"`), sau đó bấm `"Xác nhận xóa?"` trong vòng 3 giây.
  - **Kết quả mong đợi:** Bước 1: nút tự quay về `"Gỡ bỏ"`, `TEST_SP_01` chưa bị xoá. Bước 2: `DELETE /admin/products/:id` trả 200, `TEST_SP_01` biến mất khỏi danh sách (`YC-208`, `LN-203`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-214] Admin lọc sản phẩm từ thẻ danh mục và thêm danh mục mới hợp lệ
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Luồng chính` · **Ưu tiên kiểm thử:** `Trung bình` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-206, YC-209, PT-204, US-205`
- **Description:**
  - **AC phủ:** `US-205-AC1`, `US-205-AC2`
  - **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456` trên WebAdmin.
  - **Dữ liệu:** Thẻ danh mục `Giày Sneaker` (`#6`); danh mục mới tên `TEST_DM_01`, mô tả `Danh mục kiểm thử`.
  - **Bước:**
    1. Mở `http://localhost:5173/admin/categories`, bấm thẻ `Giày Sneaker`.
    2. Quay lại `http://localhost:5173/admin/categories`, bấm `"Thêm danh mục"`, nhập tên `TEST_DM_01`, mô tả `Danh mục kiểm thử`, bấm `"Tạo danh mục"`.
  - **Kết quả mong đợi:** Bước 1 chuyển sang `/admin/products?categoryId=6` và lọc đúng SP thuộc `#6`; Bước 2 hiện alert `"Thêm danh mục thành công!"` và thẻ `TEST_DM_01` xuất hiện trong danh sách (`YC-209`).
  - **Hậu điều kiện cần dọn:** Xoá bản ghi `TEST_DM_01` trong bảng `categories` (nếu cần) sau buổi chạy.

### [TC-215] Chặn tạo danh mục khi bỏ trống tên danh mục
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Lớp tương đương không hợp lệ` · **Ưu tiên kiểm thử:** `Trung bình` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-206, YC-209, PT-204, US-205`
- **Description:**
  - **AC phủ:** `US-205-AC3`
  - **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/admin/categories`.
  - **Dữ liệu:** `Tên danh mục = ""` (rỗng).
  - **Bước:**
    1. Bấm `"Thêm danh mục"`.
    2. Để trống ô `Tên danh mục`, bấm `"Tạo danh mục"`.
  - **Kết quả mong đợi:** Trình duyệt chặn submit biểu mẫu (`required`), không gọi `POST /admin/categories` và modal vẫn mở (`YC-209`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-216] Thủ kho được phép truy cập và quản lý `/admin/products` và `/admin/categories`
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Bảng quyết định` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-207, YC-210, US-204, US-205`
- **Description:**
  - **AC phủ:** `US-204-AC1`, `US-205-AC1`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`.
  - **Dữ liệu:** Tài khoản `thukho@gmail.com` / `123456`.
  - **Bước:**
    1. Đăng nhập `thukho@gmail.com` / `123456` tại `http://localhost:5173/login`.
    2. Quan sát Sidebar, mở `http://localhost:5173/admin/products` và `http://localhost:5173/admin/categories`.
  - **Kết quả mong đợi:** Sidebar hiển thị `Danh mục` và `Sản phẩm`; cả hai trang tải dữ liệu bình thường (HTTP 200) (`YC-210`).
  - **Hậu điều kiện cần dọn:** Đăng xuất WebAdmin.

### [TC-217] Chặn vai `cskh` và `shipper` truy cập quản trị sản phẩm và danh mục
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Bảng quyết định` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Không`
- **Liên kết:** `relates to KB-207, YC-210, US-204, US-205`
- **Description:**
  - **AC phủ:** `US-204-AC4`, `US-205-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`.
  - **Dữ liệu:** Tài khoản `cskh@gmail.com` / `123456`, `shipper@gmail.com` / `123456`.
  - **Bước:**
    1. Đăng nhập `cskh@gmail.com` tại `http://localhost:5173/login`, kiểm tra Sidebar không có `Sản phẩm`, `Danh mục`; gõ thẳng URL `http://localhost:5173/admin/products` và `/admin/categories`.
    2. Dùng PowerShell gọi API bằng token `shipper@gmail.com`:
       `$t = (Invoke-RestMethod -Method Post -Uri "http://localhost:3000/auth/login" -ContentType "application/json" -Body '{"email":"shipper@gmail.com","password":"123456"}').token; try { Invoke-RestMethod -Uri "http://localhost:3000/admin/products" -Headers @{Authorization="Bearer $t"} } catch { $_.Exception.Response.StatusCode.value__ }`
  - **Kết quả mong đợi:** Sidebar ẩn menu `Sản phẩm`/`Danh mục`; API `/admin/products` và `/admin/categories` trả HTTP `403` cho cả `cskh` và `shipper`; ghi nhận hành vi UI khi gõ thẳng URL (`YC-210`, `NV-205`).
  - **Hậu điều kiện cần dọn:** Đăng xuất WebAdmin.

### [TC-218] Chặn vai `customer` và khách chưa đăng nhập truy cập WebAdmin sản phẩm/danh mục
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Loại ca:** `Bảng quyết định` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Không`
- **Liên kết:** `relates to KB-207, YC-210, US-204, US-205`
- **Description:**
  - **AC phủ:** `US-204-AC4`, `US-205-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`.
  - **Dữ liệu:** Tài khoản `customer@gmail.com` / `123456`.
  - **Bước:**
    1. Thử đăng nhập `customer@gmail.com` / `123456` tại `http://localhost:5173/login`.
    2. Dùng PowerShell gọi `GET http://localhost:3000/admin/products` bằng token `customer@gmail.com` và gọi không có token.
  - **Kết quả mong đợi:** Trên WebAdmin `customer` bị chặn quay về `/login` (ghi nhận `NV-207` nếu thiếu thông báo); API trả HTTP `403` với token `customer` và `401` khi không có token (`YC-210`).
  - **Hậu điều kiện cần dọn:** Không.

---

## 2. Bảng phủ PT / Luật / Chuyển → TC và AC → TC

### Phủ AC → TC (19/19 AC cụm C2 — 100%)
| US | AC | TC phủ |
|---|---|---|
| US-201 | AC1 · AC2 · AC3 · AC4 | TC-201, TC-202 · TC-203 · TC-203 · TC-201, TC-203 |
| US-202 | AC1 · AC2 · AC3 · AC4 | TC-204 · TC-205 · TC-207, TC-208 · TC-206 |
| US-203 | AC1 · AC2 · AC3 | TC-209 · TC-209 · TC-210 |
| US-204 | AC1 · AC2 · AC3 · AC4 | TC-211, TC-216 · TC-213 · TC-212 · TC-217, TC-218 |
| US-205 | AC1 · AC2 · AC3 · AC4 | TC-214, TC-216 · TC-214 · TC-215 · TC-217, TC-218 |

### Tự kiểm
- **Tổng số TC cụm C2:** **18 TC** (`TC-201`..`TC-218`, trong đó `15` ca `Tự động hoá được = Có`, `3` ca API `= Không`), khớp 100% với `18` ca dự kiến ở `B4_kich_ban.md`.
- Mọi giá trị chọn đúng D6; mọi AC (19/19) và mọi PT (`PT-201`..`PT-204`) đều được phủ 100%; kết quả mong đợi lấy từ YC/LN, không lấy theo hành vi sai hiện tại.
