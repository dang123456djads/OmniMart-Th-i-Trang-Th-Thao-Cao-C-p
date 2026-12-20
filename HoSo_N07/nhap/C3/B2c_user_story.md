---
buoc: B2c
cum: C3
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# Bản nháp B2c – User Story cụm C3 (Giỏ hàng & đặt hàng)

> Parent chung: Epic `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`).
> Assignee: `Chí Nguyên` (Trương Nguyễn Chí Nguyên). Labels: `c3`.
> Không dùng Story point (theo `HoSo_N07/cau_hinh_nhom.md` mục 9.1). Mọi tiêu chí chấp nhận (AC) chỉ viết lại từ `YC-301`–`YC-313` và `LN-301`–`LN-304` đã đẩy Jira ở B2b (`DA_DAY_JIRA`).

---

## 1. Bảng quyết định đối chiếu backlog (`cau_hinh_nhom.md` mục 9.2)

| Mã backlog | Quyết định | Lý do |
|---|---|---|
| `US-301` | Sửa | Giữ nguyên phạm vi quản lý giỏ hàng trang giỏ hàng, sửa câu chữ vai từ "Khách" thành nhóm vai chuẩn `customer/VIP` theo quy tắc B2c (căn cứ `YC-301`, `YC-302`, `YC-303`, `LN-303`). |
| `US-302` | Sửa | Giữ nguyên phạm vi chọn và thêm địa chỉ giao hàng trên trang thanh toán, chuẩn hoá vai thành `customer/VIP` (căn cứ `YC-304`, `YC-305`, `YC-306`, `LN-304`). |
| `US-303` | Sửa | Giữ nguyên phạm vi tính phí ship biên `lỗi xử lý hệ thống.000₫`, hóa đơn chi tiết và bảo toàn giá server, chuẩn hoá vai thành `customer/VIP` (căn cứ `YC-307`, `YC-308`, `YC-309`, `LN-301`, `LN-302`). |
| `US-304` | Sửa | Giữ nguyên phạm vi đặt hàng COD/chuyển khoản và từ chối khi thiếu điều kiện, chuẩn hoá vai thành `customer/VIP` (căn cứ `YC-310`, `YC-311`, `YC-312`, `YC-313`). |

*(Không phát sinh Story mới; không có Story nào thuộc mục 9.3 ngoài phạm vi).*

---

## 2. Danh sách User Story cụm C3 (4 Story: `US-301` → `US-304`)

### US-301
- **Work type:** Story
- **Summary:** `[US-301] Là customer/VIP, tôi muốn quản lý giỏ hàng trên WebClient`
- **Trường = giá trị:** `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Câu chuyện:** Là `customer/VIP`, tôi muốn thêm biến thể sản phẩm vào giỏ hàng, chỉnh số lượng và xoá sản phẩm trên trang giỏ hàng, để chuẩn bị đúng các món cần mua trước khi thanh toán.
 - **Tiêu chí chấp nhận (4 AC):**
 - `US-301-AC1` *(Luồng chính)*: Cho trước `customer/VIP` đã đăng nhập và ở trang chi tiết sản phẩm – Khi chọn đủ biến thể (size, màu), bấm thêm vào giỏ rồi mở trang giỏ hàng, tăng số lượng hoặc bấm nút xoá – Thì hai biến thể khác nhau tách thành hai dòng riêng, số lượng và tạm tính cập nhật tức thì, bấm thùng rác xoá dòng khỏi giỏ và khi giỏ trống hiện thông báo rỗng kèm nút `Tiếp tục mua sắm` (`YC-301`).
 - `US-301-AC2` *(Luồng chính / giao diện)*: Cho trước `customer/VIP` đã có sản phẩm trong giỏ hàng giỏ hàng lưu trên trình duyệt trên WebClient – Khi tải lại trang (F5) hoặc chuyển giữa các trang mua sắm – Thì danh sách sản phẩm, số lượng trong giỏ và badge số lượng trên thanh điều hướng vẫn được giữ nguyên (`YC-302`).
 - `US-301-AC3` *(Biên / lỗi)*: Cho trước một dòng sản phẩm trong trang giỏ hàng đang có số lượng bằng `1` – Khi `customer/VIP` bấm nút giảm (`-`) xuống dưới `1` – Thì sản phẩm đó tự động bị xoá khỏi giỏ hàng không hiển thị hộp thoại xác nhận và tạm tính giảm tương ứng (`YC-301` / `LN-303`).
 - `US-301-AC4` *(Phân quyền)*: Cho trước `khách chưa đăng nhập` đang ở trang chi tiết sản phẩm hoặc trang giỏ hàng – Khi bấm nút `"Đăng nhập để mua hàng"` hoặc bấm `"Thanh toán ngay"` – Thì hệ thống chặn thao tác thêm giỏ/thanh toán, hiển thị thông báo yêu cầu đăng nhập và chuyển hướng về trang đăng nhập (`YC-303`).
 - **Trang / chức năng dịch vụ:** trang giỏ hàng, trang chi tiết sản phẩm · `bộ nhớ trình duyệt giỏ hàng lưu trên trình duyệt
 - **Ngoài phạm vi:** Giỏ hàng lưu server (giỏ hàng lưu phía máy chủ – mục 9.3, D1 Q1), ứng dụng di động Mobile App.
 - **Nghi vấn liên quan:** `NV-301`, `NV-302`, `NV-305`.
 - **Nguồn:** Quan sát `P-C3-1` dòng 1–7 (`P-C3-1_01.png`, `P-C3-1_02.png`); CNPM mục 2.1a (tr. 7), mục 5.1 (tr. 22);.

