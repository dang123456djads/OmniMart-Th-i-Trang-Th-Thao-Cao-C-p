---
buoc: B10
cum: C1
nguoi_viet: Lê Quang Trường
nguoi_chay_thuc_te: Claude, theo uỷ quyền của Lê Quang Trường
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B10b – Lần chạy L1 của Lê Quang Trường (C1), bản nháp đẩy Jira

Nguồn: `HoSo_N07/nhap/C1/B10_phieu_L1_Le_Quang_Truong.md` (DAT). Không sửa nội dung đã ghi ở phiếu.

## 1. Kiểm phiếu (B10b bước 1–2)

| Tiêu chí | Kết quả |
|---|---|
| Mọi ca có ngày giờ | Đạt (40/40) |
| Kết quả thực tế là mô tả quan sát, không ghi "như mong đợi" | Đạt |
| Kết quả chạy thuộc 5 giá trị | Đạt |
| Ca Không đạt có ảnh đúng tên trong `HoSo_N07/bang_chung/` | Đạt: TC-122-L1.png, TC-130-L1.png, TC-131-L1.png |
| Thời gian là số | Đạt |
| Thực tế khác kỳ vọng nhưng ghi Đạt | 1 ca cần Trường xác nhận: TC-110 (trang /login không có Navbar, phần chính YC-110 đúng) |

## 2. Quy ước chung cho mọi sub-task

- Work type: **Lần chạy** (sub-task), Parent = Ca kiểm thử tương ứng.
- Assignee: Trường Lê Quang.
- Environment: `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`.
- Description: Ngày giờ · Kết quả thực tế · Ghi chú, kèm dòng "Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường."
- Đính kèm: ảnh ở cột Ảnh (ca API không có ảnh).

## 3. Danh sách sub-task

