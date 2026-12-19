---
buoc: B5
cum: C2
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Hà Doãn Quân (tự rà theo quyết định nhóm)
---

# B5 – Phân tích đầu vào, Bảng quyết định & Chuyển trạng thái – Cụm C2

> Đã đối chiếu với `DOC-03` (B3, `DA_DAY_JIRA`, duyệt ngày 19/12/2026). Mục "Ca tương ứng" đã điền khớp 100% với `B6_ca_kiem_thu.md`.

## 1. Phân tích đầu vào (Work type: Phân tích đầu vào)

### [PT-201] Từ khoá tìm kiếm và bộ lọc danh mục trên WebClient
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Liên kết:** `PT-201 relates to YC-201, YC-202`
- **Description:**
  - **Điều kiện:** Ô tìm kiếm `Search...` trên `/` và bộ lọc danh mục cha/con trên `/categories`.
  - **Miền hợp lệ:** Chuỗi ký tự UTF-8 (không phân biệt hoa thường), hoặc danh mục cha/con tồn tại trong bảng `categories`.
  - **Lớp hợp lệ:**
    - `EP1`: Từ khoá khớp một phần tên SP (VD `[QA]`, `biên ship`)
    - `EP2`: Danh mục cha/con có sản phẩm (`Phụ kiện`)
    - `EP3`: Danh mục con không có sản phẩm (`[QA] Danh mục rỗng`)
  - **Lớp không hợp lệ / ngoại lệ:**
    - `EP4`: Từ khoá không khớp sản phẩm nào (`khongtontai123`)
  - **Giá trị biên:** Danh mục có `0` sản phẩm (`[QA] Danh mục rỗng`), danh mục có `> 0` sản phẩm (`Phụ kiện`: 5 SP).
  - **Giá trị đại diện:** `[QA]`, `khongtontai123`, `[QA] Danh mục rỗng`.
  - **Ca tương ứng:** `TC-201`, `TC-202`, `TC-203`.

### [PT-202] Số lượng mua theo tồn kho biến thể trên `/product/:id` (H-15)
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Liên kết:** `PT-202 relates to YC-204, YC-205`
- **Description:**
  - **Điều kiện:** Số lượng `quantity` người dùng chọn khi thêm biến thể `[QA] Tồn kho & biến thể` vào giỏ hàng; ràng buộc `stock >= 0` (`init_schema.sql`), bước nhảy `1`.
  - **Miền hợp lệ:** Số nguyên `1 <= quantity <= stock` (khi `stock >= 1`).
  - **Lớp hợp lệ:**
    - `EP1`: Biến thể còn đủ tồn kho (`Size L`, `stock = 100`, chọn `quantity = 1`)
  - **Lớp không hợp lệ:**
    - `EP2`: Biến thể hết hàng (`Size S`, `stock = 0`, chọn `quantity >= 1`)
    - `EP3`: Số lượng vượt tồn kho (`Size M`, `stock = 1`, chọn `quantity = 3 > 1`)
  - **Giá trị biên:**
    - Biên tồn kho `0`: `stock = 0` (`Size S`), `stock = 1` (`Size M`), `stock = 100` (`Size L`).
    - Biên số lượng với `stock = 1`: dưới/tại `1`, trên `2` hoặc `3`.
  - **Giá trị đại diện:** `Size S` (`stock = 0`, `qty = 1`), `Size M` (`stock = 1`, `qty = 3`), `Size XL` (`price = 350000`, `stock = 100`).
  - **Ca tương ứng:** `TC-204`, `TC-207`, `TC-208`.

### [PT-203] Giá sản phẩm khi Admin/Thủ kho tạo sản phẩm mới (`/admin/products`)
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Liên kết:** `PT-203 relates to YC-208`
- **Description:**
  - **Điều kiện:** Trường `price` (đơn vị VND, bước nhảy `1`) khi tạo sản phẩm qua `POST /admin/products`; CSDL có `check (price >= 0)` (`init_schema.sql:145`).
  - **Miền hợp lệ:** Số nguyên dương `price > 0` (VD `250000`).
  - **Lớp hợp lệ:**
    - `EP1`: Giá dương (`250000`)
  - **Lớp không hợp lệ:**
    - `EP2`: Giá âm (`-10000`)
    - `EP3`: Giá rỗng / sai kiểu
  - **Giá trị biên (quanh biên `0`):** Dưới `-1` (đại diện `-10000`), tại `0`, trên `1` (đại diện `250000`).
  - **Giá trị đại diện:** `250000`, `-10000`.
  - **Ca tương ứng:** `TC-211`, `TC-212`.