---

### US-302
- **Work type:** Story
- **Summary:** `[US-302] Là customer/VIP, tôi muốn chọn hoặc thêm địa chỉ giao hàng trên trang thanh toán
- **Trường = giá trị:** `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Câu chuyện:** Là `customer/VIP`, tôi muốn xem danh sách địa chỉ đã lưu, đổi địa chỉ giao hàng hoặc thêm địa chỉ mới ngay trên trang thanh toán, để đơn hàng được giao đến đúng người nhận và địa điểm mong muốn.
 - **Tiêu chí chấp nhận (4 AC):**
 - `US-302-AC1` *(Luồng chính)*: Cho trước `customer/VIP` đã đăng nhập có ≥ 1 địa chỉ (trong đó có địa chỉ mặc định `is_default = true`) và mở trang thanh toán – Khi danh sách địa chỉ tải từ chức năng quản lý địa chỉ giao hàng – Thì hệ thống tự động chọn sẵn địa chỉ `Mặc định` bất kể vị trí trong danh sách và cho phép bấm chuyển sang địa chỉ khác (`YC-304` / `LN-304`).
 - `US-302-AC2` *(Luồng chính)*: Cho trước `customer/VIP` đã đăng nhập mở form `"Thêm địa chỉ mới"` trên trang thanh toán – Khi nhập đủ 3 trường bắt buộc (`full_name`, `phone`, `address`) và bấm `"Lưu địa chỉ"` – Thì hệ thống lưu địa chỉ qua chức năng quản lý địa chỉ giao hàng, hiển thị toast thành công, tự chọn địa chỉ vừa tạo và tự đặt `is_default = true` nếu là địa chỉ đầu tiên của tài khoản (`YC-305` / `LN-304`).
 - `US-302-AC3` *(Biên / lỗi)*: Cho trước `customer/VIP` ở form `"Thêm địa chỉ mới"` trên trang thanh toán hoặc thực hiện chức năng quản lý địa chỉ giao hàng – Khi để trống ít nhất 1 trong 3 trường (`full_name`, `phone`, `address`) – Thì giao diện chặn gửi form bằng kiểm tra bắt buộc và dịch vụ hệ thống trả về HTTP `400` `{"message":"Missing fields"}`, không lưu địa chỉ thiếu trường (`YC-305`).
 - `US-302-AC4` *(Phân quyền)*: Cho trước `khách chưa đăng nhập` (không có phiên đăng nhập phiên đăng nhập hợp lệ) – Khi thực hiện chức năng quản lý địa chỉ giao hàng hoặc chức năng quản lý địa chỉ giao hàng – Thì backend từ chối với HTTP `từ chối do chưa đăng nhập` `{"message":"chưa đăng nhập"}`; khi đã đăng nhập, chức năng quản lý địa chỉ giao hàng chỉ trả về địa chỉ của chính `req.user.id` (`YC-306`).
 - **Trang / chức năng dịch vụ:** trang thanh toán · chức năng quản lý địa chỉ giao hàng
 - **Ngoài phạm vi:** Sửa/xoá địa chỉ (web không có chức năng – mục 9.3), ứng dụng di động Mobile App.
 - **Nghi vấn liên quan:** `NV-303`.
 - **Nguồn:** Quan sát `P-C3-1` dòng 8–11, 13 (`P-C3-1_03.png`, `P-C3-1_04.png`, `P-C3-1_05.png`); README mục Tính năng nổi bật; CNPM mục 2.1a (tr. 7), mục 2.2 (tr. 8), mục 4.3 (tr. 20);.