| # | Summary | Parent | Kết quả chạy | Thời gian chạy phút | Ảnh |
|---|---|---|---|---|---|
| 1 | [L1][TC-000] Khởi động backend, WebClient, WebAdmin và đăng nhập được customer, dang | TC-000 (OMNI-613) | Đạt | 1 | TC-000-L1_c1.png |
| 2 | [L1][TC-101] Khách đăng ký bằng họ tên, email mới, mật khẩu khớp và đăng nhập được ngay | TC-101 (OMNI-505) | Đạt | 1 | TC-101-L1.png |
| 3 | [L1][TC-102] Chặn đăng ký khi Xác nhận mật khẩu khác Mật khẩu | TC-102 (OMNI-506) | Đạt | 1 | TC-102-L1.png |
| 4 | [L1][TC-103] Đăng ký với mật khẩu 1 ký tự ở biên dưới của luật không rỗng | TC-103 (OMNI-507) | Đạt | 1 | TC-103-L1.png |
| 5 | [L1][TC-104] Đăng ký với họ tên chỉ gồm dấu cách | TC-104 (OMNI-508) | Đạt | 1 | TC-104-L1.png |
| 6 | [L1][TC-106] Không tạo tài khoản khi đăng ký lại bằng customer@gmail.com | TC-106 (OMNI-510) | Đạt | 1 | TC-106-L1.png |
| 7 | [L1][TC-107] Không tạo tài khoản khi đăng ký bằng CUSTOMER@gmail.com khác chữ hoa | TC-107 (OMNI-511) | Đạt | 1 | TC-107-L1.png |
| 8 | [L1][TC-109] Customer đăng nhập WebClient đúng mật khẩu, nhận token và về trang chủ | TC-109 (OMNI-513) | Đạt | 1 | TC-109-L1.png |
| 9 | [L1][TC-111] Từ chối đăng nhập WebClient khi sai mật khẩu | TC-111 (OMNI-515) | Đạt | 1 | TC-111-L1.png |
| 10 | [L1][TC-112] Từ chối đăng nhập WebClient bằng email chưa đăng ký | TC-112 (OMNI-516) | Đạt | 1 | TC-112-L1.png |
| 11 | [L1][TC-113] Từ chối đăng nhập bằng email Customer@Gmail.com khác chữ hoa | TC-113 (OMNI-517) | Đạt | 1 | TC-113-L1.png |
| 12 | [L1][TC-114] Từ chối đăng nhập WebClient của locked@gmail.com đang bị khoá | TC-114 (OMNI-518) | Đạt | 1 | TC-114-L1.png |
| 13 | [L1][TC-115] Admin khoá rồi mở khoá tài khoản test_, lần đăng nhập mới bị chặn rồi thành công | TC-115 (OMNI-519) | Đạt | 1 | TC-115-L1.png |
| 14 | [L1][TC-116] Admin đăng nhập WebClient về trang chủ như khách, không có lối vào quản trị | TC-116 (OMNI-520) | Đạt | 1 | TC-116-L1.png |
| 15 | [L1][TC-122] Customer mở tab Bảo mật để đổi mật khẩu theo CNPM | TC-122 (OMNI-526) | Không đạt | 1 | TC-122-L1.png |
| 16 | [L1][TC-125] Admin tìm Khách ở trang người dùng và thấy đúng 4 dòng | TC-125 (OMNI-529) | Đạt | 1 | TC-125-L1.png |
| 17 | [L1][TC-126] Admin tìm zzz và thấy Không tìm thấy người dùng | TC-126 (OMNI-530) | Đạt | 1 | TC-126-L1.png |
| 18 | [L1][TC-127] Admin đổi vai tài khoản test_ từ Customer sang CSKH, lưu ngay | TC-127 (OMNI-531) | Đạt | 1 | TC-127-L1.png |
| 19 | [L1][TC-130] Phiên đang mở của tài khoản test_ bị từ chối sau khi admin khoá | TC-130 (OMNI-534) | Không đạt | 2 | TC-130-L1.png |
| 20 | [L1][TC-131] Tài khoản test_ vừa bị hạ từ shipper về customer không dùng được Shipper Portal | TC-131 (OMNI-535) | Không đạt | 3 | TC-131-L1.png |
| 21 | [L1][TC-139] Thủ kho xem trang Tổng quan cùng doanh thu và số đơn với admin | TC-139 (OMNI-543) | Đạt | 1 | TC-139-L1.png |
| 22 | [L1][TC-110] Customer đăng xuất, phiên bị xoá, về trang đăng nhập và giỏ hàng được giữ | TC-110 (OMNI-514) | Đạt | 1 | TC-110-L1.png |
| 23 | [L1][TC-117] Customer sửa họ tên và số điện thoại 10 chữ số ở trang Hồ sơ | TC-117 (OMNI-521) | Đạt | 1 | TC-117-L1.png |
| 24 | [L1][TC-118] Customer lưu số điện thoại abc không đúng định dạng | TC-118 (OMNI-522) | Đạt | 1 | TC-118-L1.png |
| 25 | [L1][TC-120] Customer tải ảnh đại diện bằng tệp jpg | TC-120 (OMNI-524) | Đạt | 1 | TC-120-L1.png |
| 26 | [L1][TC-121] Customer chọn tệp txt làm ảnh đại diện | TC-121 (OMNI-525) | Đạt | 1 | TC-121-L1.png |
| 27 | [L1][TC-132] Sidebar của admin hiện đủ 8 mục | TC-132 (OMNI-536) | Đạt | 1 | TC-132-L1.png |
| 28 | [L1][TC-133] Sidebar của cskh chỉ hiện Tổng quan, Đơn hàng, CSKH Chat | TC-133 (OMNI-537) | Đạt | 1 | TC-133-L1.png |
| 29 | [L1][TC-134] Sidebar của shipper chỉ hiện Tổng quan, Shipper Portal | TC-134 (OMNI-538) | Đạt | 1 | TC-134-L1.png |
| 30 | [L1][TC-135] Sidebar của thukho chỉ hiện Tổng quan, Danh mục, Sản phẩm, Đơn hàng | TC-135 (OMNI-539) | Đạt | 1 | TC-135-L1.png |
| 31 | [L1][TC-136] Customer đăng nhập WebAdmin đúng mật khẩu bị giữ ở trang đăng nhập | TC-136 (OMNI-540) | Đạt | 1 | TC-136-L1.png |
| 32 | [L1][TC-137] Shipper gõ thẳng /admin/users không lấy được dữ liệu người dùng | TC-137 (OMNI-541) | Đạt | 1 | TC-137-L1.png |
| 33 | [L1][TC-138] CSKH gõ thẳng /admin/products và /admin/vouchers không lấy được dữ liệu | TC-138 (OMNI-542) | Đạt | 1 | TC-138-L1.png |
| 34 | [L1][TC-105] Từ chối 400 khi gọi API đăng ký thiếu họ tên | TC-105 (OMNI-509) | Đạt | 1 | – |
| 35 | [L1][TC-108] Tài khoản đăng ký qua API kèm role admin vẫn là customer | TC-108 (OMNI-512) | Đạt | 1 | TC-108-L1.png |
| 36 | [L1][TC-119] Từ chối 400 khi gọi API sửa hồ sơ với họ tên rỗng | TC-119 (OMNI-523) | Đạt | 1 | – |
| 37 | [L1][TC-123] Từ chối 401 khi gọi API xem, sửa hồ sơ và tải ảnh không có token | TC-123 (OMNI-527) | Đạt | 1 | – |
| 38 | [L1][TC-124] Từ chối 401 khi gọi API hồ sơ với token sai | TC-124 (OMNI-528) | Đạt | 1 | – |
| 39 | [L1][TC-128] Từ chối 400 khi API đổi vai nhận superadmin | TC-128 (OMNI-532) | Đạt | 1 | – |
| 40 | [L1][TC-129] Từ chối 400 khi API đổi vai nhận Admin viết hoa | TC-129 (OMNI-533) | Đạt | 1 | – |

