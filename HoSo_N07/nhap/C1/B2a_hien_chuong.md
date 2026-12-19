---
buoc: B2a
cum: C1
nguoi_viet: Lê Quang Trường
trang_thai: NHAP
nguoi_ra_soat:
---

# B2a – Hiến chương phiên khám phá cụm C1 (Tài khoản & phân quyền)

Phạm vi cụm C1 (`cau_hinh_nhom.md` mục 2): đăng nhập, đăng ký, hồ sơ, ảnh đại diện (`/auth`, `/user/profile`, `/user/upload-avatar`); quản lý người dùng, khoá, đổi vai (`/admin/users`); chặn customer vào WebAdmin.
Story của cụm (`cau_hinh_nhom.md` mục 9.2): US-101 → US-105.

## 1. Chức năng của cụm

Đường dẫn rút gọn: `BE` = `OmniMart_BTL-main/MobileApp/backend/src`, `WC` = `OmniMart_BTL-main/WebClient/src`, `WA` = `OmniMart_BTL-main/WebAdmin/src`.

| # | Chức năng | Mức tin cậy | Nguồn | Story |
|---|---|---|---|---|
| F1 | Đăng ký bằng email + mật khẩu (tên, email, mật khẩu, nhập lại mật khẩu) | Có tài liệu | CNPM mục 2.1 a; CNPM mục 4.3 (`POST /auth/register`, Public); `WC/pages/SignUp.jsx:20-33`; `BE/routes/auth.js:68-126` | US-101 |
| F2 | Đăng ký: báo lỗi khi mật khẩu nhập lại không khớp (chỉ kiểm ở giao diện) | Phỏng đoán | `WC/pages/SignUp.jsx:20` | US-101 |
| F3 | Đăng ký: kiểm trùng email bằng chuỗi gốc, lưu email chữ thường; vai mặc định customer | Phỏng đoán | `BE/routes/auth.js:76-94`; D2 bảng luật | US-101 |
| F4 | Đăng nhập nhận JWT 7 ngày; sai mật khẩu → 400 "Wrong password"; tài khoản bị khoá → 403 "Account locked" | Có tài liệu | CNPM mục 7.2 TC-001, TC-002, TC-003; CNPM mục 3.2 ("JWT Token (7 ngày hết hạn)"); `BE/routes/auth.js:10-65` | US-102 |
| F5 | Đăng nhập: email không tồn tại → 400 "User not found"; tìm email đúng nguyên chuỗi (không đổi chữ thường) | Phỏng đoán | `BE/routes/auth.js:16-23` | US-102 |
| F6 | WebClient: sau đăng nhập, admin/seller chuyển tới `/admin`, vai khác về `/` (WebClient không có route `/admin`, route lạ quay về `/`) | Phỏng đoán | `WC/pages/Login.jsx:22-25`; `WC/App.jsx:31-44` | US-102 |
| F7 | Nút "Quên mật khẩu?" trên WebClient (CNPM ghi có chức năng quên mật khẩu) | Phỏng đoán | `WC/pages/Login.jsx:78`; CNPM mục 2.1 a; D7 H-17. Xử lý quên mật khẩu ở `cau_hinh_nhom.md` mục 9.3 – không viết Story, chỉ quan sát nút | US-102 (chỉ quan sát) |
| F8 | Đăng xuất (Navbar và trang Hồ sơ) | Phỏng đoán | `WC/components/Navbar.jsx:63`; `WC/pages/Profile.jsx:431-433` | US-102 |
| F9 | Xem hồ sơ (`GET /user/profile`, cần đăng nhập) | Có tài liệu | CNPM mục 4.3; `BE/routes/user.js:8-25` | US-103 |
| F10 | Cập nhật hồ sơ: web gửi tên + số điện thoại; tên rỗng → 400 "Name is required"; không kiểm định dạng điện thoại | Có tài liệu (chức năng) / Phỏng đoán (luật) | CNPM mục 2.1 a; `WC/pages/Profile.jsx:88-90`; `BE/routes/user.js:28-53` | US-103 |
| F11 | Upload ảnh đại diện; giao diện chọn `image/*`, backend không giới hạn loại/kích thước tệp | Có tài liệu (chức năng) / Phỏng đoán (luật) | CNPM mục 2.1 a; `WC/pages/Profile.jsx:102-112, 172`; `BE/routes/user.js:56-98`; `BE/middlewares/upload.js:3` | US-103 |
| F12 | Tab "Bảo mật" trên trang Hồ sơ; CNPM ghi có "Đổi mật khẩu" nhưng `renderTabContent` không có nhánh `security` | Phỏng đoán | CNPM mục 2.1 a và 5.1; `WC/pages/Profile.jsx:423-424, 369-370` | US-103 |
| F13 | Admin xem danh sách người dùng, tìm theo tên/email | Có tài liệu | CNPM mục 2.1 b; `BE/routes/admin.js:144-163`; `WA/pages/Users.jsx:17-33, 61-67` | US-104 |
| F14 | Admin khoá/mở tài khoản (đảo `is_active`) | Có tài liệu | CNPM mục 2.1 b, 4.3; `BE/routes/admin.js:165-182`; `WA/pages/Users.jsx:37` | US-104 |
| F15 | Admin đổi vai (customer, shipper, cskh, thukho, admin, seller); vai khác → 400 "Invalid role" | Có tài liệu | CNPM mục 2.1 b, 4.3; `BE/routes/admin.js:184-196`; `WA/pages/Users.jsx:46, 134-139` | US-104 |
| F16 | WebAdmin chỉ cho admin, cskh, shipper, thukho vào; vai khác bị đưa về `/login` | Phỏng đoán | `WA/App.jsx:16-26`; D2 | US-105 |
| F17 | Sidebar hiển thị menu theo vai; mọi route WebAdmin chỉ kiểm "là vai nội bộ", không kiểm từng trang | Phỏng đoán | `WA/components/Sidebar.jsx:27-43`; `WA/App.jsx:49-96` | US-105 |
| F18 | API chặn theo vai: không token → 401 "Unauthorized"; sai vai → 403 "Forbidden"; token sai → 401 "Invalid token" | Có tài liệu | CNPM mục 7.2 TC-004, TC-005; `BE/middlewares/auth.js:8-24` | US-105 |
| F19 | Vai nằm trong JWT lúc đăng nhập (không đọc lại từ CSDL ở mỗi request) | Phỏng đoán | `BE/routes/auth.js:32-36`; `BE/middlewares/auth.js:14-17` | US-104, US-105 |

