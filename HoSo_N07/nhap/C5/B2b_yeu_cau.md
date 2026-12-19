---
buoc: B2b
cum: C5
nguoi_viet: Đặng Hải Đăng
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Nguyễn Phan Anh
---

# B2b – Yêu cầu, luật nghiệp vụ, nghi vấn và phiên khám phá – Cụm C5 Vòng đời đơn hàng

Mọi work item dưới đây có Parent là Epic `[C5] Vòng đời đơn hàng`, Assignee là Đặng Hải Đăng, Labels là `c5`. Khi trích quan sát, "P-C5-1 dòng k" là dòng thứ k trong bảng của tệp ghi chép phiên đó, kèm giờ để dễ dò. Đường dẫn mã viết tắt: `orders.js`, `admin.js`, `shipper.js` nằm trong `MobileApp/backend/src/routes/`; các tệp `.jsx` nằm trong `pages/` của WebClient hoặc WebAdmin như ghi kèm.

## 1. Yêu cầu (work type Yêu cầu)

### [YC-501] Customer xem danh sách đơn hàng của mình
Loại YC: Chức năng. Mức tin cậy: Có tài liệu. Ưu tiên kiểm thử: Trung bình.

**Phát biểu.** Customer đã đăng nhập mở `/orders` trên WebClient thì thấy mọi đơn của chính mình, mỗi đơn có mã, ngày đặt, trạng thái và tổng tiền, đơn mới nhất đứng trước.

**Luật nghiệp vụ kèm theo.** API `GET /orders` chỉ trả đơn của người đang đăng nhập và chỉ vai customer được gọi. Danh sách sắp theo ngày tạo giảm dần.

**Cách nhóm biết.** CNPM phần Quản lý đơn hàng của khách. Mã `orders.js:8-75`, chặn vai khác ở `orders.js:13-15`, sắp xếp ở `orders.js:66`. Quan sát P-C5-1 dòng 2 (16:53:33): customer thấy 4 đơn #1 đến #4, cùng ngày 19/12/2026, cùng tổng 330,000₫.

**Điểm còn nghi vấn.** NV-501: thứ tự danh sách đổi sau mỗi lần đơn được cập nhật, và nhãn trạng thái giữa `/orders` và `/profile` không giống nhau.

### [YC-502] Customer xem chi tiết một đơn của mình
Loại YC: Chức năng. Mức tin cậy: Có tài liệu. Ưu tiên kiểm thử: Trung bình.

**Phát biểu.** Customer mở `/orders/:id` của đơn mình thì thấy trạng thái, từng sản phẩm với size, màu, đơn giá, số lượng, phần tạm tính và tổng cộng. Đơn đã hoàn thành có nút "Viết đánh giá" cạnh sản phẩm và không có nút hủy.

**Luật nghiệp vụ kèm theo.** Nút "Viết đánh giá" chỉ hiện khi đơn ở trạng thái completed (`OrderDetail.jsx:167`). Nút hủy chỉ hiện khi đơn pending hoặc paid (`OrderDetail.jsx:229`).

**Cách nhóm biết.** CNPM màn hình Chi tiết đơn hàng. Mã `orders.js:78-145`. Quan sát P-C5-1 dòng 4 (16:55:23) với đơn 1 và dòng 5 (16:56:48) với đơn 3.

**Điểm còn nghi vấn.** NV-502: dòng phí vận chuyển luôn ghi "Miễn phí" dù tổng có cộng phí ship. NV-503: thông tin nhận hàng và phương thức thanh toán là chữ ghi cứng, không lấy từ đơn.

### [YC-503] Khách chưa đăng nhập không xem được đơn, customer không xem được đơn của người khác
Loại YC: Bảo mật và phân quyền. Mức tin cậy: Suy ra từ hành vi. Ưu tiên kiểm thử: Cao.

**Phát biểu.** Khách chưa đăng nhập mở `/orders` hoặc `/orders/:id` thì bị chuyển về `/login`. Customer gõ thẳng đường dẫn chi tiết của một đơn không thuộc mình thì trang không hiện chi tiết đơn đó.

**Luật nghiệp vụ kèm theo.** Mọi API `/orders` đi qua `authMiddleware`. Phần đọc đơn lọc theo `user_id` của người đăng nhập (`orders.js:82-87`).

**Cách nhóm biết.** Quan sát P-C5-1 dòng 1 (16:51:28): cả `/orders` và `/orders/1` chuyển về `/login`. P-C5-1 dòng 6 (16:58:25): customer mở `/orders/5` của vip, trang quay vòng rồi trống.

**Điểm còn nghi vấn.** NV-504: API `GET /orders/5` vẫn trả 200 cho customer, và phần lấy sản phẩm của đơn không lọc theo chủ đơn.

### [YC-504] Customer hủy đơn đang chờ xử lý hoặc đã thanh toán
Loại YC: Chức năng. Mức tin cậy: Suy ra từ hành vi. Ưu tiên kiểm thử: Cao.

**Phát biểu.** Customer bấm "Hủy đơn hàng" ở đơn pending thì hệ thống hỏi xác nhận "Bạn có chắc chắn muốn hủy đơn hàng #1? Thao tác này không thể hoàn tác.". Xác nhận xong, hệ thống báo "Đơn hàng đã được hủy" và đơn hiện "Đã hủy" ở cả `/orders` lẫn `/profile`. Đơn đang giao, đã hoàn thành hoặc đã hủy không có nút hủy.

**Luật nghiệp vụ kèm theo.** LN-501.

**Cách nhóm biết.** Mã `orders.js:243-286`, nút hủy ở `OrderHistory.jsx:110` và `Profile.jsx:323`. Quan sát P-C5-1 dòng 3 (16:53:33) về nút trên danh sách, dòng 7 (17:00:58) khi hủy đơn 1, dòng 8 (17:02:21) ở `/profile`.

**Điểm còn nghi vấn.** Seed không có đơn paid nên chưa thử hủy đơn paid. NV-501 về thứ tự và nhãn. NV-506: đơn 3 bị admin đưa từ completed về pending thì lại có nút hủy dù đã thanh toán (P-C5-2 dòng 23, 29).

### [YC-505] API hủy đơn chặn người không phải chủ đơn
Loại YC: Bảo mật và phân quyền. Mức tin cậy: Phỏng đoán. Ưu tiên kiểm thử: Trung bình.

**Phát biểu.** Customer gọi API hủy một đơn không phải của mình thì bị từ chối với mã 403 và thông báo "Không phải đơn hàng của bạn". Gọi với trạng thái khác cancelled thì bị từ chối 400 "Chỉ được hủy đơn". Gọi không kèm token thì bị 401.

**Luật nghiệp vụ kèm theo.** LN-501.

