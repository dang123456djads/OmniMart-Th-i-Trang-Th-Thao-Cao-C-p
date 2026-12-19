---
buoc: B6
cum: C3
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# Bản nháp B6 – Ca kiểm thử hộp đen cụm C3 (Giỏ hàng & đặt hàng)

> Parent chung: Epic `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`).
> Assignee: `Chí Nguyên` (Trương Nguyễn Chí Nguyên). Labels: `c3`.
> Kết quả mong đợi lấy từ `YC`/`LN` đã duyệt (không viết theo hành vi lỗi hiện tại của mã).

---

## 1. Danh sách Ca kiểm thử (25 TC: `TC-301` → `TC-325`)

### TC-301
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-301] Thêm hai biến thể vào giỏ hàng, tăng số lượng và xoá sản phẩm trên /cart`
- **Trường = giá trị:** `Loại ca = Luồng chính`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-301`, `YC-301`, `PT-301`, `US-301`
- **Description:**
  - **AC phủ:** `US-301-AC1`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456` trên WebClient; giỏ hàng `omnimart_cart` đang rỗng.
  - **Dữ liệu:** Sản phẩm `[QA] Tồn kho & biến thể` – biến thể size `L` (`300.000₫`) và size `XL` (`350.000₫`).
  - **Bước:**
    1. Mở `http://localhost:5174`, chọn sản phẩm `[QA] Tồn kho & biến thể`.
    2. Chọn size `L`, bấm nút `Thêm vào giỏ hàng`; tiếp tục chọn size `XL`, bấm `Thêm vào giỏ hàng`.
    3. Mở `http://localhost:5174/cart`, bấm nút `+` trên dòng `300.000₫` để tăng số lượng lên `2`.
    4. Bấm nút thùng rác để xoá lần lượt cả hai dòng sản phẩm.
  - **Kết quả mong đợi:** Toast `"Đã thêm sản phẩm vào giỏ hàng!"`; hai biến thể tách thành 2 dòng riêng trên `/cart`; khi tăng SL dòng `300.000₫` lên `2`, `Tạm tính` cập nhật thành `950.000₫` (badge giỏ = `3`); sau khi xoá hết hiện `"Giỏ hàng của bạn trống"` và nút `Tiếp tục mua sắm` (`YC-301`).
  - **Hậu điều kiện cần dọn:** Không cần (giỏ đã trống).

### TC-302
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-302] Giảm số lượng sản phẩm từ 1 xuống 0 trên /cart tự động xoá khỏi giỏ`
- **Trường = giá trị:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-301`, `YC-301`, `PT-301`, `US-301`
- **Description:**
  - **AC phủ:** `US-301-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456`; giỏ hàng đang có 1 sản phẩm `[QA] Tồn kho & biến thể` size `L` (SL `1`).
  - **Dữ liệu:** `quantity = 1 → 0`.
  - **Bước:**
    1. Mở `http://localhost:5174/cart`.
    2. Bấm nút `-` ở dòng sản phẩm có số lượng `1`.
  - **Kết quả mong đợi:** Sản phẩm bị xoá ngay khỏi giỏ hàng không có hộp thoại xác nhận, màn hình chuyển sang trạng thái `"Giỏ hàng của bạn trống"`, badge giỏ hàng mất số đếm (`YC-301`, `LN-303`).
  - **Hậu điều kiện cần dọn:** Không cần.

### TC-303
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-303] Tải lại trang (F5) trên /cart giữ nguyên danh sách và số lượng giỏ hàng`
- **Trường = giá trị:** `Loại ca = Chuyển trạng thái`; `Ưu tiên kiểm thử = Trung bình`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-302`, `YC-302`, `PT-301`, `US-301`
- **Description:**
  - **AC phủ:** `US-301-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456`; đã thêm `[QA] Tồn kho & biến thể` size `L` với SL `3`.
  - **Dữ liệu:** `[QA] Tồn kho & biến thể` size `L`, SL `3`, tạm tính `900.000₫`.
  - **Bước:**
    1. Mở `http://localhost:5174/cart`, kiểm tra SL = `3` và `Tạm tính = 900.000₫`.
    2. Nhấn phím `F5` tải lại trang.
  - **Kết quả mong đợi:** Sau khi tải lại, dòng sản phẩm vẫn còn với SL = `3`, `Tạm tính = 900.000₫` và badge giỏ hàng trên thanh điều hướng = `3` (`YC-302`).
  - **Hậu điều kiện cần dọn:** Xoá sản phẩm khỏi giỏ (`omnimart_cart`).

