---
buoc: B2b
cum: C4
nguoi_viet: Hà Doãn Quân
trang_thai: CHO_RA_SOAT
nguoi_ra_soat: Đặng Hải Đăng
---

# B2b – Yêu cầu, Luật nghiệp vụ, Nghi vấn & Phiên khám phá – Cụm C4

## 1. Yêu cầu (Work type: Yêu cầu)

### [YC-401] Khách xem danh sách voucher còn hiệu lực và sao chép mã trên WebClient
- **Loại YC:** Chức năng · **Mức tin cậy:** Có tài liệu · **Ưu tiên kiểm thử:** Trung bình
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Description:**
  - **Phát biểu:** Là khách (kể cả chưa đăng nhập), khi mở `/vouchers`, hệ thống gọi `GET /vouchers/list` và chỉ hiển thị các voucher còn hạn (`expired_at >= hiện tại`, ẩn `EXPIRED`) kèm `% giảm`, đơn tối thiểu, giảm tối đa, ngày hết hạn và nút `"Sao chép"` (chuyển thành `"Đã lưu"` kèm toast xác nhận).
  - **Luật nghiệp vụ kèm theo:** `LN-401` (chỉ hiển thị voucher chưa hết hạn trên trang công khai).
  - **Cách nhóm biết:** `README.md` mục Tính năng nổi bật; `BaoCao_OmniMart_CNPM.docx` mục 2.1a; `WebClient/src/pages/Vouchers.jsx:12-36,80-139`; `MobileApp/backend/src/routes/vouchers.js:9-25`; Quan sát `P-C4-1` dòng 1 (`P-C4-1_01.png`).
  - **Điểm còn nghi vấn:** Không.

### [YC-402] Khách chưa đăng nhập được xem danh sách voucher công khai nhưng bị chặn khi áp voucher
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Cao
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Description:**
  - **Phát biểu:** Là khách chưa đăng nhập, hệ thống cho phép gọi công khai `GET /vouchers/list` (`/vouchers`), nhưng khi gọi `POST /vouchers/apply` không kèm JWT token hợp lệ thì bị chặn với HTTP `401`.
  - **Luật nghiệp vụ kèm theo:** `GET /vouchers/list` là route public; `POST /vouchers/apply` bắt buộc qua `authMiddleware()`.
  - **Cách nhóm biết:** `MobileApp/backend/src/routes/vouchers.js:9,130`; Quan sát `P-C4-1` dòng 1, 6.
  - **Điểm còn nghi vấn:** Không.

### [YC-403] Khách hàng áp dụng voucher hợp lệ và tính đúng số tiền giảm tại trang thanh toán
- **Loại YC:** Luật nghiệp vụ · **Mức tin cậy:** Có tài liệu · **Ưu tiên kiểm thử:** Cao
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Description:**
  - **Phát biểu:** Là khách hàng đã đăng nhập (`customer` hoặc `vip`), khi nhập mã voucher hợp lệ (không phân biệt hoa thường) tại `/checkout`, hệ thống tính `discount_amount = Math.floor(subtotal * discount_percent / 100)`, áp trần `max_discount` nếu có, tính trên tạm tính sau giảm VIP, và chỉ giảm trên tiền hàng (không trừ phí ship).
  - **Luật nghiệp vụ kèm theo:** `LN-402` (công thức tính giảm giá, trần `max_discount`, tính trên subtotal sau VIP, `PCT100` giảm tối đa 100% tiền hàng và vẫn giữ phí ship `30,000₫` nếu subtotal < `500,000₫`).
  - **Cách nhóm biết:** `BaoCao_OmniMart_CNPM.docx` mục 1.2, 2.1a; `MobileApp/backend/src/routes/vouchers.js:130-165`; `WebClient/src/pages/Checkout.jsx:88-96`; Quan sát `P-C4-1` dòng 2, 3, 4, 5 (`P-C4-1_02.png`, `P-C4-1_03.png`, `P-C4-1_04.png`).
  - **Điểm còn nghi vấn:** `NV-401` (voucher không được kiểm lại ở `POST /checkout` – H-02); `NV-406` (hard reload `/checkout` khi đã đăng nhập bị đẩy về `/login`, ảnh hưởng luồng áp voucher – chuyển phối hợp cụm C3).