**Cách nhóm biết.** Chỉ đọc từ mã: `orders.js:243-266` (dòng 248, 262, 266), `middlewares/auth.js:10-11`. Hai phiên chưa gọi API này với đơn của người khác.

**Điểm còn nghi vấn.** Chưa có quan sát. Xem câu hỏi cần chốt số 2.

### [YC-506] Admin, CSKH, thủ kho xem toàn bộ đơn và tìm đơn
Loại YC: Chức năng. Mức tin cậy: Có tài liệu. Ưu tiên kiểm thử: Trung bình.

**Phát biểu.** Admin, CSKH hoặc thủ kho mở `/admin/orders` trên WebAdmin thì thấy đơn của mọi khách. Ô tìm kiếm lọc theo mã đơn hoặc tên khách, không phân biệt chữ hoa chữ thường.

**Luật nghiệp vụ kèm theo.** API `GET /admin/orders` chỉ nhận ba vai admin, cskh, thukho (`admin.js:512`). Bộ lọc tìm kiếm ở `Orders.jsx:47-50`.

**Cách nhóm biết.** CNPM phần Quản lý đơn hàng của WebAdmin. Quan sát P-C5-1 dòng 11 (17:09:23): tìm "3" ra đơn #3, tìm "Customer" hay "customer" đều ra 4 đơn.

**Điểm còn nghi vấn.** Chưa thử tìm theo email khách.

### [YC-507] Nhân viên đổi trạng thái đơn trên giao diện quản trị theo luồng cho phép
Loại YC: Chức năng. Mức tin cậy: Suy ra từ hành vi. Ưu tiên kiểm thử: Cao.

**Phát biểu.** Trong chi tiết đơn ở `/admin/orders`, đơn chờ xử lý có hai nút "Xác nhận & Giao hàng" và "Hủy đơn". Đơn đang giao có "Giao hàng thành công" và "Hủy đơn". Đơn đã hoàn thành chỉ còn tiêu đề "Cập nhật trạng thái", không có nút nào. Bấm nút thì hệ thống báo "Cập nhật trạng thái thành công!" và trạng thái mới hiện ngay.

**Luật nghiệp vụ kèm theo.** LN-502.

**Cách nhóm biết.** CNPM phần Quản lý đơn hàng. Mã `Orders.jsx:206-213`. Quan sát P-C5-1 dòng 12 (17:11:18) với đơn 3 completed, P-C5-2 dòng 12 (17:46:42) khi hủy đơn 2 đang giao, P-C5-2 dòng 27 (17:52:54) với đơn 3 pending.

**Điểm còn nghi vấn.** Chi tiết đơn không cho biết đơn đã gắn shipper nào (P-C5-2 dòng 27).

### [YC-508] Trạng thái đơn chỉ được đi tiếp, không được lùi
Loại YC: Luật nghiệp vụ. Mức tin cậy: Phỏng đoán. Ưu tiên kiểm thử: Cao.

**Phát biểu.** Khi nhân viên đổi trạng thái đơn, hệ thống chỉ chấp nhận các bước pending sang shipped hoặc cancelled, và shipped sang completed hoặc cancelled. Đơn đã completed hoặc cancelled không được đưa về trạng thái trước.

**Luật nghiệp vụ kèm theo.** LN-502. Luật này rút từ luồng nút trên giao diện, CNPM không ghi ràng buộc ở backend.

**Cách nhóm biết.** Mã giao diện `Orders.jsx:206-213`. Mã backend `admin.js:645-658` nhận mọi trạng thái trong bốn giá trị mà không xét trạng thái cũ (giả thuyết H-09). Quan sát P-C5-2 dòng 10 (17:45:56): admin gọi API đưa đơn 3 từ completed về pending và được chấp nhận.

**Điểm còn nghi vấn.** NV-506.

### [YC-509] Chỉ admin, CSKH, thủ kho được vào quản lý đơn; customer bị chặn khỏi WebAdmin
Loại YC: Bảo mật và phân quyền. Mức tin cậy: Suy ra từ hành vi. Ưu tiên kiểm thử: Cao.

**Phát biểu.** Menu "Đơn hàng" chỉ hiện với admin, CSKH và thủ kho. Shipper không thấy mục này. API quản lý đơn từ chối vai khác. Customer đăng nhập WebAdmin thì không vào được trang nào và vẫn ở `/login`.

**Luật nghiệp vụ kèm theo.** WebAdmin chỉ cho bốn vai admin, cskh, shipper, thukho (`WebAdmin/src/App.jsx:23-26`). API `/admin/orders` dùng `authMiddleware(["admin", "cskh", "thukho"])` (`admin.js:512`, `admin.js:645`).

**Cách nhóm biết.** Quan sát P-C5-1 dòng 13 (17:13:53): menu của cskh, thukho, shipper. P-C5-1 dòng 14 (17:17:28): shipper gõ `/admin/orders` thấy bảng trống. P-C5-1 dòng 9 (17:04:43): customer đăng nhập WebAdmin bị xóa form và ở lại `/login`.

**Điểm còn nghi vấn.** NV-505: customer bị chặn mà không có thông báo. NV-507: shipper gõ thẳng đường dẫn vẫn mở được khung trang.

### [YC-510] Shipper xem đơn chờ nhận và đơn mình đang giao
Loại YC: Chức năng. Mức tin cậy: Có tài liệu. Ưu tiên kiểm thử: Trung bình.

**Phát biểu.** Shipper mở `/admin/shipper` thì tab "Đơn hàng chờ nhận" liệt kê đơn pending chưa có shipper, tab "Đang đi giao" liệt kê đơn shipped của chính mình. Mỗi đơn hiện tên, số điện thoại, địa chỉ người nhận, tổng tiền và hình thức thanh toán. Đơn đã hủy hay đã hoàn thành không hiện ở tab nào.

**Luật nghiệp vụ kèm theo.** `GET /shipper/orders/pending` lấy đơn pending chưa có shipper (`shipper.js:13`). `GET /shipper/orders/my-deliveries` lấy đơn shipped của người gọi (`shipper.js:45`).

**Cách nhóm biết.** CNPM phần Cổng Giao vận. Quan sát P-C5-2 dòng 1 (17:43:30): tab chờ nhận có đơn 1 và 5, không có đơn 4. Dòng 2 (17:43:39): tab đang giao chỉ có đơn 2. Dòng 5 (17:44:34): shipper2 không còn thấy đơn 1 sau khi shipper nhận.

**Điểm còn nghi vấn.** NV-508: đơn trả bằng banking vẫn ghi "Thu hộ COD". Dòng "đơn khả dụng" ở góc trên đổi theo tab đang mở, chưa rõ nó đếm gì (P-C5-2 dòng 2).

### [YC-511] Shipper nhận đơn chờ giao, mỗi đơn chỉ một shipper
Loại YC: Chức năng. Mức tin cậy: Có tài liệu. Ưu tiên kiểm thử: Cao.

