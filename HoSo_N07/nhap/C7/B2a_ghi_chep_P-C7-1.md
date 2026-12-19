---
buoc: B2a
cum: C7
phien: P-C7-1
nguoi_viet: Nguyễn Phan Anh
trang_thai: NHAP
nguoi_ra_soat:
---

# Ghi chép phiên khám phá P-C7-1 – Đánh giá sản phẩm từ chi tiết đơn hàng (US-701)

- **Ngày chạy:** 19/12/2026
- **Môi trường:** WebClient `http://localhost:5174` · Backend `http://localhost:3000` · Chrome · Dữ liệu QA trên Supabase
- **Hiến chương tham chiếu:** `HoSo_N07/nhap/C7/B2a_hien_chuong.md` (mục 2)

| Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh (tên tệp trong HoSo_N07/bang_chung/) |
|---|---|---|---|---|
| 19:03 | (Ý tưởng 1) Đăng nhập `customer@gmail.com` / `123456`, mở lần lượt `/orders/1`, `/orders/2`, `/orders/3`, `/orders/4`, `/orders/6` | Các đơn trạng thái `Đã hoàn thành` (`/orders/1`, `/orders/2`, `/orders/3`) đều **có nút `"Viết đánh giá"`** cạnh sản phẩm `[QA] Tồn kho & biến thể`. Đơn `Đang giao` (`/orders/4`) và đơn `Chờ xử lý` (`/orders/6`) **không hiện** nút `"Viết đánh giá"`. *(Ghi chú: đơn #1, #2, #4 đã thay đổi trạng thái so với seed gốc từ lượt test trước của nhóm, chưa có đơn `cancelled` để kiểm UI).* | – | – |
| 19:05 | (Ý tưởng 2) Trên `/orders/3`, bấm `"Viết đánh giá"`, thử bấm `"Gửi đánh giá"` khi để trống ô nhận xét và khi nhập toàn khoảng trắng `"   "` | Cả hai lần (rỗng lúc 19:05:48 và `"   "` lúc 19:06:20) đều bị chặn, hiện toast lỗi `"Vui lòng nhập nội dung đánh giá"`, modal giữ nguyên mở. | – | – |
| 19:07 | (Ý tưởng 3) Trên modal `/orders/3`, chọn **4 sao**, nhập `"TEST_Chất lượng vải tốt, đúng mô tả"`, bấm `"Gửi đánh giá"` | Toast thành công: `"Cảm ơn bạn đã đánh giá sản phẩm!"`, modal tự đóng, nút `"Viết đánh giá"` đổi thành nhãn tĩnh `"Đã đánh giá"`. | – | – |
| 19:07 | (Ý tưởng 4) Mở `/product/28` (`[QA] Tồn kho & biến thể`) lúc đang đăng nhập và sau khi đăng xuất (chưa đăng nhập) | Cả hai trạng thái đều hiển thị công khai giống nhau: điểm trung bình `4.0`, `(1 đánh giá)`, khu vực `Đánh giá từ khách hàng (1)` hiện `Customer Demo`, 4/5 sao, nội dung `"TEST_Chất lượng vải tốt, đúng mô tả"`. | – | – |
| 19:26 | (Ý tưởng 5 – API) Dùng token `customer@gmail.com` gọi lại `POST /reviews` cho cùng `order_id: 3`, `product_id: 28` | HTTP `400` (CSDL chặn trùng lặp cùng `(user, product, order)`). | – | – |
| 19:26 | (Ý tưởng 6 – API, `H-14`) Dùng token `customer@gmail.com` gọi `POST /reviews` cho đơn `#6` (`pending`, `product_id: 26`, `rating: 5`, `comment: "TEST_H14_pending"`) | HTTP `200` `{"message":"Review submitted","review":{"id":3,...,"order_id":6}}` — đánh giá thành công dù đơn `#6` vẫn đang ở trạng thái `pending`. | Xác nhận `H-14`: `POST /reviews` không kiểm trạng thái đơn hàng `completed`. | – |
| 19:26 | (Ý tưởng 7 – API) Gọi `POST /reviews` (token `customer@gmail.com`): (a) thiếu `comment`; (b) `comment: "   "` (đơn #1); (c) `rating: 0` và `rating: 6` (đơn #2); (d) `order_id: 9999` | (a) Thiếu `comment` → HTTP `400`. (b) `comment: "   "` → **HTTP `200`** (`review.id = 4`, lưu thành công chuỗi toàn khoảng trắng!). (c) `rating: 0` và `rating: 6` → đều HTTP `400`. (d) `order_id: 9999` → HTTP `400`. | API `POST /reviews` không `trim()` `comment` nên chấp nhận nhận xét toàn khoảng trắng (trái với kiểm tra ở UI). | – |
| 19:26 | (Ý tưởng 8 & 10 – API, IDOR & RBAC) (a) `customer@gmail.com` gọi `POST /reviews` cho đơn `#5` (đơn của `vip@gmail.com`); (b) `shipper@gmail.com` gọi `POST /reviews` cho đơn `#3` (đơn của `customer@gmail.com`) | (a) HTTP `200` (`review.id = 7`, `order_id: 5`) — customer đánh giá được đơn của người khác! (b) HTTP `200` (`review.id = 8`, `order_id: 3`) — shipper đánh giá được đơn của khách hàng! | Lỗ hổng phân quyền nghiêm trọng (IDOR & thiếu kiểm vai): `POST /reviews` không kiểm tra đơn thuộc `req.user.id` và không giới hạn vai `customer`. | – |
| 19:26 | (Ý tưởng 9 – API) Gọi `POST /reviews` không có token và `GET /reviews/28` không có token | `POST /reviews` không token → HTTP `401`. `GET /reviews/28` không token → HTTP `200` (trả danh sách đánh giá công khai). | – | – |

**Thời lượng thực tế:** 23 phút (`19:03 – 19:26`, ngày 19/12/2026; phần API chạy nối tiếp lúc 19:26)
