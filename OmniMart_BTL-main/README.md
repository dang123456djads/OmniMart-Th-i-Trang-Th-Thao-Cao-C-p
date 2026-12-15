# Phát triển Hệ thống Sàn thương mại điện tử Thời trang OmniMart (Mô hình Tập trung Single-Vendor)

## 📝 Giới thiệu Đề tài
Dự án **OmniMart** là một giải pháp thương mại điện tử chuyên biệt cho ngành **Thời trang** (Quần áo, Giày dép, Phụ kiện), tập trung vào trải nghiệm mua sắm đồng nhất, cao cấp với kiến trúc **Single-vendor** (đơn cửa hàng tập trung). 

Hệ thống được xây dựng thành một hệ sinh thái hoàn chỉnh, giải quyết trọn vẹn bài toán từ khâu quản lý biến thể sản phẩm (Size, Màu sắc), chăm sóc khách hàng (Chat trực tuyến), giao nhận (Cổng Shipper), đến các chương trình kích cầu mua sắm nâng cao (VIP, Voucher).

Hệ thống bao gồm 4 khối chính: **Backend API**, **Giao diện Khách hàng Web (WebClient)**, **Giao diện Quản trị Web (WebAdmin)**, và **Ứng dụng Di động (Mobile App)**.

---

## 🏗️ Kiến trúc Hệ thống
Dự án được xây dựng theo mô hình Client-Server với các thành phần hoạt động đồng bộ:

1.  **Backend API (`MobileApp/backend`)**: 
    *   **Công nghệ**: Node.js & Express.
    *   **Nhiệm vụ**: Cung cấp RESTful API bảo mật, xử lý luồng thanh toán, tính toán chiết khấu VIP tự động (chống gian lận client-side), xác thực JWT và kết nối Supabase (PostgreSQL).

2.  **Giao diện Khách hàng - Web Client (`WebClient`)**:
    *   **Công nghệ**: React, Vite, Framer Motion.
    *   **Nhiệm vụ**: Nền tảng mua sắm chính của khách hàng trên Web. Tối ưu UX/UI với giao diện Glassmorphism cao cấp. Tích hợp Quản lý Hồ sơ, Sổ địa chỉ, Checkout nâng cao, Yêu thích và Đánh giá đơn hàng.

3.  **Trang Quản trị & Điều hành - Web Admin (`WebAdmin`)**:
    *   **Công nghệ**: React, Vite, Framer Motion, Recharts.
    *   **Nhiệm vụ**: Cung cấp công cụ quản trị đa năng với phân quyền chi tiết. Bao gồm: Dashboard biểu đồ động (thời gian thực), Quản lý người dùng, Quản lý sản phẩm & danh mục, Cổng giao hàng cho Shipper, và Quản lý mã giảm giá (Vouchers).

4.  **Ứng dụng Di động (`MobileApp/OmniMart`)**:
    *   **Công nghệ**: React Native (Expo).
    *   **Nhiệm vụ**: Cung cấp trải nghiệm mua sắm linh hoạt trên thiết bị di động với các tính năng: duyệt đồ thời trang theo category, chọn size/màu, đặt hàng.

---

## ✨ Tính năng Nổi bật
Dự án đã được nâng cấp mạnh mẽ để đáp ứng tiêu chuẩn E-commerce hiện đại:

*   **Hệ thống Đặc quyền VIP**: Khách hàng có thể gia hạn gói VIP (30 ngày) để tận hưởng ưu đãi giảm giá tự động trên mọi đơn hàng. Logic tính giá được xử lý bảo mật tại Backend.
*   **Voucher & Mã giảm giá**: Tích hợp tính năng săn mã và áp dụng mã giảm giá thời gian thực trong quá trình Checkout.
*   **Checkout Nâng cao**: Tùy chọn linh hoạt Sổ địa chỉ, hỗ trợ đa dạng phương thức thanh toán (COD, Chuyển khoản Techcombank có hướng dẫn) kết hợp cùng hiển thị chi tiết hóa đơn minh bạch.
*   **Cổng Giao vận (Shipper Portal)**: Màn hình chuyên dụng cho Shipper tiếp nhận đơn hàng, xem chi tiết thông tin người nhận (Họ tên, SĐT, Địa chỉ thực tế) và cập nhật trạng thái giao hàng.
*   **Real-time Chat**: Tích hợp kênh trao đổi trực tiếp giữa bộ phận CSKH và Khách hàng sử dụng cơ chế Polling / Realtime.
*   **Phân quyền chặt chẽ (RBAC)**: Tương tác qua Dropdown đổi vai trò tự động, chia quyền rõ rệt: `Admin` (Quản trị toàn sàn), `CSKH` (Chăm sóc khách hàng), `Shipper` (Giao nhận), và `Customer` (Khách hàng).

---

## 🛠️ Stack Công nghệ
*   **Frontend (WebClient & WebAdmin)**: React 19, Vite, Framer Motion (Micro-animations), Lucide Icons, Recharts (Biểu đồ động).
*   **Mobile**: React Native, Expo, React Navigation.
*   **Backend**: Node.js, Express, Supabase SDK, Bcrypt, JWT.
*   **Cơ sở dữ liệu**: PostgreSQL (Supabase) với khóa ngoại tường minh.
*   **Thiết kế (Architecture)**: UML / Draw.io tích hợp sẵn (xem file `OmniMart_UseCase.drawio`).

---

## 🗄️ Khởi tạo Database (Supabase)

1. Tạo project mới trên [supabase.com](https://supabase.com).
2. Vào **SQL Editor**, lần lượt chạy:
   - `MobileApp/backend/supabase/migrations/20261215000000_init_schema.sql` (tạo bảng, trigger, RLS, storage bucket `products` & `avatars`)
   - `MobileApp/backend/supabase/seed.sql` (tài khoản test, danh mục, sản phẩm, voucher)
3. Sao chép `MobileApp/backend/.env.example` thành `.env`, điền `SUPABASE_URL` và **service_role key** vào `SUPABASE_KEY` (Project Settings → API).

Tài khoản test sau khi seed (mật khẩu `123456`): `dang@gmail.com` (admin), `cskh@gmail.com`, `shipper@gmail.com`, `thukho@gmail.com`, `customer@gmail.com`, `vip@gmail.com`.

## 🚀 Hướng dẫn Triển khai (Chạy song song 4 Terminal)

### 1. Khởi động Backend API
```bash
cd MobileApp/backend
npm install
npm run dev
```
*Cổng mặc định: `http://localhost:3000`*

### 2. Khởi động Giao diện Khách hàng (Web Client)
```bash
cd WebClient
npm install
npm run dev
```
*Cổng mặc định: Vite tự cấp (thường là `http://localhost:5174`)*

### 3. Khởi động Trang Quản trị (Web Admin)
```bash
cd WebAdmin
npm install
npm run dev
```
*Cổng mặc định: `http://localhost:5173`*

### 4. Khởi động Ứng dụng Di động (Tùy chọn)
```bash
cd MobileApp/OmniMart
npm install
npx expo start
```
*Dùng Expo Go trên điện thoại để quét mã QR.*

---

## 🔐 Thông tin Đăng nhập (Môi trường Test)

*   **Tài khoản Admin (Toàn quyền)**: `dang@gmail.com`
*   **Mật khẩu chung**: `123456`

*(Bạn có thể đăng nhập vào WebAdmin bằng tài khoản Admin để cấp quyền CSKH, Shipper cho các tài khoản đăng ký mới khác thông qua trang Quản lý Người dùng).*

---
*Dự án được thực hiện cho học phần Công nghệ phần mềm © 2026 OmniMart Team. Đã trải qua đợt nâng cấp Single-vendor và Đại tu UI/UX toàn diện.*
