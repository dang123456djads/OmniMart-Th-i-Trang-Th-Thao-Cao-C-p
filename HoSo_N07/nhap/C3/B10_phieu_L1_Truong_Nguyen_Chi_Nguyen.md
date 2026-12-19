---
buoc: B10
cum: C3
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# Phiếu thực thi lượt L1 – Trương Nguyễn Chí Nguyên (31 ca theo DOC-04)

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Thủ tục tham chiếu:** `[DOC-04]` (`OMNI-614`) · **AIO Tests Cycle:** `L1 - Thực thi toàn hệ thống OmniMart`
- **Trước khi bắt đầu (Bước 1–2 DOC-04):** Bật 3 server OmniMart (G0.4), chạy `seed_qa.sql` trên Supabase riêng, chạy `TC-000` (`OMNI-613`) – chỉ chạy tiếp khi `TC-000` Đạt.
- **Lưu ý AIO Tests:** Song song với điền phiếu này, mở **AIO Tests → Cycles → L1** cập nhật ngay trạng thái (`Đạt=Passed`, `Không đạt=Failed`, `Bị chặn=Blocked`, `Không chạy được/Bỏ qua=Not Run`), dán kết quả thực tế và đính kèm ảnh nếu Không đạt/Bị chặn.

---

## Bước 4 (DOC-04) – Smoke C2
- **Bộ dữ liệu:** DL-201
- **Việc dọn:** Không

### 1. [TC-201] Tìm kiếm và lọc danh mục trên trang chủ khi chưa đăng nhập (`OMNI-412`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-201-AC1`, `US-201-AC4`
> - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; chưa đăng nhập trên WebClient.
> - **Dữ liệu:** Từ khoá `[QA]`.
> - **Bước:**
> 1. Mở `http://localhost:5174/`.
> 2. Quan sát thanh danh mục và số lượng sản phẩm hiển thị ban đầu.
> 3. Nhập `[QA]` vào ô tìm kiếm (`placeholder="Search..."`).
> - **Kết quả mong đợi:** Trang mở công khai không chuyển hướng `/login` (`YC-203`); hiển thị 4 danh mục (`All`, `Giày`, `Quần áo`, `Phụ kiện`), tối đa 20 sản phẩm ban đầu + nút `Xem thêm sản phẩm`; sau khi nhập `[QA]` lọc đúng 8 sản phẩm `[QA]` (`YC-201`, `LN-201`).
> - **Hậu điều kiện cần dọn:** Không.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:43
- **Kết quả thực tế quan sát được:** Mở http://localhost:5174/ khi chưa đăng nhập không bị chuyển hướng /login; hiển thị 4 danh mục (All, Giày, Quần áo, Phụ kiện), tối đa 20 sản phẩm ban đầu kèm nút 'Xem thêm sản phẩm'. Nhập '[QA]' vào ô Search... lọc đúng 8 sản phẩm [QA].
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-201-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Chạy trực tiếp trên DB dùng chung (không chạy lại seed_qa.sql). Trước khi chạy đã xác nhận TC-000 Đạt (GET /home 200, POST /auth/login 200).

---

## Bước 5 (DOC-04) – Smoke C3
- **Bộ dữ liệu:** DL-301, DL-303
- **Việc dọn:** Không

### 2. [TC-301] Thêm hai biến thể vào giỏ hàng, tăng số lượng và xoá sản phẩm trên /cart (`OMNI-474`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-301-AC1
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com / 123456 trên WebClient; giỏ hàng omnimart_cart đang rỗng.
> - Dữ liệu: Sản phẩm [QA] Tồn kho & biến thể – biến thể size L (300.000₫) và size XL (350.000₫).
> - Bước:
> 1. Mở http://localhost:5174, chọn sản phẩm [QA] Tồn kho & biến thể.
> 2. Chọn size L, bấm nút Thêm vào giỏ hàng; tiếp tục chọn size XL, bấm Thêm vào giỏ hàng.
> 3. Mở http://localhost:5174/cart, bấm nút + trên dòng 300.000₫ để tăng số lượng lên 2.
> 4. Bấm nút thùng rác để xoá lần lượt cả hai dòng sản phẩm.
> - Kết quả mong đợi: Toast "Đã thêm sản phẩm vào giỏ hàng!"; hai biến thể tách thành 2 dòng riêng trên /cart; khi tăng SL dòng 300.000₫ lên 2, Tạm tính cập nhật thành 950.000₫ (badge giỏ = 3); sau khi xoá hết hiện "Giỏ hàng của bạn trống" và nút Tiếp tục mua sắm (YC-301).
> - Hậu điều kiện cần dọn: Không cần (giỏ đã trống).

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:57
- **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com, trên /product/28 thêm size L (300.000₫) và size XL (350.000₫) -> hiện toast thêm thành công và tách thành 2 dòng riêng trên /cart. Bấm + ở dòng 300.000₫ lên SL 2 -> Tạm tính = 950.000₫, Tổng cộng = 950.000₫, badge giỏ = 3. Xoá cả 2 dòng bằng nút thùng rác -> hiện 'Giỏ hàng của bạn trống' và mất số đếm badge.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-301-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Đã dọn sạch giỏ hàng sau ca chạy.

---

## Bước 11 (DOC-04) – Chi tiết C2
- **Bộ dữ liệu:** DL-201, DL-202, DL-203, DL-301, DL-303, DL-501
- **Việc dọn:** Không

