---
buoc: B4
cum: C3
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# Bản nháp B4 – Kịch bản kiểm thử cụm C3 (Giỏ hàng & đặt hàng)

> Parent chung: Epic `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`).
> Assignee: `Chí Nguyên` (Trương Nguyễn Chí Nguyên). Labels: `c3`.
> Giá trị trường `Kỹ thuật` (Checkboxes) và `Ưu tiên kiểm thử` (Dropdown) tuân thủ đúng bảng D6 của `testing-deliverables-workflow-v2.md`.

---

## 1. Danh sách Kịch bản kiểm thử (12 KB: `KB-301` → `KB-312`)

### KB-301
- **Work type:** Kịch bản
- **Summary:** `[KB-301] Thêm biến thể vào giỏ, điều chỉnh số lượng và xoá sản phẩm trên trang giỏ hàng
- **Trường = giá trị:** `Kỹ thuật = Lớp tương đương và giá trị biên`; `Số ca dự kiến = 3`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Tình huống:** Khách hàng thêm hai biến thể khác nhau của cùng sản phẩm vào giỏ, tăng/giảm số lượng, giảm số lượng từ `1` xuống `0` (tự xoá theo `LN-303`) và xoá toàn bộ để kiểm tra trạng thái giỏ trống trên trang giỏ hàng.
 - **Vai:** `customer`, `VIP`
 - **US và tiêu chí chấp nhận liên quan:** `US-301` (`US-301-AC1`, `US-301-AC3`)
 - **YC liên quan:** `YC-301`
 - **Lý do chọn kỹ thuật:** Số lượng sản phẩm có miền số nguyên dương với biên dưới `1` (dưới biên `0` kích hoạt tự xoá) và các lớp thao tác giỏ hàng (thêm mới, cộng dồn, xoá, giỏ rỗng).
 - **Cách tính số ca dự kiến (3):** 1 ca luồng chính (thêm 2 biến thể tách dòng + tăng SL + xoá thùng rác) + 1 ca biên giảm SL `1 → 0` tự xoá + 1 ca trạng thái giỏ rỗng.

### KB-302
- **Work type:** Kịch bản
- **Summary:** `[KB-302] Duy trì giỏ hàng bộ nhớ trình duyệt khi tải lại trang, đổi tài khoản và đổi giá sản phẩm`
- **Trường = giá trị:** `Kỹ thuật = Đoán lỗi, Chuyển trạng thái`; `Số ca dự kiến = 3`; `Ưu tiên kiểm thử = Trung bình`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Tình huống:** Kiểm tra khả năng lưu bền vững của giỏ hàng giỏ hàng lưu trên trình duyệt khi nhấn F5, khi đăng xuất chuyển sang tài khoản khác (`NV-301`) và khi Admin thay đổi giá sản phẩm trong lúc hàng đã nằm trong giỏ (``, `NV-305`).
 - **Vai:** `customer`, `admin` (thay đổi giá nền)
 - **US và tiêu chí chấp nhận liên quan:** `US-301` (`US-301-AC2`)
 - **YC liên quan:** `YC-302`
 - **Lý do chọn kỹ thuật:** Có chuyển trạng thái phiên (đăng nhập → F5 → đăng xuất → đăng nhập tài khoản khác) và gắn trực tiếp giả thuyết D7 (``) cùng nghi vấn rò rỉ giỏ hàng (`NV-301`).
 - **Cách tính số ca dự kiến (3):** 1 ca F5 giữ nguyên giỏ + 1 ca chuyển tài khoản kiểm tra rò rỉ giỏ hàng lưu trên trình duyệt + 1 ca Admin đổi giá kiểm tra lệch giá giỏ ``.

### KB-303
- **Work type:** Kịch bản
- **Summary:** `[KB-303] Chặn khách chưa đăng nhập thêm vào giỏ và chuyển thanh toán từ trang giỏ hàng
- **Trường = giá trị:** `Kỹ thuật = Lớp tương đương`; `Số ca dự kiến = 2`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Tình huống:** Khách chưa đăng nhập thử bấm nút mua hàng trên trang chi tiết sản phẩm và bấm `"Thanh toán ngay"` trên trang giỏ hàng để kiểm tra cơ chế chặn và điều hướng về trang đăng nhập.
 - **Vai:** `khách chưa đăng nhập`
 - **US và tiêu chí chấp nhận liên quan:** `US-301` (`US-301-AC4`)
 - **YC liên quan:** `YC-303`
 - **Lý do chọn kỹ thuật:** Chia lớp tương đương theo trạng thái xác thực (chưa đăng nhập trên 2 điểm vào: trang chi tiết sản phẩm và trang giỏ hàng).
 - **Cách tính số ca dự kiến (2):** 1 ca chưa đăng nhập bấm mua ở trang chi tiết sản phẩm + 1 ca chưa đăng nhập bấm thanh toán ở trang giỏ hàng.

