---
buoc: B2a
cum: C2
nguoi_viet: Hà Doãn Quân
trang_thai: NHAP
nguoi_ra_soat:
---

# Ghi chép phiên khám phá P-C2-1 (WebClient: Trang chủ, Danh mục, Chi tiết SP, Yêu thích)

- **Ngày thực hiện:** 2026-12-19 (16:27 – 16:29 theo dấu thời gian tệp ảnh chụp gốc, xem bằng chứng `P-C2_dau_thoi_gian_anh_goc.png`; bổ sung kiểm API lúc 16:44)
- **Người thực hiện:** Hà Doãn Quân
- **Môi trường:** WebClient `http://localhost:5174` · Backend `http://localhost:3000` · CSDL Supabase riêng của Quân (`omnimart-test-quan`, đã chạy `init_schema.sql` + `seed.sql` + `seed_qa.sql` lúc 12:08 ngày 2026-12-19, 7/7 dòng kiểm tra khớp `mong_doi`, chưa thay đổi dữ liệu trước khi mở phiên)

| Giờ (theo dấu thời gian ảnh gốc) | Thao tác | Quan sát | Nghi vấn | Ảnh (tên tệp trong HoSo_N07/bang_chung/) |
|---|---|---|---|---|
| 16:27 | Mở `http://localhost:5174/` khi chưa đăng nhập; nhập `[QA]` vào ô tìm kiếm `Search...` | Hiện 4 nút danh mục (`All`, `Giày`, `Quần áo`, `Phụ kiện`), ban đầu tải 20 sản phẩm + nút `Xem thêm sản phẩm`. Nhập `[QA]` lọc đúng 8 sản phẩm `[QA]` (gồm các SP biên ship, biên VIP, tồn kho, không có giá VIP). | – | `P-C2-1_01.png` (16:27:15) |
| 16:27 | Nhập `khongtontai123` vào ô tìm kiếm trên `/` | Lưới sản phẩm trống hoàn toàn, không hiện bất kỳ thông báo "Không tìm thấy sản phẩm" nào. | Thiếu thông báo trạng thái rỗng khi tìm kiếm không có kết quả. | `P-C2-1_02.png` (16:27:15) |
| 16:27 | Mở `http://localhost:5174/categories` → chọn `Phụ kiện` → bấm chip `[QA] Danh mục rỗng` lần 1, rồi bấm lại lần 2 | Lần 1: chip đổi thành `Đang chọn ✓`, tiêu đề `Sản phẩm của "[QA] Danh mục rỗng"`, `0 sản phẩm`, hiện thông báo `"Hiện chưa có sản phẩm nào thuộc mục này"`. Lần 2: bỏ lọc danh mục con, quay lại `Tất cả sản phẩm của "Phụ kiện"` (`5 sản phẩm`). | – | `P-C2-1_03.png` (16:27:36) |
| 16:28 | Mở `[QA] Tồn kho & biến thể` (`/product/25`) khi chưa đăng nhập; bấm lần lượt các size `S`, `M`, `L`, `XL` và bấm nút mua | Size `S`/`M`/`L` hiện `300,000₫` (`270,000₫ Giá VIP`), Size `XL` hiện `350,000₫` (`270,000₫ Giá VIP`). Giao diện **không hiển thị số lượng tồn kho** của từng biến thể. Nút mua ghi `"Đăng nhập để mua hàng"`; bấm vào hiện alert `"Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!"` và chuyển sang `/login`. | Không hiển thị số tồn kho biến thể trên trang chi tiết; biến thể `XL` giá gốc 350.000₫ vẫn giữ `vip_price` của sản phẩm cha là 270.000₫. | – |
| 16:28 | Đăng nhập `customer@gmail.com` / `123456`, vào lại `/product/25`, chọn Size `S` (tồn 0) tăng số lượng lên `3` rồi bấm `"Thêm vào giỏ hàng"`; lặp lại với Size `M` (tồn 1) tăng lên `3` | Cả 2 trường hợp đều **không bị chặn**: bấm `+` tăng được lên `3`, bấm `"Thêm vào giỏ hàng"` hiện 3 toast `"Đã thêm sản phẩm vào giỏ hàng!"`, badge giỏ hàng tăng lên `3` rồi `6`. | Xác nhận giả thuyết H-15: giao diện không kiểm tra/giới hạn số lượng theo tồn kho biến thể (thêm được cả biến thể tồn 0). | `P-C2-1_04.png` (16:28:28) |
| 16:28 | Đăng nhập `customer@gmail.com`, mở `http://localhost:5174/profile` → tab `Danh sách yêu thích` | Hiện tiêu đề `"Danh sách yêu thích"` và thông báo `"Chưa có sản phẩm yêu thích"`. | – | `P-C2-1_07.png` (16:28:37) |
| 16:28 | Đăng nhập `vip@gmail.com` / `123456`, mở `[QA] Biên VIP 500.000` (`/product/24`) và `[QA] Không có giá VIP` (`/product/28`) | `/product/24`: hiện giá gốc `600,000₫` gạch ngang bên cạnh giá `500,000₫` kèm nhãn `"GIÁ VIP CỦA BẠN"`. `/product/28`: chỉ hiện giá thường `200,000₫`, không có nhãn/giá VIP. | – | `P-C2-1_05.png` (16:28:50) |
| 16:29 | Truy cập `http://localhost:5174/product/999999` | Hiện thông báo `"Không thể tải thông tin sản phẩm. Vui lòng thử lại sau."` cùng nút `"Quay lại trang chủ"`; console ghi nhận HTTP 404. | – | `P-C2-1_06.png` (16:29:10) |
| 16:44 | Gọi API `GET http://localhost:3000/favorites` không kèm token | Backend trả HTTP `401` (từ chối truy cập chưa đăng nhập). | – | – |

**Thời lượng thực tế:** 4 phút (16:27 – 16:29 theo dấu thời gian tạo tệp ảnh gốc trong `P-C2_dau_thoi_gian_anh_goc.png` + 1 phút kiểm API lúc 16:44; ghi chú: `P-C2-1_01.png` và `P-C2-1_02.png` đều chụp trong cùng bước tìm kiếm `step_4` lúc 16:27:15 nên cùng giây)