**Phát biểu.** Shipper bấm "Nhận giao đơn này" thì hệ thống gán đơn cho shipper đó, chuyển đơn sang đang giao và báo "Bạn đã nhận giao đơn hàng thành công! Hãy chuẩn bị đi giao.". Đơn rời danh sách chờ của mọi shipper. Ai nhận một đơn đã có shipper thì bị từ chối với mã 400 và thông báo "Đơn hàng này đã có shipper khác nhận giao từ trước".

**Luật nghiệp vụ kèm theo.** LN-503.

**Cách nhóm biết.** CNPM phần Cổng Giao vận và bảng kiểm thử API. Mã `shipper.js:77-117`, lỗi 400 ở `shipper.js:93`. Quan sát P-C5-2 dòng 3 (17:43:52), dòng 4 (17:44:18) admin thấy đơn 1 "Đang giao", dòng 6 (17:44:40) hai shipper cùng nhận đơn 5, dòng 21 (17:49:47) admin nhận đơn 3 đã gắn shipper bị 400. Ảnh `P-C5-2_01.png`.

**Điểm còn nghi vấn.** NV-509 về hai shipper nhận cùng lúc (giả thuyết H-07).

### [YC-512] Shipper chỉ nhận được đơn đang chờ xử lý
Loại YC: Luật nghiệp vụ. Mức tin cậy: Phỏng đoán. Ưu tiên kiểm thử: Cao.

**Phát biểu.** Shipper gọi nhận một đơn đã hủy hoặc đã hoàn thành thì bị từ chối. Gọi nhận một đơn không tồn tại thì nhận mã lỗi HTTP chuẩn 404.

**Luật nghiệp vụ kèm theo.** LN-503. Luật về trạng thái rút từ cách giao diện chỉ liệt kê đơn pending; CNPM không ghi ràng buộc ở API.

**Cách nhóm biết.** Mã `shipper.js:77-100` không kiểm trạng thái, trả 442 ở `shipper.js:89` (giả thuyết H-05, H-08). Quan sát P-C5-2 dòng 15 (17:47:36): nhận đơn 9999 trả 442 "Đơn hàng không tồn tại". Dòng 16 (17:47:41): nhận đơn 4 đã hủy thành công, đơn thành shipped.

**Điểm còn nghi vấn.** NV-510 và NV-511.

### [YC-513] Shipper hoàn tất đơn mình đang giao
Loại YC: Chức năng. Mức tin cậy: Có tài liệu. Ưu tiên kiểm thử: Cao.

**Phát biểu.** Shipper bấm "Đã giao thành công" ở đơn đang giao của mình thì hệ thống báo "Tuyệt vời! Đã cập nhật giao hàng thành công.". Đơn và thanh toán chuyển sang completed, đơn rời tab đang giao. Admin thấy đơn "Hoàn thành" và customer cũng thấy "Hoàn thành".

**Luật nghiệp vụ kèm theo.** LN-504.

**Cách nhóm biết.** CNPM phần Cổng Giao vận. Mã `shipper.js:123-169`. Quan sát P-C5-2 dòng 7 (17:45:18) và dòng 8 (17:45:36) với đơn 1.

**Điểm còn nghi vấn.** Không có.

### [YC-514] Shipper chỉ hoàn tất được đơn đang giao
Loại YC: Luật nghiệp vụ. Mức tin cậy: Phỏng đoán. Ưu tiên kiểm thử: Cao.

**Phát biểu.** Hệ thống chỉ cho hoàn tất đơn đang ở trạng thái shipped. Đơn đang chờ xử lý hoặc đã hủy thì bị từ chối, kể cả khi shipper bấm từ một trang chưa tải lại.

**Luật nghiệp vụ kèm theo.** LN-504. Luật rút từ CNPM ("hoàn tất đơn đang giao") và cách giao diện chỉ hiện nút ở tab đang giao; CNPM không ghi ràng buộc ở API.

**Cách nhóm biết.** Mã `shipper.js:123-138` không kiểm trạng thái (giả thuyết H-06). Quan sát P-C5-2 dòng 14 (trước 17:47:15): đơn 2 đã bị admin hủy vẫn được shipper hoàn tất từ trang cũ, ảnh `P-C5-2_03.png`. Dòng 32 (17:55:37): shipper gọi API hoàn tất đơn 3 đang pending, đơn nhảy thẳng sang completed.

**Điểm còn nghi vấn.** NV-512 và NV-513.

### [YC-515] Chỉ shipper và admin dùng được cổng shipper; shipper không xử lý được đơn của người khác
Loại YC: Bảo mật và phân quyền. Mức tin cậy: Suy ra từ hành vi. Ưu tiên kiểm thử: Cao.

**Phát biểu.** API `/shipper/*` chỉ nhận vai shipper và admin; vai khác như CSKH bị từ chối 403. Shipper gọi hoàn tất một đơn do shipper khác nhận thì bị từ chối 403 với thông báo "Bạn không có quyền xử lý đơn hàng này". Menu "Shipper Portal" chỉ hiện với shipper và admin.

**Luật nghiệp vụ kèm theo.** `shipperAuth = authMiddleware(["shipper", "admin"])` ở `shipper.js:7`. Kiểm người nhận đơn ở `shipper.js:139`.

**Cách nhóm biết.** Quan sát P-C5-2 dòng 9 (17:45:49): shipper2 hoàn tất đơn 2 bị 403. Dòng 18 (17:48:22) và 19 (17:48:41): cskh gõ `/admin/shipper`, console ghi 403, ảnh `P-C5-2_04.png`. Dòng 20 (17:49:24): admin thấy menu "Shipper Portal". Dòng 22 (17:50:08): admin hoàn tất được đơn 5 của shipper2. P-C5-1 dòng 13: menu của shipper.

**Điểm còn nghi vấn.** NV-507: CSKH vẫn mở được khung trang với hai thông báo trái nhau. NV-514: admin hoàn tất hộ đơn của shipper khác.

### [YC-516] Nhân viên xem dashboard tổng quan
Loại YC: Chức năng. Mức tin cậy: Có tài liệu. Ưu tiên kiểm thử: Trung bình.

**Phát biểu.** Nhân viên mở `/admin` thì thấy các ô doanh thu, tổng số đơn, số đơn chờ xử lý, số đơn thành công và biểu đồ doanh thu 7 ngày. Ô chờ xử lý bằng số đơn pending hiện có.

**Luật nghiệp vụ kèm theo.** Ô "Doanh thu" hiển thị `totalRevenue`, là tổng tiền các đơn completed (`Dashboard.jsx:71-72`, `admin.js:35`). Số đơn chờ xử lý lấy từ `pendingOrders` (`admin.js:31`, `admin.js:70`).

