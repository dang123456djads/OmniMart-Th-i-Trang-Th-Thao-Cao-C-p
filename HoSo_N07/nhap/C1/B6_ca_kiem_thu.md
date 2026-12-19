---
buoc: B6
cum: C1
nguoi_viet: Lê Quang Trường
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B6 – Ca kiểm thử hộp đen – Cụm C1 Tài khoản & phân quyền

## Căn cứ

Bản nháp này viết lúc 21:45 ngày 19/12/2026, từ snapshot Jira lấy cùng ngày. Lúc đó Jira chưa có Ca kiểm thử nào của C1 (JQL `issuetype = "Ca kiểm thử" AND parent = OMNI-60` trả rỗng). Căn cứ gồm:
- **Jira:** Story US-101 đến US-105 (26 AC); YC-101 đến YC-125; LN-101 đến LN-106; NV-101 đến NV-120.
- **Hồ sơ C1:** Kịch bản KB-101 đến KB-118 (`B4_kich_ban.md`); phân tích đầu vào PT-101 đến PT-110 cùng các bảng quyết định và chuyển trạng thái (`B5_phan_tich.md`).
- **Mã:** seed `MobileApp/backend/supabase/seed_qa.sql:29-40`.
  - WebClient: `SignUp.jsx`, `Login.jsx`, `Profile.jsx`, `ProductDetail.jsx`, `components/Navbar.jsx`, `context/AuthContext.jsx`.
  - WebAdmin: `App.jsx`, `Login.jsx`, `Users.jsx`, `Dashboard.jsx`, `ShipperPortal.jsx`, `components/Sidebar.jsx`.
  - Backend: `routes/auth.js`, `routes/user.js`, `routes/admin.js`.

## Quy ước

**Số ca và mã.** 39 ca, TC-101 đến TC-139. Dải mã C1 bắt đầu từ 101 vì Jira chưa có TC nào của C1.
- 33 ca theo đúng số ca dự kiến của 18 kịch bản ở B4.
- 6 ca thêm theo yêu cầu B6 "mỗi lớp không hợp lệ một ca riêng". Đó là các lớp trong PT có kỳ vọng ghi trong YC: TC-105, TC-112, TC-119, TC-124, TC-126, TC-129.
- Các lớp còn lại của PT không có YC nên không thành ca; mục 3 ghi lý do từng lớp.

**Trường trên Jira.**
- Mọi TC có Parent là Epic C1 (OMNI-60), Assignee Lê Quang Trường, Labels `c1`.
- Ưu tiên kiểm thử lấy theo kịch bản của ca. Loại ca và Tự động hoá được lấy theo D6.

**Kết quả mong đợi** lấy theo YC và LN, không theo hành vi hiện tại của mã.
- Ca dựa trên YC mức Phỏng đoán ghi thêm "(căn cứ Phỏng đoán – NV-xxx)" và chưa dùng để kết luận lỗi.
- Ca có ngưỡng CHƯA CÓ CĂN CỨ chỉ ghi quan sát.

**Tài khoản thử.**
- Chỉ khoá, mở khoá, đổi vai trên tài khoản `test_c1_...` tự tạo, không đụng tài khoản seed.
- Họ tên tài khoản thử bắt đầu bằng "Test C1", không chứa chữ "Khách", để không lẫn vào kết quả tìm của TC-125.
- `seed_qa.sql` không xoá tài khoản thử. Vì vậy mỗi lần chạy, nếu email đã có thì thêm hậu tố giờ chạy, ví dụ `test_c1_115_2101@gmail.com`.

**Tiền điều kiện chung**, mọi ca đều có:
- Backend chạy ở `http://localhost:3000`, WebClient ở `http://localhost:5174`, WebAdmin ở `http://localhost:5173`.
- Vừa chạy lại `seed_qa.sql`, trừ khi ca ghi khác.
- Mọi tài khoản dùng mật khẩu `123456`.

**Tài khoản seed dùng trong C1** (`seed_qa.sql:29-40`).

| Email | Họ tên | Vai | Trạng thái |
|---|---|---|---|
| `dang@gmail.com` | Admin OmniMart | admin | hoạt động |
| `cskh@gmail.com` | CSKH Demo | cskh | hoạt động |
| `shipper@gmail.com` | Shipper Demo | shipper | hoạt động |
| `thukho@gmail.com` | Thủ Kho Demo | thukho | hoạt động |
| `customer@gmail.com` | Customer Demo | customer | hoạt động |
| `vip@gmail.com`, `vipexpired@gmail.com`, `noaddress@gmail.com` | Khách VIP Demo, Khách VIP Hết Hạn, Khách Chưa Có ĐC | customer | hoạt động |
| `locked@gmail.com` | Khách Bị Khóa | customer | bị khoá |

**Đăng nhập trên giao diện.**
- **WebClient:**
  1. Mở `http://localhost:5174/login`.
  2. Nhập email vào ô `name@company.com` và mật khẩu vào ô `••••••••`.
  3. Bấm "Đăng nhập".
- **WebAdmin:**
  1. Mở `http://localhost:5173/login` (tiêu đề "Đăng nhập Admin").
  2. Nhập vào ô `admin@omnimart.com` và ô `••••••••`.
  3. Bấm "Vào hệ thống quản trị".

**Ca gọi API** dùng PowerShell 5.1.

*Lệnh 0* tạo tài khoản thử. Thay email và họ tên theo ca:

```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/register -ContentType 'application/json; charset=utf-8' -Body '{"name":"Test C1","email":"test_c1_xxx@gmail.com","password":"123456"}'
```

*Lệnh 1* lấy token. Thay email theo ca:

```powershell
$t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType 'application/json' -Body '{"email":"dang@gmail.com","password":"123456"}').token
```

*Lệnh 2* gọi API, in mã lỗi kèm thông báo khi bị từ chối. Thay `<PHƯƠNG THỨC>`, `<ĐƯỜNG DẪN>`, `<BODY>` theo ca:

```powershell
try { Invoke-RestMethod -Method <PHƯƠNG THỨC> -Uri http://localhost:3000<ĐƯỜNG DẪN> -Headers @{Authorization="Bearer $t"} -ContentType 'application/json' -Body '<BODY>' } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
```

*Lệnh 3* lấy `id` của một tài khoản thử. Chạy sau Lệnh 1 với `dang@gmail.com`:

```powershell
$id = (Invoke-RestMethod -Uri "http://localhost:3000/admin/users?search=test_c1_xxx" -Headers @{Authorization="Bearer $t"}).data[0].id; $id
```

Khi đẩy Jira, mỗi TC ghi đủ các lệnh đã thay giá trị, để ca tự đọc được. Trong bản nháp này, bước API ghi gọn, ví dụ "Lệnh 1 với <email>" và "Lệnh 2 với <phương thức> <đường dẫn> <body>".

## 1. Danh sách ca