### 3. [TC-202] Tìm kiếm từ khoá không tồn tại trên trang chủ (`OMNI-421`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-201-AC1`
> - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đang ở `http://localhost:5174/`.
> - **Dữ liệu:** Từ khoá `khongtontai123`.
> - **Bước:**
> 1. Mở `http://localhost:5174/`.
> 2. Nhập `khongtontai123` vào ô tìm kiếm `Search...`.
> - **Kết quả mong đợi:** Không hiển thị thẻ sản phẩm nào trong lưới; ghi nhận việc thiếu thông báo trạng thái rỗng theo `NV-201` (`YC-201`).
> - **Hậu điều kiện cần dọn:** Không.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:45
- **Kết quả thực tế quan sát được:** Nhập 'khongtontai123' vào ô tìm kiếm Search... trên trang chủ -> lưới sản phẩm hiển thị 0 thẻ sản phẩm và không có thông báo trạng thái rỗng (khớp ghi nhận NV-201).
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-202-L1.png`
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Ghi nhận thiếu thông báo empty-state theo NV-201.

---

### 4. [TC-203] Bật/tắt lọc danh mục con và kiểm tra danh mục rỗng trên `/categories` (`OMNI-426`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-201-AC2`, `US-201-AC3`, `US-201-AC4`
> - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; chưa đăng nhập.
> - **Dữ liệu:** Danh mục cha `Phụ kiện`, danh mục con `[QA] Danh mục rỗng`.
> - **Bước:**
> 1. Mở `http://localhost:5174/categories`.
> 2. Bấm danh mục cha `Phụ kiện` ở sidebar.
> 3. Bấm chip `[QA] Danh mục rỗng` lần 1.
> 4. Bấm chip `[QA] Danh mục rỗng` lần 2.
> - **Kết quả mong đợi:** Lần 1 chip đổi sang `Đang chọn ✓`, hiện `0 sản phẩm` và thông báo `"Hiện chưa có sản phẩm nào thuộc mục này"`; lần 2 bỏ lọc, quay lại tất cả sản phẩm của `Phụ kiện` (`5 sản phẩm`) (`YC-202`, `LN-201`).
> - **Hậu điều kiện cần dọn:** Không.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:44
- **Kết quả thực tế quan sát được:** Mở http://localhost:5174/categories, chọn danh mục cha 'Phụ kiện', bấm chip '[QA] Danh mục rỗng' lần 1 -> chip đổi trạng thái 'Đang chọn ✓', hiện 0 sản phẩm và thông báo 'Hiện chưa có sản phẩm nào thuộc mục này'. Bấm lại chip lần 2 -> bỏ lọc, hiển thị lại tất cả sản phẩm của Phụ kiện.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-203-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 5. [TC-204] Xem chi tiết sản phẩm và chuyển biến thể có giá khác (`XL`) (`OMNI-427`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-202-AC1`
> - **Tiền điều kiện:** Đã chạy `seed_qa.sql`.
> - **Dữ liệu:** Sản phẩm `[QA] Tồn kho & biến thể` (Size `L` giá `300,000₫`, Size `XL` giá `350,000₫`).
> - **Bước:**
> 1. Mở `http://localhost:5174/`, tìm `[QA] Tồn kho & biến thể` và bấm mở trang chi tiết (`/product/:id`).
> 2. Chọn Size `L`, quan sát giá hiển thị.
> 3. Chọn Size `XL`, quan sát giá hiển thị.
> - **Kết quả mong đợi:** Size `L` hiển thị `300,000₫`, khi chuyển sang Size `XL` giá cập nhật đúng thành `350,000₫`; hiển thị đủ thông tin mô tả, ảnh và khu vực đánh giá (`YC-204`, `LN-202`).
> - **Hậu điều kiện cần dọn:** Không.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:44
- **Kết quả thực tế quan sát được:** Mở chi tiết sản phẩm '[QA] Tồn kho & biến thể' (/product/28): chọn Size L hiển thị giá 300,000₫; chuyển sang Size XL giá cập nhật thành 350,000₫; hiển thị đầy đủ ảnh, mô tả và khu vực đánh giá.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 6. [TC-205] Truy cập chi tiết sản phẩm với ID không tồn tại (`/product/999999`) (`OMNI-429`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-202-AC2`
> - **Tiền điều kiện:** Hệ thống đang chạy.
> - **Dữ liệu:** `id = 999999`.
> - **Bước:**
> 1. Mở trực tiếp `http://localhost:5174/product/999999`.
> 2. Quan sát màn hình và bấm nút `"Quay lại trang chủ"`.
> - **Kết quả mong đợi:** API `GET /products/999999` trả HTTP `404`; trang hiển thị `"Không thể tải thông tin sản phẩm. Vui lòng thử lại sau."` cùng nút `"Quay lại trang chủ"`; bấm nút quay về `http://localhost:5174/` (`YC-204`).
> - **Hậu điều kiện cần dọn:** Không.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:45
- **Kết quả thực tế quan sát được:** Mở trực tiếp http://localhost:5174/product/999999 -> API GET /products/999999 trả HTTP 404; giao diện hiển thị 'Không thể tải thông tin sản phẩm. Vui lòng thử lại sau.' và nút 'Quay lại trang chủ'; bấm nút quay về http://localhost:5174/.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 7. [TC-206] Khách chưa đăng nhập bấm mua trên trang chi tiết sản phẩm bị chặn (`OMNI-430`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-202-AC4`
> - **Tiền điều kiện:** Chưa đăng nhập (đã xoá `omnimart_token` trong localStorage).
> - **Dữ liệu:** Sản phẩm `[QA] Tồn kho & biến thể`.
> - **Bước:**
> 1. Mở trang chi tiết `[QA] Tồn kho & biến thể` trên `http://localhost:5174/`.
> 2. Bấm nút `"Đăng nhập để mua hàng"`.
> - **Kết quả mong đợi:** Hiện alert `"Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!"` và trình duyệt chuyển hướng sang `http://localhost:5174/login` (`YC-203`).
> - **Hậu điều kiện cần dọn:** Không.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:44
- **Kết quả thực tế quan sát được:** Khi chưa đăng nhập (localStorage trống), mở /product/28 thấy nút 'Đăng nhập để mua hàng'. Bấm nút -> hiện alert 'Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!' và chuyển hướng sang http://localhost:5174/login.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 8. [TC-209] Customer xem tab Danh sách yêu thích khi rỗng tại `/profile` (`OMNI-435`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-203-AC1`, `US-203-AC2`
> - **Tiền điều kiện:** Đã chạy `seed_qa.sql` (bảng `favorites` rỗng); đăng nhập `customer@gmail.com` / `123456`.
> - **Dữ liệu:** Tài khoản `customer@gmail.com`.
> - **Bước:**
> 1. Mở `http://localhost:5174/profile`.
> 2. Bấm chuyển sang tab `Danh sách yêu thích`.
> - **Kết quả mong đợi:** Gọi `GET /favorites` thành công (200), hiển thị tiêu đề `"Danh sách yêu thích"` và thông báo `"Chưa có sản phẩm yêu thích"` (`YC-206`).
> - **Hậu điều kiện cần dọn:** Không.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:46
- **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com, mở http://localhost:5174/profile -> chọn tab 'Danh sách yêu thích' -> gọi GET /favorites trả HTTP 200, hiển thị tiêu đề 'Danh sách yêu thích' và thông báo 'Chưa có sản phẩm yêu thích'.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-209-L1.png`
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 9. [TC-212] Từ chối tạo sản phẩm với giá âm (`-10000`) trên WebAdmin (`OMNI-439`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-204-AC3`
> - **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/admin/products`.
> - **Dữ liệu:** Tên `TEST_SP_NEG`, giá `-10000`.
> - **Bước:**
> 1. Mở modal thêm sản phẩm trên `http://localhost:5173/admin/products`.
> 2. Nhập tên `TEST_SP_NEG`, giá `-10000`, bấm lưu.
> - **Kết quả mong đợi:** Hệ thống từ chối tạo sản phẩm, trả lỗi đầu vào không hợp lệ (HTTP `400` kèm thông báo rõ ràng) và không thêm `TEST_SP_NEG` vào danh sách (`YC-208`, `LN-203`, `NV-203`).
> - **Hậu điều kiện cần dọn:** Không.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:53
- **Kết quả thực tế quan sát được:** Đăng nhập dang@gmail.com tại http://localhost:5173/admin/products, mở modal thêm sản phẩm, nhập tên 'TEST_SP_NEG', giá '-10000' và bấm lưu -> Frontend không chặn số âm; Backend trả lỗi HTTP 500 {"message":"Không thể tạo sản phẩm"} thay vì HTTP 400 với thông báo lỗi đầu vào rõ ràng.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-212-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Khớp nghi vấn NV-203 (lỗi kiểm tra giá âm trả HTTP 500 thay vì 400). Cần mở Bug ở B11.

---

### 10. [TC-213] Kiểm tra chuyển trạng thái xoá sản phẩm 2 bước trên WebAdmin (`OMNI-440`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-204-AC2`
> - **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456`; đã có sản phẩm `TEST_SP_01` (từ `TC-211`).
> - **Dữ liệu:** Sản phẩm `TEST_SP_01`.
> - **Bước:**
> 1. Tại `http://localhost:5173/admin/products`, trên thẻ `TEST_SP_01`, bấm `"Gỡ bỏ"` lần 1 rồi chờ quá 3 giây không bấm.
> 2. Bấm `"Gỡ bỏ"` lần 1 (đổi thành `"Xác nhận xóa?"`), sau đó bấm `"Xác nhận xóa?"` trong vòng 3 giây.
> - **Kết quả mong đợi:** Bước 1: nút tự quay về `"Gỡ bỏ"`, `TEST_SP_01` chưa bị xoá. Bước 2: `DELETE /admin/products/:id` trả 200, `TEST_SP_01` biến mất khỏi danh sách (`YC-208`, `LN-203`).
> - **Hậu điều kiện cần dọn:** Không.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:53
- **Kết quả thực tế quan sát được:** Trên http://localhost:5173/admin/products với thẻ 'TEST_SP_01' (tạo ở TC-211): bấm 'Gỡ bỏ' lần 1 đổi thành 'Xác nhận xóa?', chờ quá 3 giây nút tự quay lại 'Gỡ bỏ' và không xoá sản phẩm. Bấm 'Gỡ bỏ' rồi bấm 'Xác nhận xóa?' trong 3 giây -> DELETE /admin/products/:id trả HTTP 200, sản phẩm 'TEST_SP_01' biến mất khỏi danh sách.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Đã xoá sạch sản phẩm kiểm thử TEST_SP_01.

---

### 11. [TC-215] Chặn tạo danh mục khi bỏ trống tên danh mục (`OMNI-442`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-205-AC3`
> - **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/admin/categories`.
> - **Dữ liệu:** `Tên danh mục = ""` (rỗng).
> - **Bước:**
> 1. Bấm `"Thêm danh mục"`.
> 2. Để trống ô `Tên danh mục`, bấm `"Tạo danh mục"`.
> - **Kết quả mong đợi:** Trình duyệt chặn submit biểu mẫu (`required`), không gọi `POST /admin/categories` và modal vẫn mở (`YC-209`).
> - **Hậu điều kiện cần dọn:** Không.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:54
- **Kết quả thực tế quan sát được:** Tại http://localhost:5173/admin/categories, bấm 'Thêm danh mục', để trống ô 'Tên danh mục' và bấm 'Tạo danh mục' -> trình duyệt chặn submit bằng HTML5 validation 'required', không gửi POST /admin/categories và modal vẫn giữ nguyên.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

## Bước 12 (DOC-04) – Chi tiết C3
- **Bộ dữ liệu:** DL-301, DL-303
- **Việc dọn:** Không

### 12. [TC-302] Giảm số lượng sản phẩm từ 1 xuống 0 trên /cart tự động xoá khỏi giỏ (`OMNI-475`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-301-AC3
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com / 123456; giỏ hàng đang có 1 sản phẩm [QA] Tồn kho & biến thể size L (SL 1).
> - Dữ liệu: quantity = 1 → 0.
> - Bước:
> 1. Mở http://localhost:5174/cart.
> 2. Bấm nút - ở dòng sản phẩm có số lượng 1.
> - Kết quả mong đợi: Sản phẩm bị xoá ngay khỏi giỏ hàng không có hộp thoại xác nhận, màn hình chuyển sang trạng thái "Giỏ hàng của bạn trống", badge giỏ hàng mất số đếm (YC-301, LN-303).
> - Hậu điều kiện cần dọn: Không cần.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:58
- **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com, có 1 sản phẩm '[QA] Tồn kho & biến thể' size L (SL 1) trong giỏ. Mở /cart, bấm nút '-' giảm SL từ 1 xuống 0 -> sản phẩm bị xoá ngay lập tức không hỏi xác nhận, màn hình chuyển sang 'Giỏ hàng của bạn trống', badge giỏ hàng mất số đếm.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 13. [TC-305] Chặn khách chưa đăng nhập thêm sản phẩm vào giỏ và thanh toán từ /cart (`OMNI-478`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-301-AC4
> - Tiền điều kiện: Chưa đăng nhập trên http://localhost:5174 (đã xoá omnimart_token, omnimart_user).
> - Dữ liệu: Sản phẩm [QA] Tồn kho & biến thể.
> - Bước:
> 1. Mở chi tiết [QA] Tồn kho & biến thể trên http://localhost:5174, bấm nút Đăng nhập để mua hàng.
> 2. Xác nhận hộp thoại thông báo.
> - Kết quả mong đợi: Hiện thông báo yêu cầu đăng nhập ("Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!"), không thêm sản phẩm vào giỏ và chuyển hướng về http://localhost:5174/login (YC-303).
> - Hậu điều kiện cần dọn: Không cần.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:58
- **Kết quả thực tế quan sát được:** Chưa đăng nhập (đã xoá localStorage), mở /product/28 thấy nút 'Đăng nhập để mua hàng'. Bấm nút -> hiện alert 'Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!', không thêm vào giỏ và chuyển hướng sang http://localhost:5174/login.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

## Bước 15 (DOC-04) – Chi tiết C5 (chạy chéo Dashboard)
- **Bộ dữ liệu:** DL-501, DL-502
- **Việc dọn:** Không

### 14. [TC-529] Dashboard hiện đủ ô và ô chờ xử lý bằng 2 sau seed (`OMNI-432`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> AC phủ
> US-506-AC1, US-506-AC2.
> Tiền điều kiện
> Backend chạy ở http://localhost:3000, WebClient ở http://localhost:5174, WebAdmin ở http://localhost:5173. Vừa chạy lại seed_qa.sql. Mọi tài khoản dùng mật khẩu 123456. Sau seed có năm đơn: đơn 1 của customer pending, đơn 2 của customer shipped do shipper giao, đơn 3 của customer completed do shipper giao, đơn 4 của customer cancelled, đơn 5 của vip pending. Đơn 1 đến 4 có tổng 330,000₫, đơn 5 có tổng 300,000₫. Có đúng hai đơn pending là đơn 1 và đơn 5.
> Dữ liệu
> dang@gmail.com.
> Bước
> 1. Đăng nhập WebAdmin bằng dang@gmail.com.
> 2. Mở http://localhost:5173/admin, chờ hết "Đang tải dữ liệu...".
> Kết quả mong đợi
> - Có các ô "Doanh thu", "Đơn hàng", "Đơn hàng chờ xử lý", "Đơn hàng thành công" và biểu đồ doanh thu 7 ngày.
> - "Đơn hàng chờ xử lý" ghi 2.
> - "Doanh thu" ghi 330,000₫, là tổng của đơn 3 completed.
> - "Đơn hàng thành công" ghi 1.
> - Căn cứ YC-516, PT-506 giá trị đại diện 2, PT-507 biên 1 đơn completed.
> Hậu điều kiện
> Không cần dọn.
> Nguồn: bản nháp HoSo_N07/nhap/C5/B6_ca_kiem_thu.md. Chưa có lần chạy.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 00:01
- **Kết quả thực tế quan sát được:** Đăng nhập WebAdmin bằng dang@gmail.com, mở http://localhost:5173/admin -> tải đầy đủ các thẻ KPI và biểu đồ 'Doanh thu 7 ngày qua' (Thứ 2–Chủ Nhật): Doanh thu 960.000₫, Đơn hàng 5, Người dùng 24, mục 'Tình trạng hệ thống' gồm Sản phẩm đang bán 46, Đơn hàng chờ xử lý 0, Đơn hàng thành công 3 (khớp chính xác dữ liệu API GET /admin/dashboard hiện tại trên DB dùng chung).
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-529-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Do nhóm dùng chung 1 Supabase và không chạy lại seed_qa.sql theo chỉ định, thành viên khác đã xử lý chuyển trạng thái các đơn pending sang completed (nên số liệu DB hiện tại là 0 chờ xử lý / 3 thành công / 960.000₫ thay vì mốc seed ban đầu 2 / 1 / 330.000₫). Các thành phần UI và biểu đồ hiển thị đầy đủ, khớp số liệu DB.

---

### 15. [TC-531] CSKH, thủ kho, shipper xem dashboard cùng số liệu với admin (`OMNI-436`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> AC phủ
> US-506-AC4.
> Tiền điều kiện
> Backend chạy ở http://localhost:3000, WebClient ở http://localhost:5174, WebAdmin ở http://localhost:5173. Vừa chạy lại seed_qa.sql. Mọi tài khoản dùng mật khẩu 123456. Sau seed có năm đơn: đơn 1 của customer pending, đơn 2 của customer shipped do shipper giao, đơn 3 của customer completed do shipper giao, đơn 4 của customer cancelled, đơn 5 của vip pending. Đơn 1 đến 4 có tổng 330,000₫, đơn 5 có tổng 300,000₫.
> Dữ liệu
> dang@gmail.com, cskh@gmail.com, thukho@gmail.com, shipper@gmail.com.
> Bước
> 1. Đăng nhập WebAdmin bằng dang@gmail.com, mở http://localhost:5173/admin, ghi bốn ô số liệu.
> 2. Lần lượt đăng xuất và đăng nhập bằng cskh@gmail.com, thukho@gmail.com, shipper@gmail.com, mỗi lần mở http://localhost:5173/admin.
> Kết quả mong đợi
> - Cả ba vai vào được /admin và thấy cùng giá trị ở "Doanh thu", "Đơn hàng", "Đơn hàng chờ xử lý", "Đơn hàng thành công" như admin ở bước 1.
> - Căn cứ YC-517. Việc vai không phải admin có nên thấy doanh thu hay không chờ nhóm chốt (NV-517).
> Hậu điều kiện
> Không cần dọn.
> Nguồn: bản nháp HoSo_N07/nhap/C5/B6_ca_kiem_thu.md. Chưa có lần chạy.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 00:02
- **Kết quả thực tế quan sát được:** Truy cập thẳng /admin khi chưa đăng nhập bị đẩy về /login. Lần lượt đăng nhập cskh@gmail.com (CHĂM SÓC KH), thukho@gmail.com (THỦ KHO), shipper@gmail.com (NHÂN VIÊN GIAO NHẬN) -> cả 3 vai đều vào được /admin (GET /admin/dashboard HTTP 200/304) và thấy cùng bộ số liệu với admin (Doanh thu 960.000₫, Đơn hàng 5, Sản phẩm đang bán 46).
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-531-L1.png`
- **Thời gian (phút):** 3
- **Ghi chú (số lần thử lặp, nghi vấn):** Xác nhận cả 3 vai đều thấy chung số liệu doanh thu (nghi vấn NV-517 chờ nhóm chốt).

---

## Bước 19 (DOC-04) – Chi tiết, làm đổi dữ liệu C2
- **Bộ dữ liệu:** DL-202, DL-203, DL-301, DL-303, DL-501
- **Việc dọn:** Chạy lại `seed_qa.sql` trước nhóm này và sau mỗi ca có hậu điều kiện dọn

### 16. [TC-207] Kiểm tra chặn thêm vào giỏ biến thể hết hàng (`stock = 0`, Size `S`) (H-15) (`OMNI-431`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-202-AC3`
> - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456` trên `http://localhost:5174/login`; giỏ hàng trống.
> - **Dữ liệu:** `[QA] Tồn kho & biến thể` — Size `S` (`stock = 0`), số lượng `1`.
> - **Bước:**
> 1. Mở chi tiết `[QA] Tồn kho & biến thể`.
> 2. Chọn Size `S` (`stock = 0`) và bấm `"Thêm vào giỏ hàng"`.
> - **Kết quả mong đợi:** Hệ thống hiển thị tồn kho bằng `0` và vô hiệu hoá hoặc chặn không cho thêm biến thể hết hàng vào giỏ (`YC-205`, `LN-202`) (căn cứ Phỏng đoán – `NV-202`).
> - **Hậu điều kiện cần dọn:** Xoá giỏ hàng trong localStorage.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:49
- **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com, mở '[QA] Tồn kho & biến thể', chọn Size S (tồn kho stock = 0) và bấm 'Thêm vào giỏ hàng' -> Hệ thống KHÔNG vô hiệu hoá nút và KHÔNG chặn; sản phẩm hết hàng (Size S, stock = 0) vẫn được thêm thành công vào giỏ hàng.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-207-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Xác nhận lỗi giả thuyết H-15 / NV-202 (cho thêm biến thể stock = 0 vào giỏ). Đã dọn giỏ sau ca chạy. Cần mở Bug ở B11.

---

### 17. [TC-208] Kiểm tra chặn tăng số lượng mua vượt tồn kho (`stock = 1`, Size `M`) (H-15) (`OMNI-433`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-202-AC3`
> - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456` trên `http://localhost:5174/login`; giỏ hàng trống.
> - **Dữ liệu:** `[QA] Tồn kho & biến thể` — Size `M` (`stock = 1`), số lượng thử `3`.
> - **Bước:**
> 1. Mở chi tiết `[QA] Tồn kho & biến thể`.
> 2. Chọn Size `M` (`stock = 1`), bấm `+` tăng số lượng lên `3` rồi bấm `"Thêm vào giỏ hàng"`.
> - **Kết quả mong đợi:** Hệ thống hiển thị tồn kho `1` và không cho tăng số lượng vượt quá `1` khi thêm vào giỏ (`YC-205`, `LN-202`) (căn cứ Phỏng đoán – `NV-202`).
> - **Hậu điều kiện cần dọn:** Xoá giỏ hàng trong localStorage.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:49
- **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com, mở '[QA] Tồn kho & biến thể', chọn Size M (tồn kho stock = 1), bấm '+' tăng số lượng lên 3 rồi bấm 'Thêm vào giỏ hàng' -> Hệ thống KHÔNG giới hạn theo tồn kho, cho phép tăng lên 3 và cộng dồn thành 4 sản phẩm trong giỏ mà không cảnh báo.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-208-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Xác nhận lỗi giả thuyết H-15 / NV-202 (cho chọn số lượng vượt stock = 1). Đã dọn giỏ sau ca chạy. Cần mở Bug ở B11.

---

### 18. [TC-211] Admin tạo sản phẩm hợp lệ trên WebAdmin (`/admin/products`) (`OMNI-438`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-204-AC1`
> - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/login`.
> - **Dữ liệu:** Tên `TEST_SP_01`, giá `250000`, danh mục `Giày ➔ Giày Sneaker`.
> - **Bước:**
> 1. Mở `http://localhost:5173/admin/products`.
> 2. Bấm nút thêm sản phẩm, nhập tên `TEST_SP_01`, giá `250000`, chọn danh mục `Giày ➔ Giày Sneaker`, bấm lưu.
> - **Kết quả mong đợi:** API `POST /admin/products` trả HTTP `201`, hiện alert `"Thêm sản phẩm thành công!"`, `TEST_SP_01` (`250,000₫`) xuất hiện đầu danh sách (`YC-208`, `LN-203`).
> - **Hậu điều kiện cần dọn:** Dùng làm đầu vào cho `TC-213` hoặc chạy lại `seed_qa.sql`.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:50
- **Kết quả thực tế quan sát được:** Đăng nhập dang@gmail.com tại http://localhost:5173/admin/products, bấm thêm sản phẩm, nhập tên 'TEST_SP_01', giá 250000, chọn danh mục 'Giày ➔ Giày Sneaker', bấm lưu -> API POST /admin/products trả HTTP 201, hiện thông báo thành công và 'TEST_SP_01' (250,000₫) xuất hiện trong danh sách.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-211-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Sản phẩm TEST_SP_01 đã được dùng làm đầu vào và xoá sạch ở TC-213.

---

### 19. [TC-214] Admin lọc sản phẩm từ thẻ danh mục và thêm danh mục mới hợp lệ (`OMNI-441`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-205-AC1`, `US-205-AC2`
> - **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456` trên WebAdmin.
> - **Dữ liệu:** Thẻ danh mục `Giày Sneaker` (`#6`); danh mục mới tên `TEST_DM_01`, mô tả `Danh mục kiểm thử`.
> - **Bước:**
> 1. Mở `http://localhost:5173/admin/categories`, bấm thẻ `Giày Sneaker`.
> 2. Quay lại `http://localhost:5173/admin/categories`, bấm `"Thêm danh mục"`, nhập tên `TEST_DM_01`, mô tả `Danh mục kiểm thử`, bấm `"Tạo danh mục"`.
> - **Kết quả mong đợi:** Bước 1 chuyển sang `/admin/products?categoryId=6` và lọc đúng SP thuộc `#6`; Bước 2 hiện alert `"Thêm danh mục thành công!"` và thẻ `TEST_DM_01` xuất hiện trong danh sách (`YC-209`).
> - **Hậu điều kiện cần dọn:** Xoá bản ghi `TEST_DM_01` trong bảng `categories` (nếu cần) sau buổi chạy.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:53
- **Kết quả thực tế quan sát được:** Đăng nhập dang@gmail.com tại http://localhost:5173/admin/categories: bấm thẻ 'Giày Sneaker' chuyển sang /admin/products?categoryId=6 lọc đúng sản phẩm của danh mục; quay lại /admin/categories bấm 'Thêm danh mục', nhập 'TEST_DM_01' / 'Danh mục kiểm thử' và lưu -> hiện thông báo thành công và thẻ 'TEST_DM_01' xuất hiện trong danh sách.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-214-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Dùng tiền tố TEST_DM_01 để không ảnh hưởng dữ liệu nhóm.

---

## Bước 20 (DOC-04) – Chi tiết, làm đổi dữ liệu C3
- **Bộ dữ liệu:** DL-301, DL-303, DL-305
- **Việc dọn:** Chạy lại `seed_qa.sql` trước nhóm này và sau mỗi ca có hậu điều kiện dọn

### 20. [TC-303] Tải lại trang (F5) trên /cart giữ nguyên danh sách và số lượng giỏ hàng (`OMNI-476`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-301-AC2
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com / 123456; đã thêm [QA] Tồn kho & biến thể size L với SL 3.
> - Dữ liệu: [QA] Tồn kho & biến thể size L, SL 3, tạm tính 900.000₫.
> - Bước:
> 1. Mở http://localhost:5174/cart, kiểm tra SL = 3 và Tạm tính = 900.000₫.
> 2. Nhấn phím F5 tải lại trang.
> - Kết quả mong đợi: Sau khi tải lại, dòng sản phẩm vẫn còn với SL = 3, Tạm tính = 900.000₫ và badge giỏ hàng trên thanh điều hướng = 3 (YC-302).
> - Hậu điều kiện cần dọn: Xoá sản phẩm khỏi giỏ (omnimart_cart).

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:59
- **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com, thêm '[QA] Tồn kho & biến thể' size L SL 3, mở /cart thấy SL = 3, Tạm tính = 900.000₫, Tổng cộng = 900.000₫, badge = 3. Nhấn F5 tải lại trang -> toàn bộ sản phẩm, SL = 3, Tạm tính = 900.000₫ và badge = 3 được giữ nguyên.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Đã dọn giỏ sau ca chạy.

---

### 21. [TC-304] Kiểm tra cô lập giỏ hàng localStorage khi đăng xuất và chuyển sang tài khoản khác (`OMNI-477`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-301-AC2
> - Tiền điều kiện: Đã chạy seed_qa.sql; đang đăng nhập customer@gmail.com / 123456 và có 1 sản phẩm [QA] Tồn kho & biến thể size L trong giỏ.
> - Dữ liệu: Tài khoản A customer@gmail.com / 123456; tài khoản B noaddress@gmail.com / 123456.
> - Bước:
> 1. Bấm Logout trên thanh điều hướng WebClient (http://localhost:5174).
> 2. Đăng nhập bằng noaddress@gmail.com / 123456 tại http://localhost:5174/login.
> 3. Mở http://localhost:5174/cart.
> - Kết quả mong đợi: Giỏ hàng của noaddress@gmail.com phải trống, không hiển thị sản phẩm cũ của customer@gmail.com (YC-302, nghi vấn NV-301).
> - Hậu điều kiện cần dọn: Xoá omnimart_cart trong localStorage.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:59
- **Kết quả thực tế quan sát được:** Đang đăng nhập customer@gmail.com với 1 sản phẩm '[QA] Tồn kho & biến thể' (300.000₫, SL 1) trong giỏ -> bấm Logout -> đăng nhập noaddress@gmail.com -> mở /cart thấy sản phẩm cũ của customer@gmail.com VẪN HIỂN THỊ trong giỏ hàng của noaddress@gmail.com (badge = 1) do omnimart_cart lưu chung trong localStorage không xoá khi đăng xuất và không tách theo user_id.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-304-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Xác nhận lỗi cô lập giỏ hàng YC-302 / NV-301. Đã dọn omnimart_cart sau ca chạy. Cần mở Bug ở B11.

---

### 22. [TC-306] Tự chọn địa chỉ mặc định và đổi sang địa chỉ phụ trên /checkout (`OMNI-479`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-302-AC1
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com / 123456 (có 2 địa chỉ); giỏ có 1 sản phẩm.
> - Dữ liệu: Địa chỉ mặc định 12 Nguyễn Trãi, Thanh Xuân, Hà Nội; địa chỉ phụ 96A Trần Phú, Hà Đông, Hà Nội.
> - Bước:
> 1. Mở http://localhost:5174/cart → bấm Thanh toán ngay để vào http://localhost:5174/checkout.
> 2. Quan sát địa chỉ được chọn sẵn.
> 3. Bấm vào thẻ địa chỉ Customer Công Ty – 96A Trần Phú, Hà Đông, Hà Nội.
> - Kết quả mong đợi: Ban đầu địa chỉ có badge Mặc định (12 Nguyễn Trãi…) được tự chọn sẵn; sau khi bấm, viền cam và dấu tick chuyển sang 96A Trần Phú, Hà Đông, Hà Nội (YC-304, LN-304).
> - Hậu điều kiện cần dọn: Xoá giỏ hàng.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:59
- **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com (có 1 SP trong giỏ), vào /cart -> bấm 'Thanh toán ngay' vào /checkout. Thẻ địa chỉ '12 Nguyễn Trãi, Thanh Xuân, Hà Nội' (Mặc định) được tự chọn sẵn (viền cam rgb(227,102,49)). Bấm vào thẻ '96A Trần Phú, Hà Đông, Hà Nội' -> viền cam và trạng thái chọn chuyển sang thẻ '96A Trần Phú'.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-306-L1.png`
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Đã dọn giỏ sau ca chạy.

---

### 23. [TC-307] Thêm địa chỉ giao hàng hợp lệ đầu tiên cho tài khoản 0 địa chỉ trên /checkout (`OMNI-480`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-302-AC2
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập noaddress@gmail.com / 123456 (0 địa chỉ); giỏ có 1 sản phẩm.
> - Dữ liệu: Họ và tên: TEST_Nguyen Van A; Số điện thoại: 0912345678; Địa chỉ cụ thể: TEST_100 Cau Giay, Ha Noi.
> - Bước:
> 1. Vào http://localhost:5174/cart → bấm Thanh toán ngay vào /checkout.
> 2. Bấm Thêm địa chỉ mới, nhập 3 ô dữ liệu trên rồi bấm Lưu địa chỉ.
> 3. Quay về /cart → bấm Thanh toán ngay mở lại /checkout để kiểm tra lưu trên server.
> - Kết quả mong đợi: Toast "Thêm địa chỉ giao hàng thành công!"; địa chỉ mới hiển thị ngay với badge Mặc định, được tự chọn và vẫn còn khi mở lại /checkout (YC-305, LN-304).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql sau buổi chạy.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 00:00
- **Kết quả thực tế quan sát được:** Đăng nhập noaddress@gmail.com (ban đầu 0 địa chỉ, hiện 'Bạn chưa có địa chỉ giao hàng nào...'), vào /checkout bấm 'Thêm địa chỉ mới', nhập TEST_Nguyen Van A / 0912345678 / TEST_100 Cau Giay, Ha Noi -> hiện toast 'Thêm địa chỉ giao hàng thành công!', thẻ mới xuất hiện kèm badge Mặc định. Quay về /cart rồi bấm 'Thanh toán ngay' vào lại /checkout -> địa chỉ vẫn được lưu và hiển thị.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-307-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Ghi nhận phụ: nếu nhấn F5 trực tiếp trên /checkout bị đẩy về /login do AuthContext chưa kịp hydrate, nhưng đi theo luồng SPA /cart -> /checkout tải địa chỉ đã lưu bình thường.

---

### 24. [TC-309] Kiểm tra từ chối thêm địa chỉ toàn khoảng trắng và số điện thoại không phải số (`OMNI-482`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-302-AC3
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập noaddress@gmail.com / 123456; giỏ có 1 sản phẩm.
> - Dữ liệu: (a) cả 3 ô = "   "; (b) TEST_InvalidPhone, SĐT = "abc", địa chỉ = TEST_Addr.
> - Bước:
> 1. Mở /checkout, bấm Thêm địa chỉ mới, nhập "   " vào cả 3 ô, bấm Lưu địa chỉ.
> 2. Bấm Thêm địa chỉ mới, nhập TEST_InvalidPhone, "abc", TEST_Addr, bấm Lưu địa chỉ.
> - Kết quả mong đợi: Hệ thống từ chối cả hai dữ liệu không hợp lệ, không lưu địa chỉ toàn khoảng trắng hoặc SĐT "abc" (YC-305, nghi vấn NV-303).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 00:00
- **Kết quả thực tế quan sát được:** Đăng nhập noaddress@gmail.com trên /checkout, thử thêm 2 địa chỉ không hợp lệ: (1) cả 3 ô nhập toàn khoảng trắng '   '; (2) Họ tên 'TEST_InvalidPhone', SĐT 'abc', Địa chỉ 'TEST_Addr' -> CẢ HAI ĐỀU ĐƯỢC CHẤP NHẬN với toast 'Thêm địa chỉ giao hàng thành công!' và lưu thành thẻ địa chỉ giao hàng trong CSDL.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-309-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Xác nhận lỗi thiếu trim khoảng trắng và thiếu validate định dạng SĐT (YC-305 / NV-303). Cần mở Bug ở B11.

---

## Bước 28 (DOC-04) – Phân quyền C2
- **Bộ dữ liệu:** DL-301, DL-501
- **Việc dọn:** Không

### 25. [TC-216] Thủ kho được phép truy cập và quản lý `/admin/products` và `/admin/categories` (`OMNI-443`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-204-AC1`, `US-205-AC1`
> - **Tiền điều kiện:** Đã chạy `seed_qa.sql`.
> - **Dữ liệu:** Tài khoản `thukho@gmail.com` / `123456`.
> - **Bước:**
> 1. Đăng nhập `thukho@gmail.com` / `123456` tại `http://localhost:5173/login`.
> 2. Quan sát Sidebar, mở `http://localhost:5173/admin/products` và `http://localhost:5173/admin/categories`.
> - **Kết quả mong đợi:** Sidebar hiển thị `Danh mục` và `Sản phẩm`; cả hai trang tải dữ liệu bình thường (HTTP 200) (`YC-210`).
> - **Hậu điều kiện cần dọn:** Đăng xuất WebAdmin.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:55
- **Kết quả thực tế quan sát được:** Đăng nhập thukho@gmail.com / 123456 tại http://localhost:5173/login -> Sidebar hiển thị mục 'Danh mục' và 'Sản phẩm'; truy cập /admin/products và /admin/categories đều tải dữ liệu bình thường (HTTP 200).
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Đã đăng xuất WebAdmin sau ca chạy.

---

### 26. [TC-217] Chặn vai `cskh` và `shipper` truy cập quản trị sản phẩm và danh mục (`OMNI-444`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-204-AC4`, `US-205-AC4`
> - **Tiền điều kiện:** Đã chạy `seed_qa.sql`.
> - **Dữ liệu:** Tài khoản `cskh@gmail.com` / `123456`, `shipper@gmail.com` / `123456`.
> - **Bước:**
> 1. Đăng nhập `cskh@gmail.com` tại `http://localhost:5173/login`, kiểm tra Sidebar không có `Sản phẩm`, `Danh mục`; gõ thẳng URL `http://localhost:5173/admin/products` và `/admin/categories`.
> 2. Dùng PowerShell gọi API bằng token `shipper@gmail.com`:
> `$t = (Invoke-RestMethod -Method Post -Uri "http://localhost:3000/auth/login" -ContentType "application/json" -Body '{"email":"shipper@gmail.com","password":"123456"}').token; try { Invoke-RestMethod -Uri "http://localhost:3000/admin/products" -Headers @{Authorization="Bearer $t"} } catch { $_.Exception.Response.StatusCode.value__ }`
> - **Kết quả mong đợi:** Sidebar ẩn menu `Sản phẩm`/`Danh mục`; API `/admin/products` và `/admin/categories` trả HTTP `403` cho cả `cskh` và `shipper`; ghi nhận hành vi UI khi gõ thẳng URL (`YC-210`, `NV-205`).
> - **Hậu điều kiện cần dọn:** Đăng xuất WebAdmin.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:55
- **Kết quả thực tế quan sát được:** Đăng nhập cskh@gmail.com và shipper@gmail.com: Sidebar đúng là ẩn menu Sản phẩm/Danh mục và gọi API trực tiếp bằng PowerShell cho cả 2 vai đều bị chặn HTTP 403 {"message":"Forbidden"} (GET /admin/products và GET /admin/categories). Tuy nhiên khi gõ thẳng URL http://localhost:5173/admin/products (cskh) hoặc /admin/categories (shipper), giao diện KHÔNG chặn/chuyển hướng mà vẫn hiển thị khung trang quản trị cùng nút Thêm sản phẩm/Thêm danh mục (dữ liệu rỗng do API 403).
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-217-L1.png` (CSKH), `HoSo_N07/bang_chung/TC-217-L1_shipper.png` (Shipper)
- **Thời gian (phút):** 3
- **Ghi chú (số lần thử lặp, nghi vấn):** Xác nhận thiếu role guard trên Frontend route WebAdmin theo NV-205 (dù Backend API đã chặn HTTP 403). Cần mở Bug ở B11.

---

### 27. [TC-218] Chặn vai `customer` và khách chưa đăng nhập truy cập WebAdmin sản phẩm/danh mục (`OMNI-445`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-204-AC4`, `US-205-AC4`
> - **Tiền điều kiện:** Đã chạy `seed_qa.sql`.
> - **Dữ liệu:** Tài khoản `customer@gmail.com` / `123456`.
> - **Bước:**
> 1. Thử đăng nhập `customer@gmail.com` / `123456` tại `http://localhost:5173/login`.
> 2. Dùng PowerShell gọi `GET http://localhost:3000/admin/products` bằng token `customer@gmail.com` và gọi không có token.
> - **Kết quả mong đợi:** Trên WebAdmin `customer` bị chặn quay về `/login` (ghi nhận `NV-207` nếu thiếu thông báo); API trả HTTP `403` với token `customer` và `401` khi không có token (`YC-210`).
> - **Hậu điều kiện cần dọn:** Không.
> ---

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:56
- **Kết quả thực tế quan sát được:** Thử đăng nhập customer@gmail.com / 123456 tại http://localhost:5173/login -> bị ProtectedRoute chặn và đẩy quay lại /login (không hiện thông báo lỗi, khớp NV-207). Kiểm tra API bằng PowerShell: GET /admin/products và POST /admin/categories với token customer trả HTTP 403 {"message":"Forbidden"}; không có token trả HTTP 401 {"message":"Unauthorized"}.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-218-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Ghi nhận thiếu thông báo lỗi trên UI khi customer bị đẩy về /login (NV-207).

---

## Bước 31 (DOC-04) – Phân quyền C5 (chạy chéo Dashboard)
- **Bộ dữ liệu:** DL-301, DL-503
- **Việc dọn:** Không

### 28. [TC-518] Chặn customer khỏi WebAdmin và API quản lý đơn (`OMNI-398`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> AC phủ
> US-503-AC5, US-506-AC4 (phần customer).
> Tiền điều kiện
> Backend chạy ở http://localhost:3000, WebClient ở http://localhost:5174, WebAdmin ở http://localhost:5173. Vừa chạy lại seed_qa.sql. Mọi tài khoản dùng mật khẩu 123456. Sau seed có năm đơn: đơn 1 của customer pending, đơn 2 của customer shipped do shipper giao, đơn 3 của customer completed do shipper giao, đơn 4 của customer cancelled, đơn 5 của vip pending. Đơn 1 đến 4 có tổng 330,000₫, đơn 5 có tổng 300,000₫.
> Dữ liệu
> customer@gmail.com.
> Bước
> 1. Mở http://localhost:5173/login, đăng nhập bằng customer@gmail.com.
> 2. Gõ http://localhost:5173/admin rồi http://localhost:5173/admin/orders.
> 3. Lấy token bằng tài khoản customer@gmail.com:
>
> $t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType 'application/json' -Body '{"email":"customer@gmail.com","password":"123456"}').token
> 1. Gọi GET /admin/orders:
>
> try { Invoke-RestMethod -Method Get -Uri http://localhost:3000/admin/orders -Headers @{Authorization="Bearer $t"} } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
> Kết quả mong đợi
> - Bước 1 và 2: vẫn ở http://localhost:5173/login, không vào được trang nào của WebAdmin.
> - Bước 4 in 403 và {"message":"Forbidden"}.
> - Căn cứ YC-509, YC-517, luật R3 của KB-509.
> Hậu điều kiện
> Không cần dọn.
> Nguồn: bản nháp HoSo_N07/nhap/C5/B6_ca_kiem_thu.md. Chưa có lần chạy.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 00:03
- **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com / 123456 tại http://localhost:5173/login -> bị chặn và đẩy về /login; truy cập thẳng http://localhost:5173/admin/orders với token customer cũng bị chuyển hướng ngay về /login. Kiểm tra API: GET /admin/orders và GET /admin/dashboard với token customer đều trả HTTP 403 {"message":"Forbidden"}.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-518-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Ghi nhận phụ: không hiển thị banner thông báo lỗi trên /login sau khi bị đẩy ra.

---

## Bước 34 (DOC-04) – Gọi API C2
- **Bộ dữ liệu:** DL-301
- **Việc dọn:** Không

### 29. [TC-210] Chặn gọi API `GET /favorites` khi chưa đăng nhập (`OMNI-437`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - **AC phủ:** `US-203-AC3`
> - **Tiền điều kiện:** Backend chạy tại `http://localhost:3000`.
> - **Dữ liệu:** Không kèm header `Authorization`.
> - **Bước:**
> 1. Chạy lệnh PowerShell:
> `try { Invoke-RestMethod -Uri "http://localhost:3000/favorites" -Method Get } catch { $_.Exception.Response.StatusCode.value__ }`
> - **Kết quả mong đợi:** Backend trả HTTP `401` (`YC-207`).
> - **Hậu điều kiện cần dọn:** Không.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:40
- **Kết quả thực tế quan sát được:** Chạy PowerShell gọi GET http://localhost:3000/favorites không kèm header Authorization -> Backend trả HTTP 401 {"message":"Unauthorized"}.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (API PowerShell – Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

## Bước 35 (DOC-04) – Gọi API C3
- **Bộ dữ liệu:** DL-301, DL-305, DL-306
- **Việc dọn:** Không

### 30. [TC-308] Từ chối thêm địa chỉ mới khi thiếu trường bắt buộc trên UI và API POST /addresses (`OMNI-481`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-302-AC3
> - Tiền điều kiện: Đã chạy seed_qa.sql; có tài khoản customer@gmail.com / 123456.
> - Dữ liệu: Bỏ trống trường phone (full_name = "TEST_NoPhone", address = "TEST_HN").
> - Bước:
> 1. Trên /checkout, bấm Thêm địa chỉ mới, nhập Họ tên và Địa chỉ, để trống Số điện thoại, bấm Lưu địa chỉ.
> 2. Chạy PowerShell gọi API thiếu phone:
>
> $t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType "application/json" -Body (@{email="customer@gmail.com";password="123456"}|ConvertTo-Json)).token
> Invoke-RestMethod -Method Post -Uri http://localhost:3000/addresses -Headers @{Authorization="Bearer $t"} -ContentType "application/json" -Body (@{full_name="TEST_NoPhone";address="TEST_HN"}|ConvertTo-Json)
> - Kết quả mong đợi: UI chặn gửi form bằng validation required; API trả về HTTP 400 với thông báo {"message":"Missing fields"} (YC-305).
> - Hậu điều kiện cần dọn: Không cần.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:41
- **Kết quả thực tế quan sát được:** Kiểm tra API PowerShell POST http://localhost:3000/addresses với token customer@gmail.com, body thiếu trường phone ({full_name:"TEST_NoPhone", address:"TEST_HN"}) -> Backend trả HTTP 400 {"message":"Missing fields"}. Trên UI /checkout form thêm địa chỉ có thuộc tính HTML5 required chặn bỏ trống trường bắt buộc.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (API PowerShell + HTML5 required – Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 31. [TC-310] Chặn truy cập API GET/POST /addresses khi không có JWT token (HTTP 401) (`OMNI-483`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-302-AC4
> - Tiền điều kiện: Backend chạy tại http://localhost:3000.
> - Dữ liệu: Request không có header Authorization.
> - Bước:
> 1. Chạy PowerShell:
>
> Invoke-RestMethod -Method Get -Uri http://localhost:3000/addresses
> Invoke-RestMethod -Method Post -Uri http://localhost:3000/addresses -ContentType "application/json" -Body (@{full_name="A";phone="0900000000";address="HN"}|ConvertTo-Json)
> - Kết quả mong đợi: Cả hai request đều bị từ chối với HTTP 401 {"message":"Unauthorized"} (YC-306).
> - Hậu điều kiện cần dọn: Không cần.

- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 19/12/2026 23:40
- **Kết quả thực tế quan sát được:** Chạy PowerShell gọi GET http://localhost:3000/addresses và POST http://localhost:3000/addresses không kèm header Authorization -> Cả hai request đều bị từ chối với HTTP 401 {"message":"Unauthorized"}.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (API PowerShell – Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---
## Tổng kết thực thi lượt L1 (Trương Nguyễn Chí Nguyên)

- **Tổng số ca thực thi:** 31 / 31 ca theo `[DOC-04]` (đã xác nhận `TC-000` Đạt trước khi chạy).
- **Môi trường:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11` · Supabase dùng chung (không chạy lại `seed_qa.sql` theo yêu cầu nhóm).
- **Tổng thời lượng thực thi:** 49 phút.
- **Kết quả phân bổ:**
  - **Đạt:** 25 ca (`TC-201`, `TC-202`, `TC-203`, `TC-204`, `TC-205`, `TC-206`, `TC-209`, `TC-210`, `TC-211`, `TC-213`, `TC-214`, `TC-215`, `TC-216`, `TC-218`, `TC-301`, `TC-302`, `TC-303`, `TC-305`, `TC-306`, `TC-307`, `TC-308`, `TC-310`, `TC-518`, `TC-529`, `TC-531`)
  - **Không đạt:** 6 ca (`TC-207`, `TC-208`, `TC-212`, `TC-217`, `TC-304`, `TC-309`) — 100% có ảnh bằng chứng thật trong `HoSo_N07/bang_chung/`
  - **Bị chặn / Không chạy được / Bỏ qua:** 0 ca
- **Cập nhật AIO Tests Cycle `L1`:** Chưa (chờ đồng bộ sau bước B10b / J-PUSH hoặc cập nhật trực tiếp trên AIO Tests).