Loại khỏi phạm vi: quên mật khẩu (`/auth/forgot-password`), xử lý yêu cầu đặt lại mật khẩu (`/admin/password-requests/*`), seller/shop – `cau_hinh_nhom.md` mục 9.3 và D1 Q1. Màn hình EditProfile của Mobile App – D1 Q1.

Phủ Story: P-C1-1 chạm US-101, US-102, US-103; P-C1-2 chạm US-102, US-104, US-105. Hai phiên phủ đủ 5 Story của cụm.

## 2. Hiến chương P-C1-1 – Tài khoản phía khách hàng (WebClient)

- **Mục tiêu:** khám phá đăng ký, đăng nhập, đăng xuất, cập nhật hồ sơ và ảnh đại diện trên WebClient, để rút ra YC chức năng, luật nhập liệu và YC phân quyền cho US-101, US-102, US-103.
- **Thời lượng:** 60 phút.
- **Trang/URL:** http://localhost:5174/signup · http://localhost:5174/login · http://localhost:5174/profile · http://localhost:5174/ (Navbar, nút Logout).
- **Tài khoản seed (mật khẩu 123456):** `customer@gmail.com`, `locked@gmail.com` (bị khoá), `dang@gmail.com` (admin), `cskh@gmail.com`.
- **Dữ liệu seed dùng:** bảng `users` sau `seed_qa.sql` (`seed_qa.sql:29-45`). Email đăng ký mới dùng tiền tố `test_` (VD `test_c1_01@gmail.com`) để lần chạy `seed_qa.sql` sau tự xoá (`seed_qa.sql:22`).
- **Ý tưởng thử:**
  1. Đăng ký tài khoản mới hợp lệ `test_c1_01@gmail.com`, rồi đăng nhập bằng chính tài khoản đó. (US-101, F1)
  2. Đăng ký với mật khẩu nhập lại khác mật khẩu. Ghi đúng thông báo. (US-101, F2)
  3. Đăng ký lại `customer@gmail.com`, sau đó đăng ký `CUSTOMER@gmail.com`. So hai kết quả. (US-101, F3, D7 H-12)
  4. Đăng ký mật khẩu 1 ký tự, và tên chỉ có dấu cách. (US-101, D7 H-13)
  5. Đăng nhập `customer@gmail.com` sai mật khẩu; đăng nhập email chưa đăng ký. Ghi thông báo hiển thị trên web. (US-102, F4, F5)
  6. Đăng nhập `locked@gmail.com` / 123456. Ghi thông báo. (US-102, F4)
  7. Đăng nhập `Customer@Gmail.com` / 123456 (chữ hoa). (US-102, F5)
  8. Đăng nhập `dang@gmail.com` và `cskh@gmail.com` trên WebClient. Ghi URL sau khi đăng nhập và trang hiển thị. (US-102, US-105, F6)
  9. Bấm "Quên mật khẩu?". Ghi điều xảy ra. (US-102, F7, D7 H-17)
  10. Chưa đăng nhập, gõ thẳng http://localhost:5174/profile. Sau đó đăng xuất và bấm nút Back của trình duyệt. (US-103, US-102, F8, F9)
  11. Ở tab Hồ sơ: xoá trống tên rồi lưu; nhập điện thoại `abc` rồi lưu; tải lại trang (F5) xem dữ liệu còn không. (US-103, F10)
  12. Tải ảnh đại diện PNG hợp lệ; thử chọn tệp `.txt` (đổi bộ lọc tệp thành "All files"); mở tab "Bảo mật". (US-103, F11, F12)