### [YC-404] Từ chối áp dụng voucher không tồn tại, hết hạn hoặc chưa đủ giá trị đơn tối thiểu
- **Loại YC:** Luật nghiệp vụ · **Mức tin cậy:** Có tài liệu · **Ưu tiên kiểm thử:** Cao
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Description:**
  - **Phát biểu:** Là khách hàng đã đăng nhập, khi áp dụng mã không tồn tại (`KHONGTONTAI`) hệ thống trả HTTP `404` (`"Voucher không tồn tại"`); khi mã đã hết hạn (`EXPIRED`) trả HTTP `400` (`"Voucher đã hết hạn"`); khi `subtotal < min_order` (VD `200,000₫` với `MIN300`) trả HTTP `400` (`"Đơn hàng cần tối thiểu 300,000₫ để dùng voucher này"`), còn `subtotal == min_order` (`300,000₫`) được chấp nhận.
  - **Luật nghiệp vụ kèm theo:** `LN-402` (thứ tự kiểm tra: tồn tại → hết hạn → đơn tối thiểu `subtotal >= min_order`).
  - **Cách nhóm biết:** Nguyên văn thông báo lỗi trên giao diện từ Quan sát `P-C4-1` dòng 2, 3 (`P-C4-1_02.png`); các mã HTTP `404`/`400` đọc từ `MobileApp/backend/src/routes/vouchers.js:143-155`; đối chiếu thêm `BaoCao_OmniMart_CNPM.docx` mục kiểm thử API voucher.
  - **Điểm còn nghi vấn:** `NV-402` (`POST /vouchers/apply` không kiểm kiểu dữ liệu `code` và `subtotal`, chấp nhận `subtotal` âm/chuỗi – H-16).

### [YC-405] Kiểm tra hợp lệ đầu vào `code` và `subtotal` ở `POST /vouchers/apply`
- **Loại YC:** Luật nghiệp vụ · **Mức tin cậy:** Phỏng đoán · **Ưu tiên kiểm thử:** Cao
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Description:**
  - **Phát biểu:** Là khách hàng (hoặc client gọi API), khi gửi `POST /vouchers/apply` với `code` không phải chuỗi (VD số `12345`) hoặc `subtotal` không phải số dương (VD `-100000`, `"abc"`), hệ thống cần từ chối với HTTP `400` thay vì tính `discount_amount` âm/`null` hoặc lỗi `500`.
  - **Luật nghiệp vụ kèm theo:** `LN-402`; thực tế quan sát `P-C4-1` dòng 7 cho thấy `subtotal = -100000` trả HTTP `200` với `discount_amount = -10000`, `subtotal = "abc"` trả `200` với `discount_amount = null`, `code = 12345` trả HTTP `500`.
  - **Cách nhóm biết:** `MobileApp/backend/src/routes/vouchers.js:132-165`; sổ tay D7 (H-16); Quan sát `P-C4-1` dòng 7.
  - **Điểm còn nghi vấn:** `NV-402` (chưa có tài liệu quy định mã lỗi/thông báo cho đầu vào sai kiểu — mức tin cậy Phỏng đoán).

### [YC-406] Admin xem tất cả voucher, tạo voucher hợp lệ và xoá voucher trên WebAdmin
- **Loại YC:** Chức năng · **Mức tin cậy:** Có tài liệu · **Ưu tiên kiểm thử:** Cao
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Description:**
  - **Phát biểu:** Là `admin`, khi mở `/admin/vouchers`, hệ thống hiển thị tất cả voucher (bao gồm cả voucher đã hết hạn kèm nhãn `Hết hạn`), cho phép tạo voucher mới (`code`, `discount_percent`, `max_discount`, `min_order`, `expired_at`) và xoá voucher sau hộp thoại xác nhận `window.confirm`.
  - **Luật nghiệp vụ kèm theo:** `LN-403` (voucher tạo thành công xuất hiện ngay ở WebAdmin và ở WebClient `/vouchers` nếu còn hạn; xoá thành công sẽ biến mất ở cả hai trang).
  - **Cách nhóm biết:** `README.md` mục Kiến trúc WebAdmin; `BaoCao_OmniMart_CNPM.docx` mục 2.1b; `WebAdmin/src/pages/Vouchers.jsx:27-72`; `MobileApp/backend/src/routes/admin.js:689-718`; Quan sát `P-C4-2` dòng 1, 2, 4 (`P-C4-2_01.png`).
  - **Điểm còn nghi vấn:** `NV-403` (WebAdmin không có nút Sửa voucher như mô tả CNPM mục 2.1b), `NV-404` (validation tạo voucher bị ghi đè bởi `admin.js` nên trả 500 `"Server error"` – H-10).