**Cách nhóm biết.** CNPM phần Dashboard tổng quan. Mã `admin.js:9-73`. Quan sát P-C5-1 dòng 10 (17:06:38): doanh thu 330,000₫, chờ xử lý 0, thành công 1 khi đơn 5 đang pending. P-C5-2 dòng 17 (17:48:05) và dòng 26 (17:52:24): chờ xử lý vẫn 0 khi đơn 3 pending, doanh thu 960,000₫, ảnh `P-C5-2_08.png`.

**Điểm còn nghi vấn.** NV-515: ô chờ xử lý luôn 0. NV-516: ô doanh thu không phải doanh thu hôm nay, và trang tải lâu.

### [YC-517] Dashboard chỉ mở cho nhân viên WebAdmin
Loại YC: Bảo mật và phân quyền. Mức tin cậy: Suy ra từ hành vi. Ưu tiên kiểm thử: Trung bình.

**Phát biểu.** Admin, CSKH, thủ kho và shipper vào được `/admin` và thấy cùng bộ số liệu. Customer không vào được WebAdmin nên không thấy dashboard.

**Luật nghiệp vụ kèm theo.** API `GET /admin/dashboard` nhận các vai admin, seller, thukho, cskh, shipper (`admin.js:9`). WebAdmin chặn vai ngoài bốn vai nhân viên (`WebAdmin/src/App.jsx:23-26`).

**Cách nhóm biết.** Quan sát P-C5-1 dòng 16 (17:22:31): cskh, thukho, shipper đều thấy "Doanh thu 330,000₫". P-C5-2 dòng 31 (17:54:59): shipper2 thấy doanh thu 960,000₫. P-C5-1 dòng 9: customer bị chặn khỏi WebAdmin.

**Điểm còn nghi vấn.** NV-517: chưa rõ CSKH, thủ kho và shipper có được xem doanh thu hay không.

### [YC-518] API chính của vòng đời đơn hàng phản hồi trong 2000 ms trên môi trường local
Loại YC: Phi chức năng. Mức tin cậy: Suy ra từ hành vi. Ưu tiên kiểm thử: Trung bình.

**Phát biểu.** Trên môi trường local (backend ở `http://localhost:3000`, dữ liệu `seed_qa.sql`), mỗi API đọc chính của cụm trả phản hồi trong tối đa 2000 ms. Năm API được đo là `GET /orders` và `GET /orders/1` với customer, `GET /admin/orders` và `GET /admin/dashboard` với admin, `GET /shipper/orders/pending` với shipper. Mỗi API gọi một lần làm nóng, sau đó đo 5 lần liên tiếp. Yêu cầu đạt khi cả 5 lần đo của mọi API đều không quá 2000 ms.

**Căn cứ ngưỡng.** CNPM mục 2.2 nêu tiêu chí Hiệu năng là "Tốc độ phản hồi" nhưng không ghi con số. Ngưỡng 2000 ms do nhóm thống nhất bổ sung để đáp ứng cổng D9 mục 2, không phải con số của tài liệu dự án.

**Cách đo.** Cách 1 dùng PowerShell. Lấy token bằng lệnh `$t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType 'application/json' -Body '{"email":"dang@gmail.com","password":"123456"}').token`, rồi đo bằng `(Measure-Command { Invoke-RestMethod -Uri http://localhost:3000/admin/dashboard -Headers @{Authorization="Bearer $t"} }).TotalMilliseconds`. Đổi email sang `customer@gmail.com` hoặc `shipper@gmail.com` và đổi đường dẫn cho các API còn lại. Cách 2 dùng Chrome DevTools: mở tab Network, bật "Disable cache", tải trang `/orders` của WebClient hoặc `/admin`, `/admin/orders`, `/admin/shipper` của WebAdmin, rồi đọc cột Time của yêu cầu API tương ứng.

**Cách nhóm biết.** CNPM mục 2.2. Mã `orders.js:8`, `orders.js:78`, `admin.js:9`, `admin.js:512`, `shipper.js:13`. Quan sát P-C5-2 dòng 26 (17:52:24): admin mở `/admin` phải chờ hơn 6 giây ở "Đang tải dữ liệu...", ảnh `P-C5-2_08.png`. Đây là thời gian tải trang quan sát một lần, chưa phải số đo API.

**Điểm còn nghi vấn.** NV-516: trang dashboard tải lâu.

## 2. Luật nghiệp vụ (work type Luật nghiệp vụ)

### [LN-501] Khách chỉ hủy được đơn của mình khi đơn chờ xử lý hoặc đã thanh toán
Số lần thử lại: 1.

**Luật.** Customer chỉ hủy được đơn của chính mình, và chỉ khi đơn ở trạng thái pending hoặc paid. Nút hủy chỉ hiện ở hai trạng thái này. Hủy xong, đơn chuyển sang cancelled. Nguồn: `orders.js:243-286`, `OrderHistory.jsx:110`, `OrderDetail.jsx:229`.

**Phép thử đã làm.** Xem nút trên danh sách bốn đơn của customer, chỉ đơn 1 pending có nút hủy (P-C5-1 dòng 3). Mở đơn 3 completed, không có nút hủy (dòng 5). Hủy đơn 1 một lần và thấy đơn thành "Đã hủy" (dòng 7, 8). Chưa thử đơn paid và chưa thử hủy đơn của người khác.

**YC liên quan.** YC-504, YC-505.

### [LN-502] Luồng trạng thái đơn trên giao diện quản trị
Số lần thử lại: 1.

**Luật.** Giao diện quản trị chỉ cho đổi pending sang shipped hoặc cancelled, và shipped sang completed hoặc cancelled. Đơn completed hoặc cancelled không còn nút. Khi hủy, thanh toán cũng chuyển sang cancelled (`admin.js:655-658`). Backend thì nhận mọi trạng thái trong bốn giá trị mà không xét trạng thái cũ (`admin.js:645-658`).

**Phép thử đã làm.** Xem nút ở đơn completed (P-C5-1 dòng 12), hủy đơn shipped trên giao diện (P-C5-2 dòng 12), xem nút ở đơn pending (P-C5-2 dòng 27). Gọi API đưa đơn completed về pending một lần (P-C5-2 dòng 10).

**YC liên quan.** YC-507, YC-508.

### [LN-503] Mỗi đơn chỉ một shipper nhận
Số lần thử lại: 2.

**Luật.** Nhận đơn sẽ gán `shipper_id` và chuyển đơn sang shipped. Đơn đã có shipper thì bị từ chối 400. Mã không kiểm trạng thái đơn trước khi nhận (`shipper.js:77-117`).

**Phép thử đã làm.** Lần 1: hai shipper cùng bấm nhận đơn 5 cách nhau dưới một giây, chỉ shipper2 được gán (P-C5-2 dòng 6). Lần 2: admin gọi API nhận đơn 3 đã có shipper, bị 400 (dòng 21). Riêng tình huống đồng thời mới thử một lần.

