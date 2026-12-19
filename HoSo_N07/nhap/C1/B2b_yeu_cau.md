---
buoc: B2b
cum: C1
nguoi_viet: Lê Quang Trường
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B2b – Yêu cầu, Luật nghiệp vụ, Nghi vấn & Phiên khám phá – Cụm C1

Đường dẫn rút gọn: `BE` = `OmniMart_BTL-main/MobileApp/backend/src`, `WC` = `OmniMart_BTL-main/WebClient/src`, `WA` = `OmniMart_BTL-main/WebAdmin/src`.
Cách trích quan sát: `P-C1-n <giờ>` = dòng có giờ đó trong `HoSo_N07/nhap/C1/B2a_ghi_chep_P-C1-n.md`; ảnh ở `HoSo_N07/bang_chung/`.
Lưu ý về nguồn quan sát: phần lớn hai phiên do Claude chạy bằng script Selenium theo yêu cầu của Trường (ghi rõ trong tệp ghi chép); lần chạy 17:22 của P-C1-1 không lưu ảnh. Xem Câu hỏi cần chốt 1.

## 1. Yêu cầu (Work type: Yêu cầu)

Mọi YC: **Parent:** `[C1] Tài khoản & phân quyền` · **Assignee:** Lê Quang Trường · **Labels:** `c1`.

### US-101 – Khách đăng ký tài khoản

### [YC-101] Khách đăng ký tài khoản bằng tên, email, mật khẩu và được chuyển sang trang đăng nhập → `OMNI-253`
- **Loại YC:** Chức năng · **Mức tin cậy:** Đã kiểm chứng · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là khách, khi nhập Họ tên, Email, Mật khẩu, Nhập lại mật khẩu hợp lệ ở `/signup` và bấm đăng ký, hệ thống tạo tài khoản, hiện toast "Đăng ký thành công! Vui lòng đăng nhập." và chuyển sang `/login`; tài khoản mới đăng nhập được ngay.
  - **Luật nghiệp vụ kèm theo:** `LN-101`, `LN-102`.
  - **Cách nhóm biết:** CNPM mục 2.1 a, 4.3 (`POST /auth/register`); `WC/pages/SignUp.jsx:20-33`; `BE/routes/auth.js:68-126`; Quan sát `P-C1-1 17:22–17:23`, `P-C1-1 17:52:27` (`P-C1-1_13.png`), `P-C1-1 20:24:23–20:24:27` (`P-C1-1_01.png`).
  - **Điểm còn nghi vấn:** Header sau đăng nhập không hiện tên người dùng (`P-C1-1 17:22–17:23`) – ghi nhận, chưa đủ căn cứ thành NV.

### [YC-102] Đăng ký bị chặn khi mật khẩu nhập lại không khớp → `OMNI-254`
- **Loại YC:** Luật nghiệp vụ · **Mức tin cậy:** Đã kiểm chứng · **Ưu tiên kiểm thử:** Trung bình
- **Description:**
  - **Phát biểu:** Là khách, khi Mật khẩu và Nhập lại mật khẩu khác nhau, hệ thống hiện toast đỏ "Mật khẩu xác nhận không khớp", giữ ở `/signup` và không gửi yêu cầu đăng ký lên server.
  - **Luật nghiệp vụ kèm theo:** Chỉ kiểm ở giao diện (`WC/pages/SignUp.jsx:20`); API không kiểm trường nhập lại.
  - **Cách nhóm biết:** `WC/pages/SignUp.jsx:20-23`; Quan sát `P-C1-1 17:23–17:24`, `P-C1-1 20:24:32` (`P-C1-1_02.png`, không có lệnh gọi API).
  - **Điểm còn nghi vấn:** Lỗi chỉ hiện bằng toast, không có báo lỗi tại ô nhập – ghi nhận giao diện.

### [YC-103] Email đăng ký là duy nhất, không phân biệt chữ hoa chữ thường → `OMNI-255`
- **Loại YC:** Luật nghiệp vụ · **Mức tin cậy:** Đã kiểm chứng · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là khách, khi đăng ký bằng email đã có tài khoản (`customer@gmail.com`) hoặc cùng email khác chữ hoa (`CUSTOMER@gmail.com`), hệ thống không tạo tài khoản mới.
  - **Luật nghiệp vụ kèm theo:** `LN-101`. Thực tế: email trùng nguyên chuỗi → 400 "Email đã tồn tại"; email khác chữ hoa → 400 "Tạo tài khoản thất bại" kèm `details` lỗi CSDL `users_email_key`.
  - **Cách nhóm biết:** `BE/routes/auth.js:76-94, 100-108`; D7 H-12; Quan sát `P-C1-1 17:24–17:26`, `P-C1-1 20:24:37`, `P-C1-1 20:24:42` (`P-C1-1_03.png`).
  - **Điểm còn nghi vấn:** `NV-101`.

### [YC-104] Ràng buộc độ dài mật khẩu và tên khi đăng ký → `OMNI-256`
- **Loại YC:** Luật nghiệp vụ · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là khách, khi đăng ký, hệ thống chỉ yêu cầu tên, email, mật khẩu không rỗng. Thực tế mật khẩu 1 ký tự (`1`) được chấp nhận; tên chỉ gồm dấu cách được chấp nhận và lưu thành chuỗi rỗng.
  - **Luật nghiệp vụ kèm theo:** `LN-102`. Độ dài tối thiểu của mật khẩu và quy tắc tên: CHƯA CÓ CĂN CỨ.
  - **Cách nhóm biết:** `BE/routes/auth.js:72-74, 95-96`; D7 H-13; Quan sát `P-C1-1 17:52:22` (`P-C1-1_11.png`), `P-C1-1 17:52:25` (`P-C1-1_12.png`).
  - **Điểm còn nghi vấn:** `NV-102`.

### [YC-105] Đăng ký là chức năng công khai và luôn tạo tài khoản vai customer → `OMNI-257`
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Trung bình
- **Description:**
  - **Phát biểu:** Là khách chưa đăng nhập, hệ thống cho mở `/signup` và gọi `POST /auth/register` không cần token; tài khoản tạo ra luôn có vai `customer`, người đăng ký không chọn được vai khác.
  - **Luật nghiệp vụ kèm theo:** `role = "customer"` cố định ở server.
  - **Cách nhóm biết:** CNPM mục 4.3 (Public); `BE/routes/auth.js:88`; Quan sát `P-C1-1 17:52:22`, `17:52:25`, `17:52:27`, `20:24:23` (API trả `"role":"customer"`).
  - **Điểm còn nghi vấn:** Không.

### US-102 – Người dùng đăng nhập WebClient/WebAdmin; tài khoản bị khoá bị chặn

