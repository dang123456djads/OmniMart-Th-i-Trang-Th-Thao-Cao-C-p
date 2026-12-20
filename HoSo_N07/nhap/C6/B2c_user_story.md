---
buoc: B2c
cum: C6
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B2c – User Story – Cụm C6 (VIP)

> Parent chung: Epic `[C6] VIP` (`OMNI-65`). Assignee: `Phan Anh Nguyễn` (Nguyễn Phan Anh). Labels: `c6`.
> Mọi tiêu chí chấp nhận (AC) chỉ viết lại từ `YC-601`–`YC-609` và `LN-601`–`LN-603` đã đẩy Jira (`OMNI-196`–`OMNI-216`).

---

## 1. Bảng quyết định theo backlog (`cau_hinh_nhom.md` mục 9.2)

| Mã backlog | Quyết định | Lý do |
|---|---|---|
| `US-601` | Giữ | Đầy đủ căn cứ từ `YC-601`, `YC-602`, `LN-601` và quan sát `P-C6-1`. |
| `US-602` | Giữ | Đầy đủ căn cứ từ `YC-603`, `YC-604`, `YC-605`, `LN-602` và quan sát `P-C6-1`, `P-C6-2`. |
| `US-603` | Giữ | Đầy đủ căn cứ từ `YC-606`, `YC-607`, `YC-608`, `YC-609`, `LN-603` và quan sát `P-C6-2`. |

---

## 2. Danh sách User Story (3 Story: `US-601` → `US-603`)

### US-601
- **Work type:** Story
- **Summary:** `[US-601] Là customer, tôi muốn nâng cấp gói thành viên VIP 30 ngày trên trang hồ sơ`
- **Trường = giá trị:** `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP` (`OMNI-65`)
- **Labels:** `c6`
- **Description:**
 - **Câu chuyện:** Là customer, tôi muốn xem trạng thái gói thành viên và nâng cấp lên gói VIP 30 ngày trên trang hồ sơ cá nhân, để được kích hoạt đặc quyền mua sắm VIP cho tài khoản của mình.
 - **Tiêu chí chấp nhận:**
 - `US-601-AC1` *(Luồng chính)*: Cho trước tài khoản customer đang ở gói Standard (`membership_type = 'normal'`) đã đăng nhập – Khi mở trang hồ sơ cá nhân → tab "Gói thành viên VIP" và bấm `"Nâng cấp ngay"` (chức năng nâng cấp VIP) – Thì hệ thống báo thành công, chuyển trạng thái sang `"Thành viên VIP"` với thời hạn hiệu lực VIP = ngày nâng cấp + 30 ngày`, tạo bản ghi `subscriptions` (`amount: 99000`, `status: 'active'`) và giữ nguyên sau khi tải lại trang (`YC-601`, `LN-601`).
 - `US-601-AC2` *(Biên/lỗi)*: Cho trước tài khoản đang là VIP còn hạn sử dụng – Khi thực hiện chức năng nâng cấp VIP – Thì hệ thống ghi nhận đúng quy tắc thời hạn 30 ngày từ thời điểm nâng cấp và không gây lỗi máy chủ (ghi nhận nghi vấn `NV-601` về việc ghi đè làm mất ngày còn lại và không qua bước thanh toán) (`YC-601`, `LN-601`).
 - `US-601-AC3` *(Phân quyền & bảo mật)*: Cho trước khách chưa đăng nhập (không có phiên đăng nhập hợp lệ) – Khi thực hiện chức năng nâng cấp VIP – Thì backend từ chối với HTTP `từ chối do chưa đăng nhập`; đồng thời khi tài khoản hợp lệ gọi dịch vụ hệ thống, chỉ vai `customer` được phép sử dụng và phản hồi không được trả kèm trường `password` (`YC-602`).
 - **Trang / chức năng dịch vụ:** trang hồ sơ cá nhân · chức năng nâng cấp VIP, chức năng hồ sơ cá nhân
 - **Ngoài phạm vi:** Mobile App; thanh toán thật qua cổng ngân hàng.
 - **Nghi vấn liên quan:** `NV-601`, `NV-602`, `NV-607`.
 - **Nguồn:** README mục Tính năng nổi bật; CNPM mục 1.2 (tr. 5), mục 2.1a (tr. 7), mục 4.3 (tr. 20); Quan sát `P-C6-1` dòng 7–9;.

### US-602
- **Work type:** Story
- **Summary:** `[US-602] Là VIP, tôi muốn thấy giá và khu vực ưu đãi VIP còn hạn, trong khi tài khoản không phải VIP hoặc VIP hết hạn thì không được hưởng`
- **Trường = giá trị:** `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP` (`OMNI-65`)
- **Labels:** `c6`
- **Description:**
 - **Câu chuyện:** Là VIP, tôi muốn xem khu vực ưu đãi độc quyền trang ưu đãi dành riêng cho VIP và thấy nổi bật "Giá VIP của bạn" trên trang chi tiết sản phẩm khi gói còn hạn (và mất ưu đãi kèm khả năng gia hạn khi hết hạn), để biết chính xác quyền lợi VIP của mình.
 - **Tiêu chí chấp nhận:**
 - `US-602-AC1` *(Luồng chính)*: Cho trước tài khoản VIP còn hạn (`membership_type = 'vip'` và thời hạn hiệu lực VIP > hiện tại`) đã đăng nhập – Khi mở trang ưu đãi dành riêng cho VIP – Thì khu vực "Thế Giới Ưu Đãi VIP" được mở khoá và hiển thị danh sách sản phẩm ưu đãi kèm giá gốc và giá VIP (`YC-603`, `LN-602`).
 - `US-602-AC2` *(Luồng chính & biên)*: Cho trước tài khoản VIP còn hạn mở trang chi tiết sản phẩm – Khi sản phẩm có `vip_price` – Thì giá gốc bị gạch ngang và hiển thị nổi bật giá VIP kèm nhãn `"Giá VIP của bạn"`; Khi sản phẩm có `vip_price = null` – Thì chỉ hiển thị giá gốc và không hiện badge VIP (`YC-604`).
 - `US-602-AC3` *(Biên/lỗi – VIP hết hạn)*: Cho trước tài khoản VIP đã hết hạn (thời hạn VIP đã hết) – Khi mở trang hồ sơ cá nhân, trang ưu đãi dành riêng cho VIP, trang chi tiết sản phẩm – Thì tài khoản không còn được hưởng ưu đãi VIP (bị khoá trang ưu đãi dành riêng cho VIP, không hiện `"Giá VIP của bạn"`) và được phép gia hạn lại gói VIP 30 ngày (`YC-605`, `LN-602`).
 - `US-602-AC4` *(Phân quyền)*: Cho trước khách chưa đăng nhập hoặc customer thường (`membership_type = 'normal'`) – Khi mở trang ưu đãi dành riêng cho VIP – Thì khu vực ưu đãi bị khoá, hiển thị nút `"Đăng Nhập Để Trở Thành VIP"` (chuyển trang đăng nhập) với khách chưa đăng nhập hoặc nút `"Nâng Cấp VIP Ngay (99K/Tháng)"` (chuyển trang hồ sơ cá nhân) với customer thường (`YC-603`).
 - **Trang / chức năng dịch vụ:** trang ưu đãi dành riêng cho VIP, trang chi tiết sản phẩm, trang hồ sơ cá nhân · chức năng xem sản phẩm, chức năng xem sản phẩm
 - **Ngoài phạm vi:** Mobile App; quản trị giá sản phẩm trên WebAdmin (thuộc C2).
 - **Nghi vấn liên quan:** `NV-603`, `NV-604`, `NV-606`.
 - **Nguồn:** README mục Tính năng nổi bật; CNPM mục 2.1a (tr. 7), mục 3.3 (tr. 12), mục 5.1 (tr. 22); Quan sát `P-C6-1` dòng 1–7, `P-C6-2` dòng 7;.

