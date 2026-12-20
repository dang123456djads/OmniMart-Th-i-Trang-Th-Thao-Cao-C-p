---
buoc: B2c
cum: C2
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Đặng Hải Đăng
---

# B2c – User Story – Cụm C2 (Sản phẩm, danh mục, yêu thích)

## 1. Bảng quyết định theo backlog (cau_hinh_nhom.md mục 9.2)

| Mã backlog | Quyết định | Lý do |
|---|---|---|
| US-201 | Giữ | Đủ căn cứ từ `YC-201`, `YC-202`, `YC-203` và quan sát `P-C2-1`. |
| US-202 | Giữ | Đủ căn cứ từ `YC-203`, `YC-204`, `YC-205` và quan sát `P-C2-1`. |
| US-203 | Giữ | Đủ căn cứ từ `YC-206`, `YC-207` và quan sát `P-C2-1`. |
| US-204 | Giữ | Đủ căn cứ từ `YC-208`, `YC-210` và quan sát `P-C2-2`. |
| US-205 | Giữ | Đủ căn cứ từ `YC-209`, `YC-210` và quan sát `P-C2-2`. |

---

## 2. Danh sách User Story (Work type: Story)

### [US-201] Là khách chưa đăng nhập, tôi muốn duyệt trang chủ và cây danh mục
- **Work type:** Story · **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Ưu tiên kiểm thử:** Cao · **Labels:** `c2`
- **Description:**
 - **Câu chuyện:** Là khách chưa đăng nhập, tôi muốn duyệt danh sách sản phẩm trên trang chủ, tìm kiếm theo tên và lọc theo cây danh mục cha–con trên web, để nhanh chóng tìm đúng sản phẩm thời trang cần mua.
 - **Tiêu chí chấp nhận:**
 - `US-201-AC1` (Luồng chính): Cho trước hệ thống đã chạy và khách đang ở cổng WebClient – Khi xem trang chủ và nhập `[QA]` vào ô tìm kiếm `Search...` – Thì ban đầu hiển thị tối đa 20 sản phẩm cùng 4 danh mục cha (`All`, `Giày`, `Quần áo`, `Phụ kiện`) và khi tìm `[QA]` lọc đúng 8 sản phẩm `[QA]` (`YC-201` / `LN-201`).
 - `US-201-AC2` (Luồng chính): Cho trước khách đang ở trang danh mục sản phẩm – Khi chọn danh mục cha `Phụ kiện` rồi bấm chip danh mục con lần 1 và bấm lại lần 2 – Thì lần 1 lọc đúng sản phẩm của danh mục con (`Đang chọn ✓`) và lần 2 bỏ lọc quay về toàn bộ sản phẩm của danh mục cha (`YC-202` / `LN-201`).
 - `US-201-AC3` (Biên/lỗi): Cho trước khách đang ở trang danh mục sản phẩm – Khi chọn `[QA] Danh mục rỗng` – Thì hiển thị `0 sản phẩm` và thông báo `"Hiện chưa có sản phẩm nào thuộc mục này"` (`YC-202`).
 - `US-201-AC4` (Phân quyền): Cho trước khách chưa đăng nhập (không có phiên đăng nhập phiên đăng nhập) – Khi truy cập trang chủ và trang danh mục sản phẩm (chức năng tải trang chủ) – Thì vẫn được xem đầy đủ danh mục và sản phẩm công khai mà không bị chuyển sang trang đăng nhập (`YC-203`).
 - **Màn hình / chức năng liên quan:** trang chủ, trang danh mục sản phẩm · chức năng tải trang chủ
 - **Ngoài phạm vi:** Ứng dụng di động (Mobile App); quản lý sellerphân hệ gian hàng (mục 9.3).
 - **Nghi vấn liên quan:** `NV-201` (tìm kiếm không có kết quả trên trang chủ thiếu thông báo rỗng).
 - **Nguồn:** `BaoCao_OmniMart_CNPM.docx` mục 2.1a; Quan sát `P-C2-1` dòng 1–3.

