# 03. TÀI LIỆU MÔI TRƯỜNG & DỮ LIỆU KIỂM THỬ (QA)

**Dự án:** OmniMart – Hệ thống TMĐT Thời trang Thể thao (Single-Vendor)  
**Học phần:** INT1401 – Kiểm thử và Đảm bảo chất lượng phần mềm  
**Thời gian dựng lại từ đầu:** ≤ 30 phút  

---

## 1. Năm thành phần môi trường kiểm thử (Bài 4 – Vấn đề 1)

| Thành phần | Cấu hình chuẩn QA |
|---|---|
| **Phần cứng** | Laptop thành viên (Windows 11), RAM ≥ 8 GB |
| **Phần mềm** | Node.js 18+ (hiện dùng v22), Python 3.10+ (hiện dùng 3.14), Chrome / Firefox / Edge bản mới nhất (Selenium Manager tự quản lý driver) |
| **Mạng** | `localhost` (Backend `:3000`, WebAdmin `:5173`, WebClient `:5174`); kết nối Internet tới Supabase Cloud |
| **Công cụ** | Jira Cloud Free (`OMNI`), Excel, Git, Postman / Newman, `pytest` + `pytest-html`, `Jest` + `Supertest` |
| **Dữ liệu kiểm thử** | Supabase project QA + bộ script `seed_qa.sql` (nạp & reset idempotent) |

---

## 2. Hướng dẫn dựng môi trường QA từ đầu (≤ 30 phút)

### Bước 1: Khởi tạo CSDL & Dữ liệu QA trên Supabase
Mở **Supabase Dashboard → SQL Editor** và chạy lần lượt 3 file SQL (theo đúng thứ tự):
1. `OmniMart_BTL-main/MobileApp/backend/supabase/migrations/20261215000000_init_schema.sql` (17 bảng, ràng buộc, trigger, RLS, bucket ảnh `products` và `avatars`).
2. `OmniMart_BTL-main/MobileApp/backend/supabase/seed.sql` (dữ liệu demo nền: 6 user, 16 danh mục, 21 sản phẩm, 30 biến thể, 3 voucher).
3. `testdata/seed_qa.sql` (bộ dữ liệu QA + reset). Kiểm tra bảng kết quả ở cuối truy vấn: cột `so_luong` phải khớp 100% cột `mong_doi` (`users QA = 10`, `san pham [QA] = 8`, `bien the [QA] = 11`, `voucher QA = 6`, `don hang = 5`, `dia chi customer = 2`, `gio hang = 0`).

### Bước 2: Cấu hình biến môi trường Backend
Sao chép `OmniMart_BTL-main/MobileApp/backend/.env.example` thành `.env` và điền:
- `SUPABASE_URL`: URL project Supabase QA
- `SUPABASE_KEY`: **service_role** key (không commit `.env` lên Git)
- `JWT_SECRET`: chuỗi bí mật ngẫu nhiên
- `PORT=3000`

### Bước 3: Khởi động 3 thành phần trên 3 cửa sổ terminal riêng
> Lưu ý: Phải truyền `--port` và `--strictPort` cho Vite để tránh WebClient và WebAdmin chiếm nhầm cổng `5173`.

```powershell
# Terminal 1 – Backend API (:3000)
cd OmniMart_BTL-main\MobileApp\backend
npm install
npm run dev

# Terminal 2 – WebAdmin (:5173)
cd OmniMart_BTL-main\WebAdmin
npm install
npm run dev -- --port 5173 --strictPort

# Terminal 3 – WebClient (:5174)
cd OmniMart_BTL-main\WebClient
npm install
npm run dev -- --port 5174 --strictPort
```

### Bước 4: Đóng băng build & gắn tag Git
Mỗi vòng kiểm thử sử dụng một tag cố định để ghi nhận đúng phiên bản build trong Execution Record và Jira Bug Report:
```powershell
git tag build-1.0
# Sau đợt sửa lỗi thứ nhất:
git tag build-1.1
```

---

## 3. Bộ dữ liệu QA chuẩn (`testdata/seed_qa.sql`)