### [YC-106] Người dùng đăng nhập WebClient bằng email và mật khẩu đúng → `OMNI-258`
- **Loại YC:** Chức năng · **Mức tin cậy:** Đã kiểm chứng · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là người dùng đã có tài khoản đang hoạt động, khi nhập đúng email và mật khẩu ở `/login`, hệ thống cấp JWT, chuyển về `/` và Navbar hiện nút "Logout".
  - **Luật nghiệp vụ kèm theo:** JWT hết hạn sau 7 ngày (CNPM mục 3.2) – `LN-104`.
  - **Cách nhóm biết:** CNPM mục 7.2 TC-001; `BE/routes/auth.js:10-65`; `WC/pages/Login.jsx:20-28`; Quan sát `P-C1-1 17:22–17:23`, `P-C1-1 17:52:30` (`P-C1-1_14.png`), `P-C1-1 20:24:27` (`P-C1-1_01.png`), `P-C1-2 20:05:44` (`P-C1-2_16.png`).
  - **Điểm còn nghi vấn:** Không.

### [YC-107] Đăng nhập sai mật khẩu hoặc email chưa đăng ký bị từ chối → `OMNI-259`
- **Loại YC:** Luật nghiệp vụ · **Mức tin cậy:** Đã kiểm chứng · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là người dùng, khi nhập sai mật khẩu hoặc email chưa đăng ký, hệ thống từ chối đăng nhập, ở lại `/login`. Web hiện cùng một câu "Request failed with status code 400"; API trả 400 "Wrong password" hoặc 400 "User not found".
  - **Luật nghiệp vụ kèm theo:** CNPM mục 7.2 TC-002.
  - **Cách nhóm biết:** `BE/routes/auth.js:16-31`; `WC/pages/Login.jsx:27-28` (hiện `err.message` của thư viện gọi API); Quan sát `P-C1-1 17:40–17:41`, `P-C1-1 20:24:46`, `P-C1-1 20:24:50` (`P-C1-1_04.png`).
  - **Điểm còn nghi vấn:** `NV-103`.

### [YC-108] Tài khoản bị khoá không đăng nhập được WebClient và WebAdmin → `OMNI-260`
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Đã kiểm chứng · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là người dùng có tài khoản bị khoá (`is_active = false`), khi đăng nhập WebClient hoặc WebAdmin bằng đúng mật khẩu, hệ thống từ chối với API 403 "Account locked"; web hiện "Request failed with status code 403".
  - **Luật nghiệp vụ kèm theo:** `LN-103`.
  - **Cách nhóm biết:** CNPM mục 7.2 TC-003; `BE/routes/auth.js:25-30`; Quan sát `P-C1-1 ~17:43`, `P-C1-1 20:24:54` (`P-C1-1_05.png`), `P-C1-2 20:04:16` (`P-C1-2_02.png`), `P-C1-2 20:05:34` (`P-C1-2_14.png`).
  - **Điểm còn nghi vấn:** `NV-103` (thông báo không nói rõ bị khoá).

### [YC-109] Email đăng nhập được so khớp nguyên chuỗi, phân biệt chữ hoa chữ thường → `OMNI-261`
- **Loại YC:** Luật nghiệp vụ · **Mức tin cậy:** Đã kiểm chứng · **Ưu tiên kiểm thử:** Trung bình
- **Description:**
  - **Phát biểu:** Là người dùng, khi nhập email khác chữ hoa so với email đã lưu (`Customer@Gmail.com` thay vì `customer@gmail.com`), hệ thống trả 400 "User not found" dù mật khẩu đúng.
  - **Luật nghiệp vụ kèm theo:** `LN-101` (email lưu chữ thường nhưng tìm bằng chuỗi gốc).
  - **Cách nhóm biết:** `BE/routes/auth.js:16-23`; Quan sát `P-C1-1 ~17:44`, `P-C1-1 20:24:58` (`P-C1-1_06.png`).
  - **Điểm còn nghi vấn:** `NV-104`.

### [YC-110] Đăng xuất xoá phiên đăng nhập trên trình duyệt và về trang đăng nhập → `OMNI-262`
- **Loại YC:** Chức năng · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Trung bình
- **Description:**
  - **Phát biểu:** Là người dùng đã đăng nhập, khi bấm "Logout" trên Navbar, hệ thống xoá token và thông tin người dùng khỏi `localStorage` và chuyển sang `/login`; giỏ hàng cục bộ (`omnimart_cart`) được giữ lại.
  - **Luật nghiệp vụ kèm theo:** Không.
  - **Cách nhóm biết:** `WC/components/Navbar.jsx:63`; Quan sát `P-C1-1 17:52:33` (`P-C1-1_16.png`).
  - **Điểm còn nghi vấn:** `NV-105`.

### [YC-111] Tài khoản nội bộ đăng nhập WebClient được đối xử như khách → `OMNI-263`
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Đã kiểm chứng · **Ưu tiên kiểm thử:** Trung bình
- **Description:**
  - **Phát biểu:** Là `admin` hoặc `cskh`, khi đăng nhập WebClient, hệ thống cho vào `/` với menu khách hàng, không có lối vào trang quản trị.
  - **Luật nghiệp vụ kèm theo:** `WC/pages/Login.jsx:22-25` điều hướng admin/seller tới `/admin`, nhưng WebClient không có route này nên quay về `/` (`WC/App.jsx:44`).
  - **Cách nhóm biết:** Quan sát `P-C1-1 17:44–17:46`, `P-C1-1 20:25:02` (`P-C1-1_07.png`), `P-C1-1 20:25:06`.
  - **Điểm còn nghi vấn:** `NV-106`.

### US-103 – Customer cập nhật hồ sơ và ảnh đại diện

### [YC-112] Chỉ người đã đăng nhập mới dùng được trang và API hồ sơ → `OMNI-264`
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Có tài liệu · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là khách chưa đăng nhập, khi gọi `GET/PUT /user/profile` hoặc `POST /user/upload-avatar` không có token, hệ thống trả 401 "Unauthorized".
  - **Luật nghiệp vụ kèm theo:** Mọi route `/user/*` qua `authMiddleware()`.
  - **Cách nhóm biết:** CNPM mục 4.3, 7.2 TC-004; `BE/routes/user.js:8, 28, 56-59`; `BE/middlewares/auth.js:10-11`. Thực tế giao diện: `/profile` vẫn mở form khi chưa đăng nhập – Quan sát `P-C1-1 17:47–17:48`, `P-C1-1 20:25:12` (`P-C1-1_09.png`), `P-C1-1 20:25:14` (`P-C1-1_10.png`).
  - **Điểm còn nghi vấn:** `NV-105`. Phần API 401 chưa quan sát trên hệ thống chạy.

### [YC-113] Customer cập nhật họ tên và số điện thoại → `OMNI-265`
- **Loại YC:** Chức năng · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là customer đã đăng nhập, khi sửa Họ và tên, Số điện thoại ở tab "Hồ sơ cá nhân" và bấm "Lưu thay đổi", hệ thống lưu qua `PUT /user/profile` và hiện toast "Cập nhật hồ sơ thành công!"; email không sửa được (ô bị khoá).
  - **Luật nghiệp vụ kèm theo:** `LN-105`.
  - **Cách nhóm biết:** CNPM mục 2.1 a; `WC/pages/Profile.jsx:84-97`; `BE/routes/user.js:28-53`; Quan sát `P-C1-1 17:52:42` (`P-C1-1_19.png`), `P-C1-2 20:05:57` (`P-C1-2_19.png`).
  - **Điểm còn nghi vấn:** `NV-108`.