### [US-202] Là khách chưa đăng nhập, tôi muốn xem chi tiết sản phẩm, biến thể, tồn kho và đánh giá
- **Work type:** Story · **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Ưu tiên kiểm thử:** Cao · **Labels:** `c2`
- **Description:**
 - **Câu chuyện:** Là khách chưa đăng nhập (hoặc `customertrang chủVIP`), tôi muốn xem chi tiết sản phẩm, chọn biến thể Size/Màu, biết giá bán, tình trạng tồn kho và đánh giá trên web, để quyết định mua đúng sản phẩm phù hợp.
 - **Tiêu chí chấp nhận:**
 - `US-202-AC1` (Luồng chính): Cho trước sản phẩm `[QA] Tồn kho & biến thể` có các biến thể `S`, `M`, `L` (`300,000₫`) và `XL` (`350,000₫`) – Khi mở trang chi tiết sản phẩm và chọn lần lượt các size – Thì hiển thị đúng thông tin sản phẩm, ảnh, đánh giá và cập nhật giá hiển thị tương ứng với biến thể đã chọn (`YC-204` / `LN-202`).
 - `US-202-AC2` (Biên/lỗi): Cho trước ID sản phẩm không tồn tại (`999999`) – Khi truy cập trang chi tiết sản phẩm – Thì dịch vụ hệ thống trả HTTP `không tìm thấy dữ liệu` và trang hiển thị `"Không thể tải thông tin sản phẩm. Vui lòng thử lại sau."` cùng nút `"Quay lại trang chủ"` (`YC-204`).
 - `US-202-AC3` (Biên/lỗi): Cho trước `customer` đã đăng nhập mở sản phẩm có biến thể `stock = 0` (Size `S`) hoặc `stock = 1` (Size `M`) – Khi tăng số lượng vượt quá tồn kho để thêm vào giỏ – Thì hệ thống phải giới hạn/chặn không cho thêm vượt tồn kho (`YC-205` / `LN-202`) (Phỏng đoán – `NV-202`).
 - `US-202-AC4` (Phân quyền): Cho trước khách chưa đăng nhập đang xem trang chi tiết sản phẩm – Khi bấm nút mua (`"Đăng nhập để mua hàng"`) – Thì hệ thống chặn thêm giỏ bằng thông báo `"Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!"` và chuyển hướng sang trang đăng nhập (`YC-203`).
 - **Màn hình / chức năng liên quan:** trang chi tiết sản phẩm · chức năng xem sản phẩm, chức năng đánh giá sản phẩm
 - **Ngoài phạm vi:** Mobile App; chat theo sản phẩm (mục 9.3).
 - **Nghi vấn liên quan:** `NV-202` ( – không hiển thị tồn kho và không chặn thêm quá tồn kho).
 - **Nguồn:** `BaoCao_OmniMart_CNPM.docx` mục 2.1a; Quan sát `P-C2-1` dòng 4, 5, 7, 8.

### [US-203] Là customer, tôi muốn xem danh sách sản phẩm yêu thích
- **Work type:** Story · **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Ưu tiên kiểm thử:** Trung bình · **Labels:** `c2`
- **Description:**
 - **Câu chuyện:** Là `customer`, tôi muốn xem danh sách sản phẩm yêu thích của mình tại trang Hồ sơ trên web, để dễ dàng theo dõi lại các sản phẩm quan tâm.
 - **Tiêu chí chấp nhận:**
 - `US-203-AC1` (Luồng chính): Cho trước `customer@gmail.com` đã đăng nhập – Khi mở trang hồ sơ cá nhân và chuyển sang tab `Danh sách yêu thích` – Thì hệ thống thực hiện chức năng danh sách yêu thích và hiển thị danh sách sản phẩm yêu thích của chính tài khoản đó (`YC-206`).
 - `US-203-AC2` (Biên/lỗi): Cho trước `customer@gmail.com` chưa có sản phẩm yêu thích nào (sau khi chạy ) – Khi mở tab `Danh sách yêu thích` – Thì hiển thị thông báo `"Chưa có sản phẩm yêu thích"` (`YC-206`).
 - `US-203-AC3` (Phân quyền): Cho trước khách chưa đăng nhập (không có phiên đăng nhập phiên đăng nhập) – Khi thực hiện chức năng danh sách yêu thích – Thì hệ thống từ chối truy cập với HTTP `từ chối do chưa đăng nhập` (`YC-207`).
 - **Màn hình / chức năng liên quan:** trang hồ sơ cá nhân (tab Yêu thích) · chức năng danh sách yêu thích
 - **Ngoài phạm vi:** Thêm/bỏ yêu thích (chức năng danh sách yêu thích – web không có nút theo mục 9.3); Mobile App.
 - **Nghi vấn liên quan:** Không.
 - **Nguồn:** `README.md` mục Kiến trúc WebClient; Quan sát `P-C2-1` dòng 6, 9.

