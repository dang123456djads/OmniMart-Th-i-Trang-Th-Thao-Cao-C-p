---
buoc: B4
cum: C2
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Hà Doãn Quân (tự rà theo quyết định nhóm)
---

# B4 – Kịch bản kiểm thử – Cụm C2 (Sản phẩm, danh mục, yêu thích)

> Đã đối chiếu với `DOC-03` (B3, `DA_DAY_JIRA`, duyệt ngày 19/12/2026).

## 1. Danh sách kịch bản kiểm thử (Work type: Kịch bản)

### [KB-201] Duyệt trang chủ, lọc danh mục cha–con và tìm kiếm sản phẩm trên WebClient
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Kỹ thuật:** `Lớp tương đương` · **Số ca dự kiến:** `3` (1 ca luồng chính lọc/tìm kiếm `[QA]` + 1 ca biên tìm kiếm không có kết quả + 1 ca bật/tắt lọc danh mục con và `[QA] Danh mục rỗng`) · **Ưu tiên kiểm thử:** `Cao`
- **Description:**
 - **Tình huống:** Khách truy cập trang chủ (trang chủ) và trang danh mục (trang danh mục sản phẩm) để tìm kiếm sản phẩm theo tên, lọc theo danh mục cha/con và kiểm tra trạng thái rỗng.
 - **Vai:** Khách chưa đăng nhập (và `customer`).
 - **US và tiêu chí chấp nhận liên quan:** `US-201-AC1`, `US-201-AC2`, `US-201-AC3`, `US-201-AC4`.
 - **YC liên quan:** `YC-201`, `YC-202`, `YC-203`.
 - **Lý do chọn kỹ thuật:** Phân hoạch đầu vào tìm kiếm (khớp một phần hoa/thường, không khớp) và danh mục (có sản phẩm, danh mục rỗng) bằng `Lớp tương đương`.

### [KB-202] Xem chi tiết sản phẩm, chuyển đổi biến thể và xử lý ID không tồn tại
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Kỹ thuật:** `Lớp tương đương` · **Số ca dự kiến:** `3` (1 ca chọn biến thể giá khác `XL` + 1 ca ID không tồn tại `999999` + 1 ca phân quyền khách chưa đăng nhập bấm mua) · **Ưu tiên kiểm thử:** `Cao`
- **Description:**
 - **Tình huống:** Khách mở trang chi tiết sản phẩm để xem thông tin, chuyển giữa các biến thể Size/Màu (cập nhật giá bán), kiểm tra lỗi không tìm thấy dữ liệu khi ID không tồn tại và kiểm tra chặn thêm vào giỏ khi chưa đăng nhập.
 - **Vai:** Khách chưa đăng nhập, `customer`, `vip`.
 - **US và tiêu chí chấp nhận liên quan:** `US-202-AC1`, `US-202-AC2`, `US-202-AC4`.
 - **YC liên quan:** `YC-203`, `YC-204`.
 - **Lý do chọn kỹ thuật:** Phân hoạch ID sản phẩm (hợp lệ / không tồn tại) và trạng thái đăng nhập (chưa đăng nhập / đã đăng nhập) bằng `Lớp tương đương`.

### [KB-203] Kiểm tra giới hạn số lượng mua theo tồn kho biến thể
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Kỹ thuật:** `Lớp tương đương và giá trị biên`, `Đoán lỗi` · **Số ca dự kiến:** `2` (1 ca biến thể `stock = 0` Size `S` + 1 ca biến thể `stock = 1` Size `M` tăng số lượng vượt tồn kho) · **Ưu tiên kiểm thử:** `Cao`
- **Description:**
 - **Tình huống:** Khách hàng đã đăng nhập mở `[QA] Tồn kho & biến thể` (trang chi tiết sản phẩm), chọn biến thể có tồn kho bằng `0` (`S`) hoặc `1` (`M`) và thử tăng số lượng vượt tồn kho để thêm vào giỏ hàng.
 - **Vai:** `customer`.
 - **US và tiêu chí chấp nhận liên quan:** `US-202-AC3`.
 - **YC liên quan:** `YC-205` (Phỏng đoán – `NV-202`).
 - **Lý do chọn kỹ thuật:** Giá trị biên tồn kho (`0`, `1`, `100`) kết hợp `Đoán lỗi` theo giả thuyết `` (D7).

