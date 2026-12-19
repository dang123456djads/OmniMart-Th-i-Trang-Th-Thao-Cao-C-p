---
buoc: B2a
cum: C2
nguoi_viet: Hà Doãn Quân
trang_thai: NHAP
nguoi_ra_soat:
---

# B2a – Hiến chương phiên khám phá – Cụm C2 (Sản phẩm, danh mục, yêu thích)

## 1. Danh sách chức năng cụm C2 (phạm vi Web)

> Loại trừ theo `cau_hinh_nhom.md` mục 9.3 và D1 Q1: Mobile App, thêm/bỏ yêu thích (`POST /favorites/toggle`), sửa/xoá danh mục (web không có), seller/shop (`/seller/*`), upload ảnh mobile (`POST /upload`).

| # | Chức năng | Story (backlog 9.2) | Mức tin cậy ban đầu | Nguồn căn cứ |
|---|---|---|---|---|
| 1 | Xem trang chủ: hero banner, danh sách sản phẩm, lọc theo danh mục cha (gồm cả SP thuộc danh mục con), tìm kiếm theo tên, phân trang "Xem thêm" (mặc định 20 SP) | US-201 | Có tài liệu | `README.md` mục Kiến trúc WebClient; `BaoCao_OmniMart_CNPM.docx` mục 2.1a; `WebClient/src/pages/StoreHome.jsx:20-73`; `MobileApp/backend/src/routes/home.js:7-43` |
| 2 | Xem trang danh mục (`/categories`): chọn danh mục cha, bật/tắt lọc theo danh mục con, xem sản phẩm thuộc danh mục, dẫn link sang trang chủ `/?category=<tên>` | US-201 | Có tài liệu | `BaoCao_OmniMart_CNPM.docx` mục 2.1a; `WebClient/src/pages/Categories.jsx:30-81,145`; `MobileApp/backend/src/routes/home.js:9-22` |
| 3 | API danh sách sản phẩm có lọc `category_id`, `search`, sắp xếp `price_asc` / `price_desc` / `rating` | US-201 | Phỏng đoán | `MobileApp/backend/src/routes/products.js:8-28` |
| 4 | Xem chi tiết sản phẩm (`/product/:id`): thông tin SP, ảnh gallery, chọn biến thể (Size × Màu sắc), xem giá thường/giá VIP/tồn kho, điều chỉnh số lượng, thêm vào giỏ, đọc danh sách đánh giá & điểm rating tính từ bảng `reviews` | US-202 | Có tài liệu | `BaoCao_OmniMart_CNPM.docx` mục 2.1a; `WebClient/src/pages/ProductDetail.jsx:24-155,292-305`; `MobileApp/backend/src/routes/products.js:31-100` |
| 5 | Không giới hạn số lượng mua theo tồn kho trên giao diện chi tiết sản phẩm (giả thuyết H-15) | US-202 | Phỏng đoán | `WebClient/src/pages/ProductDetail.jsx:20,95-105,294-305`; sổ tay mục D7 (H-15) |
| 6 | Customer xem danh sách sản phẩm yêu thích tại tab Yêu thích trong `/profile` (`GET /favorites`, yêu cầu đăng nhập) | US-203 | Có tài liệu | `README.md` mục Kiến trúc WebClient; `WebClient/src/pages/Profile.jsx:41,75-78,352-355`; `MobileApp/backend/src/routes/favorites.js:55-73` |
| 7 | Admin/Thủ kho xem, tìm kiếm, lọc theo `categoryId`, thêm mới, sửa, xoá sản phẩm (xoá 2 bước xác nhận trên UI; backend cascade `order_items`, `cart`, `reviews`, `product_variants`) | US-204 | Có tài liệu | `BaoCao_OmniMart_CNPM.docx` mục 1.2, 2.1b; `WebAdmin/src/pages/Products.jsx:25-111`; `MobileApp/backend/src/routes/admin.js:198-297,384-419` |
| 8 | Admin/Thủ kho quản lý biến thể sản phẩm (xem, thêm, sửa, xoá Size/Màu/Giá/Tồn kho/Ảnh) | US-204 | Có tài liệu | `BaoCao_OmniMart_CNPM.docx` mục 1.2, 2.1b; `MobileApp/backend/src/routes/admin.js:301-382` |
| 9 | Admin/Thủ kho xem danh sách danh mục (`/admin/categories`), bấm vào danh mục để lọc SP tại `/admin/products?categoryId=<id>`, thêm danh mục mới (`POST /admin/categories`) | US-205 | Có tài liệu | `BaoCao_OmniMart_CNPM.docx` mục 2.1b; `WebAdmin/src/pages/Categories.jsx:20-85,95-120`; `MobileApp/backend/src/routes/admin.js:721-739` |
| 10 | Phân quyền WebAdmin cho sản phẩm & danh mục: chỉ `admin` và `thukho` thấy menu và được gọi API `/admin/products*`, `/admin/variants/*`, `/admin/categories`; `cskh`, `shipper`, `customer`, khách chưa đăng nhập bị chặn | US-204, US-205 | Phỏng đoán | `WebAdmin/src/App.jsx:22-26`; `WebAdmin/src/components/Sidebar.jsx:27-44`; `MobileApp/backend/src/routes/admin.js:198,239,269,301,315,340,366,384,721,730` |

