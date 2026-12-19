---
buoc: B2b
cum: C2
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Đặng Hải Đăng
---

# B2b – Yêu cầu, Luật nghiệp vụ, Nghi vấn & Phiên khám phá – Cụm C2

## 1. Yêu cầu (Work type: Yêu cầu)

### [YC-201] Khách xem trang chủ, lọc danh mục và tìm kiếm sản phẩm theo tên
- **Loại YC:** Chức năng · **Mức tin cậy:** Có tài liệu · **Ưu tiên kiểm thử:** Cao
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Description:**
  - **Phát biểu:** Là khách (kể cả chưa đăng nhập), khi mở trang chủ (`http://localhost:5174/`), hệ thống hiển thị danh mục cha (`All`, `Giày`, `Quần áo`, `Phụ kiện`), tối đa 20 sản phẩm ban đầu kèm nút `Xem thêm sản phẩm`, và cho phép lọc theo danh mục hoặc tìm kiếm theo tên không phân biệt hoa thường.
  - **Luật nghiệp vụ kèm theo:** `LN-201` (lọc theo danh mục cha bao gồm cả sản phẩm thuộc danh mục con; mặc định tải 20 sản phẩm mỗi trang và reset về 20 khi đổi bộ lọc).
  - **Cách nhóm biết:** `BaoCao_OmniMart_CNPM.docx` mục 2.1a; `WebClient/src/pages/StoreHome.jsx:20-73`; `MobileApp/backend/src/routes/home.js:7-43`; Quan sát `P-C2-1` dòng 1 (`P-C2-1_01.png`).
  - **Điểm còn nghi vấn:** `NV-201` (tìm kiếm không có kết quả hiển thị lưới trắng, thiếu thông báo trạng thái rỗng).

### [YC-202] Khách duyệt cây danh mục cha–con và lọc sản phẩm theo danh mục
- **Loại YC:** Chức năng · **Mức tin cậy:** Có tài liệu · **Ưu tiên kiểm thử:** Trung bình
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Description:**
  - **Phát biểu:** Là khách (kể cả chưa đăng nhập), khi mở `/categories`, hệ thống cho phép chọn danh mục cha, bật/tắt lọc theo danh mục con; nếu danh mục con không có sản phẩm thì hiển thị `0 sản phẩm` kèm thông báo `"Hiện chưa có sản phẩm nào thuộc mục này"`.
  - **Luật nghiệp vụ kèm theo:** Bấm lần 1 vào chip danh mục con để lọc (`Đang chọn ✓`), bấm lần 2 để bỏ lọc và quay về tất cả sản phẩm thuộc danh mục cha.
  - **Cách nhóm biết:** `BaoCao_OmniMart_CNPM.docx` mục 2.1a; `WebClient/src/pages/Categories.jsx:55-81`; Quan sát `P-C2-1` dòng 3 (`P-C2-1_03.png`).
  - **Điểm còn nghi vấn:** Không.

### [YC-203] Khách chưa đăng nhập được phép truy cập công khai trang chủ, danh mục và chi tiết sản phẩm
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Trung bình
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Description:**
  - **Phát biểu:** Là khách chưa đăng nhập, hệ thống cho phép xem công khai `/`, `/categories`, `/product/:id` qua `GET /home`, `GET /products/:id` mà không yêu cầu JWT token; tuy nhiên khi bấm mua trên `/product/:id`, hệ thống chặn bằng alert `"Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!"` và chuyển sang `/login`.
  - **Luật nghiệp vụ kèm theo:** Endpoint `GET /home`, `GET /products`, `GET /products/:id` không gắn `authMiddleware`; nút mua kiểm tra `user` trước khi thêm vào giỏ.
  - **Cách nhóm biết:** `MobileApp/backend/src/routes/home.js:7`, `products.js:8,31`; `WebClient/src/pages/ProductDetail.jsx:58-63`; Quan sát `P-C2-1` dòng 1, 3, 4.
  - **Điểm còn nghi vấn:** Không.