### [US-204] Là admin/thủ kho, tôi muốn quản lý sản phẩm và biến thể
- **Work type:** Story · **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Ưu tiên kiểm thử:** Cao · **Labels:** `c2`
- **Description:**
 - **Câu chuyện:** Là `admin` hoặc `thukho`, tôi muốn xem, thêm, sửa, xoá sản phẩm và quản lý biến thể trên WebAdmin, để duy trì đúng danh mục hàng hoá, giá bán và tồn kho của cửa hàng.
 - **Tiêu chí chấp nhận:**
 - `US-204-AC1` (Luồng chính): Cho trước `admin` (`dang@gmail.com`) hoặc `thukho` (`thukho@gmail.com`) đã đăng nhập WebAdmin – Khi mở trang quản lý sản phẩm, tạo mới sản phẩm hợp lệ (`TEST_SP_01`, giá `250000`) và quản lý biến thể – Thì sản phẩm được lưu thành công (`"Thêm sản phẩm thành công!"`) và hiển thị trong danh sách WebAdmin (`YC-208` / `LN-203`).
 - `US-204-AC2` (Luồng chính): Cho trước sản phẩm `TEST_SP_01` đang có trên trang quản lý sản phẩm – Khi bấm `"Gỡ bỏ"` lần 1 (đổi thành `"Xác nhận xóa?"`) rồi bấm lần 2 trong vòng 3 giây – Thì sản phẩm và các dữ liệu liên quan được xoá khỏi danh sách (`YC-208` / `LN-203`).
 - `US-204-AC3` (Biên/lỗi): Cho trước `admin` mở modal thêm sản phẩm – Khi nhập giá âm (`-10000`) và gửi – Thì hệ thống từ chối tạo sản phẩm và không thêm bản ghi lỗi vào danh sách (`YC-208` / `LN-203`).
 - `US-204-AC4` (Phân quyền): Cho trước người dùng có vai `cskh`, `shipper` hoặc `customer` – Khi truy cập trang quản lý sản phẩm hoặc gọi dịch vụ hệ thống trang quản lý sản phẩm – Thì `cskhtrang chủshipper` không thấy menu `Sản phẩm`, dịch vụ hệ thống trả HTTP `từ chối do không đủ quyền`, và `customer` bị chặn khỏi WebAdmin (`YC-210`).
 - **Màn hình / chức năng liên quan:** trang quản lý sản phẩm · trang quản lý sản phẩm, chức năng quản lý biến thể sản phẩm
 - **Ngoài phạm vi:** Mobile App; quản lý sản phẩm theo `sellerphân hệ gian hàng (mục 9.3).
 - **Nghi vấn liên quan:** `NV-203` (giá âm trả lỗi hệ thống phía máy chủ thay vì 400), `NV-205` (`cskh` gõ thẳng URL không bị redirect trên UI), `NV-206` (xoá sản phẩm xoá luôn chi tiết dòng sản phẩm trong đơn hàng đơn cũ ảnh hưởng C5), `NV-207` (`customer` đăng nhập WebAdmin thiếu thông báo lỗi).
 - **Nguồn:** `BaoCao_OmniMart_CNPM.docx` mục 1.2, 2.1b; Quan sát `P-C2-2` dòng 1–3, 6–9.

### [US-205] Là admin/thủ kho, tôi muốn xem và thêm danh mục
- **Work type:** Story · **Parent:** `[C2] Sản phẩm, danh mục, yêu thích` · **Assignee:** Hà Doãn Quân · **Ưu tiên kiểm thử:** Cao · **Labels:** `c2`
- **Description:**
 - **Câu chuyện:** Là `admin` hoặc `thukho`, tôi muốn xem danh sách danh mục, lọc nhanh sản phẩm theo danh mục và thêm danh mục mới trên WebAdmin, để phân loại sản phẩm thuận tiện cho khách hàng.
 - **Tiêu chí chấp nhận:**
 - `US-205-AC1` (Luồng chính): Cho trước `admin` hoặc `thukho` đang ở trang quản lý danh mục – Khi bấm vào một thẻ danh mục (VD `Giày Sneaker`, `#6`) – Thì hệ thống điều hướng sang trang quản lý sản phẩm?categoryId=6` và lọc đúng các sản phẩm thuộc danh mục đó (`YC-209`).
 - `US-205-AC2` (Luồng chính): Cho trước `admin` hoặc `thukho` mở modal `"Thêm danh mục mới"` – Khi điền đầy đủ Tên danh mục hợp lệ và bấm `"Tạo danh mục"` – Thì danh mục mới được lưu qua chức năng quản lý danh mục và hiển thị trong lưới danh mục (`YC-209`).
 - `US-205-AC3` (Biên/lỗi): Cho trước `admin` mở modal `"Thêm danh mục mới"` – Khi để trống trường bắt buộc `Tên danh mục` và bấm `"Tạo danh mục"` – Thì biểu mẫu không gửi request và yêu cầu nhập tên danh mục (`YC-209`).
 - `US-205-AC4` (Phân quyền): Cho trước người dùng có vai `cskh`, `shipper` hoặc `customer` – Khi truy cập trang quản lý danh mục hoặc thực hiện chức năng quản lý danh mục – Thì `cskhtrang chủshipper` không thấy menu `Danh mục` và dịch vụ hệ thống trả HTTP `từ chối do không đủ quyền`, còn `customer` bị chặn khỏi WebAdmin (`YC-210`).
 - **Màn hình / chức năng liên quan:** trang quản lý danh mục · chức năng quản lý danh mục
 - **Ngoài phạm vi:** Sửa/xoá danh mục (web không có chức năng theo mục 9.3); Mobile App.
 - **Nghi vấn liên quan:** `NV-204` (thiếu chọn `parent_id`/sửa/xoá so với CNPM), `NV-205` (`cskh` gõ thẳng URL không bị redirect trên UI), `NV-207` (`customer` đăng nhập WebAdmin thiếu thông báo lỗi).
 - **Nguồn:** `BaoCao_OmniMart_CNPM.docx` mục 2.1b; Quan sát `P-C2-2` dòng 4–9.