---

### US-303
- **Work type:** Story
- **Summary:** `[US-303] Là customer/VIP, tôi muốn thấy đúng phí vận chuyển và tổng tiền khi thanh toán`
- **Trường = giá trị:** `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Câu chuyện:** Là `customer/VIP`, tôi muốn xem hóa đơn chi tiết gồm giá gốc, ưu đãi VIP, giảm giá voucher, phí vận chuyển và tổng thanh toán chính xác trên trang thanh toán và được bảo toàn phía server, để biết rõ số tiền phải trả và tránh sai lệch khi tạo đơn.
 - **Tiêu chí chấp nhận (4 AC):**
 - `US-303-AC1` *(Luồng chính)*: Cho trước `customer/VIP` đã đăng nhập có sản phẩm trong giỏ và mở trang thanh toán – Khi hệ thống hiển thị hóa đơn chi tiết – Thì tổng giá gốc, giảm giá VIP (nếu VIP), giảm giá voucher (nếu áp), phí vận chuyển và tổng thanh toán được tính theo công thức `max(0, tạm tính sau giảm VIP + phí vận chuyển − giảm giá voucher)` (`YC-308` / `LN-302`).
 - `US-303-AC2` *(Biên / lỗi – phí ship)*: Cho trước `customer/VIP` trên trang thanh toán – Khi tạm tính sau giảm VIP bằng `499.999₫` – Thì phí vận chuyển là `30.000₫`; khi tạm tính sau giảm VIP bằng `lỗi xử lý hệ thống.000₫` hoặc `lỗi xử lý hệ thống.001₫` – Thì phí vận chuyển là `Miễn phí` (`0₫`) (`YC-307` / `LN-301`).
 - `US-303-AC3` *(Biên / lỗi – voucher 100% & tổng bằng 0)*: Cho trước `customer` trên trang thanh toán áp mã giảm 100% (`PCT100`) – Khi tạm tính là `lỗi xử lý hệ thống.000₫` (miễn phí ship) thì tổng thanh toán bằng `0₫`; khi tạm tính là `499.999₫` (phí ship `30.000₫`) thì voucher chỉ giảm `-499.999₫` trên tiền hàng và tổng thanh toán còn `30.000₫` (`YC-308` / `LN-302`).
 - `US-303-AC4` *(Phân quyền / bảo toàn dữ liệu phía server)*: Cho trước `customer/VIP` gửi yêu cầu chức năng đặt hàng có chỉnh sửa phí vận chuyển hoặc số tiền giảm giá (hoặc `voucher_code` không hợp lệ) từ phía client – Khi backend xử lý đặt hàng – Thì server phải tự tính và bảo toàn giá bán, hiệu lực VIP, phí vận chuyển và điều kiện voucher từ CSDL, không tin cậy số tiền giả mạo từ client (`YC-309`).
 - **Trang / chức năng dịch vụ:** trang thanh toán · chức năng đặt hàng
 - **Ngoài phạm vi:** Nhánh checkout lấy giỏ từ CSDL ( – D1 Q1), ứng dụng di động Mobile App.
 - **Nghi vấn liên quan:** `NV-302`, `NV-304`, `NV-305`, `NV-306`.
 - **Nguồn:** Quan sát `P-C3-2` dòng 1–2, 4–7 (`P-C3-2_01.png`–`06.png`); README mục Kiến trúc hệ thống & Tính năng nổi bật; CNPM mục 1.2 (tr. 5), mục 2.2 (tr. 8), mục 5.1 (tr. 22);.

---

### US-304
- **Work type:** Story
- **Summary:** `[US-304] Là customer/VIP, tôi muốn đặt hàng thành công hoặc bị từ chối đúng lý do`
- **Trường = giá trị:** `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Câu chuyện:** Là `customer/VIP`, tôi muốn chọn phương thức thanh toán và xác nhận đặt hàng trên trang thanh toán để tạo đơn mới khi đủ điều kiện, hoặc nhận thông báo từ chối rõ ràng khi thiếu thông tin bắt buộc.
 - **Tiêu chí chấp nhận (5 AC):**
 - `US-304-AC1` *(Luồng chính – COD)*: Cho trước `customer/VIP` đã đăng nhập, đã chọn địa chỉ giao hàng và giỏ hàng không rỗng trên trang thanh toán – Khi chọn `COD` và bấm `"Xác nhận Đặt hàng"` – Thì hệ thống tạo đơn mới trạng thái `pending` (cùng chi tiết dòng sản phẩm trong đơn hàng và `payments`), hiện toast `"Đặt hàng thành công! Cảm ơn bạn đã ủng hộ OmniMart."`, xoá rỗng giỏ hàng và chuyển về trang danh sách đơn hàng (`YC-310`).
 - `US-304-AC2` *(Luồng thay thế – Chuyển khoản ngân hàng)*: Cho trước `customer/VIP` trên trang thanh toán – Khi chọn `Chuyển khoản Ngân hàng` (`bank`) – Thì giao diện hiển thị thông tin Techcombank (STK, chủ tài khoản, nội dung `OM<6 ký tự cuối user.id>`) và khi đặt hàng thành công sẽ tạo đơn lưu `payment_method = bank`, `status = pending` (`YC-310`).
 - `US-304-AC3` *(Biên / lỗi – thiếu địa chỉ hoặc giỏ rỗng)*: Cho trước `customer/VIP` chưa chọn địa chỉ giao hàng hoặc giỏ hàng rỗng – Khi bấm `"Xác nhận Đặt hàng"` trên trang thanh toán hoặc thực hiện chức năng đặt hàng thiếu `address_id` / `items: []` – Thì hệ thống từ chối không tạo đơn, giao diện báo `"Vui lòng chọn hoặc thêm địa chỉ nhận hàng"`, dịch vụ hệ thống trả HTTP `400` (`"Missing address"` hoặc `"Cart is empty"`) (`YC-311`).
 - `US-304-AC4` *(Biên / lỗi – tồn kho)*: Cho trước biến thể sản phẩm có tồn kho `stock = 0` hoặc số lượng đặt lớn hơn `stock` hiện có – Khi `customer/VIP` thực hiện đặt hàng – Thì hệ thống từ chối đặt vượt tồn kho, và khi đặt hợp lệ phải trừ `stock` tương ứng sau khi tạo đơn (`YC-312`) `(Phỏng đoán – NV-308)`.
 - `US-304-AC5` *(Phân quyền)*: Cho trước `khách chưa đăng nhập` – Khi truy cập trực tiếp trang thanh toán thì bị chuyển về trang đăng nhập kèm thông báo `"Vui lòng đăng nhập để thanh toán"`; khi gọi trực tiếp chức năng đặt hàng không có phiên đăng nhập hợp lệ thì backend trả HTTP `từ chối do chưa đăng nhập` `{"message":"chưa đăng nhập"}` (`YC-313`).
 - **Trang / chức năng dịch vụ:** trang thanh toán, trang danh sách đơn hàng · chức năng đặt hàng
 - **Ngoài phạm vi:** Nhánh checkout lấy giỏ từ CSDL ( – D1 Q1), khách xác nhận nhận hàng (chức năng quản lý đơn hàng – mục 9.3), ứng dụng di động Mobile App.
 - **Nghi vấn liên quan:** `NV-307`, `NV-308`, `NV-309`.
 - **Nguồn:** Quan sát `P-C3-1` dòng 2, 8, 10 (`P-C3-1_03.png`) và `P-C3-2` dòng 3, 8–11 (`P-C3-2_07.png`–`09.png`); README mục Tính năng nổi bật; CNPM mục 2.1a (tr. 7), mục 2.2 (tr. 8), mục 4.3 (tr. 20);.