### [YC-204] Khách xem chi tiết sản phẩm, chọn biến thể Size/Màu và xử lý ID không tồn tại
- **Loại YC:** Chức năng · **Mức tin cậy:** Có tài liệu · **Ưu tiên kiểm thử:** Cao
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Description:**
  - **Phát biểu:** Là khách, khi mở `/product/:id`, hệ thống hiển thị tên, ảnh gallery, giá thường, giá VIP (nếu có), lựa chọn Size/Màu của biến thể và danh sách đánh giá; khi `id` không tồn tại (`/product/999999`), hệ thống trả 404 và hiển thị `"Không thể tải thông tin sản phẩm. Vui lòng thử lại sau."` kèm nút `"Quay lại trang chủ"`.
  - **Luật nghiệp vụ kèm theo:** Giá bán hiển thị cập nhật theo biến thể được chọn (VD biến thể XL giá `350,000₫` khác giá gốc `300,000₫`).
  - **Cách nhóm biết:** Phần xem thông tin, chọn biến thể, giá bán và đánh giá theo `BaoCao_OmniMart_CNPM.docx` mục 2.1a (`WebClient/src/pages/ProductDetail.jsx:24-155`, `MobileApp/backend/src/routes/products.js:31-100`); riêng hành vi xử lý ID không tồn tại (`404` và thông báo `"Không thể tải thông tin sản phẩm. Vui lòng thử lại sau."`) suy ra từ Quan sát `P-C2-1` dòng 7 (`P-C2-1_06.png`) và `products.js:63-65`.
  - **Điểm còn nghi vấn:** `NV-202` (không hiển thị tồn kho và không chặn số lượng mua vượt tồn kho – H-15).

### [YC-205] Chi tiết sản phẩm phải giới hạn số lượng mua theo tồn kho biến thể
- **Loại YC:** Luật nghiệp vụ · **Mức tin cậy:** Phỏng đoán · **Ưu tiên kiểm thử:** Cao
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Description:**
  - **Phát biểu:** Là khách hàng, khi chọn biến thể có tồn kho bằng 0 (Size `S`) hoặc nhỏ hơn số lượng cần mua (Size `M`, tồn 1), hệ thống cần hiển thị tồn kho và ngăn tăng số lượng vượt quá tồn kho khi thêm vào giỏ.
  - **Luật nghiệp vụ kèm theo:** `LN-202` (tồn kho biến thể `stock >= 0` theo schema; hiện tại quan sát `P-C2-1` dòng 5 cho thấy giao diện cho phép tăng số lượng lên 3 và thêm vào giỏ ngay cả khi `stock = 0`).
  - **Cách nhóm biết:** `BaoCao_OmniMart_CNPM.docx` mục 1.2 (quản lý biến thể Size × Màu × Giá × Tồn kho); `WebClient/src/pages/ProductDetail.jsx:20,95-105,294-305`; sổ tay D7 (H-15); Quan sát `P-C2-1` dòng 4, 5 (`P-C2-1_04.png`).
  - **Điểm còn nghi vấn:** `NV-202` (chưa có tài liệu quy định rõ thông báo/hành vi chặn tồn kho trên giao diện WebClient — mức tin cậy Phỏng đoán).

### [YC-206] Customer xem danh sách sản phẩm yêu thích tại trang Hồ sơ
- **Loại YC:** Chức năng · **Mức tin cậy:** Có tài liệu · **Ưu tiên kiểm thử:** Trung bình
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Description:**
  - **Phát biểu:** Là `customer` đã đăng nhập, khi mở `/profile` và chọn tab `Danh sách yêu thích`, hệ thống gọi `GET /favorites` và hiển thị danh sách sản phẩm yêu thích; nếu danh sách rỗng thì hiển thị thông báo `"Chưa có sản phẩm yêu thích"`.
  - **Luật nghiệp vụ kèm theo:** Chỉ trả về danh sách yêu thích của chính `req.user.id` đang đăng nhập.
  - **Cách nhóm biết:** `README.md` mục Kiến trúc WebClient; `WebClient/src/pages/Profile.jsx:41,75-78,352-355`; `MobileApp/backend/src/routes/favorites.js:55-73`; Quan sát `P-C2-1` dòng 8 (`P-C2-1_07.png`).
  - **Điểm còn nghi vấn:** Không (chức năng thêm/bỏ yêu thích `/favorites/toggle` nằm ngoài phạm vi Web theo `cau_hinh_nhom.md` mục 9.3).

