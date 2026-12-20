---
buoc: B4
cum: C7
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B4 – Kịch bản kiểm thử – Cụm C7 (Đánh giá & chat hỗ trợ)

> Parent chung: Epic `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`). Assignee: `Phan Anh Nguyễn`. Labels: `c7`.
> Giá trị trường `Kỹ thuật` và `Ưu tiên kiểm thử` tuân thủ bảng D6 và đối chiếu `DOC-03` mục 5.

---

## 1. Danh sách Kịch bản kiểm thử (6 KB: `KB-701` → `KB-706`)

### KB-701
- **Work type:** Kịch bản
- **Summary:** `[KB-701] Gửi đánh giá sản phẩm từ đơn đã hoàn thành và hiển thị công khai trên trang chi tiết sản phẩm
- **Trường = giá trị:** `Kỹ thuật = [Lớp tương đương]`; `Số ca dự kiến = 2`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`)
- **Labels:** `c7`
- **Description:**
 - **Tình huống:** Kiểm tra luồng chính khách hàng đánh giá sản phẩm từ đơn hàng `completed` (trang chi tiết đơn hàng), chuyển nhãn `"Đã đánh giá"`, cập nhật điểm trung bình và hiển thị công khai trên trang chi tiết sản phẩm.
 - **Vai:** `customer`, `khách chưa đăng nhập`
 - **US và tiêu chí chấp nhận:** `US-701` (`US-701-AC1`)
 - **YC liên quan:** `YC-701`
 - **Lý do chọn kỹ thuật:** Chọn giá trị đại diện lớp hợp lệ (4 sao + nhận xét hợp lệ) cho luồng chính và kiểm tra truy cập công khai.
 - **Cách tính số ca dự kiến:** `1` ca gửi đánh giá hợp lệ trên đơn `#3` completed + `1` ca xem hiển thị công khai khi chưa đăng nhập = `2` ca.

### KB-702
- **Work type:** Kịch bản
- **Summary:** `[KB-702] Kiểm tra đầu vào, biên số sao (1–5) và chống đánh giá trùng lặp`
- **Trường = giá trị:** `Kỹ thuật = [Lớp tương đương và giá trị biên]`; `Số ca dự kiến = 6`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`)
- **Labels:** `c7`
- **Description:**
 - **Tình huống:** Kiểm tra ràng buộc dữ liệu đầu vào khi gửi đánh giá qua giao diện và chức năng đánh giá sản phẩm: nhận xét rỗng/toàn khoảng trắng (`NV-701`), thiếu trường, biên `rating` (`0`, `1`, `5`, `6`), `order_id` không tồn tại và gửi trùng `(user, product, order)`.
 - **Vai:** `customer`
 - **US và tiêu chí chấp nhận:** `US-701` (`US-701-AC2`, `US-701-AC3`)
 - **YC liên quan:** `YC-702`
 - **Lý do chọn kỹ thuật:** Số sao có miền rời rạc `[1, 5]` (biên dưới `0/1`, biên trên `5/6`); các trường bắt buộc và trùng lặp dùng phân hoạch lớp tương đương không hợp lệ.
 - **Cách tính số ca dự kiến:** `1` UI rỗng/`" "` + `1` dịch vụ hệ thống thiếu trường + `1` dịch vụ hệ thống `comment: " "` + `2` biên ngoài `rating = 0` và `rating = 6` + `1` đánh giá trùng & `order_id` không tồn tại = `6` ca.

### KB-703
- **Work type:** Kịch bản
- **Summary:** `[KB-703] Kiểm tra điều kiện trạng thái đơn hàng và phân quyền chức năng đánh giá sản phẩm (IDOR)`
- **Trường = giá trị:** `Kỹ thuật = [Chuyển trạng thái, Bảng quyết định, Đoán lỗi]`; `Số ca dự kiến = 4`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`)
- **Labels:** `c7`
- **Description:**
 - **Tình huống:** Kiểm tra quy tắc chỉ đơn `completed` thuộc chính `customer` mới được đánh giá trên cả UI và chức năng đánh giá sản phẩm, bao gồm giả thuyết `` (đơn `pending`), IDOR (đơn của người khác `#5`), vai `shipper` và chưa đăng nhập (`từ chối do chưa đăng nhập`).
 - **Vai:** `customer`, `shipper`, `khách chưa đăng nhập`
 - **US và tiêu chí chấp nhận:** `US-701` (`US-701-AC4`, `US-701-AC5`)
 - **YC liên quan:** `YC-701`, `YC-703`
 - **Lý do chọn kỹ thuật:** Phụ thuộc trạng thái đơn (`pending/shipped/cancelled` vs `completed`) dùng chuyển trạng thái; tổ hợp `phiên đăng nhập × vai × chủ đơn` dùng bảng quyết định; `` và IDOR dùng đoán lỗi.
 - **Cách tính số ca dự kiến:** `1` UI ẩn nút đánh giá ở đơn chưa hoàn thành + `1` đoán lỗi `` (dịch vụ hệ thống đơn `pending`) + `1` IDOR đơn người khác & vai `shipper` + `1` không phiên đăng nhập (`từ chối do chưa đăng nhập`) = `4` ca.

