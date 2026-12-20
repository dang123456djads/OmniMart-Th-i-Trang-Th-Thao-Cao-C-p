---
buoc: B4
cum: C6
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B4 – Kịch bản kiểm thử – Cụm C6 (VIP)

> Parent chung: Epic `[C6] VIP` (`OMNI-65`). Assignee: `Phan Anh Nguyễn`. Labels: `c6`.
> Giá trị trường `Kỹ thuật` và `Ưu tiên kiểm thử` tuân thủ bảng D6 và đối chiếu `DOC-03` mục 5.

---

## 1. Danh sách Kịch bản kiểm thử (6 KB: `KB-601` → `KB-606`)

### KB-601
- **Work type:** Kịch bản
- **Summary:** `[KB-601] Nâng cấp gói thành viên VIP 30 ngày và hành vi gia hạn lại khi đang là VIP`
- **Trường = giá trị:** `Kỹ thuật = [Chuyển trạng thái, Đoán lỗi]`; `Số ca dự kiến = 3`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP` (`OMNI-65`)
- **Labels:** `c6`
- **Description:**
 - **Tình huống:** Kiểm tra chuyển trạng thái tài khoản từ Standard sang VIP 30 ngày qua trang hồ sơ cá nhân (chức năng nâng cấp VIP), lưu bền vững sau F5 và hành vi gọi nâng cấp lại khi đang là VIP (``).
 - **Vai:** `customer`, `VIP`
 - **US và tiêu chí chấp nhận:** `US-601` (`US-601-AC1`, `US-601-AC2`)
 - **YC liên quan:** `YC-601`
 - **Lý do chọn kỹ thuật:** Vòng đời thành viên `Standard → VIP` và `VIP → VIP` thuộc chuyển trạng thái; giả thuyết `` (ghi đè mất ngày còn lại, không qua thanh toán) áp dụng đoán lỗi.
 - **Cách tính số ca dự kiến:** `1` luồng chính (`Standard → VIP` + F5) + `1` đoán lỗi `` (gọi lại chức năng nâng cấp VIP khi đang là VIP) + `1` kiểm tra tạo bản ghi `subscriptions` = `3` ca.

### KB-602
- **Work type:** Kịch bản
- **Summary:** `[KB-602] Phân quyền và bảo mật chức năng nâng cấp VIP
- **Trường = giá trị:** `Kỹ thuật = [Bảng quyết định, Đoán lỗi]`; `Số ca dự kiến = 3`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP` (`OMNI-65`)
- **Labels:** `c6`
- **Description:**
 - **Tình huống:** Kiểm tra kiểm soát truy cập chức năng nâng cấp VIP với khách chưa đăng nhập, vai không phải `customer` (`shipper`) và kiểm tra phản hồi không lộ trường `password`.
 - **Vai:** `khách chưa đăng nhập`, `customer`, `shipper`
 - **US và tiêu chí chấp nhận:** `US-601` (`US-601-AC3`)
 - **YC liên quan:** `YC-602`
 - **Lý do chọn kỹ thuật:** Tổ hợp điều kiện (có phiên đăng nhập × vai) dùng bảng quyết định; kiểm tra lộ trường `password` hash trong response (`NV-602`) dùng đoán lỗi.
 - **Cách tính số ca dự kiến:** `1` không phiên đăng nhập (`từ chối do chưa đăng nhập`) + `1` vai `shipper` (kiểm chặn vai) + `1` kiểm phản hồi không chứa trường `password` = `3` ca.

### KB-603
- **Work type:** Kịch bản
- **Summary:** `[KB-603] Mở khoá khu vực ưu đãi trang ưu đãi dành riêng cho VIP và hiển thị giá VIP trên trang chi tiết sản phẩm theo vai trò`
- **Trường = giá trị:** `Kỹ thuật = [Bảng quyết định, Lớp tương đương]`; `Số ca dự kiến = 4`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP` (`OMNI-65`)
- **Labels:** `c6`
- **Description:**
 - **Tình huống:** Kiểm tra phân quyền hiển thị khu vực trang ưu đãi dành riêng cho VIP và hiển thị giá VIP trên trang chi tiết sản phẩm cho VIP còn hạn, customer thường, khách chưa đăng nhập và sản phẩm có/không có `vip_price`.
 - **Vai:** `khách chưa đăng nhập`, `customer`, `VIP`
 - **US và tiêu chí chấp nhận:** `US-602` (`US-602-AC1`, `US-602-AC2`, `US-602-AC4`)
 - **YC liên quan:** `YC-603`, `YC-604`
 - **Lý do chọn kỹ thuật:** Tổ hợp `vai × trạng thái vip_price` dùng bảng quyết định và lớp tương đương (`vip_price` có giá trị vs `null`).
 - **Cách tính số ca dự kiến:** `3` vai (`VIP còn hạn`, `customer`, `khách chưa đăng nhập`) + `1` lớp `vip_price = null` trên trang chi tiết sản phẩm = `4` ca.

