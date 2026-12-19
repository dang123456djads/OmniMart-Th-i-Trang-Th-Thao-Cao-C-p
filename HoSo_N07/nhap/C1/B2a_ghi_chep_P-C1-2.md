---
buoc: B2a
cum: C1
phien: P-C1-2
nguoi_viet: Lê Quang Trường
trang_thai: NHAP
---

# Ghi chép phiên P-C1-2 – Quản lý người dùng và phân quyền (WebAdmin)

Hiến chương: `B2a_hien_chuong.md` mục 3.
Ngày chạy: 19/12/2026
Giờ bắt đầu: 20:04
Commit OmniMart đang chạy: 81596bb (backend có thay đổi cục bộ ở `routes/cart.js`, không thuộc C1)
Trình duyệt: Chrome (cửa sổ ẩn danh, 1366x900)

**Người thao tác:** Claude, chạy bằng script Selenium theo yêu cầu của Trường. Đây không phải thao tác tay. Ý 6–9 dùng hai cửa sổ Chrome cùng lúc: cửa sổ A đăng nhập admin `dang`, cửa sổ B đăng nhập `test_c1_01`. Cột "Quan sát" có ghi phản hồi mạng (API) mà trình duyệt nhận được.

Ghi mỗi quan sát một dòng ngay sau thao tác. Quan sát ghi đúng điều thấy (thông báo, số, URL), không ghi "bình thường"/"đúng".
Ảnh lưu ở `HoSo_N07/bang_chung/` với tên `P-C1-2_<số thứ tự>.png`.

| Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh (tên tệp trong HoSo_N07/bang_chung/) |
|---|---|---|---|---|
| 20:04:13 | Ý 1: `customer@gmail.com` / 123456 đăng nhập WebAdmin | API `POST /auth/login` trả 200 (có token). Trang vẫn ở /login, không hiện thông báo nào. | Khách hàng bị chặn nhưng không được báo lý do, trông như bấm nút không có tác dụng. | P-C1-2_01.png |
| 20:04:16 | Ý 2: `locked@gmail.com` / 123456 đăng nhập WebAdmin | Hộp lỗi "Request failed with status code 403". API trả 403 `{"message":"Account locked"}`. Giống hệt WebClient (P-C1-1 ý 6). | Thông báo kỹ thuật tiếng Anh, không nói tài khoản bị khoá. | P-C1-2_02.png |
| 20:04:21 | Ý 3: `cskh` đăng nhập | Vào /admin. Sidebar: Tổng quan · Đơn hàng · CSKH Chat. Trang Tổng quan hiện Doanh thu 1,290,000₫, Đơn hàng 12 và biểu đồ doanh thu 7 ngày. | CSKH xem được doanh thu toàn cửa hàng. | P-C1-2_03.png |
| 20:04:25 | Ý 3: `shipper` đăng nhập | Vào /admin. Sidebar: Tổng quan · Shipper Portal. Trang Tổng quan vẫn hiện doanh thu và số đơn như trên. | Shipper xem được doanh thu toàn cửa hàng. | P-C1-2_04.png |
| 20:04:29 | Ý 3: `thukho` đăng nhập | Vào /admin. Sidebar: Tổng quan · Danh mục · Sản phẩm · Đơn hàng. Trang Tổng quan hiện doanh thu. | | P-C1-2_05.png |
| 20:04:34 | Ý 4: `shipper` gõ thẳng /admin/users | Trang "Quản lý người dùng" mở ra, có tiêu đề bảng, dòng "Không tìm thấy người dùng". API `/admin/users` trả 403 `Forbidden`. | Giao diện không chặn URL trực tiếp; chỉ API chặn, và trang báo "không tìm thấy" thay vì "không có quyền". | P-C1-2_06.png |
| 20:04:36 | Ý 4: `shipper` gõ thẳng /admin/vouchers | Trang "Quản lý mã giảm giá" mở ra, có nút "Thêm mã mới", dòng "Chưa có mã giảm giá nào được tạo". API trả 403. | Như trên; còn hiện nút "Thêm mã mới". | P-C1-2_07.png |
| 20:04:40 | Ý 4: `cskh` gõ thẳng /admin/products | Trang "Quản lý sản phẩm" mở ra, có nút "+ Thêm sản phẩm", dòng "Không tìm thấy sản phẩm nào". API `/admin/products` và `/admin/categories` trả 403. | Như trên. | P-C1-2_08.png |
| 20:04:47 | Ý 5: `dang` (admin) mở menu "Khách hàng" | Tiêu đề trang "Quản lý người dùng". Sidebar admin có 8 mục. Bảng hiện 20 dòng, không có nút phân trang. API trả 20 bản ghi kèm `"total":0`; trang Tổng quan báo `totalUsers` 27. | Chỉ hiện 20/27 người dùng, không có cách xem phần còn lại; trường `total` trả 0. Tên menu "Khách hàng" nhưng trang liệt kê mọi vai. | P-C1-2_09.png |
| 20:04:52 | Ý 5: tìm `gmail` | 20 dòng. Mỗi ký tự gõ gửi một lệnh gọi API (`search=g`, `gm`…). | Có thể bị cắt ở 20 dòng như trên. | P-C1-2_10.png |
| 20:04:58 | Ý 5: tìm `Khách` | 4 dòng, dòng đầu "Khách VIP Hết Hạn". Tìm có dấu hoạt động. | | P-C1-2_11.png |
| 20:05:04 | Ý 5: tìm `zzz` | "Không tìm thấy người dùng". API trả `[]`. | | P-C1-2_12.png |
| 20:05:30 | Ý 6: cửa sổ A bấm nút "Khóa tài khoản" ở dòng `test_c1_01` | Không có hộp xác nhận. API `toggle-active` trả `"is_active":false`, chấm trạng thái đổi. | Khoá tài khoản chỉ một cú bấm, không hỏi lại. | P-C1-2_13.png |
| 20:05:34 | Ý 6: cửa sổ B đăng nhập `test_c1_01` trên WebClient | "Request failed with status code 403". API trả 403 `Account locked`. | | P-C1-2_14.png |
| 20:05:41 | Ý 6: cửa sổ A bấm "Mở khóa" | API trả `"is_active":true`. | | P-C1-2_15.png |
| 20:05:44 | Ý 6: cửa sổ B đăng nhập lại | Vào /, Navbar có "Logout". Mở khoá có tác dụng ngay. | | P-C1-2_16.png |
| 20:05:51 | Ý 7: cửa sổ B đang đăng nhập; cửa sổ A khoá `test_c1_01` | API trả `"is_active":false`. | | P-C1-2_17.png |
| 20:05:55 | Ý 7: cửa sổ B mở /profile | Hồ sơ vẫn hiện đầy đủ. Các API `/addresses`, `/orders`, `/favorites` đều trả 200. | Tài khoản đã bị khoá vẫn dùng được phiên đăng nhập cũ. | P-C1-2_18.png |
| 20:05:57 | Ý 7: cửa sổ B đổi tên thành "Test C1 01 khoa" rồi bấm "Lưu thay đổi" | API `PUT /user/profile` trả 200, tên lưu thành "Test C1 01 khoa" (bảng admin cũng hiện tên mới). | Tài khoản bị khoá vẫn sửa được dữ liệu; khoá chỉ chặn lúc đăng nhập (F19). | P-C1-2_19.png |
| 20:06:04 | Ý 7: cửa sổ A mở khoá lại | API trả `"is_active":true`. | | P-C1-2_20.png |
| 20:06:10 | Ý 8: cửa sổ A đổi vai `test_c1_01` thành Shipper (chọn trong ô vai) | Không có hộp xác nhận. API `PUT /admin/users/{id}/role` trả `"role":"shipper"`. | | P-C1-2_21.png |
| 20:06:14 | Ý 8: cửa sổ B đăng nhập WebAdmin bằng `test_c1_01` | Vào /admin, vai "NHÂN VIÊN GIAO NHẬN", Sidebar: Tổng quan · Shipper Portal. | | P-C1-2_22.png |
| 20:06:20 | Ý 8: cửa sổ A đổi lại vai thành Customer khi B vẫn đăng nhập | API trả `"role":"customer"`. Ngay sau đó một phản hồi tìm kiếm đến muộn (`search=test_`) vẫn mang `"role":"shipper"`. | Kết quả tìm kiếm đến không theo thứ tự có thể làm bảng hiện vai cũ. | P-C1-2_23.png |
| 20:06:22 | Ý 8: cửa sổ B tải lại trang (F5) | Vẫn ở /admin, vẫn là "NHÂN VIÊN GIAO NHẬN", `localStorage` vẫn ghi `"role":"shipper"`. | | P-C1-2_24.png |
| 20:06:23 | Ý 8: cửa sổ B mở /admin/shipper | Trang "Cổng thông tin Shipper" hiện "7 đơn khả dụng" với tên người nhận, số điện thoại, địa chỉ giao hàng. API `/shipper/orders/pending` trả 200. | Sau khi bị hạ về Customer, tài khoản vẫn xem được dữ liệu đơn hàng và thông tin cá nhân khách hàng; vai đổi không có tác dụng tới khi đăng nhập lại hoặc token hết hạn (F19, 7 ngày). | P-C1-2_25.png |
| 20:06:29 | Ý 9: cửa sổ A đổi vai `test_c1_01` thành Seller | API trả `"role":"seller"`. | Hệ thống "single-vendor" nhưng vẫn cho chọn và lưu vai Seller. | P-C1-2_26.png |
| 20:06:32 | Ý 9: cửa sổ B đăng nhập WebAdmin bằng `test_c1_01` (Seller) | API đăng nhập trả 200. Trang ở lại /login, không có thông báo. | Như ý 1: bị chặn mà không được báo. | P-C1-2_27.png |
| 20:06:44 | Ý 9 xong, cửa sổ A đổi vai về Customer. Ý 10: tìm `dang`, xem dòng của chính admin (không bấm) | Dòng `dang@gmail.com` có ô chọn vai đang bật (không bị vô hiệu) và nút "Khóa tài khoản". | Admin có thể tự khoá hoặc tự hạ vai của chính mình. | P-C1-2_28.png |

**Kết thúc phiên (20:06:50):** dòng `test_c1_01` trên bảng admin: vai Customer, trạng thái "Hoạt động". Sau phiên, Claude dùng API đổi lại tên tài khoản từ "Test C1 01 khoa" về "Test C1 01" (điện thoại để trống).

Thời lượng thực tế: khoảng 3 phút chạy script (20:04–20:07), chưa kể thời gian đọc mã WebAdmin để viết script. Đã phủ đủ 10 ý. Ảnh P-C1-2_01 đến P-C1-2_28.