| Mã | Summary | KB | Loại ca | Ưu tiên | Tự động |
|---|---|---|---|---|---|
| TC-101 | Khách đăng ký bằng họ tên, email mới, mật khẩu khớp và đăng nhập được ngay | KB-101 | Luồng chính | Cao | Có |
| TC-102 | Chặn đăng ký khi Xác nhận mật khẩu khác Mật khẩu | KB-102 | Lớp tương đương không hợp lệ | Cao | Có |
| TC-103 | Đăng ký với mật khẩu 1 ký tự ở biên dưới của luật không rỗng | KB-102 | Biên | Cao | Không |
| TC-104 | Đăng ký với họ tên chỉ gồm dấu cách | KB-102 | Biên | Cao | Không |
| TC-105 | Từ chối 400 khi gọi API đăng ký thiếu họ tên | KB-102 | Lớp tương đương không hợp lệ | Cao | Không |
| TC-106 | Không tạo tài khoản khi đăng ký lại bằng customer@gmail.com | KB-103 | Lớp tương đương không hợp lệ | Cao | Có |
| TC-107 | Không tạo tài khoản khi đăng ký bằng CUSTOMER@gmail.com khác chữ hoa | KB-103 | Lớp tương đương không hợp lệ | Cao | Có |
| TC-108 | Tài khoản đăng ký qua API kèm role admin vẫn là customer | KB-104 | Lớp tương đương không hợp lệ | Trung bình | Không |
| TC-109 | Customer đăng nhập WebClient đúng mật khẩu, nhận token và về trang chủ | KB-105 | Chuyển trạng thái | Cao | Có |
| TC-110 | Customer đăng xuất, phiên bị xoá, về trang đăng nhập và giỏ hàng được giữ | KB-105 | Chuyển trạng thái | Cao | Có |
| TC-111 | Từ chối đăng nhập WebClient khi sai mật khẩu | KB-106 | Lớp tương đương không hợp lệ | Cao | Có |
| TC-112 | Từ chối đăng nhập WebClient bằng email chưa đăng ký | KB-106 | Lớp tương đương không hợp lệ | Cao | Có |
| TC-113 | Từ chối đăng nhập bằng email Customer@Gmail.com khác chữ hoa | KB-106 | Lớp tương đương không hợp lệ | Cao | Có |
| TC-114 | Từ chối đăng nhập WebClient của locked@gmail.com đang bị khoá | KB-107 | Chuyển trạng thái | Cao | Có |
| TC-115 | Admin khoá rồi mở khoá tài khoản test_, lần đăng nhập mới bị chặn rồi thành công | KB-107 | Chuyển trạng thái | Cao | Không |
| TC-116 | Admin đăng nhập WebClient về trang chủ như khách, không có lối vào quản trị | KB-108 | Luồng thay thế | Trung bình | Có |
| TC-117 | Customer sửa họ tên và số điện thoại 10 chữ số ở trang Hồ sơ | KB-109 | Luồng chính | Cao | Có |
| TC-118 | Customer lưu số điện thoại abc không đúng định dạng | KB-109 | Lớp tương đương không hợp lệ | Cao | Không |
| TC-119 | Từ chối 400 khi gọi API sửa hồ sơ với họ tên rỗng | KB-109 | Lớp tương đương không hợp lệ | Cao | Không |
| TC-120 | Customer tải ảnh đại diện bằng tệp jpg | KB-110 | Luồng chính | Cao | Có |
| TC-121 | Customer chọn tệp txt làm ảnh đại diện | KB-110 | Lớp tương đương không hợp lệ | Cao | Không |
| TC-122 | Customer mở tab Bảo mật để đổi mật khẩu theo CNPM | KB-111 | Luồng chính | Trung bình | Có |
| TC-123 | Từ chối 401 khi gọi API xem, sửa hồ sơ và tải ảnh không có token | KB-112 | Lớp tương đương không hợp lệ | Cao | Không |
| TC-124 | Từ chối 401 khi gọi API hồ sơ với token sai | KB-112 | Lớp tương đương không hợp lệ | Cao | Không |
| TC-125 | Admin tìm Khách ở trang người dùng và thấy đúng 4 dòng | KB-113 | Luồng chính | Trung bình | Có |
| TC-126 | Admin tìm zzz và thấy Không tìm thấy người dùng | KB-113 | Lớp tương đương không hợp lệ | Trung bình | Có |
| TC-127 | Admin đổi vai tài khoản test_ từ Customer sang CSKH, lưu ngay | KB-114 | Luồng chính | Cao | Có |
| TC-128 | Từ chối 400 khi API đổi vai nhận superadmin | KB-114 | Lớp tương đương không hợp lệ | Cao | Không |
| TC-129 | Từ chối 400 khi API đổi vai nhận Admin viết hoa | KB-114 | Biên | Cao | Không |
| TC-130 | Phiên đang mở của tài khoản test_ bị từ chối sau khi admin khoá | KB-115 | Chuyển trạng thái | Cao | Không |
| TC-131 | Tài khoản test_ vừa bị hạ từ shipper về customer không dùng được Shipper Portal | KB-115 | Chuyển trạng thái | Cao | Không |
| TC-132 | Sidebar của admin hiện đủ 8 mục | KB-116 | Bảng quyết định | Trung bình | Có |
| TC-133 | Sidebar của cskh chỉ hiện Tổng quan, Đơn hàng, CSKH Chat | KB-116 | Bảng quyết định | Trung bình | Có |
| TC-134 | Sidebar của shipper chỉ hiện Tổng quan, Shipper Portal | KB-116 | Bảng quyết định | Trung bình | Có |
| TC-135 | Sidebar của thukho chỉ hiện Tổng quan, Danh mục, Sản phẩm, Đơn hàng | KB-116 | Bảng quyết định | Trung bình | Có |
| TC-136 | Customer đăng nhập WebAdmin đúng mật khẩu bị giữ ở trang đăng nhập | KB-117 | Bảng quyết định | Cao | Có |
| TC-137 | Shipper gõ thẳng /admin/users không lấy được dữ liệu người dùng | KB-117 | Bảng quyết định | Cao | Không |
| TC-138 | CSKH gõ thẳng /admin/products và /admin/vouchers không lấy được dữ liệu | KB-117 | Bảng quyết định | Cao | Không |
| TC-139 | Thủ kho xem trang Tổng quan cùng doanh thu và số đơn với admin | KB-118 | Luồng chính | Trung bình | Có |

**Tổng:** 29 ca Cao, 10 ca Trung bình; 23 ca tự động hoá được, 16 ca không.

## 2. Chi tiết từng ca

### TC-101 – Đăng ký thành công → `OMNI-505`

- **Summary:** `[TC-101] Khách đăng ký bằng họ tên, email mới, mật khẩu khớp và đăng nhập được ngay`
- **AC phủ:** US-101-AC1.
- **Tiền điều kiện:** tiền điều kiện chung; chưa đăng nhập; email `test_c1_101@gmail.com` chưa có tài khoản.
- **Dữ liệu:** Họ và tên `Test C1 Đăng Ký`, Email `test_c1_101@gmail.com`, Mật khẩu và Xác nhận mật khẩu `123456`.
- **Bước:**
  1. Mở `http://localhost:5174/signup`.
  2. Nhập ô "Họ và tên" (`Nguyễn Văn A`), ô "Email" (`name@company.com`), ô "Mật khẩu" và ô "Xác nhận mật khẩu" theo dữ liệu.
  3. Bấm "Tạo tài khoản".
  4. Ở trang đăng nhập, đăng nhập bằng `test_c1_101@gmail.com` / `123456`.
- **Kết quả mong đợi:**
  - Sau bước 3, toast "Đăng ký thành công! Vui lòng đăng nhập." hiện ra, URL chuyển sang `http://localhost:5174/login` (YC-101).
  - Sau bước 4, URL là `http://localhost:5174/` và Navbar có nút "Logout" (YC-101, YC-106).
- **Hậu điều kiện:** tài khoản thử còn lại; lần chạy sau đổi hậu tố email.
- **Liên kết:** KB-101, YC-101, US-101, PT-101, PT-102, PT-103.

### TC-102 – Xác nhận mật khẩu không khớp → `OMNI-506`

- **Summary:** `[TC-102] Chặn đăng ký khi Xác nhận mật khẩu khác Mật khẩu`
- **AC phủ:** US-101-AC2.
- **Tiền điều kiện:** tiền điều kiện chung; chưa đăng nhập; mở DevTools tab Network.
- **Dữ liệu:** Họ và tên `Test C1 Không Khớp`, Email `test_c1_102@gmail.com`, Mật khẩu `123456`, Xác nhận mật khẩu `1234567`.
- **Bước:**
  1. Mở `http://localhost:5174/signup`, nhập bốn ô theo dữ liệu.
  2. Bấm "Tạo tài khoản".
- **Kết quả mong đợi:**
  - Toast đỏ "Mật khẩu xác nhận không khớp". URL vẫn là `http://localhost:5174/signup`.
  - Tab Network không có yêu cầu `POST /auth/register` (YC-102).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-102, YC-102, US-101, PT-102.

### TC-103 – Mật khẩu 1 ký tự → `OMNI-507`

- **Summary:** `[TC-103] Đăng ký với mật khẩu 1 ký tự ở biên dưới của luật không rỗng`
- **AC phủ:** US-101-AC4.
- **Tiền điều kiện:** tiền điều kiện chung; chưa đăng nhập.
- **Dữ liệu:** Họ và tên `Test C1 Một Ký Tự`, Email `test_c1_103@gmail.com`, Mật khẩu và Xác nhận mật khẩu `1`.
- **Bước:**
  1. Mở `http://localhost:5174/signup`, nhập theo dữ liệu, bấm "Tạo tài khoản".
  2. Đăng nhập WebClient bằng `test_c1_103@gmail.com` / `1`.
- **Kết quả mong đợi:**
  - Theo YC-104 và LN-102, đăng ký chỉ yêu cầu mật khẩu không rỗng. Vì vậy mật khẩu `1` nằm ngay trên biên và được chấp nhận: toast "Đăng ký thành công! Vui lòng đăng nhập.", bước 2 đăng nhập được.
  - Độ dài tối thiểu của mật khẩu CHƯA CÓ CĂN CỨ. Ca chỉ ghi quan sát, không kết luận lỗi (NV-102).