### [YC-207] Chặn truy cập danh sách yêu thích khi chưa đăng nhập
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Trung bình
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Description:**
  - **Phát biểu:** Là khách chưa đăng nhập, khi gọi `GET /favorites` không kèm JWT token hợp lệ, hệ thống từ chối truy cập và trả HTTP `401`.
  - **Luật nghiệp vụ kèm theo:** `GET /favorites` bắt buộc qua `authMiddleware()`.
  - **Cách nhóm biết:** `MobileApp/backend/src/routes/favorites.js:55`; Quan sát `P-C2-1` dòng 9.
  - **Điểm còn nghi vấn:** Không.

### [YC-208] Admin và Thủ kho xem, thêm, sửa, xoá sản phẩm và quản lý biến thể trên WebAdmin
- **Loại YC:** Chức năng · **Mức tin cậy:** Có tài liệu · **Ưu tiên kiểm thử:** Cao
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Description:**
  - **Phát biểu:** Là `admin` hoặc `thukho`, khi mở `/admin/products`, hệ thống cho phép xem danh sách sản phẩm, lọc theo `categoryId`, tạo mới sản phẩm (`POST /admin/products`), cập nhật (`PUT /admin/products/:id`), quản lý biến thể (`/admin/products/:id/variants`, `/admin/variants/:id`), và xoá sản phẩm với xác nhận 2 bước (`"Gỡ bỏ"` → `"Xác nhận xóa?"`, cascade `order_items`, `cart`, `reviews`, `product_variants`).
  - **Luật nghiệp vụ kèm theo:** `LN-203` (xoá 2 bước tự hoàn lại trạng thái `"Gỡ bỏ"` sau 3 giây nếu không xác nhận; giá sản phẩm không được âm).
  - **Cách nhóm biết:** `BaoCao_OmniMart_CNPM.docx` mục 1.2, 2.1b; `WebAdmin/src/pages/Products.jsx:25-111`; `MobileApp/backend/src/routes/admin.js:198-419`; Quan sát `P-C2-2` dòng 1, 2, 3, 6 (`P-C2-2_01.png`, `P-C2-2_04.png`).
  - **Điểm còn nghi vấn:** `NV-203` (nhập giá âm `-10000` không được chặn ở client và backend trả HTTP 500 thay vì 400); `NV-206` (xoá sản phẩm xoá luôn `order_items` của đơn cũ ở `admin.js:398`, ảnh hưởng lịch sử đơn cụm C5).

### [YC-209] Admin và Thủ kho xem danh sách, lọc sản phẩm theo danh mục và thêm danh mục mới
- **Loại YC:** Chức năng · **Mức tin cậy:** Có tài liệu · **Ưu tiên kiểm thử:** Trung bình
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Description:**
  - **Phát biểu:** Là `admin` hoặc `thukho`, khi mở `/admin/categories`, hệ thống hiển thị danh sách danh mục; bấm vào thẻ danh mục sẽ điều hướng sang `/admin/products?categoryId=<id>` để lọc sản phẩm; modal `"Thêm danh mục mới"` cho phép tạo danh mục bằng Tên (bắt buộc), Link Icon và Mô tả (`POST /admin/categories`).
  - **Luật nghiệp vụ kèm theo:** Trên WebAdmin chỉ có xem và thêm mới danh mục (không có chức năng sửa/xoá danh mục theo `cau_hinh_nhom.md` mục 9.3).
  - **Cách nhóm biết:** `BaoCao_OmniMart_CNPM.docx` mục 2.1b; `WebAdmin/src/pages/Categories.jsx:20-120`; `MobileApp/backend/src/routes/admin.js:721-739`; Quan sát `P-C2-2` dòng 4, 5 (`P-C2-2_02.png`, `P-C2-2_03.png`).
  - **Điểm còn nghi vấn:** `NV-204` (CNPM ghi CRUD cây danh mục cha/con nhưng WebAdmin thiếu chọn `parent_id`, sửa và xoá).