### [YC-114] Họ tên bắt buộc; số điện thoại không kiểm định dạng → `OMNI-266`
- **Loại YC:** Luật nghiệp vụ · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Trung bình
- **Description:**
  - **Phát biểu:** Là customer, khi để trống Họ và tên rồi lưu, trình duyệt chặn bằng bong bóng "Please fill out this field." và không gọi API; khi nhập số điện thoại `abc`, hệ thống vẫn lưu thành công.
  - **Luật nghiệp vụ kèm theo:** `LN-105`. Định dạng số điện thoại hợp lệ: CHƯA CÓ CĂN CỨ.
  - **Cách nhóm biết:** `BE/routes/user.js:32-34` (API trả 400 "Name is required" khi tên rỗng – chưa quan sát); Quan sát `P-C1-1 17:52:41` (`P-C1-1_18.png`), `P-C1-1 17:52:42` (`P-C1-1_19.png`).
  - **Điểm còn nghi vấn:** `NV-108`.

### [YC-115] Customer tải ảnh đại diện → `OMNI-267`
- **Loại YC:** Chức năng · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là customer, khi chọn một tệp ảnh qua biểu tượng máy ảnh ở trang Hồ sơ, hệ thống tải lên kho `avatars`, hiện toast "Cập nhật ảnh đại diện thành công!" và thay ảnh đại diện.
  - **Luật nghiệp vụ kèm theo:** Giao diện lọc `accept="image/*"`; server không giới hạn loại và kích thước tệp.
  - **Cách nhóm biết:** CNPM mục 2.1 a; `WC/pages/Profile.jsx:100-119, 172`; `BE/routes/user.js:56-98`; `BE/middlewares/upload.js:3`; Quan sát `P-C1-1 17:52:47` (`P-C1-1_21.png`), `P-C1-1 17:52:48` (`P-C1-1_22.png`).
  - **Điểm còn nghi vấn:** `NV-109`.

### [YC-116] Customer đổi mật khẩu ở tab "Bảo mật" → `OMNI-268`
- **Loại YC:** Chức năng · **Mức tin cậy:** Có tài liệu · **Ưu tiên kiểm thử:** Trung bình
- **Description:**
  - **Phát biểu:** Là customer, khi mở tab "Bảo mật" ở trang Hồ sơ, hệ thống cho đổi mật khẩu (theo CNPM).
  - **Luật nghiệp vụ kèm theo:** CHƯA CÓ CĂN CỨ (CNPM không ghi luật mật khẩu mới).
  - **Cách nhóm biết:** CNPM mục 2.1 a, 5.1; `WC/pages/Profile.jsx:369-370, 423-424` (không có nhánh `security`); Quan sát `P-C1-1 17:52:49` (`P-C1-1_23.png`) – khung nội dung trống.
  - **Điểm còn nghi vấn:** `NV-110`.

### US-104 – Admin tìm, khoá/mở, đổi vai người dùng

### [YC-117] Admin xem danh sách người dùng và tìm theo email hoặc tên → `OMNI-269`
- **Loại YC:** Chức năng · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Trung bình
- **Description:**
  - **Phát biểu:** Là `admin`, khi mở menu "Khách hàng" (`/admin/users`), hệ thống hiện bảng người dùng (tên, email, vai, ngày gia nhập, trạng thái, thao tác); ô tìm lọc theo một phần email hoặc tên, có dấu (`Khách` → 4 dòng), không khớp thì hiện "Không tìm thấy người dùng".
  - **Luật nghiệp vụ kèm theo:** Tìm `ilike` trên email và tên, mỗi trang 20 dòng (`BE/routes/admin.js:146-155`).
  - **Cách nhóm biết:** CNPM mục 2.1 b; `WA/pages/Users.jsx:17-33, 61-67`; Quan sát `P-C1-2 20:04:47`–`20:05:04` (`P-C1-2_09.png`–`P-C1-2_12.png`).
  - **Điểm còn nghi vấn:** `NV-111`.

### [YC-118] Admin khoá và mở khoá tài khoản; có hiệu lực ngay với lần đăng nhập mới → `OMNI-271`
- **Loại YC:** Chức năng · **Mức tin cậy:** Đã kiểm chứng · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là `admin`, khi bấm nút "Khóa tài khoản"/"Mở khóa" ở một dòng, hệ thống đảo `is_active` ngay; lần đăng nhập sau của tài khoản đó bị chặn (khi khoá) hoặc thành công (khi mở).
  - **Luật nghiệp vụ kèm theo:** `LN-103`.
  - **Cách nhóm biết:** CNPM mục 2.1 b, 4.3; `BE/routes/admin.js:165-182`; `WA/pages/Users.jsx:35-41, 156-162`; Quan sát `P-C1-2 20:05:30`–`20:05:44` (`P-C1-2_13.png`–`P-C1-2_16.png`), `P-C1-2 20:05:51`, `20:06:04`.
  - **Điểm còn nghi vấn:** `NV-115` (không hỏi xác nhận).

### [YC-119] Tài khoản bị khoá mất quyền dùng phiên đăng nhập đang mở → `OMNI-272`
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Đã kiểm chứng (nâng từ Phỏng đoán ngày 20/12/2026, Test Lead chốt sau L1) · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là người dùng đang đăng nhập, khi admin khoá tài khoản, các yêu cầu tiếp theo của tài khoản đó (xem, sửa hồ sơ) cần bị từ chối.
  - **Luật nghiệp vụ kèm theo:** Kỳ vọng này suy từ ý nghĩa "khoá tài khoản" (CNPM mục 2.1 b), tài liệu không nói rõ phạm vi – CHƯA CÓ CĂN CỨ về phạm vi. Thực tế: `LN-103`.
  - **Cách nhóm biết:** `BE/middlewares/auth.js:8-24` (không đọc `is_active`); Quan sát `P-C1-2 20:05:55` (`P-C1-2_18.png`), `P-C1-2 20:05:57` (`P-C1-2_19.png`) – tài khoản đã khoá vẫn sửa tên thành công.
  - **Điểm còn nghi vấn:** `NV-112`. YC Phỏng đoán – không dùng làm căn cứ kết luận lỗi khi chưa chốt (Câu hỏi 4).

### [YC-120] Admin đổi vai người dùng qua ô chọn trong bảng → `OMNI-273`
- **Loại YC:** Chức năng · **Mức tin cậy:** Đã kiểm chứng · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là `admin`, khi chọn vai khác trong ô vai (Customer, Shipper, CSKH, Thủ kho, Admin, Seller), hệ thống lưu ngay qua `PUT /admin/users/:id/role`, không hỏi xác nhận; vai ngoài danh sách bị từ chối 400 "Invalid role".
  - **Luật nghiệp vụ kèm theo:** `LN-104`.
  - **Cách nhóm biết:** CNPM mục 2.1 b, 4.3; `BE/routes/admin.js:184-196`; `WA/pages/Users.jsx:44-50, 101-140`; Quan sát `P-C1-2 20:06:10`, `20:06:20`, `20:06:29`, `20:06:44` (`P-C1-2_21.png`, `P-C1-2_23.png`, `P-C1-2_26.png`).
  - **Điểm còn nghi vấn:** `NV-114`, `NV-115`.