### KB-304
- **Work type:** Kịch bản
- **Summary:** `[KB-304] Hiển thị, tự chọn địa chỉ mặc định và đổi địa chỉ giao hàng trên trang thanh toán
- **Trường = giá trị:** `Kỹ thuật = Lớp tương đương`; `Số ca dự kiến = 2`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Tình huống:** Kiểm tra tải danh sách địa chỉ từ chức năng quản lý địa chỉ giao hàng trên trang thanh toán cho tài khoản có nhiều địa chỉ (tự chọn `is_default = true` theo `LN-304` và chuyển chọn sang địa chỉ phụ) và tài khoản chưa có địa chỉ (`noaddress@gmail.com`).
 - **Vai:** `customer`, `VIP`
 - **US và tiêu chí chấp nhận liên quan:** `US-302` (`US-302-AC1`)
 - **YC liên quan:** `YC-304`
 - **Lý do chọn kỹ thuật:** Phân lớp tương đương theo số lượng địa chỉ của tài khoản (`≥ 2` có mặc định vs `0` địa chỉ).
 - **Cách tính số ca dự kiến (2):** 1 ca có 2 địa chỉ (tự chọn mặc định + đổi sang phụ) + 1 ca tài khoản 0 địa chỉ.

### KB-305
- **Work type:** Kịch bản
- **Summary:** `[KB-305] Thêm địa chỉ giao hàng mới với đầu vào hợp lệ, thiếu trường và sai định dạng`
- **Trường = giá trị:** `Kỹ thuật = Lớp tương đương, Đoán lỗi`; `Số ca dự kiến = 4`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Tình huống:** Thêm địa chỉ mới trên form trang thanh toán và qua chức năng quản lý địa chỉ giao hàng với dữ liệu hợp lệ (địa chỉ đầu tiên tự đặt `is_default = true` theo `LN-304`), thiếu trường bắt buộc, chuỗi toàn khoảng trắng `" "` và SĐT sai định dạng `"abc"` (`NV-303`).
 - **Vai:** `customer`, `VIP`
 - **US và tiêu chí chấp nhận liên quan:** `US-302` (`US-302-AC2`, `US-302-AC3`)
 - **YC liên quan:** `YC-305`
 - **Lý do chọn kỹ thuật:** Kết hợp lớp tương đương hợp lệ/thiếu trường và đoán lỗi đối với thiếu `trim` và thiếu kiểm tra định dạng SĐT (`NV-303`).
 - **Cách tính số ca dự kiến (4):** 1 ca hợp lệ (địa chỉ đầu tiên) + 1 ca thiếu trường UI/dịch vụ hệ thống (`400`) + 1 ca toàn khoảng trắng + 1 ca SĐT không phải số (`"abc"`).

### KB-306
- **Work type:** Kịch bản
- **Summary:** `[KB-306] Phân quyền truy cập chức năng quản lý địa chỉ giao hàng khi chưa đăng nhập và theo chủ sở hữu`
- **Trường = giá trị:** `Kỹ thuật = Lớp tương đương`; `Số ca dự kiến = 2`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Tình huống:** Kiểm tra chặn truy cập trái phép khi thực hiện chức năng quản lý địa chỉ giao hàng và chức năng quản lý địa chỉ giao hàng không có phiên đăng nhập phiên đăng nhập (`từ chối do chưa đăng nhập`), và xác minh tài khoản đã đăng nhập chỉ nhìn thấy địa chỉ thuộc `req.user.id` của chính mình.
 - **Vai:** `khách chưa đăng nhập`, `customer`
 - **US và tiêu chí chấp nhận liên quan:** `US-302` (`US-302-AC4`)
 - **YC liên quan:** `YC-306`
 - **Lý do chọn kỹ thuật:** Phân lớp tương đương theo quyền xác thực (không phiên đăng nhập vs phiên đăng nhập hợp lệ của 2 tài khoản khác nhau).
 - **Cách tính số ca dự kiến (2):** 1 ca không phiên đăng nhập gọi `GET` & chức năng quản lý địa chỉ giao hàng (`từ chối do chưa đăng nhập`) + 1 ca đối chiếu danh sách địa chỉ cô lập giữa `customer` và `vip`.

### KB-307
- **Work type:** Kịch bản
- **Summary:** `[KB-307] Tính phí vận chuyển quanh biên lỗi xử lý hệ thống.000₫ sau giảm VIP cho khách thường và VIP`
- **Trường = giá trị:** `Kỹ thuật = Lớp tương đương và giá trị biên`; `Số ca dự kiến = 6`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Tình huống:** Kiểm tra ngưỡng miễn phí vận chuyển `lỗi xử lý hệ thống.000₫` (tính trên tạm tính sau giảm VIP theo `LN-301`, giả thuyết ``) tại đúng 3 điểm biên `499.999₫`, `lỗi xử lý hệ thống.000₫`, `lỗi xử lý hệ thống.001₫` cho cả tài khoản thường (`customer`) và tài khoản VIP (`vip`), đồng thời đối chiếu sự nhất quán hiển thị giữa trang giỏ hàng và trang thanh toán (`NV-302`).
 - **Vai:** `customer`, `VIP`
 - **US và tiêu chí chấp nhận liên quan:** `US-303` (`US-303-AC2`)
 - **YC liên quan:** `YC-307`
 - **Lý do chọn kỹ thuật:** Ngưỡng số học rời rạc bước nhảy `1₫` quanh mốc `lỗi xử lý hệ thống.000₫` đòi hỏi phân tích giá trị biên 3 điểm (dưới, tại, trên) trên cả 2 lớp người dùng.
 - **Cách tính số ca dự kiến (6):** 2 nhóm người dùng (thường, VIP) × 3 điểm biên (`499.999`, `lỗi xử lý hệ thống.000`, `lỗi xử lý hệ thống.001`) = `6` ca.

### KB-308
- **Work type:** Kịch bản
- **Summary:** `[KB-308] Tính tổng thanh toán hóa đơn kết hợp VIP (còn/hết hạn), phí ship và voucher 100%`
- **Trường = giá trị:** `Kỹ thuật = Bảng quyết định, Giá trị biên`; `Số ca dự kiến = 4`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Tình huống:** Kiểm tra tổ hợp công thức tổng thanh toán `max(0, tạm tính sau VIP + phí ship − giảm giá voucher)` (`LN-302`) khi kết hợp trạng thái VIP (thường / VIP còn hạn / VIP hết hạn – `NV-304`), phí ship (`0₫` / `30.000₫`) và voucher (`không` / `VALID10` / `PCT100` ở biên tổng `0₫` và `30.000₫`).
 - **Vai:** `customer`, `VIP`
 - **US và tiêu chí chấp nhận liên quan:** `US-303` (`US-303-AC1`, `US-303-AC3`)
 - **YC liên quan:** `YC-308`
 - **Lý do chọn kỹ thuật:** Nhiều điều kiện kết hợp đồng thời (loại thành viên × ngưỡng ship × loại voucher) cần Bảng quyết định (chi tiết ở B5) kết hợp biên tổng tiền bằng `0₫`.
 - **Cách tính số ca dự kiến (4):** 1 ca tổ hợp chuẩn (VIP còn hạn + voucher + ship) + 1 ca biên `lỗi xử lý hệ thống.000₫ + PCT100 = 0₫` + 1 ca biên `499.999₫ + PCT100 = 30.000₫` + 1 ca VIP hết hạn so sánh trang thanh toán với đơn lưu trên server.

### KB-309
- **Work type:** Kịch bản
- **Summary:** `[KB-309] Bảo toàn giá bán, phí vận chuyển và xác thực voucher phía server trên chức năng đặt hàng
- **Trường = giá trị:** `Kỹ thuật = Đoán lỗi`; `Số ca dự kiến = 2`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Tình huống:** Gọi trực tiếp chức năng đặt hàng với tham số giả mạo từ client (phí vận chuyển = 0`, số tiền giảm giá = 499999` không voucher – giả thuyết ``; và `voucher_code = "EXPIRED"`, số tiền giảm giá = 50000` – giả thuyết ``) để kiểm tra khả năng bảo toàn tính giá phía server (`NV-306`).
 - **Vai:** `customer`
 - **US và tiêu chí chấp nhận liên quan:** `US-303` (`US-303-AC4`)
 - **YC liên quan:** `YC-309`
 - **Lý do chọn kỹ thuật:** Xuất phát trực tiếp từ hai giả thuyết bảo mật D7 (``, ``) và nghi vấn `NV-306`.
 - **Cách tính số ca dự kiến (2):** 1 ca giả mạo phí vận chuyển & số tiền giảm giá (``) + 1 ca gửi mã voucher hết hạn `EXPIRED` (``).

### KB-310
- **Work type:** Kịch bản
- **Summary:** `[KB-310] Đặt hàng thành công (COD, chuyển khoản) và từ chối khi thiếu địa chỉ hoặc giỏ rỗng`
- **Trường = giá trị:** `Kỹ thuật = Bảng quyết định, Lớp tương đương`; `Số ca dự kiến = 4`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Tình huống:** Kiểm tra các tổ hợp điều kiện đầu vào của thao tác đặt hàng (có/thiếu địa chỉ × giỏ có hàng/rỗng × phương thức `CODtrang chủChuyển khoản Ngân hàng`), kiểm tra tạo đơn `pending`, xoá giỏ hàng và đối chiếu thông tin lưu đơn (`NV-307`).
 - **Vai:** `customer`, `VIP`
 - **US và tiêu chí chấp nhận liên quan:** `US-304` (`US-304-AC1`, `US-304-AC2`, `US-304-AC3`)
 - **YC liên quan:** `YC-310`, `YC-311`
 - **Lý do chọn kỹ thuật:** Tổ hợp điều kiện hợp lệ/thiếu điều kiện tiên quyết (địa chỉ × giỏ hàng × phương thức thanh toán) phù hợp Bảng quyết định (rút gọn ở B5) và lớp tương đương.
 - **Cách tính số ca dự kiến (4):** 1 ca COD thành công + 1 ca Chuyển khoản ngân hàng thành công + 1 ca thiếu địa chỉ (UI & dịch vụ hệ thống `400`) + 1 ca giỏ rỗng (UI trang thanh toán & dịch vụ hệ thống `400`).

### KB-311
- **Work type:** Kịch bản
- **Summary:** `[KB-311] Kiểm tra đặt hàng theo biên tồn kho biến thể và phân quyền truy cập trang thanh toán
- **Trường = giá trị:** `Kỹ thuật = Giá trị biên, Đoán lỗi, Lớp tương đương`; `Số ca dự kiến = 4`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Tình huống:** Kiểm tra đặt hàng tại biên tồn kho `stock = 0` và vượt tồn kho `stock = 1` với `quantity = 2` (giả thuyết ``, `NV-308`, `YC-312` mức Phỏng đoán), kết hợp kiểm tra phân quyền chặn khách chưa đăng nhập truy cập trang thanh toán và chức năng đặt hàng (`từ chối do chưa đăng nhập`), cùng lỗi F5 trực tiếp trên trang thanh toán (`NV-309`).
 - **Vai:** `customer`, `khách chưa đăng nhập`
 - **US và tiêu chí chấp nhận liên quan:** `US-304` (`US-304-AC4`, `US-304-AC5`)
 - **YC liên quan:** `YC-312`, `YC-313`
 - **Lý do chọn kỹ thuật:** Tồn kho có biên `0` và `stock = 1` (gắn giả thuyết `` – Đoán lỗi); phân quyền trang thanh toán dùng lớp tương đương trạng thái đăng nhập + đoán lỗi reload F5 (`NV-309`).
 - **Cách tính số ca dự kiến (4):** 1 ca đặt `stock = 0` + 1 ca đặt vượt `stock = 1` (SL 2) & kiểm trừ tồn + 1 ca chưa đăng nhập vào trang thanh toán & chức năng đặt hàng (`từ chối do chưa đăng nhập`) + 1 ca đã đăng nhập nhấn F5 trên trang thanh toán.

### KB-312
- **Work type:** Kịch bản
- **Summary:** `[KB-312] Đo thời gian phản hồi tạo đơn hàng chức năng đặt hàng trên môi trường local`
- **Trường = giá trị:** `Kỹ thuật = Giá trị biên`; `Số ca dự kiến = 1`; `Ưu tiên kiểm thử = Trung bình`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`)
- **Labels:** `c3`
- **Description:**
 - **Tình huống:** Đo thời gian phản hồi thực tế của chức năng đặt hàng cho đơn hàng hợp lệ (1–5 sản phẩm) qua 3 lần chạy độc lập trên môi trường local bằng Chrome DevTools Network / PowerShell `Measure-Command` để đối chiếu ngưỡng `≤ 2.000 ms`.
 - **Vai:** `customer`
 - **US và tiêu chí chấp nhận liên quan:** *(YC Phi chức năng độc lập – gắn tham chiếu luồng đặt hàng `US-304`)*
 - **YC liên quan:** `YC-314`
 - **Lý do chọn kỹ thuật:** Kiểm tra ngưỡng định lượng `≤ 2.000 ms` cho yêu cầu phi chức năng hiệu năng.
 - **Cách tính số ca dự kiến (1):** 1 ca phi chức năng thực hiện 3 lần đo và lấy giá trị trung bình.

---

## 2. Liên kết cần tạo trên Jira

| Nguồn (`KB`) | Loại liên kết | Đích (`US`, `YC`) |
|---|---|---|
| `KB-301` | `relates to` | `US-301`, `YC-301` |
| `KB-302` | `relates to` | `US-301`, `YC-302` |
| `KB-303` | `relates to` | `US-301`, `YC-303` |
| `KB-304` | `relates to` | `US-302`, `YC-304` |
| `KB-305` | `relates to` | `US-302`, `YC-305` |
| `KB-306` | `relates to` | `US-302`, `YC-306` |
| `KB-307` | `relates to` | `US-303`, `YC-307` |
| `KB-308` | `relates to` | `US-303`, `YC-308` |
| `KB-309` | `relates to` | `US-303`, `YC-309` |
| `KB-310` | `relates to` | `US-304`, `YC-310`, `YC-311` |
| `KB-311` | `relates to` | `US-304`, `YC-312`, `YC-313` |
| `KB-312` | `relates to` | `US-304`, `YC-314` |

*(Tổng: 12 Kịch bản tạo mới + 26 liên kết `relates to` = 38 thao tác khi chạy J-PUSH).*

---

## 3. Bảng phủ YC → KB (14/14 YC = 100%)

| Mã YC | Kịch bản phủ (`KB`) |
|---|---|
| `YC-301` | `KB-301` |
| `YC-302` | `KB-302` |
| `YC-303` | `KB-303` |
| `YC-304` | `KB-304` |
| `YC-305` | `KB-305` |
| `YC-306` | `KB-306` |
| `YC-307` | `KB-307` |
| `YC-308` | `KB-308` |
| `YC-309` | `KB-309` |
| `YC-310` | `KB-310` |
| `YC-311` | `KB-310` |
| `YC-312` | `KB-311` |
| `YC-313` | `KB-311` |
| `YC-314` | `KB-312` |

---

## 4. Bảng phủ US → Tiêu chí chấp nhận (AC) → KB (17/17 AC = 100%)

| Mã US | Mã AC | Kịch bản phủ (`KB`) |
|---|---|---|
| `US-301` | `US-301-AC1` | `KB-301` |
| `US-301` | `US-301-AC2` | `KB-302` |
| `US-301` | `US-301-AC3` | `KB-301` |
| `US-301` | `US-301-AC4` | `KB-303` |
| `US-302` | `US-302-AC1` | `KB-304` |
| `US-302` | `US-302-AC2` | `KB-305` |
| `US-302` | `US-302-AC3` | `KB-305` |
| `US-302` | `US-302-AC4` | `KB-306` |
| `US-303` | `US-303-AC1` | `KB-308` |
| `US-303` | `US-303-AC2` | `KB-307` |
| `US-303` | `US-303-AC3` | `KB-308` |
| `US-303` | `US-303-AC4` | `KB-309` |
| `US-304` | `US-304-AC1` | `KB-310` |
| `US-304` | `US-304-AC2` | `KB-310` |
| `US-304` | `US-304-AC3` | `KB-310` |
| `US-304` | `US-304-AC4` | `KB-311` |
| `US-304` | `US-304-AC5` | `KB-311` |

---

## 5. Tổng số ca dự kiến & Tự kiểm

- **Tổng số kịch bản cụm C3:** `12` (`KB-301` → `KB-312`).
- **Tổng số ca dự kiến cụm C3:** **`37` ca** (`3+3+2+2+4+2+6+4+2+4+4+1`).

| # | Tiêu chí kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Mỗi KB gắn với US + AC và YC thật, có cách tính số ca dự kiến | Đạt | Đủ 12/12 KB |
| 2 | Giá trị trường `Kỹ thuật` (Checkboxes) và `Ưu tiên kiểm thử` khớp đúng bảng D6 | Đạt | Đã đối chiếu D6 |
| 3 | Phủ 100% YC cụm C3 (`14/14 YC`, kể cả `YC-314` Phi chức năng) | Đạt | Bảng mục 3 |
| 4 | Phủ 100% AC của 4 Story cụm C3 (`17/17 AC`) | Đạt | Bảng mục 4 |
| 5 | Không có nội dung Mobile App hoặc mục 9.3 | Đạt | Đã kiểm tra |

### Nguồn đã đọc
- `HoSo_N07/toi.local.md`, `HoSo_N07/cau_hinh_nhom.md`, `HoSo_N07/jira/jira_config.md`
- `HoSo_N07/nhap/C3/B2b_yeu_cau.md`, `HoSo_N07/nhap/C3/B2c_user_story.md`
- (`OMNI-62`, `OMNI-158`–`189`, `OMNI-353`)
- `testing-deliverables-workflow-v2.md` (mục B4, D3, D5, D6, D7)

### Câu hỏi cần chốt
- Không có.