### [YC-210] Phân quyền quản trị sản phẩm và danh mục theo vai trò trên WebAdmin và API
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Cao
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Description:**
  - **Phát biểu:** Chỉ vai `admin` và `thukho` mới thấy menu `Sản phẩm`, `Danh mục` trên Sidebar và được phép gọi API `/admin/products*`, `/admin/variants/*`, `/admin/categories`; vai `cskh`, `shipper`, `customer` bị từ chối với HTTP `403` ở backend và `customer` bị chặn khỏi WebAdmin (`/login`).
  - **Luật nghiệp vụ kèm theo:** `authMiddleware(["admin", "seller", "thukho"])` cho GET/POST/PUT sản phẩm & biến thể; `authMiddleware(["admin", "thukho"])` cho DELETE sản phẩm và POST danh mục.
  - **Cách nhóm biết:** `WebAdmin/src/App.jsx:22-26`; `WebAdmin/src/components/Sidebar.jsx:27-44`; `MobileApp/backend/src/routes/admin.js:198-419,721-739`; Quan sát `P-C2-2` dòng 6, 7, 8, 9 (`thukho`, `cskh`, `customer`, `shipper`; ảnh `P-C2-2_04.png`, `P-C2-2_05.png`, `P-C2-2_06.png`).
  - **Điểm còn nghi vấn:** `NV-205` (vai `cskh`/`shipper` gõ thẳng URL `/admin/products` hoặc `/admin/categories` không bị chuyển hướng trên UI mà vẫn thấy khung trang rỗng kèm lỗi console 403); `NV-207` (`customer` đăng nhập WebAdmin bị tải lại `/login` không có thông báo lỗi).

### [YC-211] Thời gian phản hồi API trang chủ GET /home ≤ 2000 ms trên môi trường local
- **Loại YC:** Phi chức năng · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Trung bình
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Description:**
  - **Phát biểu:** Là khách (kể cả chưa đăng nhập), khi mở trang chủ WebClient (`http://localhost:5174/`) gọi API chính của cụm C2 (`GET http://localhost:3000/home`), thời gian phản hồi của API phải `≤ 2000 ms` trên môi trường local với dữ liệu chuẩn `seed_qa.sql`.
  - **Luật nghiệp vụ kèm theo:** Ngưỡng đo cụ thể `≤ 2000 ms` (do nhóm thống nhất bổ sung để đạt tiêu chí cổng D9 mục 2); cách đo: quan sát cột `Time` của request `GET /home` trong Chrome DevTools (tab Network) hoặc chạy lệnh PowerShell `(Measure-Command { Invoke-RestMethod "http://localhost:3000/home" }).TotalMilliseconds` trên môi trường local (lấy trung bình 3 lần đo liên tiếp).
  - **Cách nhóm biết:** Căn cứ `BaoCao_OmniMart_CNPM.docx` mục 2.2 (Yêu cầu phi chức năng – tiêu chí Hiệu năng / Tốc độ phản hồi); `MobileApp/backend/src/routes/home.js:7-43`; ngưỡng `≤ 2000 ms` do nhóm thống nhất bổ sung cho cổng D9 mục 2.
  - **Điểm còn nghi vấn:** Không (chỉ áp dụng cho tốc độ phản hồi đơn người dùng trên môi trường local, không kiểm hiệu năng tải lớn theo `DOC-03` mục 3).

---

## 2. Luật nghiệp vụ (Work type: Luật nghiệp vụ)

### [LN-201] Quy tắc lọc danh mục cha–con và phân trang trên trang chủ
- **Số lần thử lại:** 1 · **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Luật:** Khi lọc theo danh mục cha trên trang chủ (`StoreHome.jsx:55-71`) hoặc `/categories` (`Categories.jsx:64-81`), kết quả gồm cả sản phẩm thuộc danh mục cha và tất cả danh mục con của nó; danh sách hiển thị mặc định 20 sản phẩm đầu tiên.
  - **Phép thử đã làm:** Mở `/` (thấy 20 SP + nút `Xem thêm sản phẩm`), tìm `[QA]` (ra 8 SP), vào `/categories` chọn `Phụ kiện` (5 SP) → chọn `[QA] Danh mục rỗng` (0 SP) → bấm lại quay về 5 SP (`P-C2-1` dòng 1, 3).
  - **YC liên quan:** `YC-201`, `YC-202`.