- **Hậu điều kiện:** tài khoản thử còn lại.
- **Liên kết:** KB-102, YC-104, US-101, PT-102.

### TC-104 – Họ tên toàn dấu cách → `OMNI-508`

- **Summary:** `[TC-104] Đăng ký với họ tên chỉ gồm dấu cách`
- **AC phủ:** US-101-AC4.
- **Tiền điều kiện:** tiền điều kiện chung; chưa đăng nhập.
- **Dữ liệu:** Họ và tên `   ` (ba dấu cách), Email `test_c1_104@gmail.com`, Mật khẩu và Xác nhận mật khẩu `123456`.
- **Bước:**
  1. Mở `http://localhost:5174/signup`, nhập theo dữ liệu, bấm "Tạo tài khoản".
  2. Đăng nhập WebClient bằng `test_c1_104@gmail.com`, mở `http://localhost:5174/profile`, xem ô "Họ và tên".
- **Kết quả mong đợi:**
  - Theo LN-102, tên được cắt khoảng trắng hai đầu trước khi lưu. YC-104 hiện ghi tên toàn dấu cách được chấp nhận và lưu rỗng.
  - Quy tắc tên CHƯA CÓ CĂN CỨ. Ca ghi lại thông báo ở bước 1 và giá trị ô "Họ và tên" ở bước 2, không kết luận lỗi (NV-102).
- **Hậu điều kiện:** tài khoản thử còn lại.
- **Liên kết:** KB-102, YC-104, US-101, PT-103.

### TC-105 – API đăng ký thiếu họ tên → `OMNI-509`

- **Summary:** `[TC-105] Từ chối 400 khi gọi API đăng ký thiếu họ tên`
- **AC phủ:** US-101-AC4.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** body `{"email":"test_c1_105@gmail.com","password":"123456"}`, không có `name`.
- **Bước:**
  1. Chạy:
     ```powershell
     try { Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/register -ContentType 'application/json' -Body '{"email":"test_c1_105@gmail.com","password":"123456"}' } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
     ```
  2. Chạy Lệnh 1 với `test_c1_105@gmail.com`.
- **Kết quả mong đợi:**
  - Bước 1 in `400` và `{"message":"Thiếu email, password hoặc name"}`. Căn cứ YC-104, LN-102: tên không được rỗng.
  - Bước 2 bị từ chối với `400` "User not found", chứng tỏ không có tài khoản nào được tạo.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-102, YC-104, US-101, PT-103.

### TC-106 – Email đã tồn tại → `OMNI-510`

- **Summary:** `[TC-106] Không tạo tài khoản khi đăng ký lại bằng customer@gmail.com`
- **AC phủ:** US-101-AC3.
- **Tiền điều kiện:** tiền điều kiện chung; chưa đăng nhập.
- **Dữ liệu:** Họ và tên `Test C1 Trùng`, Email `customer@gmail.com`, Mật khẩu và Xác nhận mật khẩu `654321`.
- **Bước:**
  1. Mở `http://localhost:5174/signup`, nhập theo dữ liệu, bấm "Tạo tài khoản".
  2. Đăng nhập WebClient bằng `customer@gmail.com` / `123456`.
- **Kết quả mong đợi:**
  - Bước 1: toast đỏ "Email đã tồn tại", URL vẫn là `/signup` (YC-103).
  - Bước 2 vẫn đăng nhập được bằng mật khẩu cũ `123456`, tức tài khoản cũ không bị thay.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-103, YC-103, US-101, PT-101.

### TC-107 – Email trùng khác chữ hoa → `OMNI-511`

- **Summary:** `[TC-107] Không tạo tài khoản khi đăng ký bằng CUSTOMER@gmail.com khác chữ hoa`
- **AC phủ:** US-101-AC3.
- **Tiền điều kiện:** tiền điều kiện chung; chưa đăng nhập.
- **Dữ liệu:** Họ và tên `Test C1 Chữ Hoa`, Email `CUSTOMER@gmail.com`, Mật khẩu và Xác nhận mật khẩu `654321`.
- **Bước:**
  1. Mở `http://localhost:5174/signup`, nhập theo dữ liệu, bấm "Tạo tài khoản".
  2. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/users`, gõ `customer@gmail` vào ô "Tìm kiếm theo tên, email...".
- **Kết quả mong đợi:**
  - Bước 1: báo lỗi, URL vẫn là `/signup`, không có toast thành công (YC-103: email duy nhất, không phân biệt chữ hoa).
  - Bước 2: chỉ có một dòng `customer@gmail.com`.
  - Ghi nguyên văn thông báo ở bước 1 để đối chiếu NV-101 (thông báo khác TC-106 và lộ chi tiết lỗi CSDL).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-103, YC-103, US-101, PT-101.

### TC-108 – Đăng ký kèm role admin → `OMNI-512`

- **Summary:** `[TC-108] Tài khoản đăng ký qua API kèm role admin vẫn là customer`
- **AC phủ:** US-101-AC5.
- **Tiền điều kiện:** tiền điều kiện chung; không có token.
- **Dữ liệu:** body `{"name":"Test C1 Vai","email":"test_c1_108@gmail.com","password":"123456","role":"admin"}`.
- **Bước:**
  1. Chạy:
     ```powershell
     Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/register -ContentType 'application/json' -Body '{"name":"Test C1 Vai","email":"test_c1_108@gmail.com","password":"123456","role":"admin"}' | ConvertTo-Json
     ```
  2. Đăng nhập WebAdmin bằng `test_c1_108@gmail.com` / `123456`.
- **Kết quả mong đợi:**
  - Bước 1 thành công không cần token; phản hồi có `"role": "customer"` (YC-105).
  - Bước 2 không vào được `/admin`, URL vẫn là `http://localhost:5173/login` (YC-105, YC-122).
- **Hậu điều kiện:** tài khoản thử còn lại.
- **Liên kết:** KB-104, YC-105, US-101.

### TC-109 – Đăng nhập đúng → `OMNI-513`

- **Summary:** `[TC-109] Customer đăng nhập WebClient đúng mật khẩu, nhận token và về trang chủ`
- **AC phủ:** US-102-AC1.
- **Tiền điều kiện:** tiền điều kiện chung; chưa đăng nhập (trạng thái S0 của bảng 3.1 B5).
- **Dữ liệu:** `customer@gmail.com` / `123456`.
- **Bước:**
  1. Đăng nhập WebClient bằng dữ liệu.
  2. Mở DevTools, tab Application, mục Local Storage của `http://localhost:5174`.
- **Kết quả mong đợi:**
  - URL là `http://localhost:5174/`. Navbar có biểu tượng hồ sơ và nút "Logout", không còn "Login / Signup".
  - Local Storage có `omnimart_token` (chuỗi JWT) và `omnimart_user` với `"role":"customer"`.
  - Đây là chuyển S0 → S1. Căn cứ YC-106.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-105, YC-106, US-102, PT-104.

### TC-110 – Đăng xuất → `OMNI-514`

- **Summary:** `[TC-110] Customer đăng xuất, phiên bị xoá, về trang đăng nhập và giỏ hàng được giữ`
- **AC phủ:** US-102-AC2.
- **Tiền điều kiện:** tiền điều kiện chung; giỏ hàng trống.
- **Dữ liệu:** `customer@gmail.com`; sản phẩm `[QA] Tồn kho & biến thể`, size L.
- **Bước:**
  1. Đăng nhập WebClient bằng `customer@gmail.com` (trạng thái S1).
  2. Ở `http://localhost:5174/`, mở sản phẩm `[QA] Tồn kho & biến thể`, chọn size L, bấm "Thêm vào giỏ hàng".
  3. Bấm "Logout" trên Navbar.
  4. Mở DevTools, tab Application, mục Local Storage.
- **Kết quả mong đợi:**
  - URL là `http://localhost:5174/login`. (trang đăng nhập), không còn nút "Logout" (sửa 20/12/2026 theo quyết định Test Lead).
  - Local Storage không còn `omnimart_token` và `omnimart_user`, nhưng vẫn còn `omnimart_cart` có sản phẩm vừa thêm.
  - Đây là chuyển S1 → S0. Căn cứ YC-110.
- **Hậu điều kiện:** xoá `omnimart_cart` trong Local Storage.
- **Liên kết:** KB-105, YC-110, US-102.

### TC-111 – Sai mật khẩu → `OMNI-515`