### US-603
- **Work type:** Story
- **Summary:** `[US-603] Là VIP, tôi muốn được tính đúng giá VIP và phí vận chuyển nhất quán giữa giao diện và server khi thanh toán`
- **Trường = giá trị:** `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP` (`OMNI-65`)
- **Labels:** `c6`
- **Description:**
 - **Câu chuyện:** Là VIP, tôi muốn trang thanh toán tự động tính giá VIP, áp voucher trên tạm tính sau giảm VIP và lưu tổng tiền đơn hàng khớp hoàn toàn với backend, để yên tâm thanh toán đúng số tiền hiển thị.
 - **Tiêu chí chấp nhận:**
 - `US-603-AC1` *(Luồng chính)*: Cho trước tài khoản VIP còn hạn có sản phẩm có `vip_price` trong giỏ hàng – Khi mở trang thanh toán, áp voucher hợp lệ (VD `VALID10`) và đặt hàng COD – Thì hệ thống trừ đúng dòng `Đặc quyền VIP`, tính voucher trên tạm tính sau giảm VIP và lưu đơn hàng có `total_price` khớp tổng thanh toán hiển thị trên trang thanh toán (`YC-606`, `LN-603`).
 - `US-603-AC2` *(Biên phí ship VIP)*: Cho trước tài khoản VIP còn hạn mở trang thanh toán – Khi tạm tính sau giảm VIP là `499.999₫` – Thì phí vận chuyển là `30.000₫`; Khi tạm tính sau giảm VIP là `lỗi xử lý hệ thống.000₫` hoặc `lỗi xử lý hệ thống.001₫` – Thì phí vận chuyển là `Miễn phí` (`0₫`) (`YC-609`, `LN-603`).
 - `US-603-AC3` *(Biên/lỗi – nhất quán FE/BE)*: Cho trước tài khoản VIP còn hạn mua sản phẩm có `vip_price = null` hoặc biến thể có giá khác giá gốc – Khi đặt hàng qua trang thanh toán – Thì tổng thanh toán hiển thị trên giao diện phải khớp chính xác với `total_price` do backend chức năng đặt hàng lưu trong CSDL (`YC-607`, `LN-603`).
 - `US-603-AC4` *(Biên/lỗi – VIP hết hạn)*: Cho trước tài khoản VIP hết hạn (thời hạn VIP đã hết) đặt hàng trên trang thanh toán – Khi xác nhận đặt hàng – Thì giao diện và backend đều không áp giảm VIP và cùng tính giá gốc thống nhất (`YC-605`, `YC-607`, `LN-602`).
 - `US-603-AC5` *(Phân quyền & bảo toàn giá)*: Cho trước khách chưa đăng nhập truy cập trang thanh toán hoặc thực hiện chức năng đặt hàng không phiên đăng nhập – Thì bị chuyển trang đăng nhập hoặc trả HTTP `từ chối do chưa đăng nhập`; Khi customer thường đặt hàng hoặc gửi giá `item.price` giả mạo lên chức năng đặt hàng – Thì backend bỏ qua giá client, không áp giá VIP cho customer thường và luôn tính theo giá CSDL (`YC-608`).
 - **Trang / chức năng dịch vụ:** trang thanh toán, trang danh sách đơn hàng · chức năng đặt hàng, chức năng quản lý đơn hàng
 - **Ngoài phạm vi:** Mobile App; nhánh checkout lấy giỏ từ CSDL (giỏ hàng lưu phía máy chủ); giả mạo phí vận chuyển/số tiền giảm giá (thuộc `US-303`/C3).
 - **Nghi vấn liên quan:** `NV-603`, `NV-604`, `NV-605`, `NV-606`, `NV-607`.
 - **Nguồn:** README mục Kiến trúc & Tính năng nổi bật; CNPM mục 1.2 (tr. 5), mục 2.2 (tr. 8); Quan sát `P-C6-2` dòng 1–8;.