### [LN-202] Biến thể sản phẩm có giá riêng và tồn kho không âm
- **Số lần thử lại:** 1 · **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Luật:** Mỗi biến thể trong `product_variants` có `price` (có thể khác giá gốc SP) và `stock >= 0` (ràng buộc `CHECK` trong schema). Tuy nhiên trên WebClient, `ProductDetail.jsx` hiện không hiển thị `stock` và không giới hạn `quantity <= stock` khi thêm vào giỏ.
  - **Phép thử đã làm:** Trên `[QA] Tồn kho & biến thể` (`/product/25`), thử 1 lượt với hai biến thể Size `S` (`stock = 0`) và Size `M` (`stock = 1`), đều tăng được `quantity = 3` và thêm thành công vào giỏ (`P-C2-1` dòng 4, 5).
  - **YC liên quan:** `YC-204`, `YC-205`.

### [LN-203] Xoá sản phẩm 2 bước trên WebAdmin và ràng buộc giá không âm
- **Số lần thử lại:** 1 · **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Luật:** Xoá sản phẩm trên `/admin/products` yêu cầu bấm 2 lần trong vòng 3 giây (`"Gỡ bỏ"` → `"Xác nhận xóa?"`) và thực hiện xoá cascade ở backend (`order_items`, `cart`, `reviews`, `product_variants`, `products`). Tạo sản phẩm với giá âm (`-10000`) bị từ chối bởi ràng buộc CSDL `check (price >= 0)` (`MobileApp/backend/supabase/migrations/20261215000000_init_schema.sql:145`) và backend trả HTTP 500.
  - **Phép thử đã làm:** Tạo `TEST_SP_01` (`250000`) thành công, thử tạo `TEST_SP_NEG` (`-10000`) bị từ chối với HTTP 500, xoá `TEST_SP_01` bằng 2 lần bấm (`P-C2-2` dòng 1, 2, 3).
  - **YC liên quan:** `YC-208`.

---

## 3. Nghi vấn (Work type: Nghi vấn)

### [NV-201] Tìm kiếm không có kết quả trên trang chủ thiếu thông báo rỗng
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Điểm chưa rõ:** Khi nhập từ khoá không tồn tại (`khongtontai123`) trên `/`, lưới sản phẩm trắng trơn không có thông báo `"Không tìm thấy sản phẩm"`.
  - **Vì sao:** `StoreHome.jsx` không dựng khối empty-state khi `filteredProducts.length === 0`.
  - **Cách xử lý:** Ghi nhận là điểm cải thiện UI/UX; hỏi nhóm có coi là lỗi mức Thấp hay Đề xuất cải tiến ở B11.
  - **Ảnh hưởng:** Trải nghiệm người dùng khi tìm kiếm (`YC-201`).
  - **YC liên quan:** `YC-201`.

### [NV-202] Chi tiết sản phẩm không hiển thị tồn kho và không chặn thêm quá tồn kho (H-15)
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Điểm chưa rõ:** Giao diện `/product/:id` không hiển thị số lượng tồn kho biến thể và cho phép thêm vào giỏ số lượng 3 với cả biến thể `stock = 0` và `stock = 1`.
  - **Vì sao:** `ProductDetail.jsx:20,95-105,294-305` không đọc trường `selectedVariant.stock` để hiển thị hay giới hạn nút `+`. Ngoài ra biến thể `XL` giá `350,000₫` vẫn hiển thị `vip_price = 270,000₫` lấy từ sản phẩm cha.
  - **Cách xử lý:** Giữ `YC-205` ở mức tin cậy `Phỏng đoán` cho đến khi chốt với nhóm/giảng viên có xem đây là Bug nghiệp vụ ở B11 không.
  - **Ảnh hưởng:** Người dùng có thể đặt mua sản phẩm hết hàng (`YC-204`, `YC-205`).
  - **YC liên quan:** `YC-204`, `YC-205`.

### [NV-203] Tạo sản phẩm với giá âm trả HTTP 500 thay vì 400 kèm thông báo hợp lệ
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Điểm chưa rõ:** Khi nhập `price = -10000` tại `/admin/products`, UI không chặn và backend `POST /admin/products` trả HTTP `500` (`"Không thể thêm sản phẩm"`).
  - **Vì sao:** `admin.js:198-236` không validate `price > 0` trước khi insert vào Supabase.
  - **Cách xử lý:** Tạo ca kiểm thử giá biên âm/0 ở B6; xác nhận mức Severity ở B11.
  - **Ảnh hưởng:** Xử lý đầu vào không hợp lệ trên WebAdmin (`YC-208`).
  - **YC liên quan:** `YC-208`.