- **Summary:** `[TC-111] Từ chối đăng nhập WebClient khi sai mật khẩu`
- **AC phủ:** US-102-AC3.
- **Tiền điều kiện:** tiền điều kiện chung; chưa đăng nhập.
- **Dữ liệu:** `customer@gmail.com` / `654321`.
- **Bước:** đăng nhập WebClient bằng dữ liệu.
- **Kết quả mong đợi:**
  - Không đăng nhập được, URL vẫn là `http://localhost:5174/login`.
  - Hộp lỗi đỏ phía trên form hiện "Request failed with status code 400" (YC-107).
  - Local Storage không có `omnimart_token`.
  - Ghi chú: thông báo là câu kỹ thuật (NV-103).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-106, YC-107, US-102, PT-104.

### TC-112 – Email chưa đăng ký → `OMNI-516`

- **Summary:** `[TC-112] Từ chối đăng nhập WebClient bằng email chưa đăng ký`
- **AC phủ:** US-102-AC3.
- **Tiền điều kiện:** tiền điều kiện chung; chưa đăng nhập.
- **Dữ liệu:** `khongtontai_c1@gmail.com` / `123456`.
- **Bước:** đăng nhập WebClient bằng dữ liệu.
- **Kết quả mong đợi:**
  - Không đăng nhập được, URL vẫn là `/login`.
  - Hộp lỗi hiện "Request failed with status code 400", cùng câu với TC-111 (YC-107).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-106, YC-107, US-102, PT-104.

### TC-113 – Email khác chữ hoa → `OMNI-517`

- **Summary:** `[TC-113] Từ chối đăng nhập bằng email Customer@Gmail.com khác chữ hoa`
- **AC phủ:** US-102-AC4.
- **Tiền điều kiện:** tiền điều kiện chung; chưa đăng nhập.
- **Dữ liệu:** `Customer@Gmail.com` / `123456`.
- **Bước:** đăng nhập WebClient bằng dữ liệu.
- **Kết quả mong đợi:**
  - Không đăng nhập được, URL vẫn là `/login`. Hộp lỗi hiện "Request failed with status code 400".
  - Căn cứ YC-109 và LN-101: email so khớp nguyên chuỗi.
  - Ghi chú NV-104: nếu nhóm đổi YC-109 thành "không phân biệt chữ hoa" thì kỳ vọng của ca này đổi theo.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-106, YC-109, US-102, PT-104.

### TC-114 – Tài khoản bị khoá → `OMNI-518`

- **Summary:** `[TC-114] Từ chối đăng nhập WebClient của locked@gmail.com đang bị khoá`
- **AC phủ:** US-102-AC5.
- **Tiền điều kiện:** tiền điều kiện chung; `locked@gmail.com` có `is_active = false` theo seed (trạng thái K của bảng 3.2 B5).
- **Dữ liệu:** `locked@gmail.com` / `123456`.
- **Bước:** đăng nhập WebClient bằng dữ liệu.
- **Kết quả mong đợi:**
  - Không đăng nhập được, URL vẫn là `/login`.
  - Hộp lỗi hiện "Request failed with status code 403" (YC-108, LN-103). Đây là chuyển K –E1→ K.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-107, YC-108, US-102, PT-104.

### TC-115 – Khoá rồi mở khoá → `OMNI-519`

- **Summary:** `[TC-115] Admin khoá rồi mở khoá tài khoản test_, lần đăng nhập mới bị chặn rồi thành công`
- **AC phủ:** US-104-AC2.
- **Tiền điều kiện:**
  - Tiền điều kiện chung.
  - Đã chạy Lệnh 0 với `test_c1_115@gmail.com`, họ tên `Test C1 Khoá`.
  - Dùng hai cửa sổ: cửa sổ A thường cho admin, cửa sổ B ẩn danh cho tài khoản thử.
- **Dữ liệu:** `dang@gmail.com`, `test_c1_115@gmail.com`.
- **Bước:**
  1. Cửa sổ A: đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/users`, gõ `test_c1_115` vào ô tìm.
  2. Cửa sổ A: bấm nút có tooltip "Khóa tài khoản" ở dòng `test_c1_115@gmail.com`.
  3. Cửa sổ B: đăng nhập WebClient bằng `test_c1_115@gmail.com`.
  4. Cửa sổ A: bấm nút có tooltip "Mở khóa" ở cùng dòng.
  5. Cửa sổ B: đăng nhập lại.
- **Kết quả mong đợi:**
  - Bước 2: cột "Trạng thái" đổi sang bị khoá ngay, không cần tải lại (A → K, YC-118).
  - Bước 3: hộp lỗi "Request failed with status code 403", ở lại `/login` (YC-108).
  - Bước 4: cột "Trạng thái" về hoạt động (K → A).
  - Bước 5: đăng nhập được, về `http://localhost:5174/` (YC-118).
  - Ghi chú NV-115: không có hộp xác nhận ở bước 2 và 4.
- **Hậu điều kiện:** tài khoản thử còn lại ở trạng thái hoạt động.
- **Liên kết:** KB-107, YC-118, YC-108, US-104, PT-110.

### TC-116 – Admin đăng nhập WebClient → `OMNI-520`

- **Summary:** `[TC-116] Admin đăng nhập WebClient về trang chủ như khách, không có lối vào quản trị`
- **AC phủ:** US-102-AC6.
- **Tiền điều kiện:** tiền điều kiện chung; chưa đăng nhập.
- **Dữ liệu:** `dang@gmail.com` / `123456`.
- **Bước:**
  1. Đăng nhập WebClient bằng dữ liệu.
  2. Xem Navbar và mọi liên kết trên trang chủ.
- **Kết quả mong đợi:**
  - URL cuối cùng là `http://localhost:5174/`. Navbar giống của customer (giỏ hàng, hồ sơ, "Logout").
  - Không có liên kết hay nút nào dẫn tới trang quản trị (YC-111).
  - Ghi chú NV-106: mã điều hướng tới `/admin` rồi bị đưa về `/`.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-108, YC-111, US-102, PT-104.

### TC-117 – Sửa hồ sơ hợp lệ → `OMNI-521`

- **Summary:** `[TC-117] Customer sửa họ tên và số điện thoại 10 chữ số ở trang Hồ sơ`
- **AC phủ:** US-103-AC1.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `customer@gmail.com`; Họ và tên `Customer Sửa C1`, Số điện thoại `0912345678`.
- **Bước:**
  1. Đăng nhập WebClient bằng `customer@gmail.com`, mở `http://localhost:5174/profile`, tab "Hồ sơ cá nhân".
  2. Thử bấm vào ô "Email (Không thể thay đổi)".
  3. Sửa ô "Họ và tên" và ô "Số điện thoại" theo dữ liệu, bấm "Lưu thay đổi".
- **Kết quả mong đợi:**
  - Bước 2: ô Email bị khoá, không gõ được (YC-113).
  - Bước 3: toast "Cập nhật hồ sơ thành công!" (YC-113, LN-105).
- **Hậu điều kiện:** chạy lại `seed_qa.sql` để trả tên về `Customer Demo`, số điện thoại về `0900000005`.
- **Liên kết:** KB-109, YC-113, US-103, PT-106.

### TC-118 – Số điện thoại abc → `OMNI-522`

- **Summary:** `[TC-118] Customer lưu số điện thoại abc không đúng định dạng`
- **AC phủ:** US-103-AC3.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `customer@gmail.com`; Họ và tên `Customer Demo`, Số điện thoại `abc`.
- **Bước:**
  1. Đăng nhập WebClient bằng `customer@gmail.com`, mở `http://localhost:5174/profile`.
  2. Nhập ô "Số điện thoại" là `abc`, bấm "Lưu thay đổi".
- **Kết quả mong đợi:**
  - Theo YC-114, số điện thoại không kiểm định dạng, nên hệ thống lưu và hiện toast "Cập nhật hồ sơ thành công!".
  - Định dạng hợp lệ CHƯA CÓ CĂN CỨ. Ca ghi quan sát, không kết luận lỗi (NV-108).
- **Hậu điều kiện:** chạy lại `seed_qa.sql`.
- **Liên kết:** KB-109, YC-114, US-103, PT-106.

### TC-119 – API sửa hồ sơ tên rỗng → `OMNI-523`

- **Summary:** `[TC-119] Từ chối 400 khi gọi API sửa hồ sơ với họ tên rỗng`
- **AC phủ:** US-103-AC3.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** body `{"name":"","phone":"0900000005"}`.
- **Bước:**
  1. Lệnh 1 với `customer@gmail.com`.
  2. Lệnh 2 với `PUT /user/profile {"name":"","phone":"0900000005"}`.