### TC-304
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-304] Kiểm tra cô lập giỏ hàng localStorage khi đăng xuất và chuyển sang tài khoản khác`
- **Trường = giá trị:** `Loại ca = Ngoại lệ`; `Ưu tiên kiểm thử = Trung bình`; `Tự động hoá được = Không`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-302`, `YC-302`, `US-301`
- **Description:**
  - **AC phủ:** `US-301-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đang đăng nhập `customer@gmail.com` / `123456` và có 1 sản phẩm `[QA] Tồn kho & biến thể` size `L` trong giỏ.
  - **Dữ liệu:** Tài khoản A `customer@gmail.com` / `123456`; tài khoản B `noaddress@gmail.com` / `123456`.
  - **Bước:**
    1. Bấm `Logout` trên thanh điều hướng WebClient (`http://localhost:5174`).
    2. Đăng nhập bằng `noaddress@gmail.com` / `123456` tại `http://localhost:5174/login`.
    3. Mở `http://localhost:5174/cart`.
  - **Kết quả mong đợi:** Giỏ hàng của `noaddress@gmail.com` phải trống, không hiển thị sản phẩm cũ của `customer@gmail.com` (`YC-302`, nghi vấn `NV-301`).
  - **Hậu điều kiện cần dọn:** Xoá `omnimart_cart` trong `localStorage`.

### TC-305
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-305] Chặn khách chưa đăng nhập thêm sản phẩm vào giỏ và thanh toán từ /cart`
- **Trường = giá trị:** `Loại ca = Lớp tương đương không hợp lệ`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-303`, `YC-303`, `US-301`
- **Description:**
  - **AC phủ:** `US-301-AC4`
  - **Tiền điều kiện:** Chưa đăng nhập trên `http://localhost:5174` (đã xoá `omnimart_token`, `omnimart_user`).
  - **Dữ liệu:** Sản phẩm `[QA] Tồn kho & biến thể`.
  - **Bước:**
    1. Mở chi tiết `[QA] Tồn kho & biến thể` trên `http://localhost:5174`, bấm nút `Đăng nhập để mua hàng`.
    2. Xác nhận hộp thoại thông báo.
  - **Kết quả mong đợi:** Hiện thông báo yêu cầu đăng nhập (`"Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!"`), không thêm sản phẩm vào giỏ và chuyển hướng về `http://localhost:5174/login` (`YC-303`).
  - **Hậu điều kiện cần dọn:** Không cần.

