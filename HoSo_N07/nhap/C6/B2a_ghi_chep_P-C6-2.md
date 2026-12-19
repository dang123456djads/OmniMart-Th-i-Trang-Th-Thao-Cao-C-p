---
buoc: B2a
cum: C6
phien: P-C6-2
nguoi_viet: Nguyễn Phan Anh
trang_thai: NHAP
nguoi_ra_soat:
---

# Ghi chép phiên khám phá P-C6-2 – Giá VIP khi thanh toán & Bảo toàn giá phía server (US-602, US-603)

- **Ngày chạy:** 19/12/2026
- **Môi trường:** WebClient `http://localhost:5174` · Backend `http://localhost:3000` · Chrome · Dữ liệu QA trên Supabase
- **Hiến chương tham chiếu:** `HoSo_N07/nhap/C6/B2a_hien_chuong.md` (mục 3)

| Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh (tên tệp trong HoSo_N07/bang_chung/) |
|---|---|---|---|---|
| 18:50 | (Ý tưởng 9 – UI) Chưa đăng nhập, truy cập trực tiếp `http://localhost:5174/checkout` | Chuyển hướng về `/login`, hiện toast `"Vui lòng đăng nhập để thanh toán"` (lặp 2 toast do React StrictMode). | – | – |
| 18:52 | (Ý tưởng 7) Với `customer@gmail.com` (chưa nâng VIP), thêm `[QA] Biên VIP 500.000` (`/product/26`) vào giỏ, mở `/checkout` và đặt hàng COD | Trên `/checkout`: `Tổng giá gốc: 600,000₫`, **không có** dòng Đặc quyền VIP, `Phí vận chuyển: Miễn phí`, `Tổng thanh toán: 600,000₫`. Đặt hàng tạo **Đơn hàng #6**, trên `/orders` lưu đúng `600,000₫`, trạng thái `Đang xử lý`. (Ghi nhận thêm: full reload trực tiếp `/checkout` khi đã đăng nhập bị redirect về `/login`). | – | – |
| 18:55 | (Ý tưởng 1 & 2) Với `vip@gmail.com`, lần lượt đưa `[QA] Biên VIP 499.999`, `500.000`, `500.001` vào giỏ và mở `/checkout`; đặt COD cho `Biên VIP 500.000` | `Biên VIP 499.999`: Giá gốc `600,000₫`, Đặc quyền VIP `-100,001₫`, Phí vận chuyển **`30,000₫`** (kèm ghi chú đơn từ `500,000đ` sau giảm VIP miễn phí ship), Tổng `529,999₫`. `Biên VIP 500.000`: VIP `-100,000₫`, Phí ship `Miễn phí`, Tổng `500,000₫` → đặt COD tạo **Đơn hàng #7** lưu đúng `500,000₫`. `Biên VIP 500.001`: VIP `-99,999₫`, Phí ship `Miễn phí`, Tổng `500,001₫`. | Mâu thuẫn với mô tả đặc quyền VIP `"Miễn phí vận chuyển toàn quốc không yêu cầu giá trị đơn hàng"` (đơn VIP `< 500,000₫` vẫn tính `30,000₫` ship). | – |
| 18:56 | (Ý tưởng 3) Với `vip@gmail.com`, thêm `[QA] Biên VIP 500.000` và áp voucher `VALID10` trên `/checkout`, đặt COD | Toast `"Áp dụng mã giảm giá thành công!"`. `Tổng giá gốc: 600,000₫`, `Đặc quyền VIP: -100,000₫`, `Mã giảm giá (VALID10): -50,000₫` (tính 10% trên `500,000₫` sau giảm VIP), `Phí vận chuyển: Miễn phí`, `Tổng thanh toán: 450,000₫`. Đặt COD tạo **Đơn hàng #8** lưu đúng `450,000₫`. | – | – |
| 18:57 | (Ý tưởng 4) Với `vip@gmail.com`, thêm `[QA] Không có giá VIP` (`/product/29`, `200,000₫`, `vip_price = null`) vào giỏ, mở `/checkout` rồi đặt COD | Trên `/checkout` (FE): Giá gốc `200,000₫`, `Đặc quyền VIP: -20,000₫` (FE tự giảm 10%), `Phí vận chuyển: 30,000₫`, `Tổng thanh toán: 210,000₫`. Sau khi đặt COD tạo **Đơn hàng #9**, trên `/orders` (BE lưu DB) lại ghi **`230,000₫`** (`200,000 + 30,000`, không giảm 10%). | Lệch `+20,000₫` giữa FE `/checkout` (`Checkout.jsx:78` tự giảm 10% khi `vip_price` null) và BE (`checkout.js:121` giữ nguyên giá gốc). | – |
| 18:59 | (Ý tưởng 5) Với `vip@gmail.com`, thêm `[QA] Tồn kho & biến thể` (`/product/28`, size `XL`, giá biến thể `350,000₫`, `product.vip_price = 270,000₫`) vào giỏ, mở `/checkout` rồi đặt COD | Trên `/checkout` (FE): Giá gốc `350,000₫`, `Đặc quyền VIP: -80,000₫` (FE lấy thẳng `270,000₫`), `Phí vận chuyển: 30,000₫`, `Tổng thanh toán: 300,000₫`. Sau khi đặt COD tạo **Đơn hàng #10**, trên `/orders` (BE lưu DB) lại ghi **`345,000₫`** (`350,000 × 0.9 + 30,000 = 315,000 + 30,000`). | Lệch `+45,000₫` giữa FE `/checkout` (lấy thẳng `product.vip_price`) và BE (`checkout.js:103-105` tính theo tỷ lệ `vip_price/price`). | – |
| 19:00 | (Ý tưởng 6) Với `vipexpired@gmail.com` (VIP hết hạn 1 ngày), thêm `[QA] Biên VIP 500.000` vào giỏ, mở `/checkout` rồi đặt COD | Trên `/checkout` (FE): vẫn áp `Đặc quyền VIP: -100,000₫`, `Phí vận chuyển: Miễn phí`, `Tổng thanh toán: 500,000₫`. Sau khi đặt COD tạo **Đơn hàng #11**, trên `/orders` (BE lưu DB) lại ghi **`600,000₫`** (BE kiểm tra `vip_expire_at > now` nên tính giá gốc). | Lệch `+100,000₫` giữa FE `/checkout` (`Checkout.jsx:46` không kiểm `vip_expire_at`) và BE (`checkout.js:29-31`). | – |
| 19:04 | (Ý tưởng 8 & 9 – API) Gọi `POST /checkout`: (a) không token; (b) token `customer@gmail.com` (đã nâng VIP) gửi `items` giả mạo `price: 100000` cho sản phẩm `id=26` (`[QA] Biên VIP 500.000`) | (a) Không token → HTTP `401`. (b) Gửi `price: 100000` → HTTP `200`, tạo **Đơn hàng #12**; kiểm tra `GET /orders/12` thấy `total_price: 500000` (server bỏ qua giá giả mạo `100,000₫` từ client và lấy đúng giá VIP `500,000₫` từ CSDL). | – | – |

**Thời lượng thực tế:** 14 phút (`18:50 – 19:04`, ngày 19/12/2026; chạy xen kẽ hợp lý với `P-C6-1` để kiểm thử tài khoản `customer@gmail.com` trước khi nâng VIP)