### [YC-121] Đổi vai có hiệu lực với phiên đăng nhập đang mở → `OMNI-274`
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Đã kiểm chứng (nâng từ Phỏng đoán ngày 20/12/2026, Test Lead chốt sau L1) · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là người dùng bị admin hạ vai (VD Shipper → Customer), hệ thống cần ngừng cho dùng chức năng của vai cũ ngay, không chờ đăng nhập lại.
  - **Luật nghiệp vụ kèm theo:** Tài liệu không nói thời điểm vai mới có hiệu lực – CHƯA CÓ CĂN CỨ. Thực tế: `LN-104`.
  - **Cách nhóm biết:** `BE/routes/auth.js:32-36`; `BE/middlewares/auth.js:14-17`; Quan sát `P-C1-2 20:06:22` (`P-C1-2_24.png`), `P-C1-2 20:06:23` (`P-C1-2_25.png`) – tài khoản đã hạ về Customer vẫn mở "Cổng thông tin Shipper", xem 7 đơn kèm tên, SĐT, địa chỉ người nhận.
  - **Điểm còn nghi vấn:** `NV-113`. YC Phỏng đoán – xem Câu hỏi 4.

### US-105 – Nhân viên chỉ vào được chức năng đúng vai; customer bị chặn khỏi WebAdmin

### [YC-122] WebAdmin chỉ cho vai nội bộ vào; customer và seller bị đưa về trang đăng nhập → `OMNI-275`
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Đã kiểm chứng · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là `customer` hoặc `seller`, khi đăng nhập WebAdmin bằng đúng mật khẩu, hệ thống không cho vào `/admin` và giữ ở `/login`; `admin`, `cskh`, `shipper`, `thukho` vào được `/admin`.
  - **Luật nghiệp vụ kèm theo:** `LN-106`.
  - **Cách nhóm biết:** `WA/App.jsx:16-26`; Quan sát `P-C1-2 20:04:13` (`P-C1-2_01.png`), `P-C1-2 20:06:32` (`P-C1-2_27.png`), `P-C1-2 20:04:21`–`20:04:29` (`P-C1-2_03.png`–`P-C1-2_05.png`).
  - **Điểm còn nghi vấn:** `NV-116`.

### [YC-123] Sidebar WebAdmin chỉ hiện menu đúng vai → `OMNI-276`
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Suy ra từ hành vi · **Ưu tiên kiểm thử:** Trung bình
- **Description:**
  - **Phát biểu:** Là nhân viên đăng nhập WebAdmin, hệ thống hiện Sidebar theo vai: `cskh` – Tổng quan, Đơn hàng, CSKH Chat; `shipper` – Tổng quan, Shipper Portal; `thukho` – Tổng quan, Danh mục, Sản phẩm, Đơn hàng; `admin` – Tổng quan, Khách hàng, Danh mục, Sản phẩm, Đơn hàng, Mã giảm giá, CSKH Chat, Shipper Portal.
  - **Luật nghiệp vụ kèm theo:** `LN-106`.
  - **Cách nhóm biết:** `WA/components/Sidebar.jsx:27-43`; Quan sát `P-C1-2 20:04:21` (`P-C1-2_03.png`), `20:04:25` (`P-C1-2_04.png`), `20:04:29` (`P-C1-2_05.png`), `20:04:47` (`P-C1-2_09.png`).
  - **Điểm còn nghi vấn:** Không.

### [YC-124] Vai không có quyền gõ thẳng URL trang quản trị thì không lấy được dữ liệu → `OMNI-277`
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Đã kiểm chứng · **Ưu tiên kiểm thử:** Cao
- **Description:**
  - **Phát biểu:** Là `shipper` hoặc `cskh`, khi gõ thẳng URL trang không có trên Sidebar (`/admin/users`, `/admin/vouchers`, `/admin/products`), API của trang trả 403 "Forbidden" và không có dữ liệu nào hiện ra.
  - **Luật nghiệp vụ kèm theo:** `LN-106`.
  - **Cách nhóm biết:** CNPM mục 7.2 TC-005; `BE/middlewares/auth.js:17-19`; `BE/routes/admin.js:144`; Quan sát `P-C1-2 20:04:34` (`P-C1-2_06.png`), `20:04:36` (`P-C1-2_07.png`), `20:04:40` (`P-C1-2_08.png`).
  - **Điểm còn nghi vấn:** `NV-117`.

### [YC-125] Trang Tổng quan WebAdmin hiện doanh thu cho mọi vai nội bộ → `OMNI-279`
- **Loại YC:** Bảo mật và phân quyền · **Mức tin cậy:** Đã kiểm chứng · **Ưu tiên kiểm thử:** Trung bình
- **Description:**
  - **Phát biểu:** Là `cskh`, `shipper` hoặc `thukho`, khi vào `/admin`, hệ thống hiện Doanh thu (1,290,000₫), số Đơn hàng (12) và biểu đồ doanh thu 7 ngày của toàn cửa hàng.
  - **Luật nghiệp vụ kèm theo:** `GET /admin/dashboard` cho phép admin, seller, thukho, cskh, shipper (`BE/routes/admin.js:9`). Vai nào được xem doanh thu: CHƯA CÓ CĂN CỨ.
  - **Cách nhóm biết:** Quan sát `P-C1-2 20:04:21`, `20:04:25`, `20:04:29` (`P-C1-2_03.png`–`P-C1-2_05.png`).
  - **Điểm còn nghi vấn:** `NV-118`.

## 2. Luật nghiệp vụ (Work type: Luật nghiệp vụ)

Mọi LN: **Parent:** `[C1] Tài khoản & phân quyền` · **Assignee:** Lê Quang Trường.

### [LN-101] Email lưu chữ thường nhưng kiểm trùng và đăng nhập bằng chuỗi gốc → `OMNI-290`
- **Số lần thử lại:** 2
- **Description:**
  - **Luật:** Khi đăng ký, server kiểm trùng bằng email đúng như người dùng nhập (`auth.js:76-81`) rồi lưu `email.trim().toLowerCase()` (`auth.js:94`); cột email có ràng buộc duy nhất `users_email_key`. Khi đăng nhập, server tìm email đúng nguyên chuỗi (`auth.js:16-23`).
  - **Phép thử đã làm:** Đăng ký `customer@gmail.com` và `CUSTOMER@gmail.com` (`P-C1-1 17:24–17:26`, `20:24:37`, `20:24:42`); đăng nhập `Customer@Gmail.com` (`P-C1-1 ~17:44`, `20:24:58`).
  - **YC liên quan:** `YC-103`, `YC-109`.

### [LN-102] Đăng ký chỉ yêu cầu tên, email, mật khẩu không rỗng; tên được cắt khoảng trắng → `OMNI-291`
- **Số lần thử lại:** 1
- **Description:**
  - **Luật:** Server từ chối 400 "Thiếu email, password hoặc name" khi thiếu một trong ba trường (`auth.js:72-74`); không kiểm độ dài mật khẩu, không kiểm định dạng email; tên lưu `name.trim()` (`auth.js:96`) nên tên toàn dấu cách thành rỗng. Kiểm "nhập lại mật khẩu" chỉ ở giao diện (`SignUp.jsx:20`).
  - **Phép thử đã làm:** Mật khẩu `1` (`P-C1-1 17:52:22`); tên 3 dấu cách (`P-C1-1 17:52:25`); nhập lại khác (`P-C1-1 17:23–17:24`, `20:24:32`).
  - **YC liên quan:** `YC-102`, `YC-104`.

