---
buoc: B2a
cum: C6
phien: P-C6-1
nguoi_viet: Nguyễn Phan Anh
trang_thai: NHAP
nguoi_ra_soat:
---

# Ghi chép phiên khám phá P-C6-1 – Nâng cấp VIP & Hiển thị ưu đãi/giá VIP (US-601, US-602)

- **Ngày chạy:** 19/12/2026
- **Môi trường:** WebClient `http://localhost:5174` · Backend `http://localhost:3000` · Chrome · Dữ liệu QA trên Supabase
- **Hiến chương tham chiếu:** `HoSo_N07/nhap/C6/B2a_hien_chuong.md` (mục 2)

| Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh (tên tệp trong HoSo_N07/bang_chung/) |
|---|---|---|---|---|
| 18:49 | (Ý tưởng 1) Chưa đăng nhập (đã xoá `localStorage` & `sessionStorage`), mở `http://localhost:5174/special-offers` rồi bấm `"Đăng Nhập Để Trở Thành VIP"` | Khu vực VIP bị khoá (`Khu Vực Ưu Đãi Độc Quyền VIP`), liệt kê 4 đặc quyền (giảm 10% tự động, giảm 50% bộ sưu tập giới hạn, miễn phí vận chuyển toàn quốc không yêu cầu giá trị đơn, shipper ưu tiên). Bấm nút chuyển hướng đúng sang `/login`. | – | – |
| 18:50 | (Ý tưởng 2) Chưa đăng nhập, mở `/product/26` (`[QA] Biên VIP 500.000`) và `/product/29` (`[QA] Không có giá VIP`) | `/product/26` hiện giá gốc `600,000₫` kèm `500,000₫` và badge `GIÁ VIP`; nút mua là `"Đăng nhập để mua hàng"`. `/product/29` chỉ hiện `200,000₫`, không có badge `GIÁ VIP`. | – | – |
| 18:51 | (Ý tưởng 3) Đăng nhập `customer@gmail.com` / `123456`, mở `/special-offers` và bấm `"Nâng Cấp VIP Ngay (99K/Tháng)"` | Khu vực VIP vẫn bị khoá. Bấm nút chuyển hướng sang `/profile` (mở mặc định tab `Hồ sơ cá nhân`). | – | – |
| 18:53 | (Ý tưởng 6 – UI) Đăng nhập `vip@gmail.com` / `123456`, mở `/profile` tab `Thành viên VIP` và mở `/special-offers` | Tab VIP hiện `Thành viên VIP`, `Hạn sử dụng đến: 18/1/2027`, không có nút nâng cấp/gia hạn. `/special-offers` mở khoá (`MEMBER ĐẶC QUYỀN`), chào `Khách VIP Demo`, banner quảng cáo giảm 50% nhưng 3 sản phẩm hiển thị thực tế chỉ giảm 10% (`580,000₫ → 522,000₫`, `195,000₫ → 175,500₫`, `200,000₫ → 180,000₫`). | Nội dung quảng cáo "giảm nửa giá 50%" và "miễn phí vận chuyển toàn quốc" trên `/special-offers` và `/profile` mâu thuẫn với thực tế hiển thị và tính phí. | – |
| 18:54 | (Ý tưởng 9) Với `vip@gmail.com`, mở `/product/26` (`[QA] Biên VIP 500.000`), `/product/29` (`[QA] Không có giá VIP`), `/product/28` (`[QA] Tồn kho & biến thể` chọn size `XL`) | `/product/26`: giá gốc `600,000₫`, giá VIP `500,000₫` kèm badge `GIÁ VIP CỦA BẠN`. `/product/29`: chỉ hiện `200,000₫`, không có badge VIP. `/product/28`: chọn size `XL` giá gốc tăng từ `300,000₫` lên `350,000₫` nhưng giá VIP vẫn giữ cứng `270,000₫` (`GIÁ VIP CỦA BẠN`), không điều chỉnh theo giá biến thể. | Trang chi tiết sản phẩm luôn hiển thị `product.vip_price` cố định dù biến thể chọn có giá cao hơn giá gốc. | – |
| 19:00 | (Ý tưởng 7 & 8) Đăng nhập `vipexpired@gmail.com` / `123456`, mở `/profile` tab VIP, `/special-offers` và `/product/26` | `/profile` tab VIP vẫn hiện `Thành viên VIP` với `Hạn sử dụng đến: 18/12/2026` (đã quá hạn 1 ngày) và **không có nút gia hạn**. `/special-offers` **vẫn mở khoá**. `/product/26` **vẫn hiện** `500,000₫` kèm badge `GIÁ VIP CỦA BẠN`. | Giao diện chỉ kiểm `membership_type === 'vip'`, bỏ qua `vip_expire_at`, khiến VIP hết hạn vẫn thấy ưu đãi VIP và không thể gia hạn lại. | – |
| 19:02 | (Ý tưởng 4 & 5) Đăng nhập `customer@gmail.com`, mở `/profile` tab VIP (đang là `Gói Standard`), bấm `"Nâng cấp ngay"`, F5 tải lại, sau đó mở `/special-offers` và `/product/26` | Nâng cấp thành công **ngay lập tức không qua bước thanh toán hay xác nhận** (`H-11`). Toast: `"Chúc mừng! Bạn đã trở thành thành viên VIP."`, trạng thái đổi thành `Thành viên VIP`, `Hạn sử dụng đến: 18/1/2027`. Sau F5 vẫn giữ nguyên VIP. `/special-offers` đã mở khoá và `/product/26` hiện `GIÁ VIP CỦA BẠN`. | Nâng cấp VIP không có bước thanh toán/xác nhận dù giao diện ghi `99K/Tháng`. | – |
| 19:04 | (Ý tưởng 6 – API, `H-11`) Gọi `GET /user/profile` rồi `POST /user/upgrade-vip` bằng token `vip@gmail.com` | Trước khi gọi: `vip_expire_at = 2027-01-18T10:43:05+00:00`. Sau khi gọi `POST /user/upgrade-vip`: HTTP `200`, `vip_expire_at` bị ghi đè thành `2027-01-18T12:01:16+00:00` (chỉ là `now + 30 ngày`, không cộng dồn). Ngoài ra JSON trả về nguyên đối tượng `user` có cả trường **`password` (hash bcrypt)**. | (1) Xác nhận `H-11`: nâng cấp lại khi đang là VIP bị mất số ngày còn lại thay vì cộng dồn; (2) Lộ trường `password` hash trong response `POST /user/upgrade-vip`. | – |
| 19:04 | (Ý tưởng 10 – API) Gọi `POST /user/upgrade-vip`: (a) không token; (b) bằng token `shipper@gmail.com` với body `{}` | (a) Không token → HTTP `401`. (b) Token `shipper@gmail.com` với body `{}` → HTTP `200` `"Nâng cấp VIP thành công!"`, cập nhật `membership_type: "vip"` cho tài khoản shipper và trả kèm trường `password` hash. | `POST /user/upgrade-vip` không giới hạn vai `customer` (cho phép `shipper` tự nâng VIP) và trả kèm `password` hash. | – |

**Thời lượng thực tế:** 15 phút (`18:49 – 19:04`, ngày 19/12/2026)