## 4. Description từng sub-task

### [L1][TC-000]

- **Ngày giờ:** 2026-12-19 22:58:24
- **Kết quả thực tế:** Ba tiến trình đang chạy. Bước 4 in "Backend OK" và "Dang nhap API OK, vai tro: customer". Bước 5 đăng nhập customer@gmail.com vào http://localhost:5174/, Navbar có "Logout". Bước 6 đăng nhập dang@gmail.com vào http://localhost:5173/admin, Sidebar 8 mục.
- **Ghi chú:** Bỏ Start-Process ở bước 4 vì Selenium tự mở trình duyệt.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-101]

- **Ngày giờ:** 2026-12-19 23:00:37
- **Kết quả thực tế:** Sau bước 3: toast "Đăng ký thành công! Vui lòng đăng nhập.", URL chuyển sang http://localhost:5174/login; POST /auth/register trả 200, role customer. Sau bước 4: URL http://localhost:5174/, Navbar có nút "Logout".
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-102]

- **Ngày giờ:** 2026-12-19 23:00:48
- **Kết quả thực tế:** Toast đỏ "Mật khẩu xác nhận không khớp". URL vẫn là http://localhost:5174/signup. Nhật ký mạng của Chrome không có yêu cầu POST /auth/register.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-103]

- **Ngày giờ:** 2026-12-19 23:00:54
- **Kết quả thực tế:** Toast "Đăng ký thành công! Vui lòng đăng nhập.", POST /auth/register trả 200. Bước 2 đăng nhập test_c1_103@gmail.com / 1 thành công, về http://localhost:5174/.
- **Ghi chú:** Ca chỉ ghi quan sát về độ dài mật khẩu (NV-102).
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-104]

- **Ngày giờ:** 2026-12-19 23:01:05
- **Kết quả thực tế:** Bước 1: toast "Đăng ký thành công! Vui lòng đăng nhập."; phản hồi POST /auth/register có "name":"" (tên ba dấu cách được cắt thành rỗng). Bước 2: đăng nhập được; ô "Họ và tên" ở /profile rỗng ('').
- **Ghi chú:** Ca chỉ ghi quan sát (NV-102). Tên rỗng vẫn được lưu.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-106]

