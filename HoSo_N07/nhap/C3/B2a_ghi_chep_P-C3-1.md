---
buoc: B2a
cum: C3
phien: P-C3-1
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: NHAP
nguoi_ra_soat:
---

# Ghi chép phiên P-C3-1 – Giỏ hàng (US-301) & Địa chỉ giao hàng (US-302)

- **Ngày chạy:** 19/12/2026
- **Môi trường:** WebClient `http://localhost:5174` · WebAdmin `http://localhost:5173` · Backend `http://localhost:3000` · Chrome · Đã reset `seed_qa.sql`
- **Hiến chương tham chiếu:** `HoSo_N07/nhap/C3/B2a_hien_chuong.md` (mục 2)

| Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh (tên tệp trong HoSo_N07/bang_chung/) |
|---|---|---|---|---|
| 17:08 | (Ý tưởng 1) Chưa đăng nhập (đã xoá `localStorage`), mở `http://localhost:5174/cart` | Hiển thị `Giỏ hàng của bạn trống`, phụ đề `Hãy khám phá thêm các sản phẩm trên OmniMart nhé.`, nút `Tiếp tục mua sắm` trỏ về `/`. | – | – |
| 17:08 | (Ý tưởng 1) Chưa đăng nhập, truy cập trực tiếp `http://localhost:5174/checkout` | Chuyển hướng ngay về `http://localhost:5174/login`, hiện toast `"Vui lòng đăng nhập để thanh toán"` (hiển thị lặp 2 lần cùng lúc). | Toast bị nhân đôi do `useEffect` chạy 2 lần ở chế độ React StrictMode? | – |
| 17:09 | (Ý tưởng 1) Chưa đăng nhập, mở `[QA] Tồn kho & biến thể` (`/product/28`), bấm nút `"Đăng nhập để mua hàng"` | Hiện hộp thoại `window.alert`: `"Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!."`, sau khi bấm OK chuyển hướng về `/login`. | – | – |
| 17:10 | (Ý tưởng 2) Đăng nhập `customer@gmail.com` / `123456`, mở `/product/28` thêm size `L` (`300.000₫`) và size `XL` (`350.000₫`) vào giỏ, rồi mở `/cart` | Toast `"Đã thêm sản phẩm vào giỏ hàng!"`, badge giỏ = `2`. Trên `/cart` tách đúng 2 dòng (`300.000₫` và `350.000₫`), `Tạm tính: 650.000₫`, `Phí vận chuyển: Miễn phí`, `Tổng cộng: 650.000₫`. Cả 2 dòng chỉ hiện tên sản phẩm, không hiện size/màu đã chọn. | `/cart` không hiển thị thông tin biến thể (size/màu) khiến người dùng khó phân biệt hai dòng cùng sản phẩm. | `P-C3-1_01.png` |
| 17:10 | (Ý tưởng 3) Trên `/cart`, bấm `+` tăng SL dòng `300.000₫` từ `1` lên `3`, sau đó nhấn F5 tải lại trang | Sau F5, `localStorage` (`omnimart_cart`) giữ nguyên SL = `3`, `Tạm tính: 1.250.000₫`, badge giỏ = `4`. | – | – |
| 17:11 | (Ý tưởng 3) Bấm `-` trên dòng `350.000₫` (SL `1` → `0`), sau đó bấm nút thùng rác ở dòng còn lại | Bấm `-` từ 1 xuống 0 lập tức xoá sản phẩm khỏi giỏ không hỏi xác nhận (`Tạm tính: 900.000₫`, badge `3`). Bấm thùng rác xoá hết về màn hình `Giỏ hàng của bạn trống`. | Giảm SL về 0 tự xoá không có xác nhận có dễ gây xoá nhầm không? | – |
| 17:11 | (Ý tưởng 4) Tài khoản `customer@gmail.com` thêm `[QA] Tồn kho & biến thể` size `L` (`300.000₫`, SL 1), bấm `Logout`, đăng nhập `noaddress@gmail.com`, mở `/cart` | Sản phẩm `300.000₫` của `customer@gmail.com` vẫn còn nguyên trong giỏ của `noaddress@gmail.com` (badge = `1`). Đồng thời dù `Tạm tính: 300.000₫` (< 500.000₫), `/cart` vẫn ghi cứng `Phí vận chuyển: Miễn phí`, `Tổng cộng: 300.000₫`. | (1) Đăng xuất không xoá `omnimart_cart` gây rò rỉ giỏ hàng giữa các tài khoản trên cùng trình duyệt; (2) `/cart` ghi cứng phí ship `Miễn phí` sai lệch với `/checkout` (`30.000₫`). | `P-C3-1_02.png` |
| 17:12 | (Ý tưởng 7) Với `noaddress@gmail.com` (0 địa chỉ), mở `/checkout` và bấm `"Xác nhận Đặt hàng"` | Danh sách địa chỉ hiện `"Bạn chưa có địa chỉ giao hàng nào. Vui lòng thêm địa chỉ mới để tiếp tục."`. Bấm đặt hàng bị chặn, hiện toast lỗi: `"Vui lòng chọn hoặc thêm địa chỉ nhận hàng"`. | – | `P-C3-1_03.png` |
| 17:12 | (Ý tưởng 9) Bấm `"Thêm địa chỉ mới"`, lần lượt thử: (a) để trống ô Địa chỉ; (b) nhập toàn khoảng trắng `"   "` cho cả 3 ô; (c) nhập `TEST_InvalidPhone`, SĐT `"abc"`, địa chỉ `TEST_Addr` | (a) Bị chặn bởi HTML5 `required` (`"Vui lòng điền vào trường này."`). (b) Toàn khoảng trắng **được chấp nhận và lưu thành công** (toast `"Thêm địa chỉ giao hàng thành công!"`, tự gắn badge `Mặc định`). (c) SĐT `"abc"` **được chấp nhận và lưu thành công** (toast `"Thêm địa chỉ giao hàng thành công!"`). | Cả giao diện và API `POST /addresses` không trim khoảng trắng và không kiểm tra định dạng số điện thoại. | `P-C3-1_04.png` |
| 17:13 | (Ý tưởng 8) Với `noaddress@gmail.com`, thêm địa chỉ hợp lệ (`TEST_Nguyen Van A`, `0912345678`, `TEST_100 Cau Giay, Ha Noi`), bấm `"Lưu địa chỉ"`, sau đó nhấn F5 trên `/checkout` | Lưu thành công (`"Thêm địa chỉ giao hàng thành công!"`), địa chỉ mới xuất hiện và tự chọn. Khi nhấn **F5 trực tiếp trên `/checkout`**, hệ thống chuyển hướng người dùng đã đăng nhập về `/login` (dù `localStorage` vẫn còn token); quay lại qua `/cart` → `"Thanh toán ngay"` thì thấy địa chỉ đã lưu trên server. | Tải lại (F5) trực tiếp trang `/checkout` bị đẩy về `/login` do `Checkout` kiểm tra `!user` trước khi `AuthContext` nạp xong từ `localStorage`. | – |
| 17:14 | (Ý tưởng 6) Đăng nhập `customer@gmail.com` (có 2 địa chỉ), vào `/checkout`, quan sát chọn mặc định rồi bấm chọn địa chỉ phụ `96A Trần Phú, Hà Đông, Hà Nội` | Địa chỉ `12 Nguyễn Trãi, Thanh Xuân, Hà Nội` (có badge `Mặc định`) được tự động chọn sẵn dù nằm dưới `Customer Công Ty`. Khi bấm `96A Trần Phú…`, khung chọn viền cam + dấu tick chuyển sang địa chỉ phụ. | – | `P-C3-1_05.png` |
| 17:15 | (Ý tưởng 5 – H-18) `customer@gmail.com` thêm `[QA] Biên ship 499.999` (`499.999₫`) vào giỏ. Trên WebAdmin (`dang@gmail.com`), đổi `Giá bán (₫)` sản phẩm đó thành `600000` và lưu (`"Cập nhật thành công!"`). Quay lại WebClient `/checkout` (không thêm lại) và bấm đặt hàng COD | Trên WebAdmin, tab biến thể vẫn giữ giá riêng của biến thể `M / Đen` là `499.999₫` và không có nút sửa giá biến thể. Trên `/checkout` vẫn hiện `499.999₫`, `Phí vận chuyển: 30.000₫`, `Tổng thanh toán: 529.999₫`. Đặt hàng tạo **Đơn hàng #6** trên `/orders` và `/admin/orders` lưu tổng tiền `529.999₫` (trạng thái `Đang xử lý` / `Chờ xử lý`). Đã khôi phục lại giá gốc về `499999` sau khi thử. | Đổi giá sản phẩm gốc trên WebAdmin không đồng bộ sang giá biến thể hiện có; giỏ `localStorage` giữ giá cũ không cập nhật lại khi mở `/checkout`. | `P-C3-1_06.png`, `P-C3-1_07.png` |
| 17:18 | (Ý tưởng 10) Gọi API không token: `GET /addresses`, `POST /addresses`; và gọi có token `customer@gmail.com`: `POST /addresses` thiếu trường `phone` | `GET /addresses` không token → HTTP `401` `{"message":"Unauthorized"}`; `POST /addresses` không token → HTTP `401` `{"message":"Unauthorized"}`; `POST /addresses` thiếu `phone` → HTTP `400` `{"message":"Missing fields"}`. | – | – |

**Thời lượng thực tế:** 12 phút