- **Điều cần ghi lại:** thông báo chính xác (chép nguyên văn), URL sau mỗi thao tác, dữ liệu còn lại sau khi tải lại trang, khác biệt giữa điều CNPM mô tả và điều web làm. Chụp ảnh mọi thông báo lỗi và mọi chỗ khác tài liệu.

## 3. Hiến chương P-C1-2 – Quản lý người dùng và phân quyền (WebAdmin)

- **Mục tiêu:** khám phá trang quản lý người dùng (tìm, khoá/mở, đổi vai) và việc chặn theo vai trên WebAdmin, để rút ra YC chức năng và YC "Bảo mật và phân quyền" cho US-102, US-104, US-105.
- **Thời lượng:** 60 phút.
- **Trang/URL:** http://localhost:5173/login · http://localhost:5173/admin · http://localhost:5173/admin/users · các URL khác của WebAdmin: `/admin/products`, `/admin/orders`, `/admin/vouchers`, `/admin/categories`, `/admin/chat`, `/admin/shipper` (`WA/App.jsx:49-96`).
- **Tài khoản seed (mật khẩu 123456):** `dang@gmail.com` (admin), `cskh@gmail.com`, `shipper@gmail.com`, `thukho@gmail.com`, `customer@gmail.com`, `locked@gmail.com`. Tài khoản dùng để khoá/đổi vai: `test_c1_01@gmail.com` (tạo ở P-C1-1) – không khoá/đổi vai tài khoản seed của người khác.
- **Dữ liệu seed dùng:** 10 tài khoản seed (`seed_qa.sql:29-45`) và tài khoản `test_` tạo ở P-C1-1.
- **Ý tưởng thử:**
  1. Đăng nhập `customer@gmail.com` trên WebAdmin. Ghi điều xảy ra và URL. (US-105, F16)
  2. Đăng nhập `locked@gmail.com` trên WebAdmin. So thông báo với WebClient (P-C1-1 ý 6). (US-102, F4)
  3. Lần lượt đăng nhập cskh, shipper, thukho. Ghi menu Sidebar của từng vai. (US-105, F17)
  4. Đăng nhập `shipper@gmail.com`, gõ thẳng http://localhost:5173/admin/users rồi `/admin/vouchers`. Ghi trang hiển thị và dữ liệu (có hay không). Lặp với `cskh@gmail.com` → `/admin/products`. (US-105, F17, F18)
  5. Admin vào "Khách hàng": tìm theo một phần email (`gmail`), theo tên có dấu (`Khách`), theo chuỗi không có (`zzz`). Đếm số dòng hiển thị so với 10 tài khoản seed. (US-104, F13)
  6. Admin khoá `test_c1_01@gmail.com`; ở cửa sổ ẩn danh đăng nhập tài khoản đó trên WebClient; rồi mở khoá và đăng nhập lại. (US-104, US-102, F14)
  7. Đăng nhập `test_c1_01@gmail.com` trên WebClient trước, rồi admin khoá tài khoản này; quay lại cửa sổ đang đăng nhập và thao tác (mở Hồ sơ, lưu tên). (US-104, F19)
  8. Admin đổi vai `test_c1_01@gmail.com` thành shipper; tài khoản đó đăng nhập WebAdmin; rồi đổi lại customer khi tài khoản vẫn đang đăng nhập, tải lại trang. (US-104, US-105, F15, F19)
  9. Admin đổi vai một tài khoản thành "Seller" (có trong danh sách chọn) rồi đăng nhập WebAdmin bằng tài khoản đó. Hệ thống được mô tả là "single-vendor" (README). (US-104, F15)
  10. Admin mở dòng của chính mình (`dang@gmail.com`): có nút khoá/đổi vai không. Chỉ quan sát – không bấm. (US-104, F14, F15)