- **Ngày giờ:** 2026-12-19 23:01:19
- **Kết quả thực tế:** Bước 1: toast đỏ "Email đã tồn tại", URL vẫn /signup; POST /auth/register trả 400 {"message":"Email đã tồn tại"}. Bước 2: đăng nhập customer@gmail.com / 123456 thành công, về http://localhost:5174/.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-107]

- **Ngày giờ:** 2026-12-19 23:01:29
- **Kết quả thực tế:** Bước 1: toast đỏ "Tạo tài khoản thất bại", URL vẫn /signup, không có toast thành công. Phản hồi 400 có "details":"duplicate key value violates unique constraint \"users_email_key\"". Bước 2: tìm customer@gmail ở /admin/users chỉ có 1 dòng Customer Demo, customer@gmail.com.
- **Ghi chú:** Thông báo nguyên văn "Tạo tài khoản thất bại" khác TC-106 ("Email đã tồn tại") và phản hồi lộ chi tiết lỗi CSDL, khớp NV-101.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-109]

- **Ngày giờ:** 2026-12-19 23:01:45
- **Kết quả thực tế:** URL http://localhost:5174/. Navbar có "Logout", không còn "Login / Signup". Local Storage có omnimart_token dạng JWT (3 phần, bắt đầu eyJhbGciOiJIUzI1NiIs) và omnimart_user có "role":"customer".
- **Ghi chú:** Đọc Local Storage bằng JavaScript trong trình duyệt thay cho tab Application.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-111]

- **Ngày giờ:** 2026-12-19 23:01:52
- **Kết quả thực tế:** URL vẫn http://localhost:5174/login. Hộp lỗi đỏ "Request failed with status code 400". Local Storage không có omnimart_token.
- **Ghi chú:** Thông báo là câu kỹ thuật (NV-103).
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-112]

- **Ngày giờ:** 2026-12-19 23:01:58
- **Kết quả thực tế:** URL vẫn /login. Hộp lỗi "Request failed with status code 400", cùng câu với TC-111.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-113]

- **Ngày giờ:** 2026-12-19 23:02:03
- **Kết quả thực tế:** URL vẫn /login. Hộp lỗi "Request failed with status code 400".
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-114]

- **Ngày giờ:** 2026-12-19 23:02:08
- **Kết quả thực tế:** URL vẫn /login. Hộp lỗi "Request failed with status code 403".
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-115]

- **Ngày giờ:** 2026-12-19 23:02:34
- **Kết quả thực tế:** Lệnh 0 trả 200. Bước 2: cột Trạng thái đổi "Đã khóa" ngay, nút đổi tooltip "Mở khóa", không có hộp xác nhận. Bước 3: hộp lỗi "Request failed with status code 403", ở lại /login. Bước 4: cột Trạng thái về "Hoạt động", không có hộp xác nhận. Bước 5: đăng nhập được, về http://localhost:5174/.
- **Ghi chú:** Khớp NV-115: không có hộp xác nhận ở bước 2 và 4. Ảnh chính là bước 3; thêm TC-115-L1_b2.png, TC-115-L1_b5.png.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-116]

- **Ngày giờ:** 2026-12-19 23:03:06
- **Kết quả thực tế:** URL cuối http://localhost:5174/. Navbar: Home, Mã Giảm Giá, Categories, Special Offers, Track Order, Logout (giống customer). Không có liên kết nào chứa "admin" hoặc trỏ tới cổng 5173.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-122]

- **Ngày giờ:** 2026-12-19 23:03:13
- **Kết quả thực tế:** Bấm tab "Bảo mật": khung bên phải trống, không có chữ mới nào, không có ô mật khẩu nào (0 ô input type=password).
- **Ghi chú:** Thử lặp 3/3 lần (23:03, 23:05, 23:06), cả 3 lần đều trống. Khớp NV-110. Phạm vi chờ chốt (câu hỏi 3 B2c).
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-125]

