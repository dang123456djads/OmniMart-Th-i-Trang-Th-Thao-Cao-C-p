---
buoc: B2a
cum: C5
nguoi_viet: Đặng Hải Đăng
trang_thai: NHAP
nguoi_ra_soat:
---

# B2a – Hiến chương phiên khám phá cụm C5 (Vòng đời đơn hàng)

## 1. Phạm vi cụm

Cụm C5 gồm phần khách xem lịch sử, chi tiết và huỷ đơn trên WebClient; phần nhân viên xem và đổi trạng thái đơn, xem dashboard trên WebAdmin; và cổng shipper để nhận và hoàn tất đơn (cau_hinh_nhom.md mục 2). Không kiểm việc khách tự xác nhận nhận hàng (POST /orders/:id/complete) vì web không dùng (cau_hinh_nhom.md mục 9.3, D1 Q1).

## 2. Chức năng của cụm và nguồn

Mỗi chức năng ghi mức tin cậy ban đầu, nguồn và Story trong backlog 9.2. Mức "Phỏng đoán" chỉ để định hướng thử, chưa được dùng làm căn cứ lỗi.

1. Khách xem danh sách đơn của mình, mới nhất trước. Có tài liệu (CNPM phần Quản lý đơn hàng của khách). Mã: orders.js:8-75, chỉ vai customer được xem (orders.js:13-15). Thuộc US-501.
2. Khách xem chi tiết một đơn gồm sản phẩm, biến thể, giá, số lượng. Có tài liệu (CNPM, màn hình Chi tiết đơn hàng). Mã: orders.js:78-145. Thuộc US-501.
3. Khách huỷ đơn khi đơn còn pending hoặc paid; đơn khác trạng thái thì bị từ chối. Phỏng đoán, chỉ đọc từ mã: orders.js:243-286, nút Huỷ chỉ hiện ở hai trạng thái này (OrderHistory.jsx:110, OrderDetail.jsx:229). Thuộc US-502.
4. Admin, CSKH, thủ kho xem toàn bộ đơn, tìm theo mã đơn hoặc tên khách. Có tài liệu (CNPM phần Quản lý đơn hàng của WebAdmin). Mã: admin.js:512, Orders.jsx:47-50. Thuộc US-503.
5. Admin, CSKH, thủ kho đổi trạng thái đơn. Giao diện chỉ cho pending sang shipped hoặc cancelled, shipped sang completed hoặc cancelled (Orders.jsx:206-213). Backend nhận mọi trạng thái trong pending, shipped, completed, cancelled mà không xét trạng thái cũ (admin.js:645-658). Có tài liệu phần chức năng (CNPM), phần ràng buộc là Phỏng đoán. Thuộc US-503.
6. Shipper xem đơn chờ nhận (pending và chưa có shipper) và đơn mình đang giao. Có tài liệu (CNPM phần Cổng Giao vận). Mã: shipper.js:13-71. Thuộc US-504 và US-505.
7. Shipper nhận đơn: hệ thống gán shipper và chuyển sang shipped; đơn đã có người nhận thì báo lỗi 400. Có tài liệu (CNPM phần Cổng Giao vận và bảng kiểm thử API). Mã: shipper.js:77-117. Thuộc US-504.
8. Shipper hoàn tất đơn đang giao, đơn và thanh toán chuyển sang completed. Có tài liệu (CNPM). Mã: shipper.js:123-169, chỉ chặn người không phải shipper nhận đơn và không phải admin. Thuộc US-505.
9. Nhân viên xem dashboard với doanh thu, số đơn, đơn chờ xử lý, biểu đồ 7 ngày. Có tài liệu (CNPM phần Dashboard tổng quan). Mã: admin.js:9-73, Dashboard.jsx. Thuộc US-506.
10. WebAdmin chỉ cho admin, cskh, shipper, thukho vào; menu hiện theo vai (WebAdmin/src/App.jsx:20-26, Sidebar.jsx:25-43). Có tài liệu một phần (README mục phân quyền RBAC). Liên quan US-503, US-504, US-506.

Giả thuyết D7 của cụm: H-05, H-06, H-07, H-08, H-09. Khi đọc mã có thêm ba điểm, đều ở mức Phỏng đoán:

- Dashboard có thể luôn báo 0 đơn chờ xử lý, vì truy vấn chỉ lấy số đếm nhưng mã lại đọc độ dài danh sách (admin.js:31 và 70).
- Doanh thu hôm nay có thể cộng cả đơn đã huỷ, vì truy vấn không lọc trạng thái (admin.js:26-29).
- Mở chi tiết đơn của người khác có thể vẫn trả về danh sách sản phẩm của đơn đó, vì phần lấy sản phẩm không lọc theo chủ đơn (orders.js:89-103).

## 3. Phiên P-C5-1 – Khách và nhân viên xử lý đơn

**Mục tiêu.** Tìm hiểu cách khách xem và huỷ đơn, cách admin, CSKH, thủ kho xem và đổi trạng thái đơn, và số liệu trên dashboard. Phiên này chạm US-501, US-502, US-503, US-506. Thời lượng 60 phút.

**Trang cần mở.** WebClient http://localhost:5174 với các trang /orders, /orders/1, /orders/5, /profile (tab đơn hàng). WebAdmin http://localhost:5173 với /admin và /admin/orders.

**Tài khoản.** Mật khẩu seed đều là 123456. Dùng customer@gmail.com, vip@gmail.com, dang@gmail.com (admin), cskh@gmail.com, thukho@gmail.com, shipper@gmail.com.

**Dữ liệu seed.** Năm đơn mẫu: đơn 1 pending của customer, đơn 2 shipped, đơn 3 completed, đơn 4 cancelled (đều của customer), đơn 5 pending của vip (seed_qa.sql mục 7). Seed không có đơn ở trạng thái paid. Ý tưởng 4 và 7 làm đơn đổi trạng thái, nên chạy lại seed_qa.sql trước phiên P-C5-2.

**Ý tưởng thử.**

1. Đăng nhập customer, mở /orders. Ghi số đơn, thứ tự, trạng thái, tổng tiền từng đơn và so với seed.
2. Mở chi tiết đơn 1 và đơn 3. Xem nút Huỷ và nút Đánh giá xuất hiện ở đơn nào.
3. Khi đang là customer, gõ thẳng /orders/5 (đơn của vip). Ghi trang hiện gì. Nếu biết dùng DevTools, xem tab Network để biết phản hồi có chứa sản phẩm của đơn 5 hay không.
4. Huỷ đơn 1. Ghi thông báo, trạng thái mới ở /orders và ở /profile.
5. Với đơn 2 (shipped) và đơn 4 (cancelled), xem có cách nào bấm Huỷ trên giao diện không.
6. Chưa đăng nhập, mở /orders và /orders/1. Ghi trang chuyển đi đâu.
7. Đăng nhập admin, mở /admin/orders. Thử ô tìm kiếm với mã đơn, tên khách, chữ hoa chữ thường. Mở chi tiết đơn 3 (completed) xem còn nút đổi trạng thái nào.
8. Đăng nhập lần lượt cskh, thukho, shipper vào WebAdmin. Ghi menu mỗi vai thấy. Với shipper, gõ thẳng /admin/orders và ghi kết quả.
9. Đăng nhập admin, mở /admin. Ghi số "Đơn hàng chờ xử lý", "Đơn hàng thành công", doanh thu, rồi so với năm đơn seed (giả thuyết dashboard báo 0 đơn chờ).
10. Sau ý tưởng 4, quay lại dashboard xem số liệu đổi ra sao, nhất là doanh thu hôm nay.
11. Đăng nhập customer vào WebAdmin http://localhost:5173. Ghi bị chặn ra sao.

**Điều cần ghi lại.** Với mỗi thao tác, ghi đúng thông báo hiện ra, URL, số tiền, trạng thái hiển thị. Chụp ảnh khi số liệu lệch seed, khi một vai thấy hoặc làm được điều đáng lẽ bị chặn, và khi trạng thái đơn đổi.

## 4. Phiên P-C5-2 – Shipper nhận và giao đơn

**Mục tiêu.** Tìm hiểu cổng shipper: danh sách chờ nhận, nhận đơn, đơn đang giao, hoàn tất đơn, và đơn bị đổi trạng thái bởi admin trong lúc shipper đang xử lý. Phiên này chạm US-504, US-505 và phần phân quyền của US-503. Thời lượng 60 phút.

**Trang cần mở.** WebAdmin http://localhost:5173/admin/shipper và /admin/orders. Hai trình duyệt hoặc một cửa sổ ẩn danh để đăng nhập hai tài khoản cùng lúc.

**Tài khoản.** shipper@gmail.com, shipper2@gmail.com, dang@gmail.com (admin), cskh@gmail.com. Mật khẩu 123456.