### [YC-407] Kiểm tra hợp lệ dữ liệu khi Admin tạo voucher mới
- **Loại YC:** Luật nghiệp vụ · **Mức tin cậy:** Có tài liệu · **Ưu tiên kiểm thử:** Cao
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Description:**
  - **Phát biểu:** Là `admin`, khi tạo voucher mới tại `/admin/vouchers` với phần trăm giảm ngoài khoảng `1–100` (VD `0` hoặc `150`) hoặc mã đã tồn tại (`VALID10`), hệ thống phải từ chối tạo mới và trả thông báo lỗi nghiệp vụ rõ ràng (HTTP `400`).
  - **Luật nghiệp vụ kèm theo:** `LN-403` (`discount_percent` trong `[1, 100]`, `code` duy nhất; thực tế quan sát `P-C4-2` dòng 3 cho thấy DB chặn không cho tạo nhưng backend trả HTTP `500` `"Server error"` do `admin.js:698` thiếu validation so với `vouchers.js:50-66`).
  - **Cách nhóm biết:** `BaoCao_OmniMart_CNPM.docx` mục 2.1b ("Tạo/sửa/xóa voucher với validation đầy đủ"); `MobileApp/backend/src/routes/vouchers.js:50-66`, `admin.js:698-709`; sổ tay D7 (H-10); Quan sát `P-C4-2` dòng 3 (`P-C4-2_02.png`).
  - **Điểm còn nghi vấn:** `NV-404`.

### [YC-408] Phân quyền quản trị voucher chỉ cho phép vai Admin
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Cao
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Description:**
  - **Phát biểu:** Chỉ vai `admin` mới thấy mục `"Mã giảm giá"` trên Sidebar và được phép gọi `/admin/vouchers*`; các vai `thukho`, `cskh`, `shipper`, `customer` bị từ chối với HTTP `403` khi gọi API quản trị voucher.
  - **Luật nghiệp vụ kèm theo:** Tất cả endpoint `/admin/vouchers*` gắn `authMiddleware(["admin"])`.
  - **Cách nhóm biết:** `WebAdmin/src/components/Sidebar.jsx:27-44`; `MobileApp/backend/src/routes/admin.js:689,698,711`; Quan sát `P-C4-2` dòng 5, 6, 7 (`thukho`, `customer`, `cskh`, `shipper`; ảnh `P-C4-2_03.png`).
  - **Điểm còn nghi vấn:** `NV-405` (`thukho` gõ thẳng URL `/admin/vouchers` không bị redirect trên UI, vẫn hiện khung trang rỗng kèm console 403).

---

## 2. Luật nghiệp vụ (Work type: Luật nghiệp vụ)

### [LN-401] Lọc voucher còn hiệu lực trên trang công khai
- **Số lần thử lại:** 1 · **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Luật:** `GET /vouchers/list` chỉ trả về voucher có `new Date(expired_at) >= new Date()` (ẩn mã hết hạn như `EXPIRED`); trong khi `GET /admin/vouchers` trả về toàn bộ voucher kể cả đã hết hạn.
  - **Phép thử đã làm:** So sánh `/vouchers` (8 mã, ẩn `EXPIRED`) và `/admin/vouchers` (9 mã, hiện `EXPIRED` kèm nhãn `Hết hạn`) (`P-C4-1` dòng 1, `P-C4-2` dòng 1).
  - **YC liên quan:** `YC-401`, `YC-406`.

### [LN-402] Quy tắc tính giảm giá và điều kiện áp dụng voucher
- **Số lần thử lại:** 2 · **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Luật:** Mã voucher không phân biệt hoa thường (`toUpperCase()`); điều kiện hợp lệ: tồn tại, `expired_at >= hiện tại`, `subtotal >= min_order` (nếu có); mức giảm = `Math.floor(subtotal * discount_percent / 100)`, chặn bởi `max_discount` nếu có; với tài khoản VIP, `subtotal` là tổng tiền hàng **sau giảm VIP**; voucher chỉ giảm tiền hàng, không giảm phí vận chuyển.
  - **Phép thử đã làm:** Kiểm chứng đủ các ca `valid10`, `MIN300` (200k lỗi / 300k đạt), `CAP50` (200k giảm 40k / 500k chặn 50k), `PCT100` (300k giảm 300k + ship 30k = 30k), `VALID10` trên VIP 500k (giảm 50k) (`P-C4-1` dòng 2–5).
  - **YC liên quan:** `YC-403`, `YC-404`, `YC-405`.

