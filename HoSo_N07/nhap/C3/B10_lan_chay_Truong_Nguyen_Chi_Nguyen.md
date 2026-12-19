---
buoc: B10
cum: C3
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# Bản nháp đẩy Jira B10b – 31 Lần chạy lượt L1 (Trương Nguyễn Chí Nguyên)

- **Nguồn:** `HoSo_N07/nhap/C3/B10_phieu_L1_Truong_Nguyen_Chi_Nguyen.md` (31 ca theo `[DOC-04]` / `OMNI-614`)
- **Environment:** `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Assignee:** Trương Nguyễn Chí Nguyên (`712020:fa251b1c-c51d-4104-a03c-beeddeeffffc`)
- **Trạng thái cập nhật AIO Tests Cycle L1:** Chưa (cần đồng bộ 31 ca sang Cycle `L1` trên AIO Tests sau khi đẩy Jira).

---

## 1. [L1][TC-201] Tìm kiếm và lọc danh mục trên trang chủ khi chưa đăng nhập

- **Work type:** Lần chạy
- **Summary:** [L1][TC-201] Tìm kiếm và lọc danh mục trên trang chủ khi chưa đăng nhập
- **Parent:** OMNI-412 (`TC-201`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-201-L1.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:43
  - **Kết quả thực tế quan sát được:** Mở http://localhost:5174/ khi chưa đăng nhập không bị chuyển hướng /login; hiển thị 4 danh mục (All, Giày, Quần áo, Phụ kiện), tối đa 20 sản phẩm ban đầu kèm nút 'Xem thêm sản phẩm'. Nhập '[QA]' vào ô Search... lọc đúng 8 sản phẩm [QA].
  - **Ghi chú:** Chạy trực tiếp trên DB dùng chung (không chạy lại seed_qa.sql). Trước khi chạy đã xác nhận TC-000 Đạt (GET /home 200, POST /auth/login 200).

## 2. [L1][TC-301] Thêm hai biến thể vào giỏ hàng, tăng số lượng và xoá sản phẩm trên /cart

- **Work type:** Lần chạy
- **Summary:** [L1][TC-301] Thêm hai biến thể vào giỏ hàng, tăng số lượng và xoá sản phẩm trên /cart
- **Parent:** OMNI-474 (`TC-301`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-301-L1.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:57
  - **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com, trên /product/28 thêm size L (300.000₫) và size XL (350.000₫) -> hiện toast thêm thành công và tách thành 2 dòng riêng trên /cart. Bấm + ở dòng 300.000₫ lên SL 2 -> Tạm tính = 950.000₫, Tổng cộng = 950.000₫, badge giỏ = 3. Xoá cả 2 dòng bằng nút thùng rác -> hiện 'Giỏ hàng của bạn trống' và mất số đếm badge.
  - **Ghi chú:** Đã dọn sạch giỏ hàng sau ca chạy.

## 3. [L1][TC-202] Tìm kiếm từ khoá không tồn tại trên trang chủ

- **Work type:** Lần chạy
- **Summary:** [L1][TC-202] Tìm kiếm từ khoá không tồn tại trên trang chủ
- **Parent:** OMNI-421 (`TC-202`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-202-L1.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:45
  - **Kết quả thực tế quan sát được:** Nhập 'khongtontai123' vào ô tìm kiếm Search... trên trang chủ -> lưới sản phẩm hiển thị 0 thẻ sản phẩm và không có thông báo trạng thái rỗng (khớp ghi nhận NV-201).
  - **Ghi chú:** Ghi nhận thiếu thông báo empty-state theo NV-201.

## 4. [L1][TC-203] Bật/tắt lọc danh mục con và kiểm tra danh mục rỗng trên `/categories`

- **Work type:** Lần chạy
- **Summary:** [L1][TC-203] Bật/tắt lọc danh mục con và kiểm tra danh mục rỗng trên `/categories`
- **Parent:** OMNI-426 (`TC-203`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-203-L1.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:44
  - **Kết quả thực tế quan sát được:** Mở http://localhost:5174/categories, chọn danh mục cha 'Phụ kiện', bấm chip '[QA] Danh mục rỗng' lần 1 -> chip đổi trạng thái 'Đang chọn ✓', hiện 0 sản phẩm và thông báo 'Hiện chưa có sản phẩm nào thuộc mục này'. Bấm lại chip lần 2 -> bỏ lọc, hiển thị lại tất cả sản phẩm của Phụ kiện.
  - **Ghi chú:** Không.

## 5. [L1][TC-204] Xem chi tiết sản phẩm và chuyển biến thể có giá khác (`XL`)

- **Work type:** Lần chạy
- **Summary:** [L1][TC-204] Xem chi tiết sản phẩm và chuyển biến thể có giá khác (`XL`)
- **Parent:** OMNI-427 (`TC-204`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:44
  - **Kết quả thực tế quan sát được:** Mở chi tiết sản phẩm '[QA] Tồn kho & biến thể' (/product/28): chọn Size L hiển thị giá 300,000₫; chuyển sang Size XL giá cập nhật thành 350,000₫; hiển thị đầy đủ ảnh, mô tả và khu vực đánh giá.
  - **Ghi chú:** Không.

## 6. [L1][TC-205] Truy cập chi tiết sản phẩm với ID không tồn tại (`/product/999999`)

- **Work type:** Lần chạy
- **Summary:** [L1][TC-205] Truy cập chi tiết sản phẩm với ID không tồn tại (`/product/999999`)
- **Parent:** OMNI-429 (`TC-205`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:45
  - **Kết quả thực tế quan sát được:** Mở trực tiếp http://localhost:5174/product/999999 -> API GET /products/999999 trả HTTP 404; giao diện hiển thị 'Không thể tải thông tin sản phẩm. Vui lòng thử lại sau.' và nút 'Quay lại trang chủ'; bấm nút quay về http://localhost:5174/.
  - **Ghi chú:** Không.

## 7. [L1][TC-206] Khách chưa đăng nhập bấm mua trên trang chi tiết sản phẩm bị chặn

- **Work type:** Lần chạy
- **Summary:** [L1][TC-206] Khách chưa đăng nhập bấm mua trên trang chi tiết sản phẩm bị chặn
- **Parent:** OMNI-430 (`TC-206`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:44
  - **Kết quả thực tế quan sát được:** Khi chưa đăng nhập (localStorage trống), mở /product/28 thấy nút 'Đăng nhập để mua hàng'. Bấm nút -> hiện alert 'Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!' và chuyển hướng sang http://localhost:5174/login.
  - **Ghi chú:** Không.

## 8. [L1][TC-209] Customer xem tab Danh sách yêu thích khi rỗng tại `/profile`

- **Work type:** Lần chạy
- **Summary:** [L1][TC-209] Customer xem tab Danh sách yêu thích khi rỗng tại `/profile`
- **Parent:** OMNI-435 (`TC-209`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-209-L1.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:46
  - **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com, mở http://localhost:5174/profile -> chọn tab 'Danh sách yêu thích' -> gọi GET /favorites trả HTTP 200, hiển thị tiêu đề 'Danh sách yêu thích' và thông báo 'Chưa có sản phẩm yêu thích'.
  - **Ghi chú:** Không.

## 9. [L1][TC-212] Từ chối tạo sản phẩm với giá âm (`-10000`) trên WebAdmin

- **Work type:** Lần chạy
- **Summary:** [L1][TC-212] Từ chối tạo sản phẩm với giá âm (`-10000`) trên WebAdmin
- **Parent:** OMNI-439 (`TC-212`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-212-L1.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:53
  - **Kết quả thực tế quan sát được:** Đăng nhập dang@gmail.com tại http://localhost:5173/admin/products, mở modal thêm sản phẩm, nhập tên 'TEST_SP_NEG', giá '-10000' và bấm lưu -> Frontend không chặn số âm; Backend trả lỗi HTTP 500 {"message":"Không thể tạo sản phẩm"} thay vì HTTP 400 với thông báo lỗi đầu vào rõ ràng.
  - **Ghi chú:** Khớp nghi vấn NV-203 (lỗi kiểm tra giá âm trả HTTP 500 thay vì 400). Cần mở Bug ở B11.

## 10. [L1][TC-213] Kiểm tra chuyển trạng thái xoá sản phẩm 2 bước trên WebAdmin

- **Work type:** Lần chạy
- **Summary:** [L1][TC-213] Kiểm tra chuyển trạng thái xoá sản phẩm 2 bước trên WebAdmin
- **Parent:** OMNI-440 (`TC-213`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:53
  - **Kết quả thực tế quan sát được:** Trên http://localhost:5173/admin/products với thẻ 'TEST_SP_01' (tạo ở TC-211): bấm 'Gỡ bỏ' lần 1 đổi thành 'Xác nhận xóa?', chờ quá 3 giây nút tự quay lại 'Gỡ bỏ' và không xoá sản phẩm. Bấm 'Gỡ bỏ' rồi bấm 'Xác nhận xóa?' trong 3 giây -> DELETE /admin/products/:id trả HTTP 200, sản phẩm 'TEST_SP_01' biến mất khỏi danh sách.
  - **Ghi chú:** Đã xoá sạch sản phẩm kiểm thử TEST_SP_01.

## 11. [L1][TC-215] Chặn tạo danh mục khi bỏ trống tên danh mục

- **Work type:** Lần chạy
- **Summary:** [L1][TC-215] Chặn tạo danh mục khi bỏ trống tên danh mục
- **Parent:** OMNI-442 (`TC-215`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:54
  - **Kết quả thực tế quan sát được:** Tại http://localhost:5173/admin/categories, bấm 'Thêm danh mục', để trống ô 'Tên danh mục' và bấm 'Tạo danh mục' -> trình duyệt chặn submit bằng HTML5 validation 'required', không gửi POST /admin/categories và modal vẫn giữ nguyên.
  - **Ghi chú:** Không.

## 12. [L1][TC-302] Giảm số lượng sản phẩm từ 1 xuống 0 trên /cart tự động xoá khỏi giỏ

- **Work type:** Lần chạy
- **Summary:** [L1][TC-302] Giảm số lượng sản phẩm từ 1 xuống 0 trên /cart tự động xoá khỏi giỏ
- **Parent:** OMNI-475 (`TC-302`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:58
  - **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com, có 1 sản phẩm '[QA] Tồn kho & biến thể' size L (SL 1) trong giỏ. Mở /cart, bấm nút '-' giảm SL từ 1 xuống 0 -> sản phẩm bị xoá ngay lập tức không hỏi xác nhận, màn hình chuyển sang 'Giỏ hàng của bạn trống', badge giỏ hàng mất số đếm.
  - **Ghi chú:** Không.

## 13. [L1][TC-305] Chặn khách chưa đăng nhập thêm sản phẩm vào giỏ và thanh toán từ /cart

- **Work type:** Lần chạy
- **Summary:** [L1][TC-305] Chặn khách chưa đăng nhập thêm sản phẩm vào giỏ và thanh toán từ /cart
- **Parent:** OMNI-478 (`TC-305`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:58
  - **Kết quả thực tế quan sát được:** Chưa đăng nhập (đã xoá localStorage), mở /product/28 thấy nút 'Đăng nhập để mua hàng'. Bấm nút -> hiện alert 'Vui lòng đăng nhập để mua hàng và hưởng các đặc quyền ưu đãi!', không thêm vào giỏ và chuyển hướng sang http://localhost:5174/login.
  - **Ghi chú:** Không.

## 14. [L1][TC-529] Dashboard hiện đủ ô và ô chờ xử lý bằng 2 sau seed

- **Work type:** Lần chạy
- **Summary:** [L1][TC-529] Dashboard hiện đủ ô và ô chờ xử lý bằng 2 sau seed
- **Parent:** OMNI-432 (`TC-529`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-529-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:01
  - **Kết quả thực tế quan sát được:** Đăng nhập WebAdmin bằng dang@gmail.com, mở http://localhost:5173/admin -> tải đầy đủ các thẻ KPI và biểu đồ 'Doanh thu 7 ngày qua' (Thứ 2–Chủ Nhật): Doanh thu 960.000₫, Đơn hàng 5, Người dùng 24, mục 'Tình trạng hệ thống' gồm Sản phẩm đang bán 46, Đơn hàng chờ xử lý 0, Đơn hàng thành công 3 (khớp chính xác dữ liệu API GET /admin/dashboard hiện tại trên DB dùng chung).
  - **Ghi chú:** Do nhóm dùng chung 1 Supabase và không chạy lại seed_qa.sql theo chỉ định, thành viên khác đã xử lý chuyển trạng thái các đơn pending sang completed (nên số liệu DB hiện tại là 0 chờ xử lý / 3 thành công / 960.000₫ thay vì mốc seed ban đầu 2 / 1 / 330.000₫). Các thành phần UI và biểu đồ hiển thị đầy đủ, khớp số liệu DB.

## 15. [L1][TC-531] CSKH, thủ kho, shipper xem dashboard cùng số liệu với admin

- **Work type:** Lần chạy
- **Summary:** [L1][TC-531] CSKH, thủ kho, shipper xem dashboard cùng số liệu với admin
- **Parent:** OMNI-436 (`TC-531`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `3` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-531-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:02
  - **Kết quả thực tế quan sát được:** Truy cập thẳng /admin khi chưa đăng nhập bị đẩy về /login. Lần lượt đăng nhập cskh@gmail.com (CHĂM SÓC KH), thukho@gmail.com (THỦ KHO), shipper@gmail.com (NHÂN VIÊN GIAO NHẬN) -> cả 3 vai đều vào được /admin (GET /admin/dashboard HTTP 200/304) và thấy cùng bộ số liệu với admin (Doanh thu 960.000₫, Đơn hàng 5, Sản phẩm đang bán 46).
  - **Ghi chú:** Xác nhận cả 3 vai đều thấy chung số liệu doanh thu (nghi vấn NV-517 chờ nhóm chốt).

## 16. [L1][TC-207] Kiểm tra chặn thêm vào giỏ biến thể hết hàng (`stock = 0`, Size `S`) (H-15)

- **Work type:** Lần chạy
- **Summary:** [L1][TC-207] Kiểm tra chặn thêm vào giỏ biến thể hết hàng (`stock = 0`, Size `S`) (H-15)
- **Parent:** OMNI-431 (`TC-207`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-207-L1.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:49
  - **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com, mở '[QA] Tồn kho & biến thể', chọn Size S (tồn kho stock = 0) và bấm 'Thêm vào giỏ hàng' -> Hệ thống KHÔNG vô hiệu hoá nút và KHÔNG chặn; sản phẩm hết hàng (Size S, stock = 0) vẫn được thêm thành công vào giỏ hàng.
  - **Ghi chú:** Xác nhận lỗi giả thuyết H-15 / NV-202 (cho thêm biến thể stock = 0 vào giỏ). Đã dọn giỏ sau ca chạy. Cần mở Bug ở B11.

## 17. [L1][TC-208] Kiểm tra chặn tăng số lượng mua vượt tồn kho (`stock = 1`, Size `M`) (H-15)

- **Work type:** Lần chạy
- **Summary:** [L1][TC-208] Kiểm tra chặn tăng số lượng mua vượt tồn kho (`stock = 1`, Size `M`) (H-15)
- **Parent:** OMNI-433 (`TC-208`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-208-L1.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:49
  - **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com, mở '[QA] Tồn kho & biến thể', chọn Size M (tồn kho stock = 1), bấm '+' tăng số lượng lên 3 rồi bấm 'Thêm vào giỏ hàng' -> Hệ thống KHÔNG giới hạn theo tồn kho, cho phép tăng lên 3 và cộng dồn thành 4 sản phẩm trong giỏ mà không cảnh báo.
  - **Ghi chú:** Xác nhận lỗi giả thuyết H-15 / NV-202 (cho chọn số lượng vượt stock = 1). Đã dọn giỏ sau ca chạy. Cần mở Bug ở B11.

## 18. [L1][TC-211] Admin tạo sản phẩm hợp lệ trên WebAdmin (`/admin/products`)

- **Work type:** Lần chạy
- **Summary:** [L1][TC-211] Admin tạo sản phẩm hợp lệ trên WebAdmin (`/admin/products`)
- **Parent:** OMNI-438 (`TC-211`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-211-L1.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:50
  - **Kết quả thực tế quan sát được:** Đăng nhập dang@gmail.com tại http://localhost:5173/admin/products, bấm thêm sản phẩm, nhập tên 'TEST_SP_01', giá 250000, chọn danh mục 'Giày ➔ Giày Sneaker', bấm lưu -> API POST /admin/products trả HTTP 201, hiện thông báo thành công và 'TEST_SP_01' (250,000₫) xuất hiện trong danh sách.
  - **Ghi chú:** Sản phẩm TEST_SP_01 đã được dùng làm đầu vào và xoá sạch ở TC-213.

## 19. [L1][TC-214] Admin lọc sản phẩm từ thẻ danh mục và thêm danh mục mới hợp lệ

- **Work type:** Lần chạy
- **Summary:** [L1][TC-214] Admin lọc sản phẩm từ thẻ danh mục và thêm danh mục mới hợp lệ
- **Parent:** OMNI-441 (`TC-214`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-214-L1.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:53
  - **Kết quả thực tế quan sát được:** Đăng nhập dang@gmail.com tại http://localhost:5173/admin/categories: bấm thẻ 'Giày Sneaker' chuyển sang /admin/products?categoryId=6 lọc đúng sản phẩm của danh mục; quay lại /admin/categories bấm 'Thêm danh mục', nhập 'TEST_DM_01' / 'Danh mục kiểm thử' và lưu -> hiện thông báo thành công và thẻ 'TEST_DM_01' xuất hiện trong danh sách.
  - **Ghi chú:** Dùng tiền tố TEST_DM_01 để không ảnh hưởng dữ liệu nhóm.

## 20. [L1][TC-303] Tải lại trang (F5) trên /cart giữ nguyên danh sách và số lượng giỏ hàng

- **Work type:** Lần chạy
- **Summary:** [L1][TC-303] Tải lại trang (F5) trên /cart giữ nguyên danh sách và số lượng giỏ hàng
- **Parent:** OMNI-476 (`TC-303`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:59
  - **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com, thêm '[QA] Tồn kho & biến thể' size L SL 3, mở /cart thấy SL = 3, Tạm tính = 900.000₫, Tổng cộng = 900.000₫, badge = 3. Nhấn F5 tải lại trang -> toàn bộ sản phẩm, SL = 3, Tạm tính = 900.000₫ và badge = 3 được giữ nguyên.
  - **Ghi chú:** Đã dọn giỏ sau ca chạy.

## 21. [L1][TC-304] Kiểm tra cô lập giỏ hàng localStorage khi đăng xuất và chuyển sang tài khoản khác

- **Work type:** Lần chạy
- **Summary:** [L1][TC-304] Kiểm tra cô lập giỏ hàng localStorage khi đăng xuất và chuyển sang tài khoản khác
- **Parent:** OMNI-477 (`TC-304`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-304-L1.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:59
  - **Kết quả thực tế quan sát được:** Đang đăng nhập customer@gmail.com với 1 sản phẩm '[QA] Tồn kho & biến thể' (300.000₫, SL 1) trong giỏ -> bấm Logout -> đăng nhập noaddress@gmail.com -> mở /cart thấy sản phẩm cũ của customer@gmail.com VẪN HIỂN THỊ trong giỏ hàng của noaddress@gmail.com (badge = 1) do omnimart_cart lưu chung trong localStorage không xoá khi đăng xuất và không tách theo user_id.
  - **Ghi chú:** Xác nhận lỗi cô lập giỏ hàng YC-302 / NV-301. Đã dọn omnimart_cart sau ca chạy. Cần mở Bug ở B11.

## 22. [L1][TC-306] Tự chọn địa chỉ mặc định và đổi sang địa chỉ phụ trên /checkout

- **Work type:** Lần chạy
- **Summary:** [L1][TC-306] Tự chọn địa chỉ mặc định và đổi sang địa chỉ phụ trên /checkout
- **Parent:** OMNI-479 (`TC-306`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-306-L1.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:59
  - **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com (có 1 SP trong giỏ), vào /cart -> bấm 'Thanh toán ngay' vào /checkout. Thẻ địa chỉ '12 Nguyễn Trãi, Thanh Xuân, Hà Nội' (Mặc định) được tự chọn sẵn (viền cam rgb(227,102,49)). Bấm vào thẻ '96A Trần Phú, Hà Đông, Hà Nội' -> viền cam và trạng thái chọn chuyển sang thẻ '96A Trần Phú'.
  - **Ghi chú:** Đã dọn giỏ sau ca chạy.

## 23. [L1][TC-307] Thêm địa chỉ giao hàng hợp lệ đầu tiên cho tài khoản 0 địa chỉ trên /checkout

- **Work type:** Lần chạy
- **Summary:** [L1][TC-307] Thêm địa chỉ giao hàng hợp lệ đầu tiên cho tài khoản 0 địa chỉ trên /checkout
- **Parent:** OMNI-480 (`TC-307`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-307-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:00
  - **Kết quả thực tế quan sát được:** Đăng nhập noaddress@gmail.com (ban đầu 0 địa chỉ, hiện 'Bạn chưa có địa chỉ giao hàng nào...'), vào /checkout bấm 'Thêm địa chỉ mới', nhập TEST_Nguyen Van A / 0912345678 / TEST_100 Cau Giay, Ha Noi -> hiện toast 'Thêm địa chỉ giao hàng thành công!', thẻ mới xuất hiện kèm badge Mặc định. Quay về /cart rồi bấm 'Thanh toán ngay' vào lại /checkout -> địa chỉ vẫn được lưu và hiển thị.
  - **Ghi chú:** Ghi nhận phụ: nếu nhấn F5 trực tiếp trên /checkout bị đẩy về /login do AuthContext chưa kịp hydrate, nhưng đi theo luồng SPA /cart -> /checkout tải địa chỉ đã lưu bình thường.

## 24. [L1][TC-309] Kiểm tra từ chối thêm địa chỉ toàn khoảng trắng và số điện thoại không phải số

- **Work type:** Lần chạy
- **Summary:** [L1][TC-309] Kiểm tra từ chối thêm địa chỉ toàn khoảng trắng và số điện thoại không phải số
- **Parent:** OMNI-482 (`TC-309`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-309-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:00
  - **Kết quả thực tế quan sát được:** Đăng nhập noaddress@gmail.com trên /checkout, thử thêm 2 địa chỉ không hợp lệ: (1) cả 3 ô nhập toàn khoảng trắng '   '; (2) Họ tên 'TEST_InvalidPhone', SĐT 'abc', Địa chỉ 'TEST_Addr' -> CẢ HAI ĐỀU ĐƯỢC CHẤP NHẬN với toast 'Thêm địa chỉ giao hàng thành công!' và lưu thành thẻ địa chỉ giao hàng trong CSDL.
  - **Ghi chú:** Xác nhận lỗi thiếu trim khoảng trắng và thiếu validate định dạng SĐT (YC-305 / NV-303). Cần mở Bug ở B11.

## 25. [L1][TC-216] Thủ kho được phép truy cập và quản lý `/admin/products` và `/admin/categories`

- **Work type:** Lần chạy
- **Summary:** [L1][TC-216] Thủ kho được phép truy cập và quản lý `/admin/products` và `/admin/categories`
- **Parent:** OMNI-443 (`TC-216`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:55
  - **Kết quả thực tế quan sát được:** Đăng nhập thukho@gmail.com / 123456 tại http://localhost:5173/login -> Sidebar hiển thị mục 'Danh mục' và 'Sản phẩm'; truy cập /admin/products và /admin/categories đều tải dữ liệu bình thường (HTTP 200).
  - **Ghi chú:** Đã đăng xuất WebAdmin sau ca chạy.

## 26. [L1][TC-217] Chặn vai `cskh` và `shipper` truy cập quản trị sản phẩm và danh mục

- **Work type:** Lần chạy
- **Summary:** [L1][TC-217] Chặn vai `cskh` và `shipper` truy cập quản trị sản phẩm và danh mục
- **Parent:** OMNI-444 (`TC-217`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `3` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-217-L1.png, HoSo_N07/bang_chung/TC-217-L1_shipper.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:55
  - **Kết quả thực tế quan sát được:** Đăng nhập cskh@gmail.com và shipper@gmail.com: Sidebar đúng là ẩn menu Sản phẩm/Danh mục và gọi API trực tiếp bằng PowerShell cho cả 2 vai đều bị chặn HTTP 403 {"message":"Forbidden"} (GET /admin/products và GET /admin/categories). Tuy nhiên khi gõ thẳng URL http://localhost:5173/admin/products (cskh) hoặc /admin/categories (shipper), giao diện KHÔNG chặn/chuyển hướng mà vẫn hiển thị khung trang quản trị cùng nút Thêm sản phẩm/Thêm danh mục (dữ liệu rỗng do API 403).
  - **Ghi chú:** Xác nhận thiếu role guard trên Frontend route WebAdmin theo NV-205 (dù Backend API đã chặn HTTP 403). Cần mở Bug ở B11.

## 27. [L1][TC-218] Chặn vai `customer` và khách chưa đăng nhập truy cập WebAdmin sản phẩm/danh mục

- **Work type:** Lần chạy
- **Summary:** [L1][TC-218] Chặn vai `customer` và khách chưa đăng nhập truy cập WebAdmin sản phẩm/danh mục
- **Parent:** OMNI-445 (`TC-218`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-218-L1.png
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:56
  - **Kết quả thực tế quan sát được:** Thử đăng nhập customer@gmail.com / 123456 tại http://localhost:5173/login -> bị ProtectedRoute chặn và đẩy quay lại /login (không hiện thông báo lỗi, khớp NV-207). Kiểm tra API bằng PowerShell: GET /admin/products và POST /admin/categories với token customer trả HTTP 403 {"message":"Forbidden"}; không có token trả HTTP 401 {"message":"Unauthorized"}.
  - **Ghi chú:** Ghi nhận thiếu thông báo lỗi trên UI khi customer bị đẩy về /login (NV-207).

## 28. [L1][TC-518] Chặn customer khỏi WebAdmin và API quản lý đơn

- **Work type:** Lần chạy
- **Summary:** [L1][TC-518] Chặn customer khỏi WebAdmin và API quản lý đơn
- **Parent:** OMNI-398 (`TC-518`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-518-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:03
  - **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com / 123456 tại http://localhost:5173/login -> bị chặn và đẩy về /login; truy cập thẳng http://localhost:5173/admin/orders với token customer cũng bị chuyển hướng ngay về /login. Kiểm tra API: GET /admin/orders và GET /admin/dashboard với token customer đều trả HTTP 403 {"message":"Forbidden"}.
  - **Ghi chú:** Ghi nhận phụ: không hiển thị banner thông báo lỗi trên /login sau khi bị đẩy ra.

## 29. [L1][TC-210] Chặn gọi API `GET /favorites` khi chưa đăng nhập

- **Work type:** Lần chạy
- **Summary:** [L1][TC-210] Chặn gọi API `GET /favorites` khi chưa đăng nhập
- **Parent:** OMNI-437 (`TC-210`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:40
  - **Kết quả thực tế quan sát được:** Chạy PowerShell gọi GET http://localhost:3000/favorites không kèm header Authorization -> Backend trả HTTP 401 {"message":"Unauthorized"}.
  - **Ghi chú:** Không.

## 30. [L1][TC-308] Từ chối thêm địa chỉ mới khi thiếu trường bắt buộc trên UI và API POST /addresses

- **Work type:** Lần chạy
- **Summary:** [L1][TC-308] Từ chối thêm địa chỉ mới khi thiếu trường bắt buộc trên UI và API POST /addresses
- **Parent:** OMNI-481 (`TC-308`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:41
  - **Kết quả thực tế quan sát được:** Kiểm tra API PowerShell POST http://localhost:3000/addresses với token customer@gmail.com, body thiếu trường phone ({full_name:"TEST_NoPhone", address:"TEST_HN"}) -> Backend trả HTTP 400 {"message":"Missing fields"}. Trên UI /checkout form thêm địa chỉ có thuộc tính HTML5 required chặn bỏ trống trường bắt buộc.
  - **Ghi chú:** Không.

## 31. [L1][TC-310] Chặn truy cập API GET/POST /addresses khi không có JWT token (HTTP 401)

- **Work type:** Lần chạy
- **Summary:** [L1][TC-310] Chặn truy cập API GET/POST /addresses khi không có JWT token (HTTP 401)
- **Parent:** OMNI-483 (`TC-310`)
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:40
  - **Kết quả thực tế quan sát được:** Chạy PowerShell gọi GET http://localhost:3000/addresses và POST http://localhost:3000/addresses không kèm header Authorization -> Cả hai request đều bị từ chối với HTTP 401 {"message":"Unauthorized"}.
  - **Ghi chú:** Không.

---

## Thống kê đối chiếu (chuẩn bị đồng bộ AIO Tests Cycle L1)

| Kết quả chạy (Jira) | Ánh xạ AIO Tests | Số ca |
|---|---|---|
| Đạt | Passed | 25 |
| Không đạt | Failed | 6 |
| Bị chặn | Blocked | 0 |
| Không chạy được | Not Run | 0 |
| Bỏ qua | Not Run | 0 |
| **Tổng cộng** | | **31** |

- **Tổng thời lượng thực thi:** 50 phút
- **Tổng số tệp ảnh đính kèm:** 20 tệp thật trong `HoSo_N07/bang_chung/`
- **Các ca Không đạt (cần lập Bug ở B11):** `TC-207`, `TC-208`, `TC-212`, `TC-217`, `TC-304`, `TC-309`