---

## 2. Hiến chương phiên P-C2-1 (WebClient: Trang chủ, Danh mục, Chi tiết SP, Yêu thích)

- **Mã phiên:** `P-C2-1`
- **Thời lượng dự kiến:** 45–60 phút
- **Story bao phủ:** `US-201`, `US-202`, `US-203`
- **Mục tiêu:** Khám phá hành vi duyệt trang chủ, lọc/tìm kiếm sản phẩm, duyệt cây danh mục cha–con, xem chi tiết sản phẩm/biến thể/tồn kho/đánh giá (gồm kiểm chứng giả thuyết H-15), và xem tab Yêu thích trên WebClient với các vai khách chưa đăng nhập, `customer`, `vip`, `vipexpired`.
- **Trang / URL cần mở:**
  - `http://localhost:5174/`
  - `http://localhost:5174/categories`
  - `http://localhost:5174/product/<id>` (và ID không tồn tại như `/product/999999`)
  - `http://localhost:5174/profile` (tab Yêu thích)
- **Tài khoản seed dùng (mật khẩu `123456`):**
  - Khách chưa đăng nhập (ẩn danh / đã đăng xuất)
  - `customer@gmail.com` (`customer`)
  - `vip@gmail.com` (`customer`, VIP còn 30 ngày)
  - `vipexpired@gmail.com` (`customer`, VIP hết hạn)
- **Dữ liệu seed dùng (`seed_qa.sql`):**
  - Danh mục `[QA] Danh mục rỗng` (không có sản phẩm)
  - Sản phẩm `[QA] Tồn kho & biến thể` (biến thể S tồn 0, M tồn 1, L tồn 100, XL giá 350.000 khác giá gốc 300.000)
  - Sản phẩm `[QA] Không có giá VIP` (`price = 200.000`, `vip_price = null`)
  - Sản phẩm `[QA] Biên VIP 500.000` (`price = 600.000`, `vip_price = 500.000`)
- **Ý tưởng thử cụ thể (10 ý tưởng):**
  1. **(US-201 – Khách chưa đăng nhập)** Mở `http://localhost:5174/`, kiểm tra hiển thị danh sách sản phẩm, bấm lọc từng danh mục, nhập ô tìm kiếm `Search...` với từ khoá `[QA]`, từ khoá hoa/thường (`biên ship`), từ khoá không tồn tại (`khongtontai123`), và chuỗi chỉ có khoảng trắng.
  2. **(US-201 – Phân trang & URL)** Kiểm tra nút "Xem thêm" khi có > 20 sản phẩm; truy cập trực tiếp `http://localhost:5174/?category=Giày&search=Nike` và `/?category=KhongTonTai`.
  3. **(US-201 – Danh mục rỗng)** Mở `http://localhost:5174/categories`, chọn danh mục cha chứa `[QA] Danh mục rỗng`, bấm vào `[QA] Danh mục rỗng`, quan sát thông báo/trạng thái rỗng; bấm lại lần 2 xem có bỏ lọc danh mục con không.
  4. **(US-202 – Chi tiết SP & biến thể)** Mở `[QA] Tồn kho & biến thể`: chọn lần lượt Size `S` (tồn 0), `M` (tồn 1), `L` (tồn 100), `XL` (giá 350.000đ). Quan sát giá hiển thị và trạng thái tồn kho có thay đổi theo biến thể không.
  5. **(US-202 – Giả thuyết H-15)** Với biến thể Size `S` (tồn 0) và Size `M` (tồn 1) của `[QA] Tồn kho & biến thể`, bấm nút `+` tăng số lượng lên `2`, `5`, rồi bấm thêm vào giỏ (khi đã đăng nhập `customer@gmail.com`). Ghi rõ giao diện có chặn không.
  6. **(US-202 – Phân quyền thêm giỏ)** Khi **chưa đăng nhập**, mở chi tiết một sản phẩm và bấm thêm vào giỏ → quan sát thông báo và chuyển hướng sang `/login`.
  7. **(US-202 – Giá VIP / không có giá VIP)** Đăng nhập `vip@gmail.com` và `vipexpired@gmail.com`, mở `[QA] Biên VIP 500.000` và `[QA] Không có giá VIP` → quan sát cách hiển thị giá thường và giá VIP.
  8. **(US-202 – Ngoại lệ ID)** Truy cập `http://localhost:5174/product/999999` và `http://localhost:5174/product/abc` → quan sát màn hình báo lỗi và nút quay lại trang chủ.
  9. **(US-203 – Tab Yêu thích khi rỗng)** Đăng nhập `customer@gmail.com`, mở `http://localhost:5174/profile` → chọn tab Yêu thích (sau khi chạy `seed_qa.sql` bảng `favorites` rỗng) → quan sát giao diện khi chưa có SP yêu thích.
  10. **(US-203 – Phân quyền `/favorites`)** Khi chưa đăng nhập, truy cập `http://localhost:5174/profile` và thử gọi `GET http://localhost:3000/favorites` không kèm token → quan sát mã HTTP và phản hồi.