### [LN-403] Ràng buộc tạo và xoá voucher của Admin
- **Số lần thử lại:** 1 · **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Luật:** `discount_percent` hợp lệ trong `[1, 100]`, `code` không trùng lặp; xoá voucher yêu cầu xác nhận `window.confirm`. Hiện `admin.js:698` thiếu bước kiểm tra đầu vào trước khi insert nên các trường hợp vi phạm (`0`, `150`, trùng `VALID10`) bị DB chặn và trả HTTP `500` `"Server error"`.
  - **Phép thử đã làm:** Tạo `TEST_V15` (thành công), thử `TEST_V150`, `TEST_V0`, `VALID10` (đều trả 500 `"Server error"` và không tạo), xoá `TEST_V15` (`P-C4-2` dòng 2–4).
  - **YC liên quan:** `YC-406`, `YC-407`.

---

## 3. Nghi vấn (Work type: Nghi vấn)

### [NV-401] Voucher không được kiểm tra lại ở server khi gọi `POST /checkout` (H-02)
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Điểm chưa rõ:** `POST /checkout` nhận `discount_amount` từ request thay vì kiểm lại hiệu lực voucher tại thời điểm đặt hàng.
  - **Vì sao:** Logic kiểm tra voucher chỉ nằm trong `POST /vouchers/apply` (`vouchers.js:130-164`), không nằm trong `checkout.js`.
  - **Cách xử lý:** Phối hợp cụm C3 (`H-01`, `H-02`) khi thiết kế ca kiểm thử B6 và báo lỗi B11.
  - **Ảnh hưởng:** Có thể đặt đơn với voucher hết hạn/đã xoá (`YC-403`).
  - **YC liên quan:** `YC-403`.

### [NV-402] `POST /vouchers/apply` chấp nhận `subtotal` âm/chuỗi và lỗi 500 khi `code` là số (H-16)
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Điểm chưa rõ:** Gọi `POST /vouchers/apply` với `subtotal = -100000` trả HTTP `200` (`discount_amount: -10000`), `subtotal = "abc"` trả `200` (`discount_amount: null`), `code = 12345` trả HTTP `500`.
  - **Vì sao:** `vouchers.js:133` chỉ kiểm `!code || subtotal == null`, không kiểm `typeof code === 'string'` và `typeof subtotal === 'number' && subtotal > 0`.
  - **Cách xử lý:** Đưa vào bộ ca B6 và đối chiếu kết quả hộp trắng `WB-F01` (B7) trước khi lập Bug ở B11.
  - **Ảnh hưởng:** Sai lệch tính toán giảm giá khi gọi API (`YC-404`, `YC-405`).
  - **YC liên quan:** `YC-404`, `YC-405`.

### [NV-403] WebAdmin thiếu chức năng Sửa voucher so với báo cáo CNPM
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Điểm chưa rõ:** CNPM mục 2.1b ghi "Chỉnh sửa và xóa voucher" và `vouchers.js:89` có `PUT /admin/vouchers/:id`, nhưng giao diện `WebAdmin/src/pages/Vouchers.jsx` chỉ có nút Xoá.
  - **Vì sao:** API sửa voucher (`PUT /admin/vouchers/:id`) vẫn hoạt động ở backend vì request đi tiếp qua `vouchers.js:89` (`server.js:42`), chỉ giao diện `WebAdmin/src/pages/Vouchers.jsx` không có nút/modal sửa voucher.
  - **Cách xử lý:** Bám phạm vi backlog `US-403` ("Admin tạo và xoá voucher"), ghi nhận chênh lệch với CNPM ở báo cáo tổng kết.
  - **Ảnh hưởng:** `YC-406`.
  - **YC liên quan:** `YC-406`.

### [NV-404] `POST /admin/vouchers` thiếu validation nghiệp vụ nên trả HTTP 500 `"Server error"` (H-10)
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Điểm chưa rõ:** Khi tạo voucher `150%`, `0%`, hoặc mã trùng `VALID10`, hệ thống không báo lỗi nghiệp vụ rõ ràng (400) mà hiện alert `"Server error"` (HTTP 500).
  - **Vì sao:** `admin.js` được mount trước `vouchers.js` nên route `POST /admin/vouchers` ở `admin.js:698` (không có validation) che mất route có validation ở `vouchers.js:46-86`; đồng thời ô nhập `% Giảm` trên UI không có thuộc tính `min`/`max`.
  - **Cách xử lý:** Thiết kế ca kiểm thử biên ở B6 dựa trên `YC-407` (Có tài liệu) để kiểm chứng và báo Bug ở B11.
  - **Ảnh hưởng:** Quản trị viên không biết lý do tạo voucher thất bại (`YC-407`).
  - **YC liên quan:** `YC-407`.