### [KB-204] Xem danh sách yêu thích và kiểm tra phân quyền ` chức năng tương ứng`
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Kỹ thuật:** `Lớp tương đương` · **Số ca dự kiến:** `2` (1 ca `customer` xem tab Yêu thích rỗng + 1 ca khách chưa đăng nhập thực hiện chức năng danh sách yêu thích bị chặn từ chối do chưa đăng nhập) · **Ưu tiên kiểm thử:** `Trung bình`
- **Description:**
 - **Tình huống:** `customer` đăng nhập mở trang hồ sơ cá nhân tab `Danh sách yêu thích` (khi rỗng sau ), và kiểm tra chặn truy cập chức năng danh sách yêu thích khi không có phiên đăng nhập phiên đăng nhập.
 - **Vai:** `customer`, khách chưa đăng nhập.
 - **US và tiêu chí chấp nhận liên quan:** `US-203-AC1`, `US-203-AC2`, `US-203-AC3`.
 - **YC liên quan:** `YC-206`, `YC-207`.
 - **Lý do chọn kỹ thuật:** Chia 2 lớp trạng thái xác thực (đã đăng nhập / chưa đăng nhập) bằng `Lớp tương đương`.

### [KB-205] Quản trị sản phẩm: tạo mới hợp lệ, biên giá âm và xoá 2 bước trên WebAdmin
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Kỹ thuật:** `Lớp tương đương và giá trị biên`, `Chuyển trạng thái` · **Số ca dự kiến:** `3` (1 ca tạo SP hợp lệ `TEST_SP_01` + 1 ca tạo SP giá âm `-10000` + 1 ca chuyển trạng thái xoá 2 bước `"Gỡ bỏ"` → `"Xác nhận xóa?"` → xoá/hết 3s hoàn lại) · **Ưu tiên kiểm thử:** `Cao`
- **Description:**
 - **Tình huống:** `admin` hoặc `thukho` tạo sản phẩm hợp lệ, thử tạo sản phẩm với giá âm (`-10000`), và thực hiện luồng chuyển trạng thái xoá sản phẩm 2 bước tại trang quản lý sản phẩm.
 - **Vai:** `admin`, `thukho`.
 - **US và tiêu chí chấp nhận liên quan:** `US-204-AC1`, `US-204-AC2`, `US-204-AC3`.
 - **YC liên quan:** `YC-208`.
 - **Lý do chọn kỹ thuật:** Biên giá bán (`< 0`, `= 0`, `> 0`) và vòng đời xác nhận 2 bước (`Chuyển trạng thái`).