### TC-306
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-306] Tự chọn địa chỉ mặc định và đổi sang địa chỉ phụ trên /checkout`
- **Trường = giá trị:** `Loại ca = Luồng chính`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-304`, `YC-304`, `US-302`
- **Description:**
  - **AC phủ:** `US-302-AC1`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456` (có 2 địa chỉ); giỏ có 1 sản phẩm.
  - **Dữ liệu:** Địa chỉ mặc định `12 Nguyễn Trãi, Thanh Xuân, Hà Nội`; địa chỉ phụ `96A Trần Phú, Hà Đông, Hà Nội`.
  - **Bước:**
    1. Mở `http://localhost:5174/cart` → bấm `Thanh toán ngay` để vào `http://localhost:5174/checkout`.
    2. Quan sát địa chỉ được chọn sẵn.
    3. Bấm vào thẻ địa chỉ `Customer Công Ty – 96A Trần Phú, Hà Đông, Hà Nội`.
  - **Kết quả mong đợi:** Ban đầu địa chỉ có badge `Mặc định` (`12 Nguyễn Trãi…`) được tự chọn sẵn; sau khi bấm, viền cam và dấu tick chuyển sang `96A Trần Phú, Hà Đông, Hà Nội` (`YC-304`, `LN-304`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### TC-307
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-307] Thêm địa chỉ giao hàng hợp lệ đầu tiên cho tài khoản 0 địa chỉ trên /checkout`
- **Trường = giá trị:** `Loại ca = Luồng chính`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-305`, `YC-305`, `PT-302`, `US-302`
- **Description:**
  - **AC phủ:** `US-302-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `noaddress@gmail.com` / `123456` (0 địa chỉ); giỏ có 1 sản phẩm.
  - **Dữ liệu:** `Họ và tên`: `TEST_Nguyen Van A`; `Số điện thoại`: `0912345678`; `Địa chỉ cụ thể`: `TEST_100 Cau Giay, Ha Noi`.
  - **Bước:**
    1. Vào `http://localhost:5174/cart` → bấm `Thanh toán ngay` vào `/checkout`.
    2. Bấm `Thêm địa chỉ mới`, nhập 3 ô dữ liệu trên rồi bấm `Lưu địa chỉ`.
    3. Quay về `/cart` → bấm `Thanh toán ngay` mở lại `/checkout` để kiểm tra lưu trên server.
  - **Kết quả mong đợi:** Toast `"Thêm địa chỉ giao hàng thành công!"`; địa chỉ mới hiển thị ngay với badge `Mặc định`, được tự chọn và vẫn còn khi mở lại `/checkout` (`YC-305`, `LN-304`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql` sau buổi chạy.

### TC-308
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-308] Từ chối thêm địa chỉ mới khi thiếu trường bắt buộc trên UI và API POST /addresses`
- **Trường = giá trị:** `Loại ca = Lớp tương đương không hợp lệ`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-305`, `YC-305`, `PT-302`, `US-302`
- **Description:**
  - **AC phủ:** `US-302-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; có tài khoản `customer@gmail.com` / `123456`.
  - **Dữ liệu:** Bỏ trống trường `phone` (`full_name = "TEST_NoPhone"`, `address = "TEST_HN"`).
  - **Bước:**
    1. Trên `/checkout`, bấm `Thêm địa chỉ mới`, nhập Họ tên và Địa chỉ, để trống Số điện thoại, bấm `Lưu địa chỉ`.
    2. Chạy PowerShell gọi API thiếu `phone`:
       ```powershell
       $t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType "application/json" -Body (@{email="customer@gmail.com";password="123456"}|ConvertTo-Json)).token
       Invoke-RestMethod -Method Post -Uri http://localhost:3000/addresses -Headers @{Authorization="Bearer $t"} -ContentType "application/json" -Body (@{full_name="TEST_NoPhone";address="TEST_HN"}|ConvertTo-Json)
       ```
  - **Kết quả mong đợi:** UI chặn gửi form bằng validation `required`; API trả về HTTP `400` với thông báo `{"message":"Missing fields"}` (`YC-305`).
  - **Hậu điều kiện cần dọn:** Không cần.

### TC-309
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-309] Kiểm tra từ chối thêm địa chỉ toàn khoảng trắng và số điện thoại không phải số`
- **Trường = giá trị:** `Loại ca = Lớp tương đương không hợp lệ`; `Ưu tiên kiểm thử = Trung bình`; `Tự động hoá được = Không`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-305`, `YC-305`, `PT-302`, `US-302`
- **Description:**
  - **AC phủ:** `US-302-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `noaddress@gmail.com` / `123456`; giỏ có 1 sản phẩm.
  - **Dữ liệu:** (a) cả 3 ô = `"   "`; (b) `TEST_InvalidPhone`, SĐT = `"abc"`, địa chỉ = `TEST_Addr`.
  - **Bước:**
    1. Mở `/checkout`, bấm `Thêm địa chỉ mới`, nhập `"   "` vào cả 3 ô, bấm `Lưu địa chỉ`.
    2. Bấm `Thêm địa chỉ mới`, nhập `TEST_InvalidPhone`, `"abc"`, `TEST_Addr`, bấm `Lưu địa chỉ`.
  - **Kết quả mong đợi:** Hệ thống từ chối cả hai dữ liệu không hợp lệ, không lưu địa chỉ toàn khoảng trắng hoặc SĐT `"abc"` (`YC-305`, nghi vấn `NV-303`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-310
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-310] Chặn truy cập API GET/POST /addresses khi không có JWT token (HTTP 401)`
- **Trường = giá trị:** `Loại ca = Ngoại lệ`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-306`, `YC-306`, `US-302`
- **Description:**
  - **AC phủ:** `US-302-AC4`
  - **Tiền điều kiện:** Backend chạy tại `http://localhost:3000`.
  - **Dữ liệu:** Request không có header `Authorization`.
  - **Bước:**
    1. Chạy PowerShell:
       ```powershell
       Invoke-RestMethod -Method Get -Uri http://localhost:3000/addresses
       Invoke-RestMethod -Method Post -Uri http://localhost:3000/addresses -ContentType "application/json" -Body (@{full_name="A";phone="0900000000";address="HN"}|ConvertTo-Json)
       ```
  - **Kết quả mong đợi:** Cả hai request đều bị từ chối với HTTP `401` `{"message":"Unauthorized"}` (`YC-306`).
  - **Hậu điều kiện cần dọn:** Không cần.