### [NV-405] Vai không phải Admin gõ thẳng URL `/admin/vouchers` không bị chuyển hướng trên UI
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Điểm chưa rõ:** Đăng nhập `thukho@gmail.com` rồi gõ thẳng `/admin/vouchers`, UI vẫn dựng trang `"Quản lý mã giảm giá"` rỗng kèm nút thêm mới trong khi API trả HTTP `403`.
  - **Vì sao:** `WebAdmin/src/App.jsx:23-26` không phân quyền route theo từng vai nội bộ.
  - **Cách xử lý:** Kiểm thử cả UI và API 403 ở B6; thống nhất với Test Lead về phân loại Bug ở B11.
  - **Ảnh hưởng:** Phân quyền giao diện WebAdmin (`YC-408`).
  - **YC liên quan:** `YC-408`.

### [NV-406] Tải lại trực tiếp URL `/checkout` khi đã đăng nhập bị đẩy về `/login`
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân
- **Description:**
  - **Điểm chưa rõ:** Khi đã đăng nhập `customer@gmail.com`, nếu truy cập trực tiếp (hard reload) `http://localhost:5174/checkout` thì bị đẩy về `/login` kèm toast `"Vui lòng đăng nhập để thanh toán"`, trong khi điều hướng từ `/cart` sang `/checkout` hoạt động bình thường (`P-C4-1` dòng 2).
  - **Vì sao:** Trang `/checkout` kiểm tra state `user` trước khi `AuthContext` nạp xong phiên đăng nhập sau khi tải lại trang.
  - **Cách xử lý:** Chuyển nghi vấn cho Trương Nguyễn Chí Nguyên (chủ cụm C3 – Giỏ hàng & đặt hàng) phối hợp kiểm tra; ghi nhận ảnh hưởng tới việc áp voucher tại `/checkout`.
  - **Ảnh hưởng:** Luồng vào trang thanh toán để áp voucher (`YC-403`).
  - **YC liên quan:** `YC-403`.

---

## 4. Phiên khám phá (Work type: Phiên khám phá)

### [P-C4-1] Khám phá WebClient – Xem & Áp dụng Voucher
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân
- **Ngày:** `2026-12-19` · **Thời lượng phút:** `8`
- **Description:**
  - **Hiến chương:** `HoSo_N07/nhap/C4/B2a_hien_chuong.md` mục 2 (phủ `US-401`, `US-402`).
  - **Thời lượng thực tế:** 8 phút (16:34 – 16:41 + 1 phút kiểm API `POST /vouchers/apply` lúc 16:44).
  - **Phát hiện chính:** `/vouchers` hiện 8 mã còn hạn và ẩn `EXPIRED`, nút sao chép hoạt động đúng; áp mã trên `/checkout` xử lý đúng `MIN300` (biên 200k/300k), `CAP50` (trần 50k), `PCT100` (không trừ phí ship), `valid10` (không phân biệt hoa thường), `EXPIRED`, `KHONGTONTAI`, và tính trên tạm tính sau VIP (`500k` → giảm `50k`); `POST /vouchers/apply` không token trả 401; xác nhận H-16 (`subtotal` âm/chuỗi trả 200, `code` số trả 500); phát hiện hard reload `/checkout` đẩy về `/login` (`NV-406`).
  - **YC/NV sinh ra:** `YC-401`..`YC-405`, `LN-401`, `LN-402`, `NV-401`, `NV-402`, `NV-406`.