**YC liên quan.** YC-511, YC-512.

### [LN-504] Ai được hoàn tất đơn và kết quả khi hoàn tất
Số lần thử lại: 1.

**Luật.** Chỉ shipper đã nhận đơn hoặc admin được hoàn tất. Người khác bị 403. Hoàn tất xong, đơn và thanh toán chuyển sang completed. Mã không kiểm trạng thái đơn trước khi hoàn tất (`shipper.js:123-169`).

**Phép thử đã làm.** Shipper hoàn tất đơn 1 của mình (P-C5-2 dòng 7). Shipper2 hoàn tất đơn 2 của shipper khác bị 403 (dòng 9). Admin hoàn tất đơn 5 của shipper2 thành công (dòng 22). Mỗi tình huống thử một lần.

**YC liên quan.** YC-513, YC-514, YC-515.

## 3. Nghi vấn (work type Nghi vấn)

### [NV-501] Thứ tự và nhãn trạng thái của danh sách đơn không ổn định
**Điểm chưa rõ.** Ở P-C5-1 `/orders` xếp #1, #2, #3, #4 nhưng `/profile` xếp #2, #3, #4, #1 (dòng 2, 8). Sau mỗi lần đơn được cập nhật, đơn đó lại bị đẩy xuống cuối hoặc lên đầu (P-C5-2 dòng 8, 23, 33). Cùng một đơn pending, `/orders` ghi "Đang xử lý" còn `/profile` ghi "Chờ xử lý" (P-C5-2 dòng 29).

**Vì sao.** API sắp theo ngày tạo (`orders.js:66`), mà năm đơn seed có cùng ngày tạo nên thứ tự giữa chúng không xác định. Nhãn lấy từ hai bảng khác nhau (`OrderHistory.jsx:58` và `Profile.jsx:507`).

**Cách xử lý.** Khi viết ca kiểm thử thứ tự, dùng đơn có ngày tạo khác nhau. Hỏi nhóm có coi lệch nhãn là lỗi giao diện ở B11 không.

**Ảnh hưởng.** Khách khó tìm đơn mới, và đọc cùng một đơn với hai nhãn khác nhau.

**YC liên quan.** YC-501, YC-504.

### [NV-502] Phí vận chuyển hiển thị "Miễn phí" nhưng tổng vẫn có phí ship
**Điểm chưa rõ.** Đơn 1 có một sản phẩm 300,000₫, phần tạm tính và tổng cộng đều 330,000₫, dòng phí vận chuyển ghi "Miễn phí" (P-C5-1 dòng 4).

**Vì sao.** Trang gán cả tạm tính lẫn tổng cộng bằng `total_price`, còn chữ "Miễn phí" là chữ ghi cứng (`OrderDetail.jsx:188-200`). Đơn dưới 500.000₫ có phí ship 30.000₫ nên 30,000₫ chênh lệch có thể là phí ship.

**Cách xử lý.** Phối hợp cụm C3 (phí ship) để đối chiếu đơn lưu với trang thanh toán. Viết ca kiểm thử so tạm tính với tổng giá sản phẩm.

**Ảnh hưởng.** Khách đọc sai cấu thành số tiền phải trả.

**YC liên quan.** YC-502.

### [NV-503] Thông tin nhận hàng và phương thức thanh toán ở chi tiết đơn là chữ ghi cứng
**Điểm chưa rõ.** Mọi đơn đều ghi người nhận "Minh Tú (Demo)", địa chỉ "Số 1 Đại Cồ Việt, Hai Bà Trưng, Hà Nội", số "090 123 4567" và "Thanh toán khi nhận hàng (COD)". Seed ghi đơn 4 giao tới 12 Nguyễn Trãi và trả bằng banking (P-C5-2 dòng 24, ảnh `P-C5-2_06.png`).

**Vì sao.** Các dòng này viết thẳng trong `OrderDetail.jsx:214-226`, không đọc từ đơn.

**Cách xử lý.** Ghi nhận để viết ca kiểm thử so chi tiết đơn với dữ liệu đặt hàng. Mức lỗi chốt ở B11.

**Ảnh hưởng.** Khách thấy sai địa chỉ và cách thanh toán của chính đơn mình.

**YC liên quan.** YC-502.

### [NV-504] API chi tiết đơn trả 200 khi customer mở đơn của người khác
**Điểm chưa rõ.** Customer mở `/orders/5` của vip, tab Network ghi `GET /orders/5` trả 200 (P-C5-1 dòng 6). Chưa đọc được phần phản hồi nên chưa biết có lộ sản phẩm của đơn 5 không. Ảnh `P-C5-1_01.png` đã ghi tên nhưng chưa có trong thư mục bằng chứng.

**Vì sao.** Phần đọc đơn lọc theo chủ đơn (`orders.js:82-87`) nhưng phần lấy sản phẩm chỉ lọc theo mã đơn (`orders.js:89-103`) và mã không dừng khi không tìm thấy đơn.

**Cách xử lý.** Ở B6 viết ca gọi API trực tiếp và ghi lại phần phản hồi. Chưa kết luận lỗi khi chưa có bằng chứng.

**Ảnh hưởng.** Có thể lộ dữ liệu đơn của khách khác.

**YC liên quan.** YC-503.

### [NV-505] Customer bị chặn khỏi WebAdmin mà không có thông báo
**Điểm chưa rõ.** Customer đăng nhập WebAdmin, API đăng nhập trả 200, rồi form bị xóa trắng và vẫn ở `/login`, không có lời nào giải thích (P-C5-1 dòng 9).

**Vì sao.** `WebAdmin/src/App.jsx:23-26` chuyển về `/login` khi vai không nằm trong danh sách cho phép mà không hiện thông báo. Cụm C2 cũng ghi nhận điều này ở NV-207.

**Cách xử lý.** Phối hợp cụm C1 (chặn customer vào WebAdmin) để chỉ báo một lỗi chung ở B11.

**Ảnh hưởng.** Người dùng tưởng nhập sai mật khẩu.

**YC liên quan.** YC-509.

### [NV-506] Backend cho đưa đơn đã hoàn thành về chờ xử lý (H-09)
**Điểm chưa rõ.** Admin gọi API đổi đơn 3 từ completed về pending và được chấp nhận. Đơn vẫn gắn shipper cũ và thanh toán vẫn completed (P-C5-2 dòng 10). Sau đó không shipper nào thấy đơn 3 (dòng 11), admin không thấy đơn đang gắn shipper (dòng 27), còn customer lại thấy nút hủy ở đơn đã thanh toán (dòng 23, 29).

**Vì sao.** `admin.js:645-658` chỉ kiểm giá trị trạng thái mới có nằm trong danh sách hay không, không xét trạng thái cũ. Giao diện thì không có nút cho bước này (`Orders.jsx:206-213`).