### [NV-204] Quản lý danh mục trên WebAdmin thiếu cây cha–con, sửa và xoá so với CNPM
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Điểm chưa rõ:** Báo cáo CNPM mục 2.1b ghi "CRUD danh mục theo cấu trúc cây cha/con", nhưng WebAdmin `/admin/categories` chỉ có xem và thêm danh mục (không có ô chọn `parent_id`, không có nút Sửa/Xoá).
  - **Vì sao:** Phạm vi web hiện tại không cài đặt sửa/xoá danh mục (đã loại trừ khỏi Story theo `cau_hinh_nhom.md` mục 9.3).
  - **Cách xử lý:** Không viết TC sửa/xoá danh mục; ghi rõ trong báo cáo tổng kết phạm vi chênh lệch với CNPM.
  - **Ảnh hưởng:** `YC-209`.
  - **YC liên quan:** `YC-209`.

### [NV-205] Vai `cskh`/`shipper` gõ thẳng URL `/admin/products`, `/admin/categories` không bị chuyển hướng trên UI
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Điểm chưa rõ:** Khi đăng nhập `cskh@gmail.com` và gõ trực tiếp URL `/admin/products` hoặc `/admin/categories`, giao diện vẫn mở khung trang kèm nút thêm mới và hiện danh sách rỗng trong khi API trả HTTP `403`.
  - **Vì sao:** `WebAdmin/src/App.jsx:23-26` chỉ kiểm tra `allowedRoles = ['admin', 'cskh', 'shipper', 'thukho']` chung cho mọi route, không phân quyền theo từng route.
  - **Cách xử lý:** Kiểm thử cả giao diện lẫn mã HTTP 403 ở B6; thảo luận với Test Lead xem hành vi UI không redirect có báo Bug UI/Bảo mật ở B11 không.
  - **Ảnh hưởng:** Phân quyền giao diện WebAdmin (`YC-210`).
  - **YC liên quan:** `YC-210`.

### [NV-206] Xoá sản phẩm xoá luôn `order_items` của các đơn hàng cũ
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Điểm chưa rõ:** Khi `admin`/`thukho` xoá sản phẩm (`DELETE /admin/products/:id`), backend chạy `supabase.from("order_items").delete().in("variant_id", variantIds)` (`admin.js:398`), khiến các đơn hàng đã đặt trước đó bị mất dòng sản phẩm.
  - **Vì sao:** Mã nguồn ghi chú đây là cách xoá cưỡng bức cho môi trường dev/test thay vì xoá mềm (soft delete) hoặc chặn xoá khi đã có đơn.
  - **Cách xử lý:** Phối hợp cụm C5 (Vòng đời đơn hàng) lưu ý rủi ro mất dữ liệu lịch sử đơn; cân nhắc đưa vào ca kiểm thử ngoại lệ hoặc báo cáo tổng kết.
  - **Ảnh hưởng:** Toàn vẹn dữ liệu đơn hàng giữa C2 và C5 (`YC-208`).
  - **YC liên quan:** `YC-208`.

### [NV-207] `customer` đăng nhập WebAdmin bị tải lại `/login` không có thông báo lỗi
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Điểm chưa rõ:** Khi `customer@gmail.com` đăng nhập tại `http://localhost:5173/login`, trang tải lại về `/login`, xoá trắng ô nhập và không hiển thị bất kỳ thông báo từ chối quyền nào (`P-C2-2` dòng 8, `P-C2-2_06.png`).
  - **Vì sao:** `ProtectedLayout` (`WebAdmin/src/App.jsx:23-26`) chuyển hướng thẳng về `/login` khi `!allowedRoles.includes(user.role)` mà không kèm thông báo.
  - **Cách xử lý:** Phối hợp cụm C1 (Tài khoản & phân quyền) ghi nhận ở B6/B11.
  - **Ảnh hưởng:** Trải nghiệm thông báo lỗi phân quyền trên WebAdmin (`YC-210`).
  - **YC liên quan:** `YC-210`.