### [P-C4-2] Khám phá WebAdmin – Quản lý Voucher & Phân quyền
- **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân
- **Ngày:** `2026-12-19` · **Thời lượng phút:** `4`
- **Description:**
  - **Hiến chương:** `HoSo_N07/nhap/C4/B2a_hien_chuong.md` mục 3 (phủ `US-403`).
  - **Thời lượng thực tế:** 4 phút (16:41 – 16:44 + 1 phút kiểm API `cskh`/`shipper` lúc 17:10).
  - **Phát hiện chính:** `/admin/vouchers` hiện đủ 9 mã (gồm `EXPIRED`), chỉ có nút Xoá (không có Sửa – `NV-403`); tạo/xoá `TEST_V15` thành công; tạo `150%`/`0%`/trùng `VALID10` bị DB chặn nhưng trả HTTP 500 `"Server error"` thay vì 400 (`NV-404`); `thukho` gõ thẳng URL vẫn thấy khung trang rỗng kèm API 403 (`NV-405`); `customer`, `cskh`, `shipper` gọi API `GET /admin/vouchers` đều nhận HTTP 403.
  - **YC/NV sinh ra:** `YC-406`..`YC-408`, `LN-403`, `NV-403`..`NV-405`.

---

## 5. Liên kết cần tạo trên Jira
- `YC-401`..`YC-405` `relates to` `P-C4-1`
- `YC-406`..`YC-408` `relates to` `P-C4-2`
- `LN-401` `relates to` `YC-401`, `YC-406`
- `LN-402` `relates to` `YC-403`, `YC-404`, `YC-405`
- `LN-403` `relates to` `YC-406`, `YC-407`
- `NV-401` `relates to` `YC-403` · `NV-402` `relates to` `YC-404`, `YC-405` · `NV-403` `relates to` `YC-406` · `NV-404` `relates to` `YC-407` · `NV-405` `relates to` `YC-408` · `NV-406` `relates to` `YC-403`

---

## 6. Thống kê, Tự kiểm & Câu hỏi cần chốt

### Thống kê cụm C4
- **Tổng số YC:** 8 (`YC-401`..`YC-408`)
  - Theo Loại YC: `Luật nghiệp vụ` (4), `Chức năng` (2), `Bảo mật và phân quyền` (2).
  - Theo Mức tin cậy: `Có tài liệu` (5), `Suy ra từ hành vi` (2), `Phỏng đoán` (1 — `YC-405`).
  - Theo Ưu tiên kiểm thử: `Cao` (7), `Trung bình` (1).
- **LN:** 3 (`LN-401`..`LN-403`) · **NV:** 6 (`NV-401`..`NV-406`) · **Phiên khám phá:** 2 (`P-C4-1`, `P-C4-2`).

### Tự kiểm
| Tiêu chí | Đạt / Chưa | Ghi chú |
|---|---|---|
| Mọi mã đúng dải C4 (`401`..), Summary có `[mã]` | Đạt | `YC-401`..`YC-408`, `LN-401`..`LN-403`, `NV-401`..`NV-406` |
| Giá trị chọn đúng D6, mức tin cậy đúng `cau_hinh_nhom.md` mục 4 | Đạt | `YC-405` giữ `Phỏng đoán` |
| Mỗi Story (`US-401`..`US-403`) đều có YC `Bảo mật và phân quyền` | Đạt | `YC-402` (US-401, 402), `YC-408` (US-403) |
| Không có nội dung Mobile App | Đạt | Chỉ trong phạm vi WebClient/WebAdmin |

### Câu hỏi cần chốt
1. `YC-405` (H-16 – `subtotal` âm/chuỗi, `code` số) đang ở mức `Phỏng đoán`; cần đối chiếu với kết quả hộp trắng `WB-F01` của Phan Anh (B7) để thống nhất cách báo lỗi ở B11.
2. Cụm C4 chưa có căn cứ đặt ngưỡng cho YC `Phi chức năng`; nhờ nhóm chốt ở B2d.

---

## 7. Lịch sử sửa
- **2026-12-19:** Sửa theo góp ý rà soát của Đặng Hải Đăng (`B2b_yeu_cau_ra_soat.md`): (1) cập nhật giờ và `Thời lượng phút` thực tế cho `P-C4-1` (8 phút), `P-C4-2` (4 phút) khớp tệp ghi chép không chồng giờ; (2) bổ sung kiểm chứng thực tế HTTP 403 bằng `cskh@gmail.com` và `shipper@gmail.com` cho `YC-408`; (3) sửa "Vì sao" của `NV-403` (API `PUT /admin/vouchers/:id` vẫn có qua `vouchers.js:89`, chỉ WebAdmin thiếu nút Sửa); (4) tách rõ nguồn thông báo quan sát và mã HTTP đọc từ `vouchers.js:143-155` ở `YC-404`; (5) thêm `NV-406` (hard reload `/checkout` đẩy về `/login`, ghi chú phối hợp cụm C3).