**Cách xử lý.** Cần nhóm chốt kỳ vọng của YC-508 trước khi báo lỗi, vì YC đang ở mức Phỏng đoán. Viết ca kiểm thử chuyển trạng thái ở B6.

**Ảnh hưởng.** Đơn rơi khỏi luồng giao hàng, dữ liệu thanh toán và trạng thái mâu thuẫn.

**YC liên quan.** YC-507, YC-508, YC-504.

### [NV-507] Gõ thẳng đường dẫn vẫn mở được trang mà menu đã ẩn
**Điểm chưa rõ.** Shipper gõ `/admin/orders` thì thấy trang "Quản lý đơn hàng" với bảng "Không tìm thấy đơn hàng nào" (P-C5-1 dòng 14). CSKH gõ `/admin/shipper` thì thấy "Không thể tải danh sách đơn hàng. Vui lòng thử lại." và ngay bên dưới lại ghi "Không có đơn hàng nào chờ giao. Tất cả đơn hàng hiện đã được các shipper khác đảm nhận." (P-C5-2 dòng 18, 19, ảnh `P-C5-2_04.png`).

**Vì sao.** WebAdmin chỉ kiểm vai chung cho mọi trang (`WebAdmin/src/App.jsx:23-26`). Trang shipper vẫn dựng phần danh sách trống khi đã có lỗi (`ShipperPortal.jsx:33-34`, `ShipperPortal.jsx:148`). Backend vẫn chặn đúng bằng 403.

**Cách xử lý.** Cụm C2 có NV-205 cùng loại. Thống nhất với Test Lead có báo lỗi giao diện hay không ở B11.

**Ảnh hưởng.** Nhân viên đọc được thông báo sai về tình trạng đơn.

**YC liên quan.** YC-509, YC-515.

### [NV-508] Đơn chuyển khoản vẫn ghi "Thu hộ COD" ở cổng shipper
**Điểm chưa rõ.** Đơn 4 trả bằng banking, cổng shipper hiện "BANKING" nhưng nhãn bên cạnh ghi "Thu hộ COD" và vẫn ghi tổng tiền cần thu (P-C5-2 dòng 25, ảnh `P-C5-2_07.png`).

**Vì sao.** Nhãn chỉ dựa vào trạng thái thanh toán: khác completed là ghi "Thu hộ COD" (`ShipperPortal.jsx:232`). Đơn 4 có thanh toán cancelled.

**Cách xử lý.** Ghi nhận cùng NV-510, vì đơn 4 chỉ quay lại tay shipper do lỗi nhận đơn đã hủy.

**Ảnh hưởng.** Shipper có thể thu tiền sai.

**YC liên quan.** YC-510.

### [NV-509] Hai shipper nhận cùng một đơn gần như đồng thời (H-07)
**Điểm chưa rõ.** Hai shipper bấm nhận đơn 5 cách nhau dưới một giây. Chỉ shipper2 được gán, shipper nhận thông báo lỗi nhưng đơn 5 và nút nhận vẫn nằm trên trang của shipper (P-C5-2 dòng 6).

**Vì sao.** Mã đọc `shipper_id` rồi mới cập nhật, hai bước tách rời (`shipper.js:84-100`), nên về lý thuyết hai yêu cầu cùng lúc có thể cùng qua. Lần thử duy nhất chưa cho thấy điều đó.

**Cách xử lý.** Thử lặp nhiều lần bằng hai yêu cầu API gần đồng thời ở B6 hoặc B12 trước khi kết luận.

**Ảnh hưởng.** Nếu xảy ra, một đơn có thể bị hai shipper cùng đi giao.

**YC liên quan.** YC-511.

### [NV-510] Shipper nhận được đơn đã hủy (H-05)
**Điểm chưa rõ.** Shipper gọi API nhận đơn 4 đã hủy và thành công. Đơn 4 thành shipped, thanh toán vẫn cancelled (P-C5-2 dòng 16). Customer sau đó thấy đơn 4 "Đang giao" (dòng 23, ảnh `P-C5-2_05.png`), shipper thấy đơn 4 trong tab đang giao (dòng 25).

**Vì sao.** `shipper.js:77-100` chỉ kiểm đơn có tồn tại và đã có shipper chưa, không kiểm trạng thái.

**Cách xử lý.** Cần nhóm chốt kỳ vọng của YC-512 trước khi báo lỗi. Viết ca kiểm thử nhận đơn ở từng trạng thái.

**Ảnh hưởng.** Đơn khách đã hủy có thể bị đem đi giao.

**YC liên quan.** YC-512.

### [NV-511] Đơn không tồn tại trả mã 442 (H-08)
**Điểm chưa rõ.** Gọi nhận đơn 9999 trả mã 442 kèm "Đơn hàng không tồn tại" (P-C5-2 dòng 15).

**Vì sao.** `shipper.js:89` và `shipper.js:135` viết 442. Đây không phải mã HTTP chuẩn; trường hợp này thường trả 404.

**Cách xử lý.** Hỏi nhóm có coi đây là lỗi mức Thấp ở B11 không. Ca kiểm thử ghi rõ mã mong đợi khi đã chốt.

**Ảnh hưởng.** Ứng dụng gọi API khó xử lý lỗi đúng cách.

**YC liên quan.** YC-512.

### [NV-512] Shipper hoàn tất được đơn admin đã hủy
**Điểm chưa rõ.** Admin hủy đơn 2 đang giao. Trang shipper đã tải lại thì không còn đơn 2, nhưng trang cũ chưa tải lại vẫn bấm "Đã giao thành công" được, và đơn 2 thành completed (P-C5-2 dòng 12, 13, 14, ảnh `P-C5-2_02.png`, `P-C5-2_03.png`). Sau đó doanh thu và số đơn thành công trên dashboard tính cả đơn 2 (dòng 26), và customer viết đánh giá được cho đơn 2 (dòng 28).

**Vì sao.** `shipper.js:123-138` không kiểm trạng thái trước khi hoàn tất.

**Cách xử lý.** Cần nhóm chốt kỳ vọng của YC-514. Ghi chép P-C5-2 coi đây là lỗi; chỉ báo lỗi ở B11 sau khi YC có mức tin cậy phù hợp và có ca chạy thật.

**Ảnh hưởng.** Đơn đã hủy được tính doanh thu và được đánh giá, ảnh hưởng cả cụm C7.

**YC liên quan.** YC-514, YC-516.

### [NV-513] Shipper hoàn tất được đơn đang chờ xử lý (H-06)
**Điểm chưa rõ.** Shipper gọi API hoàn tất đơn 3 đang pending (vẫn gắn shipper này) và thành công, đơn nhảy thẳng sang completed không qua shipped (P-C5-2 dòng 32).