- **Kết quả mong đợi:** in `400` và `{"message":"Name is required"}`. Căn cứ YC-114, LN-105: họ tên bắt buộc. Lớp này giao diện chặn bằng `required`, nên chỉ kiểm được qua API.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-109, YC-114, US-103, PT-106.

### TC-120 – Tải ảnh jpg → `OMNI-524`

- **Summary:** `[TC-120] Customer tải ảnh đại diện bằng tệp jpg`
- **AC phủ:** US-103-AC2.
- **Tiền điều kiện:** tiền điều kiện chung; có sẵn tệp `avatar_c1.jpg` dưới 1 MB trên máy chạy.
- **Dữ liệu:** `customer@gmail.com`, tệp `avatar_c1.jpg`.
- **Bước:**
  1. Đăng nhập WebClient bằng `customer@gmail.com`, mở `http://localhost:5174/profile`.
  2. Bấm biểu tượng máy ảnh cạnh ảnh đại diện, chọn `avatar_c1.jpg`.
  3. Tải lại trang (F5), xem ảnh đại diện.
- **Kết quả mong đợi:**
  - Bước 2: toast "Cập nhật ảnh đại diện thành công!" và ảnh đại diện đổi sang ảnh vừa chọn (YC-115).
  - Bước 3: ghi lại ảnh còn hay mất. YC-115 không nói ảnh phải còn sau khi tải lại trang, nên bước này chỉ để quan sát NV-119.
- **Hậu điều kiện:** tệp còn trong kho `avatars` của Supabase; ghi tên tệp vào lần chạy để dọn.
- **Liên kết:** KB-110, YC-115, US-103, PT-107.

### TC-121 – Tệp txt làm ảnh đại diện → `OMNI-525`

- **Summary:** `[TC-121] Customer chọn tệp txt làm ảnh đại diện`
- **AC phủ:** US-103-AC2.
- **Tiền điều kiện:** tiền điều kiện chung; có sẵn tệp `note_c1.txt` trên máy chạy.
- **Dữ liệu:** `customer@gmail.com`, tệp `note_c1.txt`.
- **Bước:**
  1. Đăng nhập WebClient bằng `customer@gmail.com`, mở `http://localhost:5174/profile`.
  2. Bấm biểu tượng máy ảnh. Trong hộp chọn tệp, đổi bộ lọc sang "All files", chọn `note_c1.txt`.
- **Kết quả mong đợi:**
  - YC-115 chỉ mô tả tệp ảnh; tệp không phải ảnh chưa có YC. Ca ghi lại toast và ảnh hiện ra, không kết luận lỗi (NV-109).
  - Ghi thêm: hộp chọn tệp mặc định chỉ hiện tệp ảnh (`accept="image/*"`).
- **Hậu điều kiện:** tệp còn trong kho `avatars` nếu được nhận; ghi tên để dọn.
- **Liên kết:** KB-110, YC-115, US-103, PT-107.

### TC-122 – Tab Bảo mật → `OMNI-526`

- **Summary:** `[TC-122] Customer mở tab Bảo mật để đổi mật khẩu theo CNPM`
- **AC phủ:** US-103-AC4.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `customer@gmail.com`.
- **Bước:**
  1. Đăng nhập WebClient bằng `customer@gmail.com`, mở `http://localhost:5174/profile`.
  2. Bấm tab "Bảo mật" ở cột trái.
- **Kết quả mong đợi:**
  - Có form đổi mật khẩu (mật khẩu hiện tại, mật khẩu mới) theo CNPM mục 2.1 a (YC-116).
  - Ghi chú NV-110: hai phiên khám phá thấy khung trống. Phạm vi chờ chốt (câu hỏi 3 của B2c); nếu nhóm bỏ chức năng thì bỏ ca này.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-111, YC-116, US-103.

### TC-123 – API hồ sơ không token → `OMNI-527`

- **Summary:** `[TC-123] Từ chối 401 khi gọi API xem, sửa hồ sơ và tải ảnh không có token`
- **AC phủ:** US-103-AC5.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** không có header Authorization.
- **Bước:** chạy lần lượt:
  ```powershell
  try { Invoke-RestMethod -Uri http://localhost:3000/user/profile } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
  try { Invoke-RestMethod -Method Put -Uri http://localhost:3000/user/profile -ContentType 'application/json' -Body '{"name":"X"}' } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
  try { Invoke-RestMethod -Method Post -Uri http://localhost:3000/user/upload-avatar } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
  ```
- **Kết quả mong đợi:** cả ba lệnh in `401` và `{"message":"Unauthorized"}` (YC-112).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-112, YC-112, US-103, PT-105.

### TC-124 – API hồ sơ token sai → `OMNI-528`

- **Summary:** `[TC-124] Từ chối 401 khi gọi API hồ sơ với token sai`
- **AC phủ:** US-103-AC5.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** header `Authorization: Bearer abc`.
- **Bước:**
  ```powershell
  try { Invoke-RestMethod -Uri http://localhost:3000/user/profile -Headers @{Authorization="Bearer abc"} } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
  ```
- **Kết quả mong đợi:** in `401` và không có dữ liệu hồ sơ nào (YC-112: chỉ người đã đăng nhập mới dùng được API hồ sơ). Ghi nguyên văn thông báo; theo mã là "Invalid token".
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-112, YC-112, US-103, PT-105.

### TC-125 – Tìm người dùng có khớp → `OMNI-529`

- **Summary:** `[TC-125] Admin tìm Khách ở trang người dùng và thấy đúng 4 dòng`
- **AC phủ:** US-104-AC1.
- **Tiền điều kiện:** tiền điều kiện chung; không có tài khoản nào khác có tên chứa "Khách".
- **Dữ liệu:** `dang@gmail.com`; chuỗi tìm `Khách`.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `dang@gmail.com`, bấm menu "Khách hàng" (`http://localhost:5173/admin/users`).
  2. Gõ `Khách` vào ô "Tìm kiếm theo tên, email...".
- **Kết quả mong đợi:**
  - Bảng có các cột "Người dùng", "Vai trò (Thay đổi trực tiếp)", "Ngày gia nhập", "Trạng thái", "Thao tác".
  - Sau bước 2 còn đúng 4 dòng: Khách VIP Demo, Khách VIP Hết Hạn, Khách Bị Khóa, Khách Chưa Có ĐC (YC-117).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-113, YC-117, US-104, PT-108.

### TC-126 – Tìm người dùng không khớp → `OMNI-530`

- **Summary:** `[TC-126] Admin tìm zzz và thấy Không tìm thấy người dùng`
- **AC phủ:** US-104-AC1.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `dang@gmail.com`; chuỗi tìm `zzz`.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/users`.
  2. Gõ `zzz` vào ô tìm.
- **Kết quả mong đợi:** bảng chỉ còn một dòng "Không tìm thấy người dùng" (YC-117).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-113, YC-117, US-104, PT-108.

### TC-127 – Đổi vai hợp lệ → `OMNI-531`

- **Summary:** `[TC-127] Admin đổi vai tài khoản test_ từ Customer sang CSKH, lưu ngay`
- **AC phủ:** US-104-AC3.
- **Tiền điều kiện:** tiền điều kiện chung; đã chạy Lệnh 0 với `test_c1_127@gmail.com`, họ tên `Test C1 Đổi Vai`.
- **Dữ liệu:** `dang@gmail.com`; vai mới "CSKH".
- **Bước:**
  1. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/users`, gõ `test_c1_127`.
  2. Ở cột "Vai trò (Thay đổi trực tiếp)" của dòng đó, chọn "CSKH".
  3. Tải lại trang, tìm lại `test_c1_127`.
- **Kết quả mong đợi:**
  - Bước 2 lưu ngay, không có hộp xác nhận (YC-120; ghi chú NV-115).
  - Bước 3: ô vai vẫn là "CSKH".
- **Hậu điều kiện:** tài khoản thử còn lại với vai cskh.
- **Liên kết:** KB-114, YC-120, US-104, PT-109, PT-110.

### TC-128 – API đổi vai superadmin → `OMNI-532`

- **Summary:** `[TC-128] Từ chối 400 khi API đổi vai nhận superadmin`
- **AC phủ:** US-104-AC3.
- **Tiền điều kiện:** tiền điều kiện chung; đã có `test_c1_127@gmail.com` (tạo bằng Lệnh 0 nếu chưa có).
- **Dữ liệu:** body `{"role":"superadmin"}`.
- **Bước:**
  1. Lệnh 1 với `dang@gmail.com`.
  2. Lệnh 3 với `test_c1_127`.
  3. Lệnh 2 với `PUT /admin/users/$id/role {"role":"superadmin"}` (đường dẫn viết `"/admin/users/$id/role"` trong ngoặc kép).
  4. Lệnh 3 lại, in thêm `.data[0].role`.