### [LN-103] Khoá tài khoản chỉ được kiểm ở bước đăng nhập → `OMNI-293`
- **Số lần thử lại:** 2
- **Description:**
  - **Luật:** `POST /auth/login` trả 403 "Account locked" khi `is_active = false` (`auth.js:25-30`). Middleware xác thực chỉ kiểm chữ ký và vai trong JWT, không đọc `is_active` (`middlewares/auth.js:8-24`), nên token đã cấp trước khi khoá vẫn dùng được tới khi hết hạn.
  - **Phép thử đã làm:** Khoá → đăng nhập bị chặn → mở → đăng nhập được (`P-C1-2 20:05:30`–`20:05:44`); đăng nhập trước, khoá sau, rồi sửa hồ sơ (`P-C1-2 20:05:51`–`20:05:57`).
  - **YC liên quan:** `YC-108`, `YC-118`, `YC-119`.

### [LN-104] Vai nằm trong JWT 7 ngày; đổi vai không làm token cũ mất hiệu lực → `OMNI-294`
- **Số lần thử lại:** 1
- **Description:**
  - **Luật:** Vai được ghi vào JWT lúc đăng nhập (`auth.js:32-36`), hết hạn sau 7 ngày (CNPM mục 3.2). API kiểm quyền theo vai trong token (`middlewares/auth.js:14-17`); WebAdmin đọc vai từ `localStorage`. Đổi vai ở CSDL chỉ có tác dụng khi người dùng đăng nhập lại.
  - **Phép thử đã làm:** Đổi `test_c1_01` thành Shipper → đăng nhập WebAdmin → đổi về Customer → tải lại trang và mở Shipper Portal (`P-C1-2 20:06:10`–`20:06:23`).
  - **YC liên quan:** `YC-120`, `YC-121`.

### [LN-105] Hồ sơ: tên bắt buộc, số điện thoại tự do; form lấy dữ liệu đã lưu lúc đăng nhập → `OMNI-295`
- **Số lần thử lại:** 1
- **Description:**
  - **Luật:** `PUT /user/profile` từ chối 400 "Name is required" khi tên rỗng (`user.js:32-34`), không kiểm số điện thoại; ô tên có `required` ở giao diện. Trang Hồ sơ điền form từ đối tượng người dùng lưu lúc đăng nhập (`Profile.jsx:43-50`), không gọi `GET /user/profile`, và không cập nhật đối tượng này sau khi lưu.
  - **Phép thử đã làm:** Tên trống, điện thoại `abc`, tải lại trang (`P-C1-1 17:52:41`–`17:52:45`).
  - **YC liên quan:** `YC-113`, `YC-114`.

### [LN-106] Phân quyền WebAdmin hai lớp: giao diện kiểm "vai nội bộ", API kiểm từng chức năng → `OMNI-296`
- **Số lần thử lại:** 2
- **Description:**
  - **Luật:** Giao diện chỉ cho vào khi vai thuộc `['admin','cskh','shipper','thukho']` (`WA/App.jsx:22-26`), mọi route trong WebAdmin dùng chung lớp kiểm này; Sidebar ẩn mục theo vai (`Sidebar.jsx:27-43`). Mỗi API quản trị tự khai báo vai được phép (VD `/admin/users` chỉ `admin` – `admin.js:144`; `/admin/dashboard` cho 5 vai – `admin.js:9`).
  - **Phép thử đã làm:** customer, seller đăng nhập WebAdmin (`P-C1-2 20:04:13`, `20:06:32`); 3 vai xem Sidebar (`20:04:21`–`20:04:29`); shipper, cskh gõ 3 URL (`20:04:34`–`20:04:40`).
  - **YC liên quan:** `YC-122`, `YC-123`, `YC-124`, `YC-125`.

## 3. Nghi vấn (Work type: Nghi vấn)

Mọi NV: **Parent:** `[C1] Tài khoản & phân quyền` · **Assignee:** Lê Quang Trường.

### [NV-101] Đăng ký email khác chữ hoa bị chặn bằng lỗi CSDL, thông báo khác và lộ chi tiết (H-12) → `OMNI-297`
- **Điểm chưa rõ:** `CUSTOMER@gmail.com` không tạo được tài khoản, nhưng web báo "Tạo tài khoản thất bại" (không phải "Email đã tồn tại") và API trả kèm `duplicate key value violates unique constraint "users_email_key"`.
- **Vì sao:** Kiểm trùng bằng chuỗi gốc, chặn cuối cùng là ràng buộc CSDL (`LN-101`); `auth.js:106-107` trả `userError.message` cho client.
- **Cách xử lý:** Thiết kế ca B6 (Đoán lỗi, Lớp tương đương email hoa/thường); báo lỗi ở B11 nếu nhóm chốt thông báo mong đợi.
- **Ảnh hưởng:** Thông báo sai lý do; lộ tên ràng buộc CSDL ra phía client.
- **YC liên quan:** `YC-103`.

### [NV-102] Không có độ dài tối thiểu cho mật khẩu; tên toàn dấu cách được lưu rỗng (H-13) → `OMNI-298`
- **Điểm chưa rõ:** Mật khẩu `1` và tên `"   "` đều đăng ký thành công.
- **Vì sao:** `LN-102`; tài liệu không nêu quy tắc mật khẩu.
- **Cách xử lý:** Hỏi nhóm chốt ngưỡng (Câu hỏi 3) trước khi thiết kế ca Giá trị biên.
- **Ảnh hưởng:** Tài khoản yếu; tên rỗng làm ảnh đại diện và lời chào trống.
- **YC liên quan:** `YC-104`.

### [NV-103] Thông báo lỗi đăng nhập là câu kỹ thuật tiếng Anh; API phân biệt được email có tồn tại → `OMNI-299`
- **Điểm chưa rõ:** Web hiện "Request failed with status code 400/403" cho sai mật khẩu, email chưa đăng ký và tài khoản bị khoá. API trả "Wrong password", "User not found", "Account locked" khác nhau.
- **Vì sao:** `WC/pages/Login.jsx:28` và WebAdmin `Login.jsx:24` hiện `err.message` của thư viện gọi API thay vì `message` server trả; server trả thông điệp riêng cho từng trường hợp (`auth.js:16-31`).
- **Cách xử lý:** Ca Giao diện cho thông báo; ca Bảo mật (dò tài khoản qua thông điệp API).
- **Ảnh hưởng:** Người dùng không biết lý do; kẻ xấu dò được email đã đăng ký.
- **YC liên quan:** `YC-107`, `YC-108`.

### [NV-104] Đăng nhập phân biệt chữ hoa trong email, trong khi email được lưu chữ thường → `OMNI-300`
- **Điểm chưa rõ:** `Customer@Gmail.com` không đăng nhập được dù cùng địa chỉ với `customer@gmail.com`.
- **Vì sao:** `LN-101`.
- **Cách xử lý:** Hỏi nhóm đây có phải hành vi mong muốn (Câu hỏi 5); nếu không, ca Lớp tương đương ở B6.
- **Ảnh hưởng:** Người dùng gõ chữ hoa (bàn phím điện thoại tự viết hoa chữ đầu) không đăng nhập được.
- **YC liên quan:** `YC-109`.