**Vì sao.** Cùng nguyên nhân với NV-512 (`shipper.js:123-138`).

**Cách xử lý.** Gộp vào ca kiểm thử chuyển trạng thái cùng NV-512.

**Ảnh hưởng.** Đơn có thể được ghi là đã giao khi chưa từng giao.

**YC liên quan.** YC-514.

### [NV-514] Admin hoàn tất hộ đơn của shipper khác
**Điểm chưa rõ.** Admin gọi API hoàn tất đơn 5 do shipper2 nhận và thành công (P-C5-2 dòng 22). Shipper2 đăng nhập lại thì không thấy đơn 5 ở đâu và không được báo (dòng 30).

**Vì sao.** Mã cho phép admin hoàn tất mọi đơn (`shipper.js:7`, `shipper.js:139`). Tài liệu chưa nói đây là quyền cố ý.

**Cách xử lý.** Hỏi nhóm đây là quyền thiết kế hay lỗ hổng phân quyền.

**Ảnh hưởng.** Shipper mất dấu đơn mình đã nhận.

**YC liên quan.** YC-515.

### [NV-515] Ô "Đơn hàng chờ xử lý" trên dashboard luôn ghi 0
**Điểm chưa rõ.** Ô này ghi 0 khi đơn 5 pending (P-C5-1 dòng 10) và khi đơn 3 pending (P-C5-2 dòng 17, 26, 31). Đã thấy bốn lần trong hai phiên.

**Vì sao.** Truy vấn chỉ lấy số đếm, không lấy danh sách (`admin.js:31`), nhưng mã lại đọc độ dài danh sách (`admin.js:70`), nên luôn ra 0.

**Cách xử lý.** Viết ca kiểm thử so ô chờ xử lý với số đơn pending trong seed.

**Ảnh hưởng.** Nhân viên không biết có đơn cần xử lý.

**YC liên quan.** YC-516.

### [NV-516] Ô "Doanh thu" là tổng mọi ngày, và dashboard tải lâu
**Điểm chưa rõ.** Ô chỉ ghi "Doanh thu", không ghi "hôm nay" (P-C5-1 dòng 10), và số trên ô bằng tổng các đơn completed (330,000₫ ở P-C5-1, 960,000₫ ở P-C5-2 dòng 26). Hiến chương dự đoán có ô doanh thu hôm nay. Lần mở lúc 17:52:24 phải chờ hơn 6 giây ở "Đang tải dữ liệu..." (P-C5-2 dòng 26). Trục biểu đồ chỉ ghi Thứ 2, 3, 4, 5, 7.

**Vì sao.** Backend tính cả `todayRevenue` và `totalRevenue` (`admin.js:34-35`) nhưng giao diện chỉ hiện `totalRevenue` (`Dashboard.jsx:71-72`). Chưa có căn cứ nào về thời gian tải chấp nhận được.

**Cách xử lý.** Đối chiếu lại CNPM phần Dashboard xem ô doanh thu phải là ngày hay tổng. Thời gian tải đưa vào câu hỏi cần chốt số 1.

**Ảnh hưởng.** Nhân viên hiểu sai con số doanh thu.

**YC liên quan.** YC-516.

### [NV-517] CSKH, thủ kho và shipper xem được doanh thu
**Điểm chưa rõ.** Ba vai này đều thấy ô doanh thu như admin (P-C5-1 dòng 16, P-C5-2 dòng 31).

**Vì sao.** API dashboard mở cho cả năm vai (`admin.js:9`). Tài liệu chưa nói vai nào được xem số liệu tài chính.

**Cách xử lý.** Hỏi nhóm và đối chiếu README mục phân quyền RBAC.

**Ảnh hưởng.** Có thể lộ số liệu kinh doanh cho vai không cần.

**YC liên quan.** YC-517.

## 4. Phiên khám phá (work type Phiên khám phá)

### [P-C5-1] Khách và nhân viên xử lý đơn
Ngày: 19/12/2026. Thời lượng phút: 35.

**Hiến chương.** `HoSo_N07/nhap/C5/B2a_hien_chuong.md` mục 3. Phiên chạm US-501, US-502, US-503, US-506, dùng WebClient `/orders`, `/orders/:id`, `/profile` và WebAdmin `/admin`, `/admin/orders`.

**Thời lượng thực tế.** 35 phút, từ 16:50:13 đến 17:25:13, trên commit 808c0b8, sau khi chạy lại seed_qa.sql.

**Phát hiện chính.** Khách chưa đăng nhập bị chuyển về `/login`. Customer hủy được đơn pending và thấy kết quả ở hai trang. API chi tiết đơn trả 200 với đơn của người khác. Chi tiết đơn ghi phí ship "Miễn phí" dù tổng có phí. Dashboard ghi 0 đơn chờ xử lý. Shipper gõ thẳng `/admin/orders` vẫn mở được trang. Customer bị chặn khỏi WebAdmin mà không có thông báo.

**YC và NV sinh ra.** YC-501 đến YC-507, YC-509, YC-516, YC-517. LN-501, LN-502. NV-501 đến NV-505, NV-507, NV-515 đến NV-517.

### [P-C5-2] Shipper nhận và giao đơn
Ngày: 19/12/2026. Thời lượng phút: 15.

**Hiến chương.** `HoSo_N07/nhap/C5/B2a_hien_chuong.md` mục 4. Phiên chạm US-504, US-505 và phần phân quyền của US-503, dùng WebAdmin `/admin/shipper`, `/admin/orders` và API `/shipper/*`.

**Thời lượng thực tế.** 15 phút 21 giây, từ 17:43:12 đến 17:58:33, trên commit 66e748a, sau khi chạy lại seed_qa.sql lúc 17:43:05. Ngắn hơn mức 60 phút của hiến chương nhưng đã đi hết 11 ý.

**Phát hiện chính.** Luồng nhận và hoàn tất đơn chạy đúng. Shipper không hoàn tất được đơn của shipper khác. Backend cho đưa đơn completed về pending (H-09). Shipper nhận được đơn đã hủy (H-05) và hoàn tất được đơn đã hủy hoặc đang chờ (H-06). Đơn không tồn tại trả 442 (H-08). Hai shipper nhận cùng lúc thì chỉ một người được (H-07, mới thử một lần). Chi tiết đơn của khách ghi cứng người nhận và cách thanh toán. Đơn chuyển khoản ghi "Thu hộ COD".

**YC và NV sinh ra.** YC-508, YC-510 đến YC-515. LN-503, LN-504. NV-506, NV-508 đến NV-514, và thêm quan sát cho NV-501, NV-503, NV-507, NV-515, NV-516, NV-517.

## 5. Liên kết cần tạo trên Jira