### KB-604
- **Work type:** Kịch bản
- **Summary:** `[KB-604] Xử lý tài khoản VIP hết hạn (thời hạn VIP đã hết) trên giao diện và thanh toán`
- **Trường = giá trị:** `Kỹ thuật = [Chuyển trạng thái]`; `Số ca dự kiến = 3`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP` (`OMNI-65`)
- **Labels:** `c6`
- **Description:**
 - **Tình huống:** Kiểm tra hành vi hệ thống khi tài khoản VIP chuyển sang trạng thái hết hạn (`vipexpired@gmail.com`): hiển thị tab VIP & nút gia hạn trên trang hồ sơ cá nhân, khoá trang ưu đãi dành riêng cho VIP, ẩn "Giá VIP của bạn" trên trang chi tiết sản phẩm, và tính giá gốc nhất quán trên trang thanh toán – chức năng đặt hàng.
 - **Vai:** `VIP` (hết hạn)
 - **US và tiêu chí chấp nhận:** `US-602` (`US-602-AC3`), `US-603` (`US-603-AC4`)
 - **YC liên quan:** `YC-605`, `YC-607`
 - **Lý do chọn kỹ thuật:** Chuyển trạng thái `VIP còn hạn → VIP hết hạn` phải thu hồi toàn bộ đặc quyền VIP và mở lại quyền gia hạn.
 - **Cách tính số ca dự kiến:** `1` ca trang hồ sơ cá nhân (trạng thái & nút gia hạn) + `1` ca trang ưu đãi dành riêng cho VIP & trang chi tiết sản phẩm + `1` ca trang thanh toán & đối chiếu đơn lưu server = `3` ca.

### KB-605
- **Work type:** Kịch bản
- **Summary:** `[KB-605] Tính giá VIP, áp voucher sau giảm VIP và biên phí vận chuyển lỗi xử lý hệ thống.000₫ trên trang thanh toán
- **Trường = giá trị:** `Kỹ thuật = [Lớp tương đương và giá trị biên]`; `Số ca dự kiến = 4`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP` (`OMNI-65`)
- **Labels:** `c6`
- **Description:**
 - **Tình huống:** Kiểm tra trang thanh toán cho VIP còn hạn quanh ngưỡng miễn phí vận chuyển `lỗi xử lý hệ thống.000₫` tính trên tạm tính sau giảm VIP (`499.999 / lỗi xử lý hệ thống.000 / lỗi xử lý hệ thống.001₫`) và kết hợp áp voucher `VALID10`.
 - **Vai:** `VIP`
 - **US và tiêu chí chấp nhận:** `US-603` (`US-603-AC1`, `US-603-AC2`)
 - **YC liên quan:** `YC-606`, `YC-609`
 - **Lý do chọn kỹ thuật:** Ngưỡng tiền `lỗi xử lý hệ thống.000₫` bước `1₫` là bài toán giá trị biên điển hình (3 điểm biên quanh ngưỡng) kết hợp lớp hợp lệ có voucher.
 - **Cách tính số ca dự kiến:** `3` điểm biên (`499.999`, `lỗi xử lý hệ thống.000`, `lỗi xử lý hệ thống.001`) + `1` ca VIP kết hợp voucher `VALID10` = `4` ca.

### KB-606
- **Work type:** Kịch bản
- **Summary:** `[KB-606] Nhất quán giá VIP FE–BE (vip_price null, biến thể lệch giá) và bảo toàn giá phía server`
- **Trường = giá trị:** `Kỹ thuật = [Đoán lỗi, Bảng quyết định]`; `Số ca dự kiến = 5`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP` (`OMNI-65`)
- **Labels:** `c6`
- **Description:**
 - **Tình huống:** Đối chiếu tổng tiền hiển thị trên trang thanh toán với `total_price` lưu ở chức năng đặt hàng cho các trường hợp dễ sai lệch (`vip_price = null`, biến thể giá `350.000₫` khác giá gốc `300.000₫`), kiểm tra customer thường không được giảm VIP, giả mạo `item.price` từ client và chặn chưa đăng nhập.
 - **Vai:** `VIP`, `customer`, `khách chưa đăng nhập`
 - **US và tiêu chí chấp nhận:** `US-603` (`US-603-AC3`, `US-603-AC5`)
 - **YC liên quan:** `YC-607`, `YC-608`
 - **Lý do chọn kỹ thuật:** Các ca lệch giá FE–BE (`NV-605`, `NV-606`) và giả mạo `item.price` dùng đoán lỗi; ma trận vai/phiên đăng nhập trên trang thanh toán dùng bảng quyết định.
 - **Cách tính số ca dự kiến:** `2` ca lệch FE–BE (`vip_price = null`, biến thể XL) + `1` ca customer thường + `1` ca giả mạo `item.price` qua dịch vụ hệ thống + `1` ca chưa đăng nhập (`từ chối do chưa đăng nhập` chức năng tương ứng) = `5` ca.