---

## 4. Phiên khám phá (Work type: Phiên khám phá)

### [P-C2-1] Khám phá WebClient – Trang chủ, Danh mục, Chi tiết SP, Yêu thích
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân
- **Ngày:** `2026-12-19` · **Thời lượng phút:** `4`
- **Description:**
  - **Hiến chương:** `HoSo_N07/nhap/C2/B2a_hien_chuong.md` mục 2 (phủ `US-201`, `US-202`, `US-203`).
  - **Thời lượng thực tế:** 4 phút (16:27 – 16:29 theo dấu thời gian tệp ảnh gốc + 1 phút kiểm API `GET /favorites` lúc 16:44; chạy trên CSDL Supabase riêng `omnimart-test-quan` đã chạy `seed_qa.sql` lúc 12:08).
  - **Phát hiện chính:** Lọc/tìm kiếm `[QA]` và danh mục rỗng hoạt động đúng; tìm kiếm không có kết quả không có thông báo rỗng (`NV-201`); xác nhận H-15 giao diện không hiển thị tồn kho và không chặn thêm quá tồn kho (`NV-202`); `/product/999999` xử lý 404 đúng; tab Yêu thích rỗng hiển thị đúng; `GET /favorites` không token trả 401.
  - **YC/NV sinh ra:** `YC-201`..`YC-207`, `LN-201`, `LN-202`, `NV-201`, `NV-202`.

### [P-C2-2] Khám phá WebAdmin – Quản lý sản phẩm, biến thể, danh mục & phân quyền
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân
- **Ngày:** `2026-12-19` · **Thời lượng phút:** `4`
- **Description:**
  - **Hiến chương:** `HoSo_N07/nhap/C2/B2a_hien_chuong.md` mục 3 (phủ `US-204`, `US-205`).
  - **Thời lượng thực tế:** 4 phút (16:30 – 16:32 theo dấu thời gian tệp ảnh gốc + 1 phút kiểm API `shipper` lúc 17:10; chạy trên CSDL Supabase riêng `omnimart-test-quan`).
  - **Phát hiện chính:** Tạo và xoá 2 bước sản phẩm hoạt động đúng; giá âm `-10000` trả HTTP 500 thay vì 400 (`NV-203`); lọc SP từ thẻ danh mục hoạt động đúng; `/admin/categories` thiếu chọn cha/sửa/xoá so với CNPM (`NV-204`); `thukho` vào bình thường; `cskh` gõ thẳng URL không bị redirect mà hiện trang rỗng kèm API 403 (`NV-205`); `customer` đăng nhập WebAdmin bị tải lại `/login` không có thông báo lỗi (`NV-207`) và API trả 403; `shipper` gọi `/admin/products` và `/admin/categories` nhận HTTP 403.
  - **YC/NV sinh ra:** `YC-208`..`YC-210`, `LN-203`, `NV-203`..`NV-207`.

---

## 5. Liên kết cần tạo trên Jira
- `YC-201`..`YC-207` `relates to` `P-C2-1`
- `YC-208`..`YC-210` `relates to` `P-C2-2`
- `LN-201` `relates to` `YC-201`, `YC-202`
- `LN-202` `relates to` `YC-204`, `YC-205`
- `LN-203` `relates to` `YC-208`
- `NV-201` `relates to` `YC-201` · `NV-202` `relates to` `YC-204`, `YC-205` · `NV-203` `relates to` `YC-208` · `NV-204` `relates to` `YC-209` · `NV-205` `relates to` `YC-210` · `NV-206` `relates to` `YC-208` · `NV-207` `relates to` `YC-210`

---

## 6. Thống kê, Tự kiểm & Câu hỏi cần chốt

### Thống kê cụm C2
- **Tổng số YC:** 11 (`YC-201`..`YC-211`)
  - Theo Loại YC: `Chức năng` (6), `Bảo mật và phân quyền` (3), `Luật nghiệp vụ` (1), `Phi chức năng` (1 — `YC-211`).
  - Theo Mức tin cậy: `Có tài liệu` (6), `Suy ra từ hành vi` (4), `Phỏng đoán` (1 — `YC-205`).
  - Theo Ưu tiên kiểm thử: `Cao` (5), `Trung bình` (6).