**Dữ liệu seed.** Chạy lại seed_qa.sql trước phiên. Đơn 1 và đơn 5 là pending chưa có shipper; đơn 2 shipped và đơn 3 completed đã gán shipper@gmail.com; đơn 4 cancelled chưa có shipper.

**Ý tưởng thử.**

1. Đăng nhập shipper, mở tab đơn chờ nhận. Ghi danh sách đơn và thông tin người nhận hiện ra, so với seed (đơn 4 có hiện không).
2. Mở tab đơn đang giao. Ghi có đơn 2 không, có đơn 3 không.
3. Nhận đơn 1. Ghi thông báo, đơn chuyển sang tab nào, trạng thái ở /admin/orders.
4. Đăng nhập shipper2 ở cửa sổ khác, xem đơn 1 còn trong danh sách chờ không. Nếu kịp, mở sẵn trang ở cả hai cửa sổ rồi cùng bấm nhận đơn 5 gần như một lúc (giả thuyết H-07).
5. Shipper hoàn tất đơn 1. Ghi thông báo và trạng thái đơn ở /admin/orders và ở tài khoản customer.
6. Shipper2 thử hoàn tất đơn 2 (của shipper khác). Trên giao diện có làm được không. Nếu biết gọi API, ghi mã phản hồi.
7. Admin đổi đơn 3 (completed) về pending qua API hoặc xem giao diện có cho không (giả thuyết H-09). Nếu đơn về pending, xem shipper có thấy lại trong danh sách chờ không.
8. Admin huỷ một đơn shipped đang nằm trong tab đang giao của shipper. Ghi shipper còn thấy đơn đó không và còn bấm hoàn tất được không.
9. Gọi nhận đơn 4 (cancelled) và đơn 9999 không tồn tại bằng Invoke-RestMethod với token của shipper (giả thuyết H-05, H-08). Ghi mã trạng thái và thông báo. Không chép token vào tệp ghi chép.
10. Đăng nhập cskh, gõ thẳng /admin/shipper. Ghi trang hiện gì và có tải được danh sách không.
11. Đăng nhập admin, mở /admin/shipper. Ghi admin có nhận và hoàn tất đơn được không.

**Điều cần ghi lại.** Thông báo thành công hoặc lỗi đúng nguyên văn, mã trạng thái khi gọi API, đơn nằm ở tab nào sau mỗi thao tác, trạng thái đơn ở /admin/orders. Chụp ảnh mỗi lần hai shipper cùng thao tác trên một đơn và mỗi lần đơn đã huỷ hoặc đã hoàn tất vẫn xử lý được.

## 5. Tự kiểm

Hai phiên cộng lại chạm đủ sáu Story của C5: US-501, US-502, US-503, US-506 ở P-C5-1; US-504, US-505 và phân quyền US-503 ở P-C5-2. Mỗi phiên có 11 ý tưởng thử, nằm trong khoảng 8 đến 12. Năm giả thuyết D7 của cụm (H-05 đến H-09) đều có ý tưởng thử tương ứng. Không có chức năng Mobile App hay chức năng ở mục 9.3. Không ghi kết quả nào, vì chưa có người chạy thật.

## 6. Nguồn đã đọc

cau_hinh_nhom.md mục 1, 2, 4, 9; sổ tay mục D1, D2, D5, D7; README.md; BaoCao_OmniMart_CNPM.docx (phần Quản lý đơn hàng, Dashboard, Cổng Giao vận, bảng kiểm thử API); MobileApp/backend/src/routes/orders.js, shipper.js, admin.js, middlewares/auth.js; WebClient/src/App.jsx, pages/OrderHistory.jsx, OrderDetail.jsx, Profile.jsx; WebAdmin/src/App.jsx, components/Sidebar.jsx, pages/Orders.jsx, ShipperPortal.jsx, Dashboard.jsx; MobileApp/backend/supabase/seed_qa.sql mục 7.

## 7. Câu hỏi cần chốt

1. Seed không có đơn ở trạng thái paid, nên chưa thử được việc huỷ đơn paid. Có cần thêm đơn paid vào dữ liệu thử không, hay ghi là chưa có căn cứ?
2. Ý tưởng gọi API trực tiếp (P-C5-2 ý 6, 7, 9) cần token lấy khi đăng nhập. Nhóm có đồng ý cho người khám phá dùng Invoke-RestMethod không, hay chỉ khám phá qua giao diện?