### [PT-204] Tên danh mục khi Admin/Thủ kho tạo danh mục mới (`/admin/categories`)
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Liên kết:** `PT-204 relates to YC-209`
- **Description:**
  - **Điều kiện:** Trường bắt buộc `Tên danh mục` (`required` tại `WebAdmin/src/pages/Categories.jsx:106`).
  - **Miền hợp lệ:** Chuỗi không rỗng (quy ước test có tiền tố `TEST_`).
  - **Lớp hợp lệ:**
    - `EP1`: Tên hợp lệ (`TEST_DM_01`)
  - **Lớp không hợp lệ:**
    - `EP2`: Chuỗi rỗng `""`
  - **Giá trị biên:** Độ dài `0` (rỗng) và `>= 1` ký tự.
  - **Giá trị đại diện:** `TEST_DM_01`, `""`.
  - **Ca tương ứng:** `TC-214`, `TC-215`.

---

## 2. Chuyển trạng thái (gắn vào Description của `KB-205` khi đẩy Jira)

### Vòng đời nút xoá sản phẩm 2 bước trên `/admin/products` (`WebAdmin/src/pages/Products.jsx:83-104`)
| Trạng thái hiện tại | Sự kiện | Trạng thái đích | Kết quả mong đợi |
|---|---|---|---|
| `Mặc định ("Gỡ bỏ")` | Bấm nút `"Gỡ bỏ"` lần 1 | `Chờ xác nhận ("Xác nhận xóa?")` | Nút đổi sang màu đỏ `"Xác nhận xóa?"`, chưa gọi `DELETE /admin/products/:id` |
| `Chờ xác nhận ("Xác nhận xóa?")` | Chờ quá 3 giây không bấm | `Mặc định ("Gỡ bỏ")` | Tự hoàn lại nút `"Gỡ bỏ"`, sản phẩm không bị xoá |
| `Chờ xác nhận ("Xác nhận xóa?")` | Bấm `"Xác nhận xóa?"` trong ≤ 3 giây | `Đã xoá` | Gọi `DELETE /admin/products/:id` (200), sản phẩm biến mất khỏi danh sách |

- **Ca tương ứng:** `TC-213`.

---

## 3. Bảng quyết định (gắn vào Description của `KB-207` khi đẩy Jira)

### Phân quyền truy cập quản trị sản phẩm & danh mục (`/admin/products*`, `/admin/categories`)
- **Trước gộp:** 5 vai × 2 nhóm hành động (UI Sidebar/Route, API) = 10 tổ hợp.
- **Sau gộp (4 luật đại diện):** Gộp `admin` và `thukho` (cùng quyền sản phẩm/danh mục); gộp `cskh` và `shipper` (cùng là nhân viên WebAdmin nhưng không có quyền sản phẩm/danh mục); giữ riêng `customer` (bị chặn khỏi cả WebAdmin) và `chưa đăng nhập`.

| Điều kiện / Hành động | R1 (`admin`, `thukho`) | R2 (`cskh`, `shipper`) | R3 (`customer`) | R4 (Chưa đăng nhập) |
|---|---|---|---|---|
| Vào được WebAdmin (`/admin`) | Có | Có | Không (về `/login`) | Không (về `/login`) |
| Thấy menu `Sản phẩm`, `Danh mục` | Có | Không | Không | Không |
| API `GET/POST /admin/products`, `/admin/categories` | `200`/`201` (Cho phép) | `403` (Từ chối) | `403` (Từ chối) | `401` (Từ chối) |
| **Ca tương ứng** | `TC-211`, `TC-216` | `TC-217` | `TC-218` | `TC-218` |

---

## 4. Tự kiểm
- Mọi điều kiện đầu vào quan trọng của C2 đều có `PT-201`..`PT-204`, dùng đúng dữ liệu biên `seed_qa.sql`.
- `KB-205` có bảng Chuyển trạng thái; `KB-207` có Bảng quyết định đầy đủ lý do gộp luật.