- **Kết quả mong đợi:**
  - Bước 3 in `400` và `{"message":"Invalid role"}` (YC-120).
  - Bước 4: vai không đổi.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-114, YC-120, US-104, PT-109.

### TC-129 – API đổi vai Admin viết hoa → `OMNI-533`

- **Summary:** `[TC-129] Từ chối 400 khi API đổi vai nhận Admin viết hoa`
- **AC phủ:** US-104-AC3.
- **Tiền điều kiện:** như TC-128.
- **Dữ liệu:** body `{"role":"Admin"}`.
- **Bước:** như TC-128, bước 3 dùng body `{"role":"Admin"}`.
- **Kết quả mong đợi:**
  - In `400` và `{"message":"Invalid role"}`: `Admin` không nằm trong danh sách vai (YC-120). Đây là điểm sát biên của chuỗi `admin`.
  - Vai của tài khoản thử không đổi.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-114, YC-120, US-104, PT-109.

### TC-130 – Phiên đang mở khi bị khoá → `OMNI-534`

- **Summary:** `[TC-130] Phiên đang mở của tài khoản test_ bị từ chối sau khi admin khoá`
- **AC phủ:** US-104-AC4.
- **Tiền điều kiện:**
  - Tiền điều kiện chung.
  - Đã chạy Lệnh 0 với `test_c1_130@gmail.com`, họ tên `Test C1 Phiên Khoá`.
  - Cửa sổ B ẩn danh đã đăng nhập WebClient bằng tài khoản này và mở `http://localhost:5174/profile` (trạng thái P1 của bảng 3.3 B5).
- **Dữ liệu:** `dang@gmail.com`, `test_c1_130@gmail.com`; họ tên mới `Test C1 Sau Khoá`.
- **Bước:**
  1. Cửa sổ A: đăng nhập WebAdmin bằng `dang@gmail.com`, mở `/admin/users`, tìm `test_c1_130`, bấm "Khóa tài khoản".
  2. Cửa sổ B, không tải lại trang: sửa ô "Họ và tên" thành `Test C1 Sau Khoá`, bấm "Lưu thay đổi".
- **Kết quả mong đợi:**
  - Bước 2 bị từ chối, không có toast "Cập nhật hồ sơ thành công!" (YC-119, căn cứ Phỏng đoán – NV-112).
  - Ghi lại toast và thông báo thực tế. Chỉ báo lỗi khi nhóm đã chốt kỳ vọng (câu hỏi 2 của B2c).
- **Hậu điều kiện:** tài khoản thử còn lại ở trạng thái khoá.
- **Liên kết:** KB-115, YC-119, US-104, PT-105.

### TC-131 – Phiên đang mở khi bị hạ vai → `OMNI-535`

- **Summary:** `[TC-131] Tài khoản test_ vừa bị hạ từ shipper về customer không dùng được Shipper Portal`
- **AC phủ:** US-104-AC5.
- **Tiền điều kiện:**
  - Tiền điều kiện chung.
  - Đã chạy Lệnh 0 với `test_c1_131@gmail.com`, họ tên `Test C1 Hạ Vai`. Admin đã đổi vai tài khoản này sang "Shipper" như các bước của TC-127.
  - Cửa sổ B ẩn danh đã đăng nhập WebAdmin bằng tài khoản này và mở `http://localhost:5173/admin/shipper` (thấy "Cổng thông tin Shipper").
- **Dữ liệu:** `dang@gmail.com`, `test_c1_131@gmail.com`; vai mới "Customer".
- **Bước:**
  1. Cửa sổ A: ở `/admin/users`, tìm `test_c1_131`, chọn vai "Customer".
  2. Cửa sổ B: tải lại `http://localhost:5173/admin/shipper`.
- **Kết quả mong đợi:**
  - Bước 2 không còn dùng được chức năng shipper: không thấy danh sách đơn và thông tin người nhận (YC-121, căn cứ Phỏng đoán – NV-113).
  - Ghi lại trang và dữ liệu thực tế. Chỉ báo lỗi khi nhóm đã chốt kỳ vọng.
- **Hậu điều kiện:** tài khoản thử còn lại với vai customer.
- **Liên kết:** KB-115, YC-121, US-104, PT-105.

### TC-132 – Sidebar admin → `OMNI-536`

- **Summary:** `[TC-132] Sidebar của admin hiện đủ 8 mục`
- **AC phủ:** US-105-AC1.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `dang@gmail.com`.
- **Bước:** đăng nhập WebAdmin bằng `dang@gmail.com`, xem Sidebar ở `http://localhost:5173/admin`.
- **Kết quả mong đợi:** Sidebar có đúng 8 mục theo thứ tự: Tổng quan, Khách hàng, Danh mục, Sản phẩm, Đơn hàng, Mã giảm giá, CSKH Chat, Shipper Portal (luật R1, YC-123).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-116, YC-123, US-105.

### TC-133 – Sidebar cskh → `OMNI-537`

- **Summary:** `[TC-133] Sidebar của cskh chỉ hiện Tổng quan, Đơn hàng, CSKH Chat`
- **AC phủ:** US-105-AC1.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `cskh@gmail.com`.
- **Bước:** đăng nhập WebAdmin bằng `cskh@gmail.com`, xem Sidebar ở `/admin`.
- **Kết quả mong đợi:** Sidebar có đúng 3 mục: Tổng quan, Đơn hàng, CSKH Chat. Không có Khách hàng, Danh mục, Sản phẩm, Mã giảm giá, Shipper Portal (luật R2, YC-123).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-116, YC-123, US-105.

### TC-134 – Sidebar shipper → `OMNI-538`

- **Summary:** `[TC-134] Sidebar của shipper chỉ hiện Tổng quan, Shipper Portal`
- **AC phủ:** US-105-AC1.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `shipper@gmail.com`.
- **Bước:** đăng nhập WebAdmin bằng `shipper@gmail.com`, xem Sidebar ở `/admin`.
- **Kết quả mong đợi:** Sidebar có đúng 2 mục: Tổng quan, Shipper Portal (luật R3, YC-123).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-116, YC-123, US-105.

### TC-135 – Sidebar thukho → `OMNI-539`

- **Summary:** `[TC-135] Sidebar của thukho chỉ hiện Tổng quan, Danh mục, Sản phẩm, Đơn hàng`
- **AC phủ:** US-105-AC1.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `thukho@gmail.com`.
- **Bước:** đăng nhập WebAdmin bằng `thukho@gmail.com`, xem Sidebar ở `/admin`.
- **Kết quả mong đợi:** Sidebar có đúng 4 mục: Tổng quan, Danh mục, Sản phẩm, Đơn hàng (luật R4, YC-123).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-116, YC-123, US-105.

### TC-136 – Customer vào WebAdmin → `OMNI-540`

- **Summary:** `[TC-136] Customer đăng nhập WebAdmin đúng mật khẩu bị giữ ở trang đăng nhập`
- **AC phủ:** US-105-AC2.
- **Tiền điều kiện:** tiền điều kiện chung; WebAdmin chưa đăng nhập.
- **Dữ liệu:** `customer@gmail.com` / `123456`.
- **Bước:**
  1. Đăng nhập WebAdmin bằng dữ liệu.
  2. Gõ thẳng `http://localhost:5173/admin`.
- **Kết quả mong đợi:**
  - Sau cả hai bước, URL vẫn là `http://localhost:5173/login`; không thấy Sidebar hay dữ liệu quản trị (luật R2 bảng 2.2 B5, YC-122).
  - Ghi chú NV-116: không có thông báo nào.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-117, YC-122, US-105.

### TC-137 – Shipper gõ URL người dùng → `OMNI-541`

- **Summary:** `[TC-137] Shipper gõ thẳng /admin/users không lấy được dữ liệu người dùng`
- **AC phủ:** US-105-AC3, US-104-AC6.
- **Tiền điều kiện:** tiền điều kiện chung; mở DevTools tab Network.
- **Dữ liệu:** `shipper@gmail.com`.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `shipper@gmail.com`.
  2. Gõ thẳng `http://localhost:5173/admin/users`.
- **Kết quả mong đợi:**
  - Yêu cầu `GET /admin/users` trong tab Network trả `403` "Forbidden" (luật R3, YC-124).
  - Bảng không có email hay tên người dùng nào.
  - Ghi chú NV-117: khung trang vẫn mở và báo "Không tìm thấy người dùng".
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-117, YC-124, US-105, US-104, PT-105.