### TC-311
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-311] Khách thường đặt đơn 499.999₫ (dưới biên) chịu phí ship 30.000₫ trên /checkout và đơn lưu`
- **Trường = giá trị:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-307`, `YC-307`, `PT-303`, `US-303`
- **Description:**
  - **AC phủ:** `US-303-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456`; giỏ rỗng.
  - **Dữ liệu:** `[QA] Biên ship 499.999` (giá `499.999₫`, SL `1`).
  - **Bước:**
    1. Thêm `[QA] Biên ship 499.999` (SL 1) vào giỏ tại `http://localhost:5174`.
    2. Mở `/cart` rồi bấm `Thanh toán ngay` vào `/checkout`.
    3. Quan sát `Phí vận chuyển` và `Tổng thanh toán`; bấm `Xác nhận Đặt hàng` (COD) và đối chiếu tổng tiền trên `/orders`.
  - **Kết quả mong đợi:** Trên `/checkout`: `Phí vận chuyển = 30.000₫`, `Tổng thanh toán = 529.999₫`; đơn lưu trên `/orders` khớp `529.999₫` (`YC-307`, `LN-301`; đồng thời ghi nhận nếu `/cart` hiện sai `Miễn phí`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql` sau buổi chạy.

### TC-312
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-312] Khách thường đặt đơn 500.000₫ (tại biên) được miễn phí ship 0₫`
- **Trường = giá trị:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-307`, `YC-307`, `PT-303`, `US-303`
- **Description:**
  - **AC phủ:** `US-303-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456`; giỏ rỗng.
  - **Dữ liệu:** `[QA] Biên ship 500.000` (giá `500.000₫`, SL `1`).
  - **Bước:**
    1. Thêm `[QA] Biên ship 500.000` (SL 1) vào giỏ, mở `/cart` → bấm `Thanh toán ngay` vào `/checkout`.
    2. Quan sát `Phí vận chuyển` và `Tổng thanh toán`.
  - **Kết quả mong đợi:** `Phí vận chuyển = Miễn phí` (`0₫`), `Tổng thanh toán = 500.000₫` (`YC-307`, `LN-301`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### TC-313
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-313] Khách thường đặt đơn 500.001₫ (trên biên) được miễn phí ship 0₫`
- **Trường = giá trị:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-307`, `YC-307`, `PT-303`, `US-303`
- **Description:**
  - **AC phủ:** `US-303-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456`; giỏ rỗng.
  - **Dữ liệu:** `[QA] Biên ship 500.001` (giá `500.001₫`, SL `1`).
  - **Bước:**
    1. Thêm `[QA] Biên ship 500.001` (SL 1) vào giỏ, mở `/cart` → bấm `Thanh toán ngay` vào `/checkout`.
    2. Quan sát `Phí vận chuyển` và `Tổng thanh toán`.
  - **Kết quả mong đợi:** `Phí vận chuyển = Miễn phí` (`0₫`), `Tổng thanh toán = 500.001₫` (`YC-307`, `LN-301`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### TC-314
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-314] Khách VIP đặt đơn có tạm tính sau VIP 499.999₫ (giá gốc 600.000₫) chịu phí ship 30.000₫`
- **Trường = giá trị:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-307`, `YC-307`, `PT-303`, `US-303`
- **Description:**
  - **AC phủ:** `US-303-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `vip@gmail.com` / `123456`; giỏ rỗng.
  - **Dữ liệu:** `[QA] Biên VIP 499.999` (giá gốc `600.000₫`, giá VIP `499.999₫`, SL `1`).
  - **Bước:**
    1. Thêm `[QA] Biên VIP 499.999` (SL 1) vào giỏ, mở `/cart` → bấm `Thanh toán ngay` vào `/checkout`.
    2. Quan sát `Tổng giá gốc`, `Đặc quyền VIP`, `Phí vận chuyển`, `Tổng thanh toán`.
  - **Kết quả mong đợi:** `Tổng giá gốc = 600.000₫`, `Đặc quyền VIP = -100.001₫`, `Phí vận chuyển = 30.000₫`, `Tổng thanh toán = 529.999₫` (`YC-307`, `LN-301`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### TC-315
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-315] Khách VIP đặt đơn có tạm tính sau VIP 500.000₫ và 500.001₫ được miễn phí ship 0₫`
- **Trường = giá trị:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-307`, `YC-307`, `PT-303`, `US-303`
- **Description:**
  - **AC phủ:** `US-303-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `vip@gmail.com` / `123456`; giỏ rỗng.
  - **Dữ liệu:** `[QA] Biên VIP 500.000` (`500.000₫` sau VIP) và `[QA] Biên VIP 500.001` (`500.001₫` sau VIP).
  - **Bước:**
    1. Thêm riêng `[QA] Biên VIP 500.000` → mở `/checkout`, kiểm tra `Phí vận chuyển` và `Tổng thanh toán`.
    2. Xoá giỏ, thêm riêng `[QA] Biên VIP 500.001` → mở `/checkout`, kiểm tra `Phí vận chuyển` và `Tổng thanh toán`.
  - **Kết quả mong đợi:** Cả hai trường hợp đều hiện `Phí vận chuyển = Miễn phí` (`0₫`), tổng lần lượt `500.000₫` và `500.001₫` (`YC-307`, `LN-301`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### TC-316
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-316] Áp voucher PCT100 (100%) cho đơn 500.000₫ (tổng 0₫) và đơn 499.999₫ (còn 30.000₫ ship)`
- **Trường = giá trị:** `Loại ca = Bảng quyết định`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-308`, `YC-308`, `PT-304`, `US-303`
- **Description:**
  - **AC phủ:** `US-303-AC1`, `US-303-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456`; giỏ rỗng.
  - **Dữ liệu:** Voucher `PCT100`; `[QA] Biên ship 500.000` và `[QA] Biên ship 499.999`.
  - **Bước:**
    1. Thêm `[QA] Biên ship 500.000` → vào `/checkout` → nhập `PCT100` → bấm `Áp dụng`.
    2. Xoá giỏ, thêm `[QA] Biên ship 499.999` → vào `/checkout` → nhập `PCT100` → bấm `Áp dụng`.
  - **Kết quả mong đợi:** Trường hợp 1: giảm `-500.000₫`, `Phí vận chuyển = Miễn phí`, `Tổng thanh toán = 0₫`. Trường hợp 2: giảm `-499.999₫`, `Phí vận chuyển = 30.000₫`, `Tổng thanh toán = 30.000₫` (`YC-308`, `LN-302`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### TC-317
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-317] Đối chiếu tổng thanh toán của tài khoản VIP hết hạn giữa /checkout và đơn lưu server`
- **Trường = giá trị:** `Loại ca = Bảng quyết định`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-308`, `YC-308`, `PT-304`, `US-303`
- **Description:**
  - **AC phủ:** `US-303-AC1`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `vipexpired@gmail.com` / `123456` (VIP hết hạn 1 ngày); giỏ rỗng.
  - **Dữ liệu:** `[QA] Biên VIP 500.000` (giá gốc `600.000₫`, giá VIP `500.000₫`).
  - **Bước:**
    1. Thêm `[QA] Biên VIP 500.000` (SL 1) vào giỏ, vào `/checkout`.
    2. Ghi nhận `Tổng thanh toán` hiển thị trên `/checkout`, sau đó bấm `Xác nhận Đặt hàng` (COD).
    3. Kiểm tra tổng tiền đơn vừa tạo trên `http://localhost:5174/orders`.
  - **Kết quả mong đợi:** Vì VIP đã hết hạn, cả `/checkout` và đơn lưu trên server đều phải tính giá gốc `600.000₫` (không hiển thị giảm VIP, không chênh lệch giữa FE và BE) (`YC-308`, nghi vấn `NV-304`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql` sau buổi chạy.

### TC-318
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-318] Từ chối giả mạo shipping_fee=0 và discount_amount=499999 khi gọi API POST /checkout`
- **Trường = giá trị:** `Loại ca = Ngoại lệ`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-309`, `YC-309`, `PT-304`, `US-303`
- **Description:**
  - **AC phủ:** `US-303-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; Backend chạy tại `http://localhost:3000`.
  - **Dữ liệu:** `customer@gmail.com` / `123456`; `[QA] Biên ship 499.999`; `shipping_fee = 0`, `discount_amount = 499999`, `voucher_code = null`.
  - **Bước:**
    1. Chạy PowerShell gọi `POST /checkout` với tham số giả mạo và kiểm tra đơn tạo ra bằng `GET /orders/:id`:
       ```powershell
       $t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType "application/json" -Body (@{email="customer@gmail.com";password="123456"}|ConvertTo-Json)).token
       $h = @{Authorization="Bearer $t"}
       $a = (Invoke-RestMethod -Uri http://localhost:3000/addresses -Headers $h | Where-Object {$_.is_default} | Select-Object -First 1).id
       $p = Invoke-RestMethod -Uri http://localhost:3000/products | Where-Object {$_.name -eq "[QA] Biên ship 499.999"} | Select-Object -First 1
       $v = (Invoke-RestMethod -Uri "http://localhost:3000/products/$($p.id)").product_variants | Select-Object -First 1
       $b = @{address_id=$a;payment_method="cod";voucher_code=$null;discount_amount=499999;shipping_fee=0;items=@(@{original_id=$p.id;variantId=$v.id;price=499999;quantity=1})} | ConvertTo-Json -Depth 5
       $r = Invoke-RestMethod -Method Post -Uri http://localhost:3000/checkout -Headers $h -ContentType "application/json" -Body $b
       Invoke-RestMethod -Uri "http://localhost:3000/orders/$($r.order_id)" -Headers $h
       ```
  - **Kết quả mong đợi:** Backend không chấp nhận số tiền giả mạo từ client: hoặc từ chối request (`400`), hoặc tự tính lại phía server thành `shipping_fee = 30000`, `discount_amount = 0`, `total_price = 529999` (không được lưu `total_price = 0`) (`YC-309`, `H-01`, `NV-306`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-319
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-319] Từ chối mã voucher hết hạn EXPIRED khi gọi API POST /checkout`
- **Trường = giá trị:** `Loại ca = Ngoại lệ`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-309`, `YC-309`, `PT-304`, `US-303`
- **Description:**
  - **AC phủ:** `US-303-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; Backend chạy tại `http://localhost:3000`.
  - **Dữ liệu:** `voucher_code = "EXPIRED"`, `discount_amount = 50000`, `shipping_fee = 30000`, `[QA] Biên ship 499.999`.
  - **Bước:**
    1. Chạy PowerShell gọi `POST /checkout` (tương tự `TC-318`) nhưng thay body bằng `voucher_code="EXPIRED"`, `discount_amount=50000`, `shipping_fee=30000`.
    2. Kiểm tra mã HTTP trả về và chi tiết đơn hàng nếu tạo thành công.
  - **Kết quả mong đợi:** Backend kiểm tra lại hiệu lực voucher và từ chối mã hết hạn `EXPIRED` bằng HTTP `400` (không tạo đơn được giảm `50.000₫`) (`YC-309`, `H-02`, `NV-306`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-320
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-320] Đặt hàng thành công phương thức COD tạo đơn pending và xoá rỗng giỏ hàng`
- **Trường = giá trị:** `Loại ca = Luồng chính`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-310`, `YC-310`, `US-304`
- **Description:**
  - **AC phủ:** `US-304-AC1`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456`; giỏ có `[QA] Biên ship 500.000` (SL 1).
  - **Dữ liệu:** Địa chỉ mặc định `12 Nguyễn Trãi…`; phương thức `COD`.
  - **Bước:**
    1. Mở `/cart` → bấm `Thanh toán ngay` vào `http://localhost:5174/checkout`.
    2. Chọn địa chỉ mặc định, chọn `COD (Thanh toán khi nhận hàng)`, bấm `Xác nhận Đặt hàng`.
    3. Kiểm tra toast, URL chuyển hướng, badge giỏ hàng và đơn mới nhất trên `/orders`.
  - **Kết quả mong đợi:** Toast `"Đặt hàng thành công! Cảm ơn bạn đã ủng hộ OmniMart."`, chuyển sang `http://localhost:5174/orders`, giỏ hàng bị xoá rỗng, đơn mới có trạng thái `Đang xử lý` (`pending`) và tổng tiền `500.000₫` (`YC-310`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql` sau buổi chạy.

### TC-321
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-321] Đặt hàng thành công phương thức Chuyển khoản Ngân hàng hiển thị Techcombank và lưu payment_method=bank`
- **Trường = giá trị:** `Loại ca = Luồng thay thế`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Có`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-310`, `YC-310`, `US-304`
- **Description:**
  - **AC phủ:** `US-304-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456`; giỏ có `[QA] Biên ship 500.000` (SL 1).
  - **Dữ liệu:** Phương thức `Chuyển khoản Ngân hàng` (`bank`).
  - **Bước:**
    1. Vào `http://localhost:5174/checkout`, bấm chọn `Chuyển khoản Ngân hàng`.
    2. Kiểm tra khối thông tin ngân hàng hiển thị, sau đó bấm `Xác nhận Đặt hàng`.
    3. Mở chi tiết đơn vừa tạo trên `/orders/:id` và đối chiếu API `GET /orders/:id`.
  - **Kết quả mong đợi:** Hiện thông tin `Techcombank (TCB)`, STK `1903567890102`, chủ TK `CÔNG TY TNHH OMNIMART VIỆT NAM`, mã nội dung `OM...`; đơn lưu `payment_method = "bank"`, `status = "pending"`; trang `/orders/:id` hiển thị đúng phương thức chuyển khoản và địa chỉ nhận hàng thật (`YC-310`, nghi vấn `NV-307`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql` sau buổi chạy.

### TC-322
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-322] Từ chối đặt hàng khi chưa chọn địa chỉ hoặc giỏ hàng rỗng trên UI và API POST /checkout`
- **Trường = giá trị:** `Loại ca = Bảng quyết định`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-310`, `YC-311`, `US-304`
- **Description:**
  - **AC phủ:** `US-304-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`.
  - **Dữ liệu:** Tài khoản `noaddress@gmail.com` / `123456` (0 địa chỉ); API `POST /checkout` thiếu `address_id` và `items: []`.
  - **Bước:**
    1. Đăng nhập `noaddress@gmail.com`, thêm 1 sản phẩm vào giỏ, vào `/checkout` và bấm `Xác nhận Đặt hàng`.
    2. Xoá giỏ hàng, truy cập trực tiếp `http://localhost:5174/checkout` (khi đã đăng nhập).
    3. Chạy PowerShell gọi `POST /checkout` (a) thiếu `address_id` và (b) `items: []`:
       ```powershell
       $t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType "application/json" -Body (@{email="customer@gmail.com";password="123456"}|ConvertTo-Json)).token
       $h = @{Authorization="Bearer $t"}
       Invoke-RestMethod -Method Post -Uri http://localhost:3000/checkout -Headers $h -ContentType "application/json" -Body (@{payment_method="cod";items=@()}|ConvertTo-Json)
       $a = (Invoke-RestMethod -Uri http://localhost:3000/addresses -Headers $h | Select-Object -First 1).id
       Invoke-RestMethod -Method Post -Uri http://localhost:3000/checkout -Headers $h -ContentType "application/json" -Body (@{address_id=$a;payment_method="cod";items=@()}|ConvertTo-Json)
       ```
  - **Kết quả mong đợi:** UI thiếu địa chỉ hiện toast `"Vui lòng chọn hoặc thêm địa chỉ nhận hàng"`; giỏ rỗng vào `/checkout` chuyển về `/cart`; API trả HTTP `400` `{"message":"Missing address"}` và `{"message":"Cart is empty"}` (`YC-311`).
  - **Hậu điều kiện cần dọn:** Không cần.

### TC-323
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-323] Kiểm tra đặt hàng khi tồn kho biến thể bằng 0 hoặc vượt tồn kho và trừ tồn kho`
- **Trường = giá trị:** `Loại ca = Biên`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-311`, `YC-312`, `PT-305`, `US-304`
- **Description:**
  - **AC phủ:** `US-304-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456`.
  - **Dữ liệu:** `[QA] Tồn kho & biến thể` – size `S` (`stock = 0`, SL `1`) và size `M` (`stock = 1`, SL `2`).
  - **Bước:**
    1. Mở `[QA] Tồn kho & biến thể`, chọn size `S` (`stock = 0`), thử thêm vào giỏ và đặt hàng COD trên `/checkout`.
    2. Chọn size `M` (`stock = 1`), đặt SL = `2`, thêm vào giỏ và đặt hàng COD trên `/checkout`.
    3. Đăng nhập WebAdmin (`http://localhost:5173`, `dang@gmail.com` / `123456`) → Sản phẩm → `[QA] Tồn kho & biến thể` → tab Biến thể kiểm tra `stock`.
  - **Kết quả mong đợi:** Hệ thống từ chối đặt mua biến thể có `stock = 0` và từ chối đặt số lượng `2 > stock (1)`; nếu đặt hợp lệ thì `stock` giảm tương ứng (`YC-312`, căn cứ Phỏng đoán – `NV-308`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql`.

### TC-324
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-324] Chặn khách chưa đăng nhập truy cập /checkout và gọi POST /checkout (HTTP 401)`
- **Trường = giá trị:** `Loại ca = Ngoại lệ`; `Ưu tiên kiểm thử = Cao`; `Tự động hoá được = Không`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-311`, `YC-313`, `US-304`
- **Description:**
  - **AC phủ:** `US-304-AC5`
  - **Tiền điều kiện:** Chưa đăng nhập trên `http://localhost:5174`; Backend chạy tại `http://localhost:3000`.
  - **Dữ liệu:** Request `POST /checkout` không kèm header `Authorization`.
  - **Bước:**
    1. Truy cập trực tiếp `http://localhost:5174/checkout` khi chưa đăng nhập.
    2. Chạy PowerShell:
       ```powershell
       Invoke-RestMethod -Method Post -Uri http://localhost:3000/checkout -ContentType "application/json" -Body (@{address_id=1;payment_method="cod"}|ConvertTo-Json)
       ```
  - **Kết quả mong đợi:** UI chuyển hướng ngay về `http://localhost:5174/login` kèm thông báo `"Vui lòng đăng nhập để thanh toán"`; API trả về HTTP `401` `{"message":"Unauthorized"}` (`YC-313`).
  - **Hậu điều kiện cần dọn:** Không cần.

### TC-325
- **Work type:** Ca kiểm thử
- **Summary:** `[TC-325] Đo thời gian phản hồi đặt hàng POST /checkout đạt ngưỡng ≤ 2.000 ms trên local`
- **Trường = giá trị:** `Loại ca = Phi chức năng`; `Ưu tiên kiểm thử = Trung bình`; `Tự động hoá được = Không`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Liên kết:** `KB-312`, `YC-314`, `PT-306`, `US-304`
- **Description:**
  - **AC phủ:** `— (YC Phi chức năng độc lập gắn luồng US-304)`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; hệ thống chạy ổn định tại `http://localhost:3000`.
  - **Dữ liệu:** `customer@gmail.com` / `123456`; đơn hợp lệ 1 sản phẩm `[QA] Biên ship 500.000` (COD), đo 3 lần độc lập.
  - **Bước:**
    1. Chạy PowerShell đo 3 lần `POST /checkout` bằng `Measure-Command`:
       ```powershell
       $t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType "application/json" -Body (@{email="customer@gmail.com";password="123456"}|ConvertTo-Json)).token
       $h = @{Authorization="Bearer $t"}
       $a = (Invoke-RestMethod -Uri http://localhost:3000/addresses -Headers $h | Where-Object {$_.is_default} | Select-Object -First 1).id
       $p = Invoke-RestMethod -Uri http://localhost:3000/products | Where-Object {$_.name -eq "[QA] Biên ship 500.000"} | Select-Object -First 1
       $v = (Invoke-RestMethod -Uri "http://localhost:3000/products/$($p.id)").product_variants | Select-Object -First 1
       $b = @{address_id=$a;payment_method="cod";discount_amount=0;shipping_fee=0;items=@(@{original_id=$p.id;variantId=$v.id;price=500000;quantity=1})} | ConvertTo-Json -Depth 5
       1..3 | ForEach-Object { (Measure-Command { Invoke-RestMethod -Method Post -Uri http://localhost:3000/checkout -Headers $h -ContentType "application/json" -Body $b | Out-Null }).TotalMilliseconds }
       ```
  - **Kết quả mong đợi:** Cả 3 lần đều trả HTTP `200` và thời gian phản hồi trung bình `≤ 2.000 ms` (`YC-314`).
  - **Hậu điều kiện cần dọn:** Chạy lại `seed_qa.sql` sau buổi chạy.

---

## 2. Bảng cập nhật "Ca tương ứng" cho `PT-301` → `PT-306` (hành động Sửa trên Jira)

| Mã PT | Khoá Jira | Ca tương ứng cần cập nhật |
|---|---|---|
| `PT-301` | `OMNI-374` | `TC-301`, `TC-302`, `TC-303` |
| `PT-302` | `OMNI-375` | `TC-307`, `TC-308`, `TC-309` |
| `PT-303` | `OMNI-377` | `TC-311`, `TC-312`, `TC-313`, `TC-314`, `TC-315` |
| `PT-304` | `OMNI-379` | `TC-316`, `TC-317`, `TC-318`, `TC-319` |
| `PT-305` | `OMNI-380` | `TC-323` |
| `PT-306` | `OMNI-381` | `TC-325` |

---

## 3. Bảng phủ AC → TC (17/17 AC = 100%) & YC → TC (14/14 YC = 100%)

| Mã US | Mã AC | Ca kiểm thử phủ (`TC`) |
|---|---|---|
| `US-301` | `US-301-AC1` | `TC-301` |
| `US-301` | `US-301-AC2` | `TC-303`, `TC-304` |
| `US-301` | `US-301-AC3` | `TC-302` |
| `US-301` | `US-301-AC4` | `TC-305` |
| `US-302` | `US-302-AC1` | `TC-306` |
| `US-302` | `US-302-AC2` | `TC-307` |
| `US-302` | `US-302-AC3` | `TC-308`, `TC-309` |
| `US-302` | `US-302-AC4` | `TC-310` |
| `US-303` | `US-303-AC1` | `TC-316`, `TC-317` |
| `US-303` | `US-303-AC2` | `TC-311`, `TC-312`, `TC-313`, `TC-314`, `TC-315` |
| `US-303` | `US-303-AC3` | `TC-316` |
| `US-303` | `US-303-AC4` | `TC-318`, `TC-319` |
| `US-304` | `US-304-AC1` | `TC-320` |
| `US-304` | `US-304-AC2` | `TC-321` |
| `US-304` | `US-304-AC3` | `TC-322` |
| `US-304` | `US-304-AC4` | `TC-323` |
| `US-304` | `US-304-AC5` | `TC-324` |
| *(Phi CN)* | `YC-314` | `TC-325` |

---

## 4. Thống kê & Tự kiểm (theo Prompt B6 & D5 mục 12)

- **Tổng số TC cụm C3:** **`25` ca** (`TC-301` → `TC-325`).
  - Theo `Loại ca`: Luồng chính `4`, Luồng thay thế `1`, Biên `7`, Ngoại lệ `5`, Lớp tương đương không hợp lệ `3`, Bảng quyết định `3`, Chuyển trạng thái `1`, Phi chức năng `1`.
  - Theo `Ưu tiên kiểm thử`: Cao `21`, Trung bình `4`.
  - Theo `Tự động hoá được`: Có `13`, Không `12`.

| # | Tiêu chí kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Phủ 100% 17/17 AC, 14/14 YC, 12/12 KB, 6/6 PT cụm C3 | Đạt | Mục 2 & 3 |
| 2 | Kết quả mong đợi lấy theo YC/LN; `TC-323` (`YC-312`) ghi rõ `(căn cứ Phỏng đoán – NV-308)` | Đạt | Đã kiểm |
| 3 | Ca API ghi rõ lệnh PowerShell `Invoke-RestMethod` và `Tự động hoá được = Không` | Đạt | `TC-308`, `310`, `318`, `319`, `322`, `324`, `325` |
| 4 | Có cập nhật `Ca tương ứng` cho cả 6 `PT` và liên kết `TC → KB, YC, PT, US` | Đạt | Tổng 25 tạo + 92 liên kết + 6 sửa PT = 123 thao tác |

### Nguồn đã đọc
- `HoSo_N07/nhap/C3/B2b_yeu_cau.md`, `B2c_user_story.md`, `B4_kich_ban.md`, `B5_phan_tich.md`
- `OmniMart_BTL-main/MobileApp/backend/supabase/seed_qa.sql`
- `WebClient/src/pages/Cart.jsx`, `Checkout.jsx`, `ProductDetail.jsx`
- `testing-deliverables-workflow-v2.md` (mục B6, D3, D5, D6)

### Câu hỏi cần chốt
- Không có.
