---
buoc: B2a
cum: C4
nguoi_viet: Hà Doãn Quân
trang_thai: NHAP
nguoi_ra_soat:
---

# Ghi chép phiên khám phá P-C4-1 (WebClient: Xem & Áp dụng Voucher)

- **Ngày thực hiện:** 2026-12-19 (16:34 – 16:41; bổ sung kiểm API lúc 16:44)
- **Người thực hiện:** Hà Doãn Quân
- **Môi trường:** WebClient `http://localhost:5174` · Backend `http://localhost:3000` · Đã chạy `seed_qa.sql`

| Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh (tên tệp trong HoSo_N07/bang_chung/) |
|---|---|---|---|---|
| 16:35 | Mở `http://localhost:5174/vouchers` khi chưa đăng nhập; bấm nút `"Sao chép"` trên thẻ `VALID10` | Hiện `8 mã khả dụng` (`PCT100`, `CAP50`, `TODAY`, `VALID10`, `MIN300`, `SALE20`, `FREESHIP`, `WELCOME10`); mã `EXPIRED` được ẩn. Bấm `"Sao chép"` hiện toast `"Đã sao chép mã: VALID10"` và nút đổi sang màu xanh `"Đã lưu"`. | – | `P-C4-1_01.png` |
| 16:37 | Đăng nhập `customer@gmail.com` / `123456`, thêm 1 SP `[QA] Không có giá VIP` (`200,000₫`), vào `/checkout` qua `/cart`; lần lượt áp `MIN300`, `EXPIRED`, `KHONGTONTAI`, `CAP50` | - `MIN300`: toast `"Đơn hàng cần tối thiểu 300,000₫ để dùng voucher này"`, tổng giữ `230,000₫`.<br>- `EXPIRED`: toast `"Voucher đã hết hạn"`.<br>- `KHONGTONTAI`: toast `"Voucher không tồn tại"`.<br>- `CAP50`: hiện `"Đã áp dụng mã CAP50 (Giảm 20%)"`, giảm `-40,000₫`, phí ship `30,000₫`, tổng `190,000₫`. | Lưu ý phụ: vào thẳng URL `/checkout` bằng hard reload khi đã đăng nhập bị đẩy về `/login` kèm toast `"Vui lòng đăng nhập để thanh toán"` (vào từ `/cart` thì bình thường). | `P-C4-1_02.png` |
| 16:39 | Giỏ hàng 1 SP `[QA] Tồn kho & biến thể` Size `L` (`300,000₫`), tại `/checkout` lần lượt áp `valid10` (chữ thường), `MIN300`, `PCT100` | - `valid10`: chấp nhận không phân biệt hoa thường, hiện `"Đã áp dụng mã VALID10 (Giảm 10%)"`, giảm `-30,000₫`, tổng `300,000₫` (gồm ship `30,000₫`).<br>- `MIN300`: đúng biên `300,000₫` được chấp nhận, giảm `-30,000₫`.<br>- `PCT100`: giảm `-300,000₫` (chỉ giảm tiền hàng), phí ship vẫn `30,000₫`, tổng thanh toán `30,000₫`. | – | – |
| 16:40 | Giỏ hàng 1 SP `[QA] Biên ship 500.000` (`500,000₫`), tại `/checkout` áp `CAP50` (20%, tối đa 50.000₫) | Giảm bị chặn đúng trần `-50,000₫` (thay vì `100,000₫`), phí ship `Miễn phí`, tổng thanh toán `450,000₫`. | – | `P-C4-1_03.png` |
| 16:41 | Đăng nhập `vip@gmail.com` / `123456`, giỏ 1 SP `[QA] Biên VIP 500.000` (giá gốc `600,000₫`, giá VIP `500,000₫`), tại `/checkout` áp `VALID10` | Tổng giá gốc `600,000₫`, Đặc quyền VIP `-100,000₫`, `Mã giảm giá (VALID10): -50,000₫` (tính 10% trên tạm tính **sau VIP** `500,000₫`), phí ship `Miễn phí`, tổng thanh toán `450,000₫`. | – | `P-C4-1_04.png` |
| 16:44 | Gọi API `POST http://localhost:3000/vouchers/apply` không kèm token với `{ "code": "VALID10", "subtotal": 300000 }` | Backend trả HTTP `401`. | – | – |
| 16:44 | Dùng token `customer@gmail.com` gọi `POST http://localhost:3000/vouchers/apply` với 3 payload dị biệt (H-16): `subtotal: -100000`, `subtotal: "abc"`, `code: 12345` | - `subtotal = -100000` → HTTP `200`, trả `discount_amount: -10000` (giảm giá âm!).<br>- `subtotal = "abc"` → HTTP `200`, trả `discount_amount: null` (`Math.floor(NaN)`).<br>- `code = 12345` → HTTP `500` (lỗi `code.toUpperCase is not a function`). | Xác nhận giả thuyết H-16: `POST /vouchers/apply` không kiểm kiểu dữ liệu của `code` và `subtotal`, không chặn `subtotal <= 0`. | – |

**Thời lượng thực tế:** 8 phút (16:34 – 16:41 + 1 phút kiểm API lúc 16:44)