---

## 3. Kiểm tra INVEST

| US | Độc lập (I) | Thương lượng được (N) | Có giá trị (V) | Ước lượng được (E) | Nhỏ (S) | Kiểm thử được (T) | Ghi chú |
|---|---|---|---|---|---|---|---|
| `US-601` | Đạt | Đạt | Đạt | Đạt | Đạt (3 AC) | Đạt | Luồng nâng VIP tách bạch, kiểm trực tiếp trên trang hồ sơ cá nhân và dịch vụ hệ thống |
| `US-602` | Đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt | Kiểm hiển thị & phân quyền VIP trên trang ưu đãi dành riêng cho VIP, trang chi tiết sản phẩm |
| `US-603` | Đạt | Đạt | Đạt | Đạt | Đạt (5 AC) | Đạt | Kiểm tính giá VIP, biên ship 500k và đối chiếu FE–BE ở trang thanh toán |

---

## 4. Liên kết cần tạo trên Jira

| Nguồn | Loại liên kết | Đích |
|---|---|---|
| `US-601` | `relates to` | `YC-601`, `YC-602`, `P-C6-1` |
| `US-602` | `relates to` | `YC-603`, `YC-604`, `YC-605`, `P-C6-1`, `P-C6-2` |
| `US-603` | `relates to` | `YC-605`, `YC-606`, `YC-607`, `YC-608`, `YC-609`, `P-C6-2` |

---

## 5. Bảng phủ YC → US (Cụm C6)

| Mã YC | Loại YC | Thuộc Story |
|---|---|---|
| `YC-601` | Chức năng | `US-601` |
| `YC-602` | Bảo mật và phân quyền | `US-601` |
| `YC-603` | Bảo mật và phân quyền | `US-602` |
| `YC-604` | Giao diện | `US-602` |
| `YC-605` | Luật nghiệp vụ | `US-602`, `US-603` |
| `YC-606` | Chức năng | `US-603` |
| `YC-607` | Luật nghiệp vụ | `US-603` |
| `YC-608` | Bảo mật và phân quyền | `US-603` |
| `YC-609` | Luật nghiệp vụ | `US-603` |

---

## 6. Thống kê, tự kiểm & câu hỏi cần chốt

- **Thống kê:** `3` User Story (`US-601`–`US-603`) · `12` AC (`US-601`: 3, `US-602`: 4, `US-603`: 5) · YC được phủ: **`9/9` (100%)**.
- **Tự kiểm:** Mọi Story có 3–5 AC, đủ 3 loại AC bắt buộc (luồng chính, biên/lỗi, phân quyền); mọi AC chỉ trích `YC-601`–`YC-609` / `LN-601`–`LN-603` đã có; không có Mobile App hay mục 9.3; INVEST đạt 3/3.
- **Nguồn đã đọc:** `HoSo_N07/cau_hinh_nhom.md` (mục 1, 2, 9), `HoSo_N07/nhap/C6/B2b_yeu_cau.md` (`DA_DAY_JIRA`), `B2a_hien_chuong.md`, `B2a_ghi_chep_P-C6-1.md`, `B2a_ghi_chep_P-C6-2.md`.
- **Câu hỏi cần chốt:** Không có (mọi YC cần thiết cho AC luồng chính, biên/lỗi, phân quyền đều đã có đủ ở B2b).