- **Điều cần ghi lại:** URL, tài khoản dùng, giá trị nhập, phản hồi/thông báo/số tiền/tồn kho thực tế, mọi điểm nghi vấn (nhất là H-15 và biến thể XL giá 350.000đ), chụp ảnh `P-C2-1_01.png`, `P-C2-1_02.png`… lưu vào `HoSo_N07/bang_chung/`.

---

## 3. Hiến chương phiên P-C2-2 (WebAdmin: Quản lý sản phẩm, biến thể, danh mục & phân quyền)

- **Mã phiên:** `P-C2-2`
- **Thời lượng dự kiến:** 45–60 phút
- **Story bao phủ:** `US-204`, `US-205`
- **Mục tiêu:** Khám phá các thao tác quản trị sản phẩm, biến thể, danh mục trên WebAdmin với vai `admin`, `thukho`, kiểm tra dữ liệu biên/sai định dạng (tiền tố `TEST_`), và kiểm tra phân quyền với `cskh`, `shipper`, `customer`.
- **Trang / URL cần mở:**
  - `http://localhost:5173/login`
  - `http://localhost:5173/admin/products`
  - `http://localhost:5173/admin/categories`
- **Tài khoản seed dùng (mật khẩu `123456`):**
  - `dang@gmail.com` (`admin`)
  - `thukho@gmail.com` (`thukho`)
  - `cskh@gmail.com` (`cskh`)
  - `shipper@gmail.com` (`shipper`)
  - `customer@gmail.com` (`customer`)
- **Dữ liệu seed dùng (`seed_qa.sql`):**
  - Danh sách sản phẩm `[QA]` và danh mục sẵn có; dữ liệu tạo mới trong phiên đặt tên có tiền tố `TEST_` (VD `TEST_Ao_The_Thao`, `TEST_Danh_Muc`).
- **Ý tưởng thử cụ thể (10 ý tưởng):**
  1. **(US-204 – Tạo SP hợp lệ)** Đăng nhập `dang@gmail.com`, mở `/admin/products`, tạo sản phẩm mới tên `TEST_SP_01`, giá `250000`, chọn danh mục con, lưu → kiểm tra SP xuất hiện trong danh sách WebAdmin và trên WebClient (`http://localhost:5174/`).
  2. **(US-204 – Tạo SP biên/không hợp lệ)** Thử tạo sản phẩm với: tên rỗng, giá `0`, giá âm (`-10000`), giá chữ (`abc`), bỏ trống mô tả và ảnh → quan sát hệ thống có chặn hay vẫn lưu giá mặc định/giá âm.
  3. **(US-204 – Sửa SP)** Sửa sản phẩm `TEST_SP_01` (đổi tên thành `TEST_SP_01_Sua`, đổi giá `300000`, đổi danh mục) → tải lại trang kiểm tra dữ liệu có lưu đúng không.
  4. **(US-204 – Quản lý biến thể)** Mở quản lý biến thể của `TEST_SP_01_Sua`: thêm biến thể (`Size M`, `Màu Đen`, giá `300000`, tồn `10`), thử thêm biến thể tồn kho âm (`-5`) hoặc giá âm (`-100`), sửa tồn kho thành `0`, rồi xoá biến thể → quan sát phản hồi.
  5. **(US-204 – Xoá SP 2 bước)** Trên `TEST_SP_01_Sua`, bấm nút Xoá 1 lần rồi chờ > 3 giây (xem trạng thái xác nhận có tự reset không), sau đó bấm 2 lần liên tiếp để xoá hẳn → kiểm tra SP biến mất ở cả WebAdmin và WebClient.
  6. **(US-204 – Quyền Thủ kho)** Đăng xuất, đăng nhập `thukho@gmail.com` → kiểm tra Sidebar có mục `Danh mục` và `Sản phẩm`, thử tạo/sửa/xoá sản phẩm `TEST_SP_TK` và thêm biến thể.
  7. **(US-205 – Xem & lọc từ Danh mục)** Mở `/admin/categories`, bấm vào một thẻ danh mục bất kỳ → kiểm tra có điều hướng sang `/admin/products?categoryId=<id>` và lọc đúng danh sách sản phẩm không.
  8. **(US-205 – Thêm danh mục)** Tại `/admin/categories`, bấm "Thêm danh mục": thử để trống tên, nhập URL icon sai định dạng (`khongphaiurl`), rồi tạo danh mục hợp lệ tên `TEST_DM_01` → kiểm tra danh mục mới có hiện trên danh sách WebAdmin và WebClient `/categories` không (lưu ý `parent_id` bị `null` hay không).
  9. **(US-204, US-205 – Phân quyền vai nội bộ sai quyền)** Đăng nhập `cskh@gmail.com` và `shipper@gmail.com`: kiểm tra Sidebar không có `Sản phẩm`/`Danh mục`; gõ trực tiếp URL `http://localhost:5173/admin/products` và `http://localhost:5173/admin/categories` trên thanh địa chỉ → quan sát UI có chặn hay vẫn mở trang nhưng API trả 403.
  10. **(US-204, US-205 – Phân quyền `customer`)** Thử đăng nhập `customer@gmail.com` vào `http://localhost:5173/login` và gọi thử API `GET http://localhost:3000/admin/products` bằng token của `customer` → quan sát phản hồi.