---

## 3. Kiểm INVEST cho từng User Story

| Mã US | Độc lập (I) | Thương lượng được (N) | Có giá trị (V) | Ước lượng được (E) | Nhỏ (S) | Kiểm thử được (T) |
|---|---|---|---|---|---|---|
| `US-301` | Đạt – kiểm thử riêng được giỏ hàng trên trang giỏ hàng mà không cần đặt đơn | Đạt – tập trung hành vi giỏ hàng, chi tiết UI (hiển thị size/màu) còn mở qua `NV-302` | Đạt – giúp khách chuẩn bị đúng sản phẩm/số lượng trước khi mua | Đạt – phạm vi rõ (1 trang giỏ hàng + `CartContext`) | Đạt – 4 AC, 3 YC | Đạt – mọi AC có điều kiện Cho trước/Khi/Thì đo được |
| `US-302` | Đạt – kiểm thử riêng luồng tải/chọn/thêm địa chỉ độc lập với tạo đơn | Đạt – mở rộng kiểm tra định dạng SĐT/khoảng trắng qua `NV-303` | Đạt – đảm bảo giao đúng địa chỉ người nhận | Đạt – 2 chức năng dịch vụ chức năng quản lý địa chỉ giao hàng và khối địa chỉ trang thanh toán | Đạt – 4 AC, 3 YC | Đạt – kiểm chứng trực tiếp bằng UI và mã HTTP `400trang chủ401` |
| `US-303` | Đạt – kiểm thử riêng cách tính phí ship, tổng tiền và bảo toàn giá | Đạt – cách xử lý lệch VIP hết hạn và đồng bộ giá được nêu ở `NV-304`, `NV-305` | Đạt – minh bạch chi phí cho khách và chống gian lận giá | Đạt – công thức và mốc biên `lỗi xử lý hệ thống.000₫` rõ ràng | Đạt – 4 AC, 3 YC | Đạt – có mốc biên cụ thể (`499.999/lỗi xử lý hệ thống.000/lỗi xử lý hệ thống.001`) và kiểm tra dữ liệu phản hồi đơn |
| `US-304` | Đạt – kiểm thử luồng xác nhận đặt hàng cuối từ dữ liệu seed/giỏ sẵn | Đạt – quy tắc trừ tồn kho mở qua `NV-308` (`Phỏng đoán`) | Đạt – hoàn tất giao dịch mua hàng của khách | Đạt – 1 chức năng dịch vụ chức năng đặt hàng và 2 phương thức COD/bank | Đạt – 5 AC, 4 YC | Đạt – mọi AC có kết quả quan sát rõ (toast, URL, đơn `pending`, HTTP `400trang chủ401`) |