YC relates to phiên khám phá: YC-501 đến YC-507, YC-509, YC-516, YC-517 relates to P-C5-1. YC-508, YC-510 đến YC-515 relates to P-C5-2. Ngoài ra YC-503, YC-504, YC-507, YC-509, YC-516, YC-517 cũng relates to P-C5-2 vì có thêm quan sát ở phiên này.

LN relates to YC: LN-501 với YC-504, YC-505. LN-502 với YC-507, YC-508. LN-503 với YC-511, YC-512. LN-504 với YC-513, YC-514, YC-515.

NV relates to YC: NV-501 với YC-501, YC-504. NV-502 và NV-503 với YC-502. NV-504 với YC-503. NV-505 với YC-509. NV-506 với YC-504, YC-507, YC-508. NV-507 với YC-509, YC-515. NV-508 với YC-510. NV-509 với YC-511. NV-510 và NV-511 với YC-512. NV-512 với YC-514, YC-516. NV-513 với YC-514. NV-514 với YC-515. NV-515 và NV-516 với YC-516. NV-517 với YC-517.

## 6. Thống kê, tự kiểm và câu hỏi cần chốt

### Thống kê

Có 18 YC (YC-501 đến YC-518), 4 LN, 17 NV và 2 phiên khám phá.

Theo loại YC: Chức năng 9, Bảo mật và phân quyền 5, Luật nghiệp vụ 3, Giao diện 0, Phi chức năng 1 (YC-518).

Theo mức tin cậy: Có tài liệu 7 (YC-501, 502, 506, 510, 511, 513, 516), Suy ra từ hành vi 7 (YC-503, 504, 507, 509, 515, 517, 518), Phỏng đoán 4 (YC-505, 508, 512, 514), Đã kiểm chứng 0.

Theo ưu tiên kiểm thử: Cao 10, Trung bình 8, Thấp 0.

### Tự kiểm

| Tiêu chí | Kết quả | Ghi chú |
|---|---|---|
| Mã đúng dải C5, Summary bắt đầu bằng mã | Đạt | YC-501 đến 518, LN-501 đến 504, NV-501 đến 517 |
| Giá trị chọn theo D6, mức tin cậy theo cau_hinh_nhom.md mục 4 | Đạt | Bốn YC luật trạng thái và API hủy để Phỏng đoán vì không có tài liệu hoặc chưa quan sát |
| Mỗi Story của C5 có ít nhất một YC Bảo mật và phân quyền | Đạt | US-501: YC-503. US-502: YC-505, YC-503. US-503: YC-509. US-504 và US-505: YC-515. US-506: YC-517 |
| Mỗi khẳng định có nguồn | Đạt | Quan sát dẫn số dòng và giờ, mã dẫn file:dòng |
| Không có Mobile App hay chức năng mục 9.3 | Đạt | Không dùng POST /orders/:id/complete |
| Không ghi kết quả thực thi | Đạt | Chỉ dẫn quan sát khám phá, chưa có TC |
| Ảnh bằng chứng có trong thư mục | Chưa đủ | `P-C5-2_01` đến `_08` có. `P-C5-1_01.png` và `P-C5-1_02.png` đã ghi tên nhưng chưa có trong `HoSo_N07/bang_chung/` |

### Nguồn đã đọc

`cau_hinh_nhom.md` mục 2, 4, 9. Sổ tay mục A3, B2b, D5, D6, D7. `B2a_hien_chuong.md`, `B2a_ghi_chep_P-C5-1.md`, `B2a_ghi_chep_P-C5-2.md` của C5. Mã `orders.js`, `admin.js`, `shipper.js`, `middlewares/auth.js`; WebClient `OrderHistory.jsx`, `OrderDetail.jsx`, `Profile.jsx`; WebAdmin `App.jsx`, `Orders.jsx`, `ShipperPortal.jsx`, `Dashboard.jsx`. Phần CNPM dẫn lại theo những gì hiến chương đã trích.

### Câu hỏi cần chốt

1. Cụm chưa có YC Phi chức năng. Dashboard một lần tải hơn 6 giây (P-C5-2 dòng 26), nhưng chưa có căn cứ chọn ngưỡng. Nhóm có chốt ngưỡng chung về thời gian tải ở B2d không? Đã chốt 19/12/2026: nhóm thống nhất ngưỡng 2000 ms cho API chính trên môi trường local, ghi ở YC-518.
2. YC-505 (API hủy đơn chặn người không phải chủ) mới ở mức Phỏng đoán. Có cần thử bằng API trước B2c để nâng mức không, hay giữ nguyên và để B6 kiểm?
3. YC-508, YC-512, YC-514 là luật về trạng thái đơn mà CNPM không ghi rõ, nên đang ở mức Phỏng đoán. Nhóm có đồng ý dùng luồng nút trên giao diện làm kỳ vọng không? Nếu không, các NV-506, NV-510, NV-512, NV-513 chưa đủ căn cứ để báo lỗi ở B11.
4. Seed không có đơn paid nên chưa thử hủy đơn paid. Có thêm đơn paid vào dữ liệu thử không?
5. P-C5-1 dòng 15: nút "Đăng xuất" của WebAdmin phản hồi chậm, phải bấm nhiều lần. Việc này thuộc cụm C1. Chuyển cho Trường ghi nhận?
6. Admin hoàn tất hộ đơn của shipper khác (NV-514) và các vai không phải admin xem được doanh thu (NV-517): đây là quyền thiết kế hay lỗi phân quyền?

## 7. Đã đẩy lên Jira

Ngày 19/12/2026, J-PUSH đã tạo 40 work item và 54 liên kết relates to trên space OMNI, dưới Epic OMNI-64. YC-501 đến YC-517 là OMNI-118 đến OMNI-134. LN-501 đến LN-504 là OMNI-135 đến OMNI-138. NV-501 đến NV-517 là OMNI-139 đến OMNI-155. P-C5-1 là OMNI-156, P-C5-2 là OMNI-157. Bảng ánh xạ đầy đủ ở `HoSo_N07/jira/id_map.json`, từng thao tác ở `HoSo_N07/jira/nhat_ky.md`. Ảnh bằng chứng chưa được đính kèm lên Jira.

Ngày 19/12/2026, J-PUSH bổ sung tạo YC-518 là OMNI-354, loại Phi chức năng, dưới Epic OMNI-64. Đợt này không tạo liên kết.

## Lịch sử sửa

- 19/12/2026: Thêm YC-518 loại Phi chức năng (ngưỡng 2000 ms cho 5 API đọc chính, đo bằng PowerShell Measure-Command hoặc Chrome DevTools) để đạt cổng D9 mục 2. Cập nhật mục Thống kê, dòng tự kiểm về mã và câu hỏi số 1. Trạng thái về DAT để chờ J-PUSH thao tác này.
- 19/12/2026: J-PUSH tạo YC-518 = OMNI-354, đã đọc lại trên Jira. Trạng thái về DA_DAY_JIRA.