Mật khẩu chung của toàn bộ tài khoản QA: `123456`.  
Quy ước: dữ liệu do tester tạo thêm phải có tiền tố `TEST_` (email `test_...`, sản phẩm `TEST_...`, voucher `TEST_...`) để `seed_qa.sql` tự động dọn sạch khi reset vòng mới.

| Nhóm | Dữ liệu chuẩn sau khi chạy `seed_qa.sql` |
|---|---|
| **Tài khoản (10)** | `dang@gmail.com` (admin), `cskh@gmail.com` (cskh), `shipper@gmail.com` & `shipper2@gmail.com` (shipper), `thukho@gmail.com` (thukho), `customer@gmail.com` (2 địa chỉ, 1 mặc định), `vip@gmail.com` (VIP còn hạn 30 ngày), `vipexpired@gmail.com` (VIP hết hạn), `locked@gmail.com` (bị khóa), `noaddress@gmail.com` (0 địa chỉ) |
| **Sản phẩm `[QA]` (8)** | `[QA] Biên ship 499.999` / `500.000` / `500.001` (khách thường), `[QA] Biên VIP 499.999` / `500.000` / `500.001` (khách VIP), `[QA] Tồn kho & biến thể` (S tồn `0`, M tồn `1`, L tồn `100`, XL giá `350.000`), `[QA] Không có giá VIP` (`vip_price = null`) |
| **Danh mục QA** | `[QA] Danh mục rỗng` (con của *Phụ kiện*, 0 sản phẩm) |
| **Voucher QA (6)** | `VALID10` (10%), `MIN300` (10%, đơn tối thiểu 300k), `CAP50` (20%, trần 50k), `EXPIRED` (hết hạn hôm qua), `TODAY` (hết hạn 23:59:59 giờ VN hôm nay), `PCT100` (100%) |
| **Đơn hàng mẫu (5)** | `#1` `pending` (customer), `#2` `shipped` (customer, shipper@), `#3` `completed` (customer, shipper@), `#4` `cancelled` (customer), `#5` `pending` (vip@ – test IDOR) |

---

## 4. Checklist môi trường trước mỗi vòng chạy

- [ ] Đang checkout đúng tag build (`git describe --tags`)
- [ ] Đã chạy `testdata/seed_qa.sql` trên Supabase QA và bảng kiểm tra cuối khớp 100%
- [ ] Backend chạy tại `http://localhost:3000` trỏ đúng Supabase QA
- [ ] WebAdmin chạy tại `http://localhost:5173`, WebClient chạy tại `http://localhost:5174`
- [ ] Đăng nhập kiểm tra được đủ 5 vai trò (`customer`, `admin`, `cskh`, `shipper`, `thukho`)
- [ ] Smoke Test `8/8` (`pytest -m smoke`) đạt `PASS`

---

## 5. Bộ Smoke Test (8 ca – chạy đầu mỗi build, ≤ 30 phút)

| Mã TC | Luồng kiểm tra | Kết quả mong đợi |
|---|---|---|
| `SMK_01` | Mở trang chủ WebClient (`http://localhost:5174`) | Hiển thị danh sách sản phẩm và bộ lọc danh mục |
| `SMK_02` | Đăng nhập `customer@gmail.com` / `123456` | Chuyển về trang chủ, hiển thị nút `Logout` và `/profile` |
| `SMK_03` | Mở `[QA] Tồn kho & biến thể` (hoặc SP mẫu), chọn biến thể, thêm vào giỏ | Giỏ hàng hiển thị sản phẩm vừa thêm |
| `SMK_04` | Checkout COD với địa chỉ mặc định | Chuyển sang `/orders`, xuất hiện đơn mới trạng thái `Đang xử lý` (`pending`) |
| `SMK_05` | Đăng nhập `dang@gmail.com` vào WebAdmin (`http://localhost:5173`) | Truy cập thành công `/admin`, hiển thị KPI Dashboard |
| `SMK_06` | Admin mở trang `/admin/orders` | Tìm thấy đơn vừa đặt trong bảng |
| `SMK_07` | `shipper@gmail.com` đăng nhập Shipper Portal, nhận đơn rồi hoàn tất | Đơn chuyển `pending` → `shipped` → `completed` |
| `SMK_08` | Gọi `GET http://localhost:3000/products` | Trả về HTTP `200`, mảng JSON không rỗng |
