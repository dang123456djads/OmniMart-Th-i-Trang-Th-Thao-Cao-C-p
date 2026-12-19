---
buoc: B2a
cum: C2
nguoi_viet: Hà Doãn Quân
trang_thai: NHAP
nguoi_ra_soat:
---

# Ghi chép phiên khám phá P-C2-2 (WebAdmin: Quản lý sản phẩm, biến thể, danh mục & phân quyền)

- **Ngày thực hiện:** 2026-12-19 (16:30 – 16:32 theo dấu thời gian tệp ảnh chụp gốc, xem bằng chứng `P-C2_dau_thoi_gian_anh_goc.png`; bổ sung kiểm API shipper lúc 17:10)
- **Người thực hiện:** Hà Doãn Quân
- **Môi trường:** WebAdmin `http://localhost:5173` · Backend `http://localhost:3000` · CSDL Supabase riêng của Quân (`omnimart-test-quan`, đã chạy `init_schema.sql` + `seed.sql` + `seed_qa.sql` lúc 12:08 ngày 2026-12-19, 7/7 dòng kiểm tra khớp `mong_doi`)

| Giờ (theo dấu thời gian ảnh gốc) | Thao tác | Quan sát | Nghi vấn | Ảnh (tên tệp trong HoSo_N07/bang_chung/) |
|---|---|---|---|---|
| 16:30 | Đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/login`, mở `/admin/products`, tạo SP `TEST_SP_01` (giá `250000`, danh mục `Giày ➔ Giày Sneaker`) | Tải 29 sản phẩm ban đầu. Lưu `TEST_SP_01` hiện alert `"Thêm sản phẩm thành công!"`, danh sách lên 30 SP và `TEST_SP_01` (`250,000₫`) đứng đầu danh sách. | – | – |
| 16:30 | Thử tạo SP `TEST_SP_NEG` với giá âm `-10000` | Giao diện không chặn giá âm ở client; gửi lên server nhận HTTP `500` (`Products.jsx:126`) và hiện alert `"Không thể thêm sản phẩm"`, modal giữ nguyên, SP không được tạo. | Backend không trả 400 kèm thông báo lỗi hợp lệ mà để DB/server lỗi 500 khi giá âm. | – |
| 16:30 | Trên `TEST_SP_01`, bấm `"Gỡ bỏ"` lần 1 rồi bấm `"Xác nhận xóa?"` lần 2 | Lần 1 nút đổi thành màu đỏ `"Xác nhận xóa?"` (tự hoàn lại `"Gỡ bỏ"` sau 3 giây nếu không bấm); lần 2 xoá ngay không có hộp thoại confirm, danh sách về 29 SP. | – | `P-C2-2_01.png` (16:30:27) |
| 16:30 | Mở `/admin/categories`, bấm thẻ danh mục `"Giày Sneaker"` (`#6`) | Chuyển sang `/admin/products?categoryId=6` và lọc đúng 2 sản phẩm thuộc danh mục `#6`. | – | `P-C2-2_02.png` (16:30:57) |
| 16:31 | Mở lại `/admin/categories`, quan sát các thẻ danh mục và mở modal `"Thêm danh mục mới"` | Thẻ danh mục chỉ hiện tên, mô tả, `#id` — **không có nút Sửa hoặc Xoá**. Modal tạo mới có 3 trường: `Tên danh mục`, `Link Icon (Image URL)`, `Mô tả` và nút `"Tạo danh mục"`. | Khác CNPM mục 2.1b ghi "CRUD danh mục theo cấu trúc cây cha/con" (web không cho chọn `parent_id`, không có sửa/xoá). | `P-C2-2_03.png` (16:31:13) |
| 16:31 | Đăng xuất, đăng nhập `cskh@gmail.com` / `123456`, kiểm tra Sidebar rồi gõ thẳng URL `/admin/products` và `/admin/categories` | Sidebar chỉ hiện `Tổng quan`, `Đơn hàng`, `CSKH Chat`. Khi gõ thẳng URL: UI **không chuyển hướng/chặn**, vẫn dựng khung trang kèm nút thêm mới và hiện danh sách rỗng (`"Không tìm thấy sản phẩm nào"` / `"Chưa có danh mục nào"`), trong khi console báo HTTP `403` (`Categories.jsx:25`). | `ProtectedLayout` (`WebAdmin/src/App.jsx:23-26`) chỉ chặn `customer`, không chặn route theo vai giữa các nhân viên nội bộ (chỉ ẩn menu ở Sidebar và phụ thuộc API trả 403). | `P-C2-2_05.png` (16:31:37) |
| 16:32 | Đăng xuất, đăng nhập `thukho@gmail.com` / `123456`, kiểm tra Sidebar và mở `/admin/products` | Sidebar hiện 4 mục: `Tổng quan`, `Danh mục`, `Sản phẩm`, `Đơn hàng`. Trang `/admin/products` tải bình thường 29 sản phẩm. | – | `P-C2-2_04.png` (16:32:03) |
| 16:32 | Đăng xuất, thử đăng nhập `customer@gmail.com` / `123456` tại `http://localhost:5173/login`; đồng thời gọi API `GET http://localhost:3000/admin/products` bằng token `customer` | Trên UI: trang tải lại về `/login`, xoá trắng ô nhập và **không hiển thị thông báo lỗi** cho người dùng. Trên API: backend trả HTTP `403`. | Trải nghiệm đăng nhập sai vai trên WebAdmin thiếu thông báo lỗi rõ ràng. | `P-C2-2_06.png` (16:32:28) |
| 17:10 | Dùng token `shipper@gmail.com` gọi API `GET http://localhost:3000/admin/products` và `GET http://localhost:3000/admin/categories` | Cả hai endpoint đều trả HTTP `403`. | – | – |

**Thời lượng thực tế:** 4 phút (16:30 – 16:32 theo dấu thời gian tạo tệp ảnh gốc trong `P-C2_dau_thoi_gian_anh_goc.png` + 1 phút kiểm API lúc 17:10)