### [NV-105] Trang Hồ sơ không được bảo vệ ở giao diện; bấm Back sau đăng xuất vẫn thấy hồ sơ người cũ → `OMNI-301`
- **Điểm chưa rõ:** Chưa đăng nhập vẫn mở `/profile` (form, nút "Lưu thay đổi"; bấm Lưu không có phản hồi). Sau Logout, bấm Back thì trang vẫn hiện tên, email của người vừa đăng xuất.
- **Vì sao:** Route `/profile` không có lớp kiểm đăng nhập (`WC/App.jsx:37`); trang giữ dữ liệu cũ khi quay lại.
- **Cách xử lý:** Ca Bảo mật ở B6 (truy cập trực tiếp, Back sau Logout).
- **Ảnh hưởng:** Lộ thông tin trên máy dùng chung.
- **YC liên quan:** `YC-110`, `YC-112`.

### [NV-106] Admin/CSKH đăng nhập WebClient vào như khách; mã điều hướng admin tới `/admin` không tồn tại → `OMNI-302`
- **Điểm chưa rõ:** Mã có ý định đưa admin/seller sang trang quản trị nhưng WebClient không có route đó.
- **Vì sao:** `WC/pages/Login.jsx:22-25` và `WC/App.jsx:44`.
- **Cách xử lý:** Hỏi nhóm có cần chặn hay điều hướng tài khoản nội bộ trên WebClient không (Câu hỏi 6).
- **Ảnh hưởng:** Tài khoản nội bộ có thể đặt hàng như khách.
- **YC liên quan:** `YC-111`.

### [NV-107] Nút "Quên mật khẩu?" không có tác dụng (H-17) → `OMNI-307`
- **Điểm chưa rõ:** Bấm nút không đổi trang, không gọi API.
- **Vì sao:** Nút không gắn xử lý (`WC/pages/Login.jsx:78`); CNPM mục 2.1 a ghi có quên mật khẩu.
- **Cách xử lý:** Quên mật khẩu nằm ngoài phạm vi Story (`cau_hinh_nhom.md` mục 9.3) – chỉ ghi nhận, nhóm quyết có báo lỗi giao diện không.
- **Ảnh hưởng:** Người quên mật khẩu không tự lấy lại được.
- **YC liên quan:** `YC-106`.

### [NV-108] Số điện thoại đã lưu không hiện lại; không kiểm định dạng số điện thoại → `OMNI-308`
- **Điểm chưa rõ:** Lưu `abc` thành công (API trả `"phone":"abc"`), tải lại trang thì ô Số điện thoại trống.
- **Vì sao:** `LN-105` (form lấy dữ liệu lúc đăng nhập, không đọc lại từ server).
- **Cách xử lý:** Ca Chức năng (lưu rồi tải lại) và Lớp tương đương không hợp lệ cho SĐT sau khi chốt định dạng (Câu hỏi 3).
- **Ảnh hưởng:** Người dùng tưởng chưa lưu và nhập lại; dữ liệu SĐT rác.
- **YC liên quan:** `YC-113`, `YC-114`.

### [NV-109] Server nhận tệp không phải ảnh làm ảnh đại diện và báo thành công → `OMNI-309`
- **Điểm chưa rõ:** Tệp `.txt` được tải lên (đuôi lưu `.plain`), toast "Cập nhật ảnh đại diện thành công!", ảnh đại diện bị vỡ.
- **Vì sao:** `upload.js:3` không có `fileFilter`, không giới hạn kích thước; chỉ giao diện lọc `image/*`.
- **Cách xử lý:** Ca Đoán lỗi (tệp sai loại, tệp lớn) ở B6.
- **Ảnh hưởng:** Ảnh vỡ; kho lưu trữ nhận tệp tuỳ ý.
- **YC liên quan:** `YC-115`.

### [NV-110] Tab "Bảo mật" trống, không có đổi mật khẩu như CNPM → `OMNI-310`
- **Điểm chưa rõ:** Bấm tab "Bảo mật" chỉ tô sáng tab, khung nội dung trống.
- **Vì sao:** `Profile.jsx` không có nhánh `security` (`369-370`), trái CNPM mục 2.1 a, 5.1.
- **Cách xử lý:** Hỏi nhóm đổi mật khẩu có thuộc phạm vi kiểm không (Câu hỏi 7).
- **Ảnh hưởng:** Người dùng không đổi được mật khẩu trên web.
- **YC liên quan:** `YC-116`.

### [NV-111] Danh sách người dùng chỉ hiện 20 dòng, không phân trang, `total` luôn 0 → `OMNI-311`
- **Điểm chưa rõ:** Bảng hiện 20 người trong khi trang Tổng quan báo `totalUsers` 27; API trả `"total":0`. Ô tìm gọi API ở mỗi phím gõ; có lần phản hồi đến sai thứ tự (`search=test_` mang vai cũ sau khi đã đổi).
- **Vì sao:** `admin.js:146-158` lấy 20 dòng/trang và không yêu cầu đếm; `Users.jsx` không có điều khiển trang; tìm theo `useEffect([search])` không huỷ yêu cầu cũ.
- **Cách xử lý:** Ca Chức năng tìm người dùng thứ 21 trở đi; nhóm chốt có cần phân trang.
- **Ảnh hưởng:** Admin không thấy được mọi người dùng; bảng có thể hiện dữ liệu cũ.
- **YC liên quan:** `YC-117`.

### [NV-112] Khoá tài khoản không thu hồi phiên đang đăng nhập → `OMNI-312`
- **Điểm chưa rõ:** Tài khoản đã khoá vẫn mở Hồ sơ và sửa tên thành công bằng token cũ.
- **Vì sao:** `LN-103`.
- **Cách xử lý:** Chốt kỳ vọng `YC-119` (Câu hỏi 4), rồi thiết kế ca Chuyển trạng thái (đang đăng nhập → bị khoá).
- **Ảnh hưởng:** Khoá tài khoản không ngăn được người đang dùng trong tối đa 7 ngày.
- **YC liên quan:** `YC-119`.

### [NV-113] Đổi vai không có hiệu lực tới khi đăng nhập lại; tài khoản bị hạ vai vẫn xem dữ liệu đơn và thông tin khách → `OMNI-313`
- **Điểm chưa rõ:** Sau khi hạ Shipper → Customer, tài khoản vẫn vào WebAdmin với vai "NHÂN VIÊN GIAO NHẬN" và API `/shipper/orders/pending` trả 200 kèm tên, SĐT, địa chỉ người nhận.
- **Vì sao:** `LN-104`.
- **Cách xử lý:** Chốt kỳ vọng `YC-121` (Câu hỏi 4); ca Chuyển trạng thái ở B6.
- **Ảnh hưởng:** Nhân viên nghỉ việc hoặc bị hạ quyền vẫn truy cập dữ liệu cá nhân của khách.
- **YC liên quan:** `YC-121`.