---

## 4. Liên kết cần tạo trên Jira

| Nguồn | Loại liên kết | Đích |
|---|---|---|
| `US-301` | `relates to` | `YC-301`, `YC-302`, `YC-303`, `P-C3-1` |
| `US-302` | `relates to` | `YC-304`, `YC-305`, `YC-306`, `P-C3-1` |
| `US-303` | `relates to` | `YC-307`, `YC-308`, `YC-309`, `P-C3-2` |
| `US-304` | `relates to` | `YC-310`, `YC-311`, `YC-312`, `YC-313`, `P-C3-1`, `P-C3-2` |

*(Tổng: 4 Story tạo mới + 18 liên kết `relates to` = 22 thao tác khi chạy J-PUSH).*

---

## 5. Bảng phủ YC → US (cụm C3)

| Mã YC | Loại YC | Mức tin cậy | Thuộc Story (US) | Ghi chú |
|---|---|---|---|---|
| `YC-301` | Chức năng | Có tài liệu | `US-301` (`AC1`, `AC3`) | Đã phủ |
| `YC-302` | Giao diện | Suy ra từ hành vi | `US-301` (`AC2`) | Đã phủ |
| `YC-303` | Bảo mật và phân quyền | Suy ra từ hành vi | `US-301` (`AC4`) | Đã phủ |
| `YC-304` | Chức năng | Có tài liệu | `US-302` (`AC1`) | Đã phủ |
| `YC-305` | Chức năng | Suy ra từ hành vi | `US-302` (`AC2`, `AC3`) | Đã phủ |
| `YC-306` | Bảo mật và phân quyền | Suy ra từ hành vi | `US-302` (`AC4`) | Đã phủ |
| `YC-307` | Luật nghiệp vụ | Đã kiểm chứng | `US-303` (`AC2`) | Đã phủ |
| `YC-308` | Luật nghiệp vụ | Có tài liệu | `US-303` (`AC1`, `AC3`) | Đã phủ |
| `YC-309` | Bảo mật và phân quyền | Có tài liệu | `US-303` (`AC4`) | Đã phủ |
| `YC-310` | Chức năng | Có tài liệu | `US-304` (`AC1`, `AC2`) | Đã phủ |
| `YC-311` | Luật nghiệp vụ | Suy ra từ hành vi | `US-304` (`AC3`) | Đã phủ |
| `YC-312` | Luật nghiệp vụ | Phỏng đoán | `US-304` (`AC4`) | Đã phủ *(ghi rõ Phỏng đoán – NV-308)* |
| `YC-313` | Bảo mật và phân quyền | Suy ra từ hành vi | `US-304` (`AC5`) | Đã phủ |