---

## 2. Liên kết cần tạo trên Jira

| Nguồn | Loại liên kết | Đích |
|---|---|---|
| `KB-601` | `relates to` | `US-601`, `YC-601` |
| `KB-602` | `relates to` | `US-601`, `YC-602` |
| `KB-603` | `relates to` | `US-602`, `YC-603`, `YC-604` |
| `KB-604` | `relates to` | `US-602`, `US-603`, `YC-605`, `YC-607` |
| `KB-605` | `relates to` | `US-603`, `YC-606`, `YC-609` |
| `KB-606` | `relates to` | `US-603`, `YC-607`, `YC-608` |

---

## 3. Bảng phủ YC → KB và US/AC → KB

### Phủ YC → KB (9/9 YC = 100%)
| Mã YC | Kịch bản phủ |
|---|---|
| `YC-601` | `KB-601` |
| `YC-602` | `KB-602` |
| `YC-603` | `KB-603` |
| `YC-604` | `KB-603` |
| `YC-605` | `KB-604` |
| `YC-606` | `KB-605` |
| `YC-607` | `KB-604`, `KB-606` |
| `YC-608` | `KB-606` |
| `YC-609` | `KB-605` |

### Phủ US → AC → KB (12/12 AC = 100%)
| US | AC | Kịch bản phủ |
|---|---|---|
| `US-601` | `US-601-AC1`, `US-601-AC2` | `KB-601` |
| `US-601` | `US-601-AC3` | `KB-602` |
| `US-602` | `US-602-AC1`, `US-602-AC2`, `US-602-AC4` | `KB-603` |
| `US-602` | `US-602-AC3` | `KB-604` |
| `US-603` | `US-603-AC1`, `US-603-AC2` | `KB-605` |
| `US-603` | `US-603-AC3`, `US-603-AC5` | `KB-606` |
| `US-603` | `US-603-AC4` | `KB-604` |

---

## 4. Tổng số ca dự kiến & Tự kiểm
- **Tổng số ca dự kiến cụm C6:** `3 + 3 + 4 + 3 + 4 + 5 = 22` ca.
- **Tự kiểm:** Đủ 9/9 YC và 12/12 AC có kịch bản phủ; giá trị `Kỹ thuật` & `Ưu tiên kiểm thử` khớp bảng D6; không có Mobile App hay mục 9.3.
- **Câu hỏi cần chốt:** Không có.