### [NV-114] Vẫn chọn và lưu được vai "Seller" trong hệ thống một người bán → `OMNI-314`
- **Điểm chưa rõ:** README mô tả single-vendor, nhưng ô vai có Seller và lưu thành công; tài khoản Seller không vào được WebAdmin, ở WebClient được điều hướng như admin (`Login.jsx:22`).
- **Vì sao:** `admin.js:184-196` chấp nhận `seller`; `WA/App.jsx:22` không có `seller`.
- **Cách xử lý:** Seller/shop ngoài phạm vi (`cau_hinh_nhom.md` mục 9.3); nhóm quyết có ghi lỗi giao diện không.
- **Ảnh hưởng:** Admin đổi nhầm thành Seller làm tài khoản mất quyền mà không rõ lý do.
- **YC liên quan:** `YC-120`.

### [NV-115] Khoá và đổi vai không hỏi xác nhận; admin tự khoá hoặc tự hạ vai được → `OMNI-315`
- **Điểm chưa rõ:** Một cú bấm là khoá hoặc đổi vai; dòng của chính `dang@gmail.com` vẫn có ô vai đang bật và nút "Khóa tài khoản" (chỉ quan sát, không bấm).
- **Vì sao:** `Users.jsx:35-50` gọi API ngay; `admin.js:165-196` không chặn tự sửa chính mình.
- **Cách xử lý:** Ca Đoán lỗi trên tài khoản `test_` có vai admin, không dùng tài khoản seed.
- **Ảnh hưởng:** Bấm nhầm khoá người dùng; admin cuối cùng có thể tự khoá mình.
- **YC liên quan:** `YC-118`, `YC-120`.

### [NV-116] WebAdmin chặn customer/seller mà không thông báo → `OMNI-316`
- **Điểm chưa rõ:** API đăng nhập trả 200, trang đứng yên ở `/login`, không có lời nhắn.
- **Vì sao:** `Login.jsx` chuyển tới `/admin`, lớp kiểm vai (`App.jsx:24-26`) đưa lại `/login` mà không đặt thông báo.
- **Cách xử lý:** Ca Giao diện ở B6.
- **Ảnh hưởng:** Người dùng tưởng hệ thống lỗi.
- **YC liên quan:** `YC-122`.

### [NV-117] Gõ thẳng URL ngoài quyền vẫn mở khung trang, báo "Không tìm thấy" và hiện nút thêm mới → `OMNI-317`
- **Điểm chưa rõ:** Shipper mở `/admin/users`, `/admin/vouchers`; CSKH mở `/admin/products`: trang hiện tiêu đề, nút "Thêm mã mới"/"+ Thêm sản phẩm" và "Không tìm thấy…" thay vì "không có quyền".
- **Vì sao:** `LN-106` – giao diện không kiểm từng trang.
- **Cách xử lý:** Trùng ý với `NV-405` của C4 (URL `/admin/vouchers`) – phối hợp Quân khi báo lỗi B11 để không ghi trùng.
- **Ảnh hưởng:** Gây hiểu nhầm dữ liệu trống; dữ liệu vẫn được API bảo vệ.
- **YC liên quan:** `YC-124`.

### [NV-118] Shipper, CSKH, Thủ kho xem được doanh thu toàn cửa hàng → `OMNI-318`
- **Điểm chưa rõ:** Trang Tổng quan của 3 vai đều hiện Doanh thu, số đơn, biểu đồ 7 ngày.
- **Vì sao:** `admin.js:9` cho 5 vai gọi `/admin/dashboard`; tài liệu không nói vai nào được xem doanh thu.
- **Cách xử lý:** Nhóm chốt (Câu hỏi 8).
- **Ảnh hưởng:** Lộ số liệu kinh doanh cho nhân viên không cần.
- **YC liên quan:** `YC-125`.

## 4. Phiên khám phá (Work type: Phiên khám phá)

### [P-C1-1] Khám phá WebClient – Tài khoản phía khách hàng → `OMNI-251`
- **Parent:** `[C1] Tài khoản & phân quyền` · **Assignee:** Lê Quang Trường
- **Ngày:** `2026-12-19` · **Thời lượng phút:** `28`
- **Description:**
  - **Hiến chương:** `HoSo_N07/nhap/C1/B2a_hien_chuong.md` mục 2 (phủ `US-101`, `US-102`, `US-103`), 12 ý tưởng thử.
  - **Thời lượng thực tế:** 28 phút: 17:22–17:48 (ý 1–3, 5–10); 17:52 chạy nốt ý 4, 10, 11, 12 bằng script (khoảng 1 phút); 20:24 chạy lại ý 1–10 bằng script để lấy ảnh (khoảng 1 phút).
  - **Người thao tác:** phần 17:52 và 20:24 do Claude chạy bằng script Selenium; lần 17:22 không lưu ảnh.
  - **Phát hiện chính:** email khác chữ hoa bị chặn bằng lỗi CSDL và lộ chi tiết; mật khẩu 1 ký tự, tên toàn dấu cách được chấp nhận; thông báo đăng nhập là câu kỹ thuật tiếng Anh, API phân biệt email tồn tại; đăng nhập phân biệt chữ hoa; quên mật khẩu không hoạt động; `/profile` mở được khi chưa đăng nhập và sau Logout + Back; SĐT không kiểm định dạng và không hiện lại sau F5; tải được tệp `.txt` làm ảnh đại diện; tab Bảo mật trống.
  - **YC/NV sinh ra:** `YC-101`..`YC-116`, `LN-101`, `LN-102`, `LN-105`, `NV-101`..`NV-110`.

### [P-C1-2] Khám phá WebAdmin – Quản lý người dùng và phân quyền → `OMNI-252`
- **Parent:** `[C1] Tài khoản & phân quyền` · **Assignee:** Lê Quang Trường
- **Ngày:** `2026-12-19` · **Thời lượng phút:** `3`
- **Description:**
  - **Hiến chương:** `HoSo_N07/nhap/C1/B2a_hien_chuong.md` mục 3 (phủ `US-102`, `US-104`, `US-105`), 10 ý tưởng thử.
  - **Thời lượng thực tế:** 3 phút (20:04–20:07), do Claude chạy bằng script Selenium với 2 cửa sổ (admin và `test_c1_01`); chưa kể thời gian đọc mã để viết script.
  - **Phát hiện chính:** khoá tài khoản chỉ chặn lúc đăng nhập, phiên cũ vẫn sửa được dữ liệu; hạ vai không có hiệu lực tới khi đăng nhập lại, tài khoản đã hạ vẫn xem đơn và thông tin khách; giao diện không chặn URL ngoài quyền (API chặn 403); customer/seller bị chặn khỏi WebAdmin không có thông báo; khoá/đổi vai không hỏi xác nhận, admin tự khoá được mình; vai Seller vẫn chọn được; bảng người dùng chỉ hiện 20/27; mọi vai nội bộ xem doanh thu.
  - **YC/NV sinh ra:** `YC-106`, `YC-108`, `YC-117`..`YC-125`, `LN-103`, `LN-104`, `LN-106`, `NV-111`..`NV-118`.