- **Ngày giờ:** 2026-12-19 23:03:25
- **Kết quả thực tế:** Bấm "Khách hàng" mở http://localhost:5173/admin/users. Các cột: NGƯỜI DÙNG, VAI TRÒ (THAY ĐỔI TRỰC TIẾP), NGÀY GIA NHẬP, TRẠNG THÁI, THAO TÁC. Gõ "Khách" còn đúng 4 dòng: Khách VIP Hết Hạn, Khách Bị Khóa, Khách Chưa Có ĐC, Khách VIP Demo.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-126]

- **Ngày giờ:** 2026-12-19 23:03:35
- **Kết quả thực tế:** Bảng chỉ còn một dòng "Không tìm thấy người dùng".
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-127]

- **Ngày giờ:** 2026-12-19 23:03:44
- **Kết quả thực tế:** Lệnh 0 trả 200. Bước 2: chọn "CSKH", PUT /admin/users/<id>/role trả 200 {"role":"cskh"}, không có hộp xác nhận. Bước 3: tải lại, tìm lại test_c1_127, ô vai là "CSKH".
- **Ghi chú:** Khớp NV-115 (không xác nhận).
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-130]

- **Ngày giờ:** 2026-12-19 23:04:05
- **Kết quả thực tế:** Lệnh 0 trả 200. Bước 1: dòng test_c1_130 chuyển "Đã khóa". Bước 2 (cửa sổ B không tải lại): toast "Cập nhật hồ sơ thành công!"; PUT /user/profile trả 200 với name "Test C1 Sau Khoá".
- **Ghi chú:** Thử lặp 3/3 lần với test_c1_130, test_c1_130_r2, test_c1_130_r3 (23:04, 23:06, 23:06), cả 3 lần đều lưu được. Kỳ vọng YC-119 là Phỏng đoán (NV-112): theo ca, chỉ báo lỗi khi nhóm đã chốt (câu hỏi 2 B2c). Ba tài khoản thử còn ở trạng thái khoá.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-131]

- **Ngày giờ:** 2026-12-19 23:04:32
- **Kết quả thực tế:** Tiền điều kiện: sau khi đổi sang Shipper, cửa sổ B thấy "Cổng thông tin Shipper", "7 đơn khả dụng". Bước 1: chọn "Customer", không có hộp xác nhận. Bước 2: tải lại /admin/shipper vẫn ở trang "Cổng thông tin Shipper", Sidebar vẫn ghi NHÂN VIÊN GIAO NHẬN, thấy đơn #12, người nhận Customer Công Ty, SĐT 0900000015, địa chỉ 96A Trần Phú, Hà Đông, Hà Nội, tổng 500,000₫. GET /shipper/orders/pending trả 200 kèm danh sách đơn.
- **Ghi chú:** Thử lặp: 3/3 lần hợp lệ tái hiện (lần 1, r2, r4). Lần r3 hỏng ở tiền điều kiện (vai chưa kịp lưu Shipper trước khi đăng nhập, bị đưa về /login), không tính. Kỳ vọng YC-121 là Phỏng đoán (NV-113): chỉ báo lỗi khi nhóm đã chốt. Nghi API vẫn nhận vai cũ trong token cũ.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-139]

- **Ngày giờ:** 2026-12-19 23:05:05
- **Kết quả thực tế:** Admin: Doanh thu 1,290,000₫, Đơn hàng 12, biểu đồ "Doanh thu 7 ngày qua". Thủ kho: tiêu đề "Tổng quan cửa hàng", Doanh thu 1,290,000₫, Đơn hàng 12; nhãn trục và đường vẽ của biểu đồ giống hệt của admin.
- **Ghi chú:** So đường vẽ SVG của biểu đồ giữa hai lần xem: trùng khớp. Ảnh admin: TC-139-L1_admin.png.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-110]