### KB-704
- **Work type:** Kịch bản
- **Summary:** `[KB-704] Khách gửi tin nhắn hỗ trợ, lưu lịch sử, tự động làm mới định kỳ và badge chưa đọc trên hộp chat hỗ trợ nổi
- **Trường = giá trị:** `Kỹ thuật = [Lớp tương đương, Đoán lỗi]`; `Số ca dự kiến = 4`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`)
- **Labels:** `c7`
- **Description:**
 - **Tình huống:** Kiểm tra luồng gửi tin nhắn từ hộp chat hỗ trợ nổi, xử lý chuỗi đặc biệt/XSS (`<script>alert(1)< chức năng tương ứng>`), chặn tin rỗng/khoảng trắng (UI & dịch vụ hệ thống `400`), tự động làm mới định kỳ tự nhận phản hồi CSKH và hiển thị badge số tin chưa đọc khi đóng khung chat (`NV-704`).
 - **Vai:** `customer`, `VIP`
 - **US và tiêu chí chấp nhận:** `US-702` (`US-702-AC1`, `US-702-AC2`, `US-702-AC3`)
 - **YC liên quan:** `YC-704`, `YC-705`
 - **Lý do chọn kỹ thuật:** Phân hoạch nội dung tin nhắn (hợp lệ, đặc biệt/HTML, rỗng/khoảng trắng) dùng lớp tương đương; lỗi badge chưa đọc khi đóng khung chat (`NV-704`) dùng đoán lỗi.
 - **Cách tính số ca dự kiến:** `1` gửi hợp lệ + ký tự đặc biệt + F5 + `1` chặn rỗng/khoảng trắng (UI & dịch vụ hệ thống) + `1` tự động làm mới định kỳ khi mở chat + `1` badge chưa đọc khi đóng chat = `4` ca.