- **Điều cần ghi lại:** menu và trang hiển thị theo từng vai; trang mở được bằng URL trực tiếp nhưng không có trên menu; thông báo khi bị chặn; thời điểm khoá/đổi vai có tác dụng (ngay, khi tải lại, hay khi đăng nhập lại). Trả `test_c1_01@gmail.com` về customer và mở khoá trước khi kết thúc phiên.

## 4. Tự kiểm

| Mục "Xong khi" / yêu cầu Prompt B2a | Kết quả |
|---|---|
| Liệt kê chức năng cụm, mỗi dòng có mức tin cậy và nguồn file:dòng hoặc mục tài liệu | Đạt – 19 chức năng F1–F19 |
| Bỏ chức năng chỉ Mobile App và chức năng ở mục 9.3 | Đạt – mục 1 "Loại khỏi phạm vi" |
| Mỗi chức năng gắn Story backlog 9.2 | Đạt |
| Hai phiên chạm mọi Story của cụm (US-101 → US-105) | Đạt – xem dòng "Phủ Story" |
| Mỗi phiên 45–60 phút, có mục tiêu, URL, tài khoản, dữ liệu, 8–12 ý tưởng, điều cần ghi | Đạt – P-C1-1: 12 ý tưởng; P-C1-2: 10 ý tưởng |
| Ý tưởng gồm biên, sai định dạng, sai vai, sai trạng thái, giả thuyết D7 | Đạt – H-12, H-13, H-17; sai vai (P-C1-2 ý 1, 4); sai trạng thái (khoá/mở, đổi vai khi đang đăng nhập) |
| Tạo tệp ghi chép trống `B2a_ghi_chep_P-C1-1.md`, `B2a_ghi_chep_P-C1-2.md` | Đạt |
| Không ghi kết quả quan sát (D5 mục 10) | Đạt – chưa có quan sát nào |

**Nguồn đã đọc:** `OmniMart_BTL-main/README.md`; `BaoCao_OmniMart_CNPM.docx` mục 2.1, 3.2, 4.2, 4.3, 5.1, 7.2; `BE/routes/auth.js`, `BE/routes/user.js`, `BE/routes/admin.js:144-196`, `BE/middlewares/auth.js`, `BE/middlewares/upload.js`; `WC/App.jsx`, `WC/pages/Login.jsx`, `WC/pages/SignUp.jsx`, `WC/pages/Profile.jsx`, `WC/components/Navbar.jsx`; `WA/App.jsx`, `WA/components/Sidebar.jsx`, `WA/pages/Users.jsx`, `WA/context/AuthContext.jsx`; `MobileApp/backend/supabase/seed_qa.sql`; migration `20261215000000_init_schema.sql` (bảng `users`); sổ tay mục D2, D5, D7.

## 5. Câu hỏi cần chốt

1. TC-000 trên máy Trường chưa đạt (19/12/2026): `customer@gmail.com` báo "Wrong password" trên CSDL backend đang dùng. Phải chạy `seed_qa.sql` đúng CSDL đó (hoặc chuyển `.env` sang CSDL riêng) trước khi chạy hai phiên.
2. P-C1-2 ý 6–9 thay đổi trạng thái tài khoản. Nếu nhóm còn dùng chung một CSDL Supabase, cần báo trước giờ chạy phiên, và chỉ thao tác trên tài khoản `test_`.
3. Có đưa chức năng "đổi mật khẩu" (CNPM mục 2.1 a ghi có, web không có giao diện – F12) thành Nghi vấn ở B2b không, hay coi là ngoài phạm vi?