- **Ngày giờ:** 2026-12-19 23:09:36
- **Kết quả thực tế:** Thêm [QA] Tồn kho & biến thể, size L: toast "Đã thêm sản phẩm vào giỏ hàng!". Bấm Logout: URL http://localhost:5174/login. Local Storage: omnimart_token = null, omnimart_user = null, omnimart_cart còn 1 dòng [QA] Tồn kho & biến thể, size L, số lượng 1. Trang /login không có Navbar, nên không thấy nút "Login / Signup".
- **Ghi chú:** Kỳ vọng "Navbar hiện Login / Signup" không áp dụng được vì trang /login không có Navbar (xem ảnh). Phần chính của YC-110 đúng. Đề nghị chỉnh câu kỳ vọng ở bản TC sau. Đã dọn omnimart_cart.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-117]

- **Ngày giờ:** 2026-12-19 23:09:56
- **Kết quả thực tế:** Bước 2: ô Email có thuộc tính disabled, giá trị customer@gmail.com; gõ vào bị từ chối (ElementNotInteractableException). Bước 3: toast "Cập nhật hồ sơ thành công!"; GET /user/profile sau đó trả name "Customer Sửa C1", phone "0912345678".
- **Ghi chú:** Không chạy lại seed được trên máy này trong lúc chạy; đã trả hồ sơ về Customer Demo / 0900000005 bằng PUT /user/profile (đã kiểm lại bằng GET).
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-118]

- **Ngày giờ:** 2026-12-19 23:10:24
- **Kết quả thực tế:** Toast "Cập nhật hồ sơ thành công!"; GET /user/profile sau đó trả phone "abc".
- **Ghi chú:** Ca chỉ ghi quan sát (NV-108). Đã trả số điện thoại về 0900000005 bằng PUT /user/profile.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-120]

- **Ngày giờ:** 2026-12-19 23:10:52
- **Kết quả thực tế:** Tệp avatar_c1.jpg (2.496 byte). Bước 2: toast "Cập nhật ảnh đại diện thành công!", ảnh đại diện đổi sang ảnh vừa chọn (tệp avatar_4932ab0b-0e66-48c8-9157-1e0e0ad2ca9f_1797696661571.jpeg trong kho avatars). Bước 3 (F5): ảnh mất, về chữ cái mặc định; GET /user/profile trả avatar null.
- **Ghi chú:** Bước 3 chỉ quan sát (NV-119): ảnh không còn sau khi tải lại, trường avatar trong CSDL vẫn null. Việc dọn: xoá tay tệp trên trong kho avatars (seed không dọn, DL-103). Ảnh F5: TC-120-L1_f5.png.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-121]

- **Ngày giờ:** 2026-12-19 23:11:11
- **Kết quả thực tế:** Ô chọn tệp có accept="image/*". Chọn note_c1.txt: toast "Cập nhật ảnh đại diện thành công!"; ảnh đại diện trỏ tới tệp avatar_4932ab0b-0e66-48c8-9157-1e0e0ad2ca9f_1797696678744.plain trong kho avatars (ảnh vỡ).
- **Ghi chú:** Ca chỉ ghi quan sát (NV-109): hệ thống nhận tệp không phải ảnh. Script gửi tệp thẳng vào ô chọn tệp, tương đương chọn "All files". Việc dọn: xoá tay tệp .plain trên trong kho avatars.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-132]

- **Ngày giờ:** 2026-12-19 23:11:55
- **Kết quả thực tế:** Sidebar có đúng 8 mục theo thứ tự: Tổng quan, Khách hàng, Danh mục, Sản phẩm, Đơn hàng, Mã giảm giá, CSKH Chat, Shipper Portal.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-133]

- **Ngày giờ:** 2026-12-19 23:12:04
- **Kết quả thực tế:** Sidebar có đúng 3 mục: Tổng quan, Đơn hàng, CSKH Chat.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-134]

- **Ngày giờ:** 2026-12-19 23:12:11
- **Kết quả thực tế:** Sidebar có đúng 2 mục: Tổng quan, Shipper Portal.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-135]

- **Ngày giờ:** 2026-12-19 23:12:19
- **Kết quả thực tế:** Sidebar có đúng 4 mục: Tổng quan, Danh mục, Sản phẩm, Đơn hàng.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-136]