### KB-705
- **Work type:** Kịch bản
- **Summary:** `[KB-705] Phân quyền truy cập và gửi tin nhắn hỗ trợ phía khách hàng`
- **Trường = giá trị:** `Kỹ thuật = [Bảng quyết định]`; `Số ca dự kiến = 3`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`)
- **Labels:** `c7`
- **Description:**
 - **Tình huống:** Kiểm tra chặn khách chưa đăng nhập trên hộp chat hỗ trợ nổi và dịch vụ hệ thống (`từ chối do chưa đăng nhập`), chặn customer đọc hội thoại người khác (chức năng chat hỗ trợ trực tuyến → `từ chối do không đủ quyền`) và chặn customer gửi phản hồi kèm `receiver_id` (`từ chối do không đủ quyền`).
 - **Vai:** `khách chưa đăng nhập`, `customer`
 - **US và tiêu chí chấp nhận:** `US-702` (`US-702-AC4`)
 - **YC liên quan:** `YC-706`
 - **Lý do chọn kỹ thuật:** Tổ hợp `trạng thái đăng nhập × chủ hội thoại × có/không receiver_id` dùng bảng quyết định.
 - **Cách tính số ca dự kiến:** `1` chưa đăng nhập (UI + `từ chối do chưa đăng nhập`) + `1` customer đọc hội thoại của VIP (`từ chối do không đủ quyền`) + `1` customer gửi kèm `receiver_id` (`từ chối do không đủ quyền`) = `3` ca.

### KB-706
- **Work type:** Kịch bản
- **Summary:** `[KB-706] CSKH/Admin quản lý phiên chat, tìm kiếm, trả lời và phân quyền trang hỗ trợ chat CSKH
- **Trường = giá trị:** `Kỹ thuật = [Bảng quyết định, Lớp tương đương]`; `Số ca dự kiến = 4`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`)
- **Labels:** `c7`
- **Description:**
 - **Tình huống:** Kiểm tra trang hỗ trợ chat CSKH cho `cskh` và `admin` (sắp xếp phiên mới nhất lên trên, tìm kiếm tên khách hoa/thường/không khớp, chọn phiên mất badge, gửi phản hồi và chặn rỗng) và phân quyền chặn `shippertrang chủthukho` (`từ chối do không đủ quyền`) và chưa đăng nhập (`từ chối do chưa đăng nhập`).
 - **Vai:** `cskh`, `admin`, `shipper`, `thukho`, `khách chưa đăng nhập`
 - **US và tiêu chí chấp nhận:** `US-703` (`US-703-AC1`, `US-703-AC2`, `US-703-AC3`, `US-703-AC4`)
 - **YC liên quan:** `YC-707`, `YC-708`, `YC-709`
 - **Lý do chọn kỹ thuật:** Ma trận phân quyền 5 vai dùng bảng quyết định; tìm kiếm (khớp hoa/thường/không khớp) và nội dung phản hồi (hợp lệ/rỗng) dùng lớp tương đương.
 - **Cách tính số ca dự kiến:** `1` xem phiên + tìm kiếm + đọc mất badge + `1` gửi phản hồi & chặn rỗng + `1` phân quyền `shippertrang chủthukho` (`từ chối do không đủ quyền` + ẩn Sidebar) + `1` chưa đăng nhập (`từ chối do chưa đăng nhập`) = `4` ca.

---

## 2. Liên kết cần tạo trên Jira

| Nguồn | Loại liên kết | Đích |
|---|---|---|
| `KB-701` | `relates to` | `US-701`, `YC-701` |
| `KB-702` | `relates to` | `US-701`, `YC-702` |
| `KB-703` | `relates to` | `US-701`, `YC-701`, `YC-703` |
| `KB-704` | `relates to` | `US-702`, `YC-704`, `YC-705` |
| `KB-705` | `relates to` | `US-702`, `YC-706` |
| `KB-706` | `relates to` | `US-703`, `YC-707`, `YC-708`, `YC-709` |

---

## 3. Bảng phủ YC → KB và US/AC → KB

### Phủ YC → KB (9/9 YC = 100%)
| Mã YC | Kịch bản phủ |
|---|---|
| `YC-701` | `KB-701`, `KB-703` |
| `YC-702` | `KB-702` |
| `YC-703` | `KB-703` |
| `YC-704` | `KB-704` |
| `YC-705` | `KB-704` |
| `YC-706` | `KB-705` |
| `YC-707` | `KB-706` |
| `YC-708` | `KB-706` |
| `YC-709` | `KB-706` |

### Phủ US → AC → KB (13/13 AC = 100%)
| US | AC | Kịch bản phủ |
|---|---|---|
| `US-701` | `US-701-AC1` | `KB-701` |
| `US-701` | `US-701-AC2`, `US-701-AC3` | `KB-702` |
| `US-701` | `US-701-AC4`, `US-701-AC5` | `KB-703` |
| `US-702` | `US-702-AC1`, `US-702-AC2`, `US-702-AC3` | `KB-704` |
| `US-702` | `US-702-AC4` | `KB-705` |
| `US-703` | `US-703-AC1`, `US-703-AC2`, `US-703-AC3`, `US-703-AC4` | `KB-706` |

---

## 4. Tổng số ca dự kiến & Tự kiểm
- **Tổng số ca dự kiến cụm C7:** `2 + 6 + 4 + 4 + 3 + 4 = 23` ca.
- **Tự kiểm:** Đủ 9/9 YC và 13/13 AC có kịch bản phủ; giá trị `Kỹ thuật` & `Ưu tiên kiểm thử` khớp bảng D6; không có Mobile App hay chat theo sản phẩm (mục 9.3).
- **Câu hỏi cần chốt:** Không có.