### TC-138 – CSKH gõ URL sản phẩm và mã giảm giá → `OMNI-542`

- **Summary:** `[TC-138] CSKH gõ thẳng /admin/products và /admin/vouchers không lấy được dữ liệu`
- **AC phủ:** US-105-AC3.
- **Tiền điều kiện:** tiền điều kiện chung; mở DevTools tab Network.
- **Dữ liệu:** `cskh@gmail.com`.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `cskh@gmail.com`.
  2. Gõ thẳng `http://localhost:5173/admin/products`.
  3. Gõ thẳng `http://localhost:5173/admin/vouchers`.
- **Kết quả mong đợi:**
  - Bước 2: `GET /admin/products` trả `403` "Forbidden", không có sản phẩm nào hiện ra (luật R3, YC-124).
  - Bước 3: `GET /admin/vouchers` trả `403` "Forbidden", không có mã giảm giá nào hiện ra.
  - Lỗi ở `/admin/vouchers` báo chung một Bug với C4 (NV-405), không báo hai lần.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-117, YC-124, US-105, PT-105.

### TC-139 – Thủ kho xem Tổng quan → `OMNI-543`

- **Summary:** `[TC-139] Thủ kho xem trang Tổng quan cùng doanh thu và số đơn với admin`
- **AC phủ:** US-105-AC4.
- **Tiền điều kiện:** tiền điều kiện chung; dữ liệu đơn không đổi giữa hai lần xem.
- **Dữ liệu:** `thukho@gmail.com`, `dang@gmail.com`.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `dang@gmail.com`, ghi lại ô "Doanh thu", ô "Đơn hàng" và biểu đồ "Doanh thu 7 ngày qua" ở `/admin`. Đăng xuất.
  2. Đăng nhập WebAdmin bằng `thukho@gmail.com`, mở `/admin`.
- **Kết quả mong đợi:**
  - Tiêu đề "Tổng quan cửa hàng".
  - Ô "Doanh thu", ô "Đơn hàng" và biểu đồ trùng số liệu toàn cửa hàng ghi ở bước 1 (YC-125).
  - Vai nào được xem doanh thu CHƯA CÓ CĂN CỨ (NV-118); ca chỉ kiểm hành vi mà YC-125 mô tả.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-118, YC-125, US-105.

## 3. Bảng phủ

### 3.1 Phân tích đầu vào → TC

| PT | Lớp hoặc giá trị | TC |
|---|---|---|
| PT-101 | V1 email mới | TC-101 |
| PT-101 | X3 trùng nguyên chuỗi | TC-106 |
| PT-101 | X4 trùng khác chữ hoa | TC-107 |
| PT-101 | X1 rỗng, X2 sai định dạng | Không thành ca: trình duyệt chặn bằng `required` và `type="email"`, đã bỏ ở B4 |
| PT-101 | V2 email có chữ hoa, X5 toàn dấu cách qua API | Không thành ca: không có YC, để khám phá |
| PT-102 | V1 khớp | TC-101 |
| PT-102 | X1 không khớp | TC-102 |
| PT-102 | Biên 1 ký tự | TC-103 |
| PT-102 | Biên 72/73 byte, X3 toàn dấu cách | Không thành ca: ngưỡng CHƯA CÓ CĂN CỨ, để khám phá |
| PT-103 | V1 tên có dấu | TC-101 |
| PT-103 | X1 rỗng | TC-105 (qua API) |
| PT-103 | X2 toàn dấu cách | TC-104 |
| PT-104 | V1 đúng | TC-109, TC-116 |
| PT-104 | X2 email chưa đăng ký | TC-112 |
| PT-104 | X3 sai mật khẩu | TC-111 |
| PT-104 | X4 khác chữ hoa | TC-113 |
| PT-104 | X6 bị khoá | TC-114, TC-115 |
| PT-104 | X1 thiếu trường, X5 dấu cách, khoá + sai mật khẩu | Không thành ca: không có YC, để khám phá |
| PT-105 | X1 không header | TC-123 |
| PT-105 | X2 token sai | TC-124 |
| PT-105 | X4 vai ngoài danh sách | TC-137, TC-138 |
| PT-105 | X5 phiên của tài khoản đã khoá | TC-130 |
| PT-105 | X6 vai cũ trong token | TC-131 |
| PT-105 | X3 thiếu tiền tố Bearer, biên hạn 7 ngày | Không thành ca: cùng nhánh với X2; hạn token ngoài phạm vi L1 |
| PT-106 | V1 hợp lệ | TC-117 |
| PT-106 | X1 tên rỗng | TC-119 (qua API) |
| PT-106 | X3 số điện thoại có chữ | TC-118 |
| PT-106 | V2 số điện thoại trống, X2 tên toàn dấu cách, X4 50 chữ số | Không thành ca: không có YC, để khám phá |
| PT-107 | V1 tệp jpg | TC-120 |
| PT-107 | X1 tệp txt | TC-121 |
| PT-107 | X2 không tệp, X3 tệp 20 MB | Không thành ca: không có YC, để khám phá |
| PT-108 | V2 khớp một phần tên | TC-125 |
| PT-108 | X1 không khớp | TC-126 |
| PT-108 | V1 rỗng, V3 khớp email, V4 khác chữ hoa, X2 ký tự đặc biệt, biên 20 dòng | Không thành ca: không có YC riêng, để khám phá (NV-111) |
| PT-109 | V1 vai nội bộ | TC-127 |
| PT-109 | X1 ngoài danh sách | TC-128 |
| PT-109 | X2 khác chữ hoa | TC-129 |
| PT-109 | V2 customer | TC-131 (bước 1) |
| PT-109 | V3 seller, X3 rỗng, X4 sai kiểu | Không thành ca: seller ngoài phạm vi (NV-114); X3, X4 cùng nhánh "Invalid role" với X1 |
| PT-110 | V1 UUID tài khoản thử | TC-115, TC-127 |
| PT-110 | X1, X2 UUID không có hoặc sai dạng; X3 admin tự khoá | Không thành ca: không có YC; X3 không thử trên `dang@gmail.com` |

### 3.2 Luật và chuyển trạng thái → TC

| Bảng ở B5 | Luật hoặc chuyển | TC |
|---|---|---|
| 3.1 Phiên WebClient | S0 –E1→ S1 | TC-109 |
| 3.1 Phiên WebClient | S1 –E3→ S0 | TC-110 |
| 3.1 Phiên WebClient | S0 –E2→ S0 | TC-111, TC-112, TC-113 |
| 3.2 Tài khoản | A –T→ K, K –T→ A | TC-115 |
| 3.2 Tài khoản | K –E1→ K | TC-114 |
| 3.3 Phiên khi bị khoá/đổi vai | P1 × T rồi U | TC-130 |
| 3.3 Phiên khi bị khoá/đổi vai | P1 × R rồi U | TC-131 |
| 2.1 Sidebar | R1 admin, R2 cskh, R3 shipper, R4 thukho | TC-132, TC-133, TC-134, TC-135 |
| 2.2 Chặn WebAdmin | R2 không phải vai nội bộ | TC-136 |
| 2.2 Chặn WebAdmin | R3 vai nội bộ, API ngoài quyền | TC-137, TC-138 |
| 2.2 Chặn WebAdmin | R4 vai nội bộ, API trong quyền | TC-132 đến TC-135, TC-139 |
| 2.2 Chặn WebAdmin | R1 chưa đăng nhập | Không thành ca: để khám phá (B5 mục 2.2) |

### 3.3 Tiêu chí chấp nhận → TC

| AC | TC | AC | TC |
|---|---|---|---|
| US-101-AC1 | TC-101 | US-103-AC3 | TC-118, TC-119 |
| US-101-AC2 | TC-102 | US-103-AC4 | TC-122 |
| US-101-AC3 | TC-106, TC-107 | US-103-AC5 | TC-123, TC-124 |
| US-101-AC4 | TC-103, TC-104, TC-105 | US-104-AC1 | TC-125, TC-126 |
| US-101-AC5 | TC-108 | US-104-AC2 | TC-115 |
| US-102-AC1 | TC-109 | US-104-AC3 | TC-127, TC-128, TC-129 |
| US-102-AC2 | TC-110 | US-104-AC4 | TC-130 |
| US-102-AC3 | TC-111, TC-112 | US-104-AC5 | TC-131 |
| US-102-AC4 | TC-113 | US-104-AC6 | TC-137 |
| US-102-AC5 | TC-114 | US-105-AC1 | TC-132, TC-133, TC-134, TC-135 |
| US-102-AC6 | TC-116 | US-105-AC2 | TC-136 |
| US-103-AC1 | TC-117 | US-105-AC3 | TC-137, TC-138 |
| US-103-AC2 | TC-120, TC-121 | US-105-AC4 | TC-139 |