## 5. Liên kết cần tạo trên Jira
- `YC-101`..`YC-116` `relates to` `P-C1-1`
- `YC-106`, `YC-108`, `YC-113`, `YC-117`..`YC-125` `relates to` `P-C1-2`
- `LN-101` `relates to` `YC-103`, `YC-109` · `LN-102` `relates to` `YC-102`, `YC-104` · `LN-103` `relates to` `YC-108`, `YC-118`, `YC-119` · `LN-104` `relates to` `YC-120`, `YC-121` · `LN-105` `relates to` `YC-113`, `YC-114` · `LN-106` `relates to` `YC-122`, `YC-123`, `YC-124`, `YC-125`
- `NV-101` → `YC-103` · `NV-102` → `YC-104` · `NV-103` → `YC-107`, `YC-108` · `NV-104` → `YC-109` · `NV-105` → `YC-110`, `YC-112` · `NV-106` → `YC-111` · `NV-107` → `YC-106` · `NV-108` → `YC-113`, `YC-114` · `NV-109` → `YC-115` · `NV-110` → `YC-116` · `NV-111` → `YC-117` · `NV-112` → `YC-119` · `NV-113` → `YC-121` · `NV-114` → `YC-120` · `NV-115` → `YC-118`, `YC-120` · `NV-116` → `YC-122` · `NV-117` → `YC-124` · `NV-118` → `YC-125` (tất cả `relates to`)

## 6. Thống kê, Tự kiểm & Câu hỏi cần chốt

### Thống kê cụm C1
- **Tổng số YC:** 25 (`YC-101`..`YC-125`)
  - Theo Loại YC: Bảo mật và phân quyền (10: `YC-105`, `108`, `111`, `112`, `119`, `121`, `122`, `123`, `124`, `125`); Chức năng (9: `YC-101`, `106`, `110`, `113`, `115`, `116`, `117`, `118`, `120`); Luật nghiệp vụ (6: `YC-102`, `103`, `104`, `107`, `109`, `114`). Phi chức năng: 0 (Câu hỏi 2). Giao diện: 0.
  - Theo Mức tin cậy: Đã kiểm chứng (13: `YC-101`, `102`, `103`, `106`, `107`, `108`, `109`, `111`, `118`, `120`, `122`, `124`, `125`); Suy ra từ hành vi (8: `YC-104`, `105`, `110`, `113`, `114`, `115`, `117`, `123`); Có tài liệu (2: `YC-112`, `YC-116`); Phỏng đoán (2: `YC-119`, `YC-121`).
  - Theo Ưu tiên kiểm thử: Cao (15), Trung bình (10), Thấp (0).
- **LN:** 6 (`LN-101`..`LN-106`) · **NV:** 18 (`NV-101`..`NV-118`) · **Phiên khám phá:** 2 (`P-C1-1`, `P-C1-2`).

### Tự kiểm
| Tiêu chí | Đạt / Chưa | Ghi chú |
|---|---|---|
| Mã đúng dải C1 (`101`..), Summary có `[mã]` | Đạt | `YC-101`..`125`, `LN-101`..`106`, `NV-101`..`118`, `P-C1-1`, `P-C1-2` |
| Giá trị chọn đúng D6 | Đạt | Loại YC, Mức tin cậy, Ưu tiên kiểm thử |
| Mức tin cậy theo `cau_hinh_nhom.md` mục 4, không nâng khi không có quan sát | Đạt | "Đã kiểm chứng" chỉ cho YC có ≥ 2 lần thử trong ghi chép; `YC-119`, `YC-121` giữ Phỏng đoán |
| Mỗi Story `US-101`..`US-105` có ≥ 1 YC Bảo mật và phân quyền | Đạt | US-101: `YC-105` · US-102: `YC-108`, `YC-111` · US-103: `YC-112` · US-104: `YC-119`, `YC-121` · US-105: `YC-122`..`YC-125` |
| YC Phi chức năng có ngưỡng đo được | Chưa | Không có căn cứ chọn ngưỡng – Câu hỏi 2 |
| Mọi khẳng định có nguồn; thiếu nguồn ghi "CHƯA CÓ CĂN CỨ" | Đạt | |
| Không có nội dung Mobile App, quên mật khẩu, seller/shop ngoài ghi nhận | Đạt | `NV-107`, `NV-114` chỉ ghi nhận |
| Không ghi gì lên Jira trước khi đồng ý | Đạt | Đã J-PUSH 19/12/2026 sau khi người dùng đồng ý: 51 work item (OMNI-251..318, có khoảng trống do nhóm khác tạo xen), 65 liên kết relates to |

### Nguồn đã đọc
`HoSo_N07/toi.local.md`; `HoSo_N07/cau_hinh_nhom.md` mục 4, 9.2, 9.3; sổ tay mục B2b, D5, D6, D7; `HoSo_N07/nhap/C1/B2a_hien_chuong.md`; `B2a_ghi_chep_P-C1-1.md`; `B2a_ghi_chep_P-C1-2.md`; `HoSo_N07/nhap/C4/B2b_yeu_cau.md` (tham khảo khung); `BE/routes/auth.js`, `BE/routes/user.js`, `BE/routes/admin.js`, `BE/middlewares/auth.js`, `BE/middlewares/upload.js`; `WC/App.jsx`, `WC/pages/Login.jsx`, `WC/pages/SignUp.jsx`, `WC/pages/Profile.jsx`; `WA/App.jsx`, `WA/pages/Login.jsx`, `WA/pages/Users.jsx`, `WA/components/Sidebar.jsx`.

### Câu hỏi cần chốt
1. **Nguồn quan sát:** phần lớn quan sát do Claude chạy bằng script (ghi rõ trong tệp ghi chép), lần 17:22 không lưu ảnh. Người rà soát quyết định có chấp nhận làm căn cứ "Suy ra từ hành vi"/"Đã kiểm chứng" không, hay Trường cần tự làm lại một số ý (đề xuất: P-C1-2 ý 7, ý 8).
2. **Phi chức năng:** C1 không có căn cứ chọn ngưỡng (VD thời gian đăng nhập, số lần đăng nhập sai trước khi khoá). Nhờ nhóm chốt ở B2d.
3. **Quy tắc nhập liệu:** độ dài tối thiểu mật khẩu, quy tắc tên, định dạng số điện thoại – tài liệu không ghi. Nhóm chốt ngưỡng hay để B6 dùng Đoán lỗi.
4. **Phạm vi khoá/đổi vai:** khoá tài khoản và hạ vai có phải có hiệu lực ngay với phiên đang mở không (`YC-119`, `YC-121` đang Phỏng đoán). Cần chốt trước khi dùng `NV-112`, `NV-113` để báo lỗi.
5. **Email đăng nhập phân biệt chữ hoa** (`NV-104`) – có phải hành vi mong muốn?
6. **Tài khoản nội bộ trên WebClient** (`NV-106`) – có cần chặn/điều hướng không?
7. **Đổi mật khẩu** (`YC-116`, `NV-110`) – có thuộc phạm vi kiểm của nhóm không (CNPM có, web không có)?
8. **Vai nào được xem doanh thu** ở trang Tổng quan (`NV-118`).
9. **Trùng với C4:** `NV-117` cùng ý với `NV-405` của C4 – thống nhất với Quân để báo lỗi một lần.