---

## 6. Thống kê, tự kiểm & câu hỏi cần chốt

### Thống kê cụm C3
- **Số User Story:** `4` (`US-301` → `US-304`).
- **Tổng số AC:** `17` (`US-301`: 4, `US-302`: 4, `US-303`: 4, `US-304`: 5 — mỗi US đều nằm trong khoảng 3–6 AC).
- **Tỷ lệ phủ YC:** `13 / 13` YC của cụm C3 (`100%`), không có YC nào bị bỏ sót.

### Bảng tự kiểm (theo Prompt B2c & D5 mục 12)

| # | Tiêu chí kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đối chiếu đủ 4 Story backlog mục 9.2, có bảng quyết định và lý do | Đạt | Mục 1 |
| 2 | Vai dùng đúng danh sách cho phép (`customer/VIP`, `khách chưa đăng nhập`), không dùng Story point | Đạt | Đã kiểm cả 4 Story |
| 3 | Mỗi US có 3–6 AC dạng Cho trước/Khi/Thì, đủ 3 loại AC bắt buộc (luồng chính, biên/lỗi, phân quyền) | Đạt | 4–5 AC/US |
| 4 | Mọi AC chỉ viết lại từ YC/LN đã có ở B2b, không bịa hành vi mới; AC từ YC Phỏng đoán ghi rõ `(Phỏng đoán – NV-308)` | Đạt | `US-304-AC4` |
| 5 | Có kiểm INVEST cho từng US, bảng liên kết `US ↔ YC/P` và bảng phủ 100% YC → US | Đạt | Mục 3, 4, 5 |
| 6 | Không đưa Mobile App hay chức năng mục 9.3 vào Story | Đạt | Đã nêu rõ ở mục "Ngoài phạm vi" từng US |

### Nguồn đã đọc
- `HoSo_N07/toi.local.md`, `HoSo_N07/cau_hinh_nhom.md` (mục 1, 2, 9), `HoSo_N07/jira/jira_config.md`
- `HoSo_N07/nhap/C3/B2b_yeu_cau.md` (`DA_DAY_JIRA`), `B2a_hien_chuong.md`, `B2a_ghi_chep_P-C3-1.md`, `B2a_ghi_chep_P-C3-2.md`
- (`OMNI-62`, `OMNI-158`–`OMNI-185`)
- `testing-deliverables-workflow-v2.md` (mục B2c, D3, D5, D6)

### Câu hỏi cần chốt
- Không có câu hỏi mới ở B2c (các điểm mở về `YC-312` Phỏng đoán và YC Phi chức năng đã được ghi nhận ở `B2b_yeu_cau.md`).