### [KB-206] Quản trị danh mục: lọc sản phẩm theo danh mục và thêm danh mục mới trên WebAdmin
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Kỹ thuật:** `Lớp tương đương` · **Số ca dự kiến:** `2` (1 ca bấm thẻ danh mục lọc SP + tạo danh mục hợp lệ `TEST_DM_01`; 1 ca bỏ trống tên danh mục bị chặn) · **Ưu tiên kiểm thử:** `Trung bình`
- **Description:**
 - **Tình huống:** `admin` hoặc `thukho` mở trang quản lý danh mục, bấm thẻ danh mục điều hướng sang trang quản lý sản phẩm?categoryId=<id>`, tạo danh mục mới hợp lệ và thử gửi form để trống tên.
 - **Vai:** `admin`, `thukho`.
 - **US và tiêu chí chấp nhận liên quan:** `US-205-AC1`, `US-205-AC2`, `US-205-AC3`.
 - **YC liên quan:** `YC-209`.
 - **Lý do chọn kỹ thuật:** Phân hoạch đầu vào tên danh mục (hợp lệ / rỗng) bằng `Lớp tương đương`.

### [KB-207] Phân quyền quản trị sản phẩm và danh mục theo vai trò trên WebAdmin và dịch vụ hệ thống
- **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` (`OMNI-61`) · **Assignee:** Hà Doãn Quân · **Labels:** `c2`
- **Kỹ thuật:** `Bảng quyết định` · **Số ca dự kiến:** `3` (1 ca `thukho` được phép vào trang quản lý sản phẩm & trang quản lý danh mục; 1 ca `cskh` không thấy menu và dịch vụ hệ thống trả từ chối do không đủ quyền; 1 ca `shippertrang chủcustomer` gọi dịch vụ hệ thống trả từ chối do không đủ quyền và `customer` bị chặn khỏi WebAdmin) · **Ưu tiên kiểm thử:** `Cao`
- **Description:**
 - **Tình huống:** Kiểm tra ma trận quyền truy cập UI (Sidebar, gõ thẳng URL) và dịch vụ hệ thống (trang quản lý sản phẩm, trang quản lý danh mục) theo 5 vai (`admin`, `thukho`, `cskh`, `shipper`, `customer`).
 - **Vai:** `admin`, `thukho`, `cskh`, `shipper`, `customer`.
 - **US và tiêu chí chấp nhận liên quan:** `US-204-AC4`, `US-205-AC4`.
 - **YC liên quan:** `YC-210`.
 - **Lý do chọn kỹ thuật:** Tổ hợp vai trò × hành động (UI/dịch vụ hệ thống) phù hợp `Bảng quyết định`.

---

## 2. Liên kết cần tạo trên Jira
- `KB-201` `relates to` `US-201`, `YC-201`, `YC-202`, `YC-203`
- `KB-202` `relates to` `US-202`, `YC-203`, `YC-204`
- `KB-203` `relates to` `US-202`, `YC-205`
- `KB-204` `relates to` `US-203`, `YC-206`, `YC-207`
- `KB-205` `relates to` `US-204`, `YC-208`
- `KB-206` `relates to` `US-205`, `YC-209`
- `KB-207` `relates to` `US-204`, `US-205`, `YC-210`

---

## 3. Bảng phủ YC → KB và US → AC → KB

### Phủ YC → KB (10/10 YC)
| YC | KB phủ |
|---|---|
| YC-201 | KB-201 |
| YC-202 | KB-201 |
| YC-203 | KB-201, KB-202 |
| YC-204 | KB-202 |
| YC-205 | KB-203 |
| YC-206 | KB-204 |
| YC-207 | KB-204 |
| YC-208 | KB-205 |
| YC-209 | KB-206 |
| YC-210 | KB-207 |

### Phủ US → AC → KB (19/19 AC)
| US | AC | KB phủ |
|---|---|---|
| US-201 | AC1, AC2, AC3, AC4 | KB-201 |
| US-202 | AC1, AC2, AC4 · AC3 | KB-202 · KB-203 |
| US-203 | AC1, AC2, AC3 | KB-204 |
| US-204 | AC1, AC2, AC3 · AC4 | KB-205 · KB-207 |
| US-205 | AC1, AC2, AC3 · AC4 | KB-206 · KB-207 |

---

## 4. Tổng số ca dự kiến & Tự kiểm
- **Tổng số ca dự kiến cụm C2:** `3 + 3 + 2 + 2 + 3 + 2 + 3 = 18` ca kiểm thử (khớp đúng 18 TC ở `B6_ca_kiem_thu.md`).
- **Tự kiểm:** 10/10 YC và 19/19 AC đều có KB phủ; không có nội dung Mobile App; đã đối chiếu `DOC-03 mục 5`.