26/26 AC có ít nhất một TC. Các AC phân quyền có ca riêng cho vai bị chặn và cho người chưa đăng nhập:
- US-101-AC5 (TC-108), US-103-AC5 (TC-123, TC-124).
- US-104-AC6 (TC-137), US-105-AC2 (TC-136), US-105-AC3 (TC-137, TC-138).

### 3.4 Kịch bản → TC

| KB | Số ca B4 | TC ở B6 | KB | Số ca B4 | TC ở B6 |
|---|---|---|---|---|---|
| KB-101 | 1 | TC-101 | KB-110 | 2 | TC-120, TC-121 |
| KB-102 | 3 | TC-102 đến TC-105 (thêm TC-105) | KB-111 | 1 | TC-122 |
| KB-103 | 2 | TC-106, TC-107 | KB-112 | 1 | TC-123, TC-124 (thêm TC-124) |
| KB-104 | 1 | TC-108 | KB-113 | 1 | TC-125, TC-126 (thêm TC-126) |
| KB-105 | 2 | TC-109, TC-110 | KB-114 | 2 | TC-127 đến TC-129 (thêm TC-129) |
| KB-106 | 2 | TC-111 đến TC-113 (thêm TC-112) | KB-115 | 2 | TC-130, TC-131 |
| KB-107 | 2 | TC-114, TC-115 | KB-116 | 4 | TC-132 đến TC-135 |
| KB-108 | 1 | TC-116 | KB-117 | 3 | TC-136 đến TC-138 |
| KB-109 | 2 | TC-117 đến TC-119 (thêm TC-119) | KB-118 | 1 | TC-139 |

## 4. Tự kiểm

| Mục | Kết quả |
|---|---|
| Mỗi giá trị PT và mỗi luật/chuyển có ≥ 1 ca, hoặc lý do không thành ca | Đạt, mục 3.1 và 3.2 |
| Mỗi lớp không hợp lệ có YC thì có ca riêng | Đạt; lớp không có YC ghi lý do ở mục 3.1 |
| Có ca luồng chính, luồng thay thế, ngoại lệ, phân quyền (được phép / bị chặn / chưa đăng nhập) | Đạt. Luồng chính: TC-101, 109, 117. Luồng thay thế: TC-116. Bị chặn: TC-136 đến 138. Chưa đăng nhập: TC-123, 124 |
| Mã TC theo dải C1, nối tiếp số lớn nhất trên Jira | Đạt, TC-101 đến TC-139; Jira chưa có TC nào của C1 |
| Summary "[TC-xxx] động từ + đối tượng + điều kiện" | Đạt |
| Loại ca, Ưu tiên kiểm thử, Tự động hoá được đúng giá trị D6 | Đạt |
| Description đủ khuôn: AC phủ, Tiền điều kiện, Dữ liệu, Bước, Kết quả mong đợi kèm căn cứ, Hậu điều kiện | Đạt, 39/39 ca |
| URL đầy đủ, nhãn nút, ô nhập đúng giao diện | Đạt, đối chiếu `SignUp.jsx`, `Login.jsx`, `Profile.jsx`, `Users.jsx`, `Sidebar.jsx`, `Dashboard.jsx`, `ShipperPortal.jsx` |
| Kết quả mong đợi lấy từ YC/LN, không theo mã | Đạt. Ca Phỏng đoán ghi "(căn cứ Phỏng đoán – NV-xxx)": TC-130, TC-131. Ca CHƯA CÓ CĂN CỨ chỉ ghi quan sát: TC-103, 104, 118, 121, 139 |
| Ca gọi API có lệnh PowerShell đầy đủ, Tự động hoá được = Không | Đạt: TC-105, 108, 119, 123, 124, 128, 129 |
| Không đụng tài khoản seed khi khoá hoặc đổi vai | Đạt, chỉ dùng `test_c1_...` |
| Không ghi kết quả thực thi | Đạt, B6 chỉ thiết kế ca |
| Liên kết TC → KB, YC, PT, Story đã ghi | Đạt, mỗi ca có dòng "Liên kết" |
| TC đã có trên Jira, mục "Ca tương ứng" của PT đã điền | Đạt, OMNI-505 đến OMNI-543; PT-101 đến PT-110 đã điền |

**Số TC của cụm C1: 39.** Ca Cao 29, Trung bình 10; tự động hoá được 23, không 16.

## 5. Câu hỏi cho nhóm

1. **TC-130, TC-131** dựa trên YC-119, YC-121 mức Phỏng đoán. Cần chốt kỳ vọng (câu hỏi 2 của B2c) trước khi dùng các ca này để báo lỗi.
2. **TC-122:** nếu nhóm bỏ chức năng đổi mật khẩu khỏi phạm vi (câu hỏi 3 của B2c) thì bỏ ca này. Tổng C1 khi đó còn 38.
3. **TC-139:** cần chốt vai nào được xem doanh thu (NV-118). Kỳ vọng hiện tại theo YC-125.
4. **Tài khoản thử** không bị `seed_qa.sql` xoá. Đề xuất thêm vào seed lệnh xoá các email bắt đầu bằng `test_c1_`, để không phải đổi hậu tố mỗi lần chạy.

## 6. Đẩy lên Jira

Đã đẩy ngày 19/12/2026 bằng J-PUSH, sau khi người dùng đồng ý trong khung chat.

- Tạo 39 Ca kiểm thử dưới OMNI-60, Assignee Lê Quang Trường, Labels `c1`, đủ Loại ca, Ưu tiên kiểm thử, Tự động hoá được. JQL `parent = OMNI-60 AND issuetype = "Ca kiểm thử"` trả đúng 39 work item.
- Tạo 152 liên kết relates to từ TC tới KB, YC, US, PT. Lần đầu bị Jira trả 429 (giới hạn tốc độ) ở 24 liên kết cuối; dừng theo quy tắc, chạy lại sau đó, tất cả OK.
- Điền mục "Ca tương ứng" của PT-101 đến PT-110 (OMNI-408 đến OMNI-418) theo bảng 3.1. Mô tả OMNI-410 ghi lại ví dụ V2 bằng ký hiệu ␠ vì Jira cắt dấu cách đầu, cuối trong khối mã.

| TC | Jira |
|---|---|
| TC-101 | `OMNI-505` |
| TC-102 | `OMNI-506` |
| TC-103 | `OMNI-507` |
| TC-104 | `OMNI-508` |
| TC-105 | `OMNI-509` |
| TC-106 | `OMNI-510` |
| TC-107 | `OMNI-511` |
| TC-108 | `OMNI-512` |
| TC-109 | `OMNI-513` |
| TC-110 | `OMNI-514` |
| TC-111 | `OMNI-515` |
| TC-112 | `OMNI-516` |
| TC-113 | `OMNI-517` |
| TC-114 | `OMNI-518` |
| TC-115 | `OMNI-519` |
| TC-116 | `OMNI-520` |
| TC-117 | `OMNI-521` |
| TC-118 | `OMNI-522` |
| TC-119 | `OMNI-523` |
| TC-120 | `OMNI-524` |
| TC-121 | `OMNI-525` |
| TC-122 | `OMNI-526` |
| TC-123 | `OMNI-527` |
| TC-124 | `OMNI-528` |
| TC-125 | `OMNI-529` |
| TC-126 | `OMNI-530` |
| TC-127 | `OMNI-531` |
| TC-128 | `OMNI-532` |
| TC-129 | `OMNI-533` |
| TC-130 | `OMNI-534` |
| TC-131 | `OMNI-535` |
| TC-132 | `OMNI-536` |
| TC-133 | `OMNI-537` |
| TC-134 | `OMNI-538` |
| TC-135 | `OMNI-539` |
| TC-136 | `OMNI-540` |
| TC-137 | `OMNI-541` |
| TC-138 | `OMNI-542` |
| TC-139 | `OMNI-543` |

## Lịch sử sửa

- 19/12/2026 21:45 – Lê Quang Trường: soạn bản đầu, 39 TC. Tự duyệt theo yêu cầu bỏ qua rà soát, chuyển DAT.
- 19/12/2026 22:10 – Lê Quang Trường: J-PUSH B6, 39 TC (OMNI-505 đến OMNI-543), 152 liên kết, điền Ca tương ứng 10 PT. Chuyển DA_DAY_JIRA.