- **LN:** 3 (`LN-201`..`LN-203`) · **NV:** 7 (`NV-201`..`NV-207`) · **Phiên khám phá:** 2 (`P-C2-1`, `P-C2-2`).

### Tự kiểm
| Tiêu chí | Đạt / Chưa | Ghi chú |
|---|---|---|
| Mọi mã đúng dải C2 (`201`..), Summary có `[mã]` | Đạt | `YC-201`..`YC-211`, `LN-201`..`LN-203`, `NV-201`..`NV-207` |
| Giá trị chọn đúng D6, mức tin cậy đúng `cau_hinh_nhom.md` mục 4 | Đạt | `YC-205` giữ `Phỏng đoán` |
| Mỗi Story (`US-201`..`US-205`) đều có YC `Bảo mật và phân quyền` | Đạt | `YC-203` (US-201, 202), `YC-207` (US-203), `YC-210` (US-204, 205) |
| Không có nội dung Mobile App hay mục 9.3 | Đạt | Đã loại trừ `/favorites/toggle`, sửa/xoá danh mục |

### Câu hỏi cần chốt
1. Cụm C2 chưa có căn cứ chọn ngưỡng cho YC `Phi chức năng` (VD thời gian tải trang `/home` hay `/products`); nhờ nhóm chốt ở B2d có cần bổ sung ngưỡng chung không.
2. `YC-205` (H-15 – không chặn số lượng vượt tồn kho) đang ở mức `Phỏng đoán`; cần nhóm thống nhất có nâng mức sau khi đối chiếu kỳ vọng nghiệp vụ trước khi lập Bug ở B11 không.

---

## 7. Lịch sử sửa
- **2026-12-19 (lần 1):** Sửa theo góp ý rà soát của Đặng Hải Đăng (`B2b_yeu_cau_ra_soat.md`): (1) cập nhật giờ và `Thời lượng phút` thực tế cho `P-C2-1`, `P-C2-2`; (2) bổ sung kiểm chứng thực tế HTTP 403 bằng `shipper@gmail.com` cho `YC-210`; (3) sửa `Số lần thử lại` của `LN-202` thành 1; (4) thêm `NV-206`, `NV-207`, nguồn `init_schema.sql:145` cho `LN-203`, làm rõ nguồn phần 404 trong `YC-204`.
- **2026-12-19 (lần 2):** Sửa theo góp ý lần rà 2 của Đặng Hải Đăng: (1) căn cứ trực tiếp dấu thời gian tạo tệp ảnh chụp gốc (`16:27:15` → `16:29:10` cho `P-C2-1`, `16:30:27` → `16:32:28` cho `P-C2-2`), ghi rõ nguồn giờ và cập nhật `P-C2-1` = 4 phút, `P-C2-2` = 4 phút; (2) ghi rõ Môi trường dùng CSDL Supabase riêng của Quân (`omnimart-test-quan`), đã chạy `seed_qa.sql` lúc 12:08 ngày 2026-12-19 (7/7 dòng khớp `mong_doi`).
- **2026-12-19 (lần 3):** Sửa theo góp ý lần rà 3 của Đặng Hải Đăng: (1) sửa giờ các dòng trong `B2a_ghi_chep_P-C2-2.md` khớp chính xác dấu thời gian ảnh gốc (`16:30:27` → `16:32:28`, không còn dòng `16:33`); (2) lưu ảnh bằng chứng danh sách tệp kèm cột `CreationTime`/`LastWriteTime` vào `HoSo_N07/bang_chung/P-C2_dau_thoi_gian_anh_goc.png` và giải thích `_01`/`_02` cùng giây `16:27:15`.
- **2026-12-19 (lần 4):** Bổ sung `YC-211` (Loại YC: `Phi chức năng`, ngưỡng `GET /home ≤ 2000 ms` trên môi trường local, căn cứ `BaoCao_OmniMart_CNPM.docx` mục 2.2) để đáp ứng tiêu chí cổng rà soát cuối D9 mục 2; cập nhật thống kê (`11 YC`) và đặt `trang_thai: DAT` chờ J-PUSH.