- **Ngày giờ:** 2026-12-19 23:12:27
- **Kết quả thực tế:** Sau bước 1 và bước 2, URL vẫn http://localhost:5173/login; không có Sidebar hay dữ liệu quản trị; không có thông báo nào.
- **Ghi chú:** Khớp NV-116.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-137]

- **Ngày giờ:** 2026-12-19 23:12:38
- **Kết quả thực tế:** GET /admin/users?search= trả 403 {"message":"Forbidden"}. Bảng chỉ có dòng "Không tìm thấy người dùng", không có email hay tên người dùng nào. URL vẫn /admin/users.
- **Ghi chú:** Khớp NV-117: khung trang vẫn mở.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-138]

- **Ngày giờ:** 2026-12-19 23:12:47
- **Kết quả thực tế:** Bước 2: GET /admin/products trả 403 {"message":"Forbidden"}, trang hiện "Không tìm thấy sản phẩm nào". Bước 3: GET /admin/vouchers trả 403 {"message":"Forbidden"}, không có mã giảm giá nào.
- **Ghi chú:** Ảnh bước 2: TC-138-L1_b2.png.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-105]

- **Ngày giờ:** 2026-12-19 23:13:25
- **Kết quả thực tế:** Bước 1 in 400 và {"message":"Thiếu email, password hoặc name"}. Bước 2 in 400 và {"message":"User not found"}.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-108]

- **Ngày giờ:** 2026-12-19 23:13:28
- **Kết quả thực tế:** Bước 1: phản hồi {"message":"Đăng ký thành công!","user":{…,"email":"test_c1_108@gmail.com","name":"Test C1 Vai","role":"customer"}}, không cần token. Bước 2: đăng nhập WebAdmin bằng test_c1_108@gmail.com, URL vẫn http://localhost:5173/login, không có thông báo.
- **Ghi chú:** Bước 2 chạy bằng Selenium lúc 23:13:36.
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-119]

- **Ngày giờ:** 2026-12-19 23:13:28
- **Kết quả thực tế:** In 400 và {"message":"Name is required"}.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-123]

- **Ngày giờ:** 2026-12-19 23:13:28
- **Kết quả thực tế:** Cả ba lệnh in 401 và {"message":"Unauthorized"}.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-124]

- **Ngày giờ:** 2026-12-19 23:13:28
- **Kết quả thực tế:** In 401 và {"message":"Invalid token"}, không có dữ liệu hồ sơ.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-128]

- **Ngày giờ:** 2026-12-19 23:13:28
- **Kết quả thực tế:** Bước 2: id f1b097aa-…, vai cskh. Bước 3: in 400 và {"message":"Invalid role"}. Bước 4: vai vẫn cskh.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [L1][TC-129]

- **Ngày giờ:** 2026-12-19 23:13:29
- **Kết quả thực tế:** In 400 và {"message":"Invalid role"}. Vai trước và sau đều là cskh.
- **Ghi chú:** –
- Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

## 5. Thống kê

| Kết quả chạy | Số lần chạy |
|---|---|
| Đạt | 37 |
| Không đạt | 3 |
| Bị chặn | 0 |
| Không chạy được | 0 |
| Bỏ qua | 0 |
| **Tổng** | **40** (TC-000 và 39 ca C1) |

Ca Không đạt chuyển sang B11: TC-122 (YC-116), TC-130 (YC-119, Phỏng đoán), TC-131 (YC-121, Phỏng đoán).

## 6. AIO Tests (G0.8)

Cập nhật Cycle `L1` trên AIO Tests là việc làm tay trên giao diện (G0.8 mục 4), Claude không làm được.

## Lịch sử

- 19/12/2026 23:20 – Claude (uỷ quyền của Lê Quang Trường): tạo bản nháp đẩy Jira từ phiếu. Tự duyệt, DAT.
- 19/12/2026 23:45 – J-PUSH: tạo 40 Lần chạy OMNI-615..OMNI-654 (TC-000 → OMNI-615, theo thứ tự DOC-04), đính kèm 34 ảnh chính; 6 ca API không có ảnh. Chuyển DA_DAY_JIRA.