- **Điều cần ghi lại:** Mọi thông báo alert/toast, mã HTTP khi API lỗi (400/403/500), hành vi khi `cskh`/`shipper` gõ thẳng URL `/admin/products` hoặc `/admin/categories`, chụp ảnh `P-C2-2_01.png`… lưu vào `HoSo_N07/bang_chung/`.

---

## 4. Tự kiểm & Câu hỏi cần chốt

### Bảng tự kiểm (theo mục B2a sổ tay)
| Tiêu chí | Đạt / Chưa | Ghi chú |
|---|---|---|
| Đọc đủ README, CNPM, route backend, trang web, `seed_qa.sql`, D7 | Đạt | Đã trích nguồn cụ thể cho từng mục |
| Loại trừ Mobile App và chức năng mục 9.3 | Đạt | Đã bỏ `/favorites/toggle`, sửa/xoá danh mục, seller/shop |
| 2 phiên khám phá phủ hết mọi Story của cụm C2 (`US-201`..`US-205`) | Đạt | `P-C2-1`: US-201, 202, 203 · `P-C2-2`: US-204, 205 |
| Mỗi phiên 45–60 phút, có 8–12 ý tưởng thử cụ thể | Đạt | Mỗi phiên có 10 ý tưởng |
| Đã tạo sẵn 2 tệp ghi chép trống `B2a_ghi_chep_P-C2-1.md`, `B2a_ghi_chep_P-C2-2.md` | Đạt | `trang_thai: NHAP` |

### Nguồn đã đọc
- `OmniMart_BTL-main/README.md`
- `OmniMart_BTL-main/BaoCao_OmniMart_CNPM.docx` (mục 1.2, 2.1a, 2.1b)
- `OmniMart_BTL-main/MobileApp/backend/supabase/seed_qa.sql`
- `OmniMart_BTL-main/MobileApp/backend/src/routes/home.js`, `products.js`, `favorites.js`, `admin.js`
- `OmniMart_BTL-main/WebClient/src/App.jsx`, `pages/StoreHome.jsx`, `pages/Categories.jsx`, `pages/ProductDetail.jsx`, `pages/Profile.jsx`
- `OmniMart_BTL-main/WebAdmin/src/App.jsx`, `components/Sidebar.jsx`, `pages/Products.jsx`, `pages/Categories.jsx`

### Câu hỏi cần chốt
1. Trên WebClient, `StoreHome.jsx` và `Categories.jsx` chỉ gọi `GET /home` rồi lọc ở client, không gọi `GET /products` (`category_id`, `search`, `sort`). Nhóm có cần tạo yêu cầu/ca kiểm thử API cho `GET /products` ở B2b không, hay chỉ kiểm qua `GET /home`?
2. Trên WebAdmin (`App.jsx:61-83`), `ProtectedLayout` cho phép cả `cskh` và `shipper` vào mọi route `/admin/*` (chỉ ẩn menu ở `Sidebar.jsx`), còn backend mới chặn 403. Cần quan sát trong `P-C2-2` để ghi nhận thành YC phân quyền hay nghi vấn NV.