---

## 3. Kiểm INVEST

| US | Độc lập | Thương lượng được | Có giá trị | Ước lượng được | Nhỏ | Kiểm thử được | Kết luận |
|---|---|---|---|---|---|---|---|
| US-201 | Đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt | Đạt |
| US-202 | Đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt | Đạt |
| US-203 | Đạt | Đạt | Đạt | Đạt | Đạt (3 AC) | Đạt | Đạt |
| US-204 | Đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt | Đạt |
| US-205 | Đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt | Đạt |

---

## 4. Liên kết cần tạo & Bảng phủ YC → US

### Liên kết cần tạo trên Jira
- `US-201` `relates to` `YC-201`, `YC-202`, `YC-203`, `P-C2-1`
- `US-202` `relates to` `YC-203`, `YC-204`, `YC-205`, `P-C2-1`
- `US-203` `relates to` `YC-206`, `YC-207`, `P-C2-1`
- `US-204` `relates to` `YC-208`, `YC-210`, `P-C2-2`
- `US-205` `relates to` `YC-209`, `YC-210`, `P-C2-2`

### Bảng phủ YC → US (10/10 YC cụm C2)
| Mã YC | Loại YC | US phủ |
|---|---|---|
| YC-201 | Chức năng | US-201 |
| YC-202 | Chức năng | US-201 |
| YC-203 | Bảo mật và phân quyền | US-201, US-202 |
| YC-204 | Chức năng | US-202 |
| YC-205 | Luật nghiệp vụ | US-202 |
| YC-206 | Chức năng | US-203 |
| YC-207 | Bảo mật và phân quyền | US-203 |
| YC-208 | Chức năng | US-204 |
| YC-209 | Chức năng | US-205 |
| YC-210 | Bảo mật và phân quyền | US-204, US-205 |

---

## 5. Thống kê, Tự kiểm & Câu hỏi cần chốt
- **Thống kê:** 5 US (`US-201`..`US-205`), 19 AC (mỗi US 3–4 AC), phủ `10/10` YC của cụm C2 (100%).
- **Tự kiểm:** Mọi Story đều có đủ ≥ 1 AC luồng chính, ≥ 1 AC biên/lỗi, ≥ 1 AC phân quyền; mọi AC đều trích mã `YC-xxxtrang chủLN-xxx` tồn tại trong `B2b_yeu_cau.md`; không viết Story cho mục 9.3.
- **Câu hỏi cần chốt:** Đã chốt (`B2b_yeu_cau.md` cụm C2 đã `DAT`; giữ thứ tự đẩy Jira: đẩy `B2b` trước rồi đẩy `B2c` để tạo liên kết `US relates to YC`).
