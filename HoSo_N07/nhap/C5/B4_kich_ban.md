---
buoc: B4
cum: C5
nguoi_viet: Đặng Hải Đăng
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# B4 – Kịch bản kiểm thử – Cụm C5 Vòng đời đơn hàng

Bản nháp này viết từ snapshot Jira lấy lúc 20:32 ngày 19/12/2026 (J-PULL, 191 work item). Căn cứ chính là 6 Story US-501 đến US-506 (OMNI-190 đến 195), 17 YC từ YC-501 đến YC-517 (OMNI-118 đến 134), 4 LN từ LN-501 đến LN-504 và 17 NV từ NV-501 đến NV-517. Cách chọn kỹ thuật theo DOC-03 mục 5 và slide Bài 3.

Mọi kịch bản dưới đây có work type Kịch bản, Parent là Epic `[C5] Vòng đời đơn hàng` (OMNI-64), Assignee là Đặng Hải Đăng, Labels là `c5`. Mỗi kịch bản liên kết relates to với Story và với từng YC ghi ở dòng "Liên kết".

Bản này chỉ nêu tình huống và số ca dự kiến. Bảng phân tích đầu vào, bảng quyết định và bảng chuyển trạng thái chi tiết sẽ làm ở B5. Kịch bản nào dựa trên YC mức Phỏng đoán thì ghi rõ. Những kịch bản đó chưa được dùng để kết luận lỗi.

## 1. Danh sách kịch bản

### KB-501 – Customer xem danh sách đơn của mình

- **Summary:** `[KB-501] Customer xem danh sách đơn hàng của mình trên WebClient`
- **Kỹ thuật:** Lớp tương đương
- **Số ca dự kiến:** 1
- **Ưu tiên kiểm thử:** Trung bình
- **Tình huống.** Customer đã đăng nhập mở trang danh sách đơn hàng để xem mọi đơn của mình. Danh sách phải đủ đơn, đủ cột và đơn mới nhất đứng trước.
- **Vai.** Customer.
- **US và AC.** US-501-AC1.
- **YC liên quan.** YC-501.
- **Lý do chọn kỹ thuật.** Ca thứ nhất là luồng chính: kiểm đủ 4 đơn của customer, mỗi đơn có mã, ngày đặt, trạng thái và tổng tiền. Ca thứ hai đoán lỗi theo NV-501. Năm đơn seed có cùng ngày tạo nên thứ tự không xác định. Vì vậy ca này đặt thêm một đơn mới rồi kiểm đơn đó đứng đầu.
- **Cách tính.** 1 ca luồng chính (đủ 4 đơn, đủ cột). Bỏ ca thứ tự vì năm đơn seed cùng ngày tạo, chuyển sang khám phá = 1.
- **Liên kết:** US-501, YC-501.

### KB-502 – Customer xem chi tiết đơn theo từng trạng thái

- **Summary:** `[KB-502] Customer xem chi tiết đơn của mình ở trạng thái chờ xử lý và đã hoàn thành`
- **Kỹ thuật:** Lớp tương đương; Đoán lỗi
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Trung bình
- **Tình huống.** Customer mở trang chi tiết đơn hàng của đơn mình. Trang phải hiện trạng thái, từng sản phẩm với size, màu, đơn giá, số lượng, tạm tính và tổng cộng. Nút hiện ra phụ thuộc trạng thái đơn.
- **Vai.** Customer.
- **US và AC.** US-501-AC2.
- **YC liên quan.** YC-502.
- **Lý do chọn kỹ thuật.** Trạng thái đơn chia nút thành hai lớp. Lớp pending/paid có nút hủy và không có "Viết đánh giá". Lớp completed có "Viết đánh giá" và không có nút hủy. Mỗi lớp một ca, dùng đơn 1 và đơn 3. Ca thứ ba đoán lỗi theo NV-502 và NV-503. Ca này so tạm tính, phí vận chuyển, người nhận và cách thanh toán trên trang với dữ liệu của đơn 4 trong seed (banking, địa chỉ riêng).
- **Cách tính.** 1 ca đơn pending + 1 ca đơn completed, ca này kiểm luôn tạm tính và phí vận chuyển (NV-502) = 2. Bỏ ca so người nhận và cách thanh toán (NV-503).
- **Liên kết:** US-501, YC-502.

### KB-503 – Truy cập đơn khi chưa đăng nhập hoặc không phải chủ đơn

- **Summary:** `[KB-503] Chặn xem đơn khi chưa đăng nhập hoặc khi mở đơn của người khác`
- **Kỹ thuật:** Bảng quyết định
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Có hai người cố xem đơn hàng. Người thứ nhất chưa đăng nhập. Người thứ hai là customer đã đăng nhập, gõ thẳng đường dẫn tới đơn 5 của vip.
- **Vai.** Khách chưa đăng nhập, customer.
- **US và AC.** US-501-AC3, US-501-AC4, US-502-AC4.
- **YC liên quan.** YC-503.
- **Lý do chọn kỹ thuật.** Bảng có hai điều kiện là "đã đăng nhập" và "là chủ đơn", gộp lại còn 3 luật:
 - Chưa đăng nhập thì bị chuyển về trang đăng nhập.
 - Đã đăng nhập và không phải chủ đơn thì không thấy chi tiết.
 - Đã đăng nhập và là chủ đơn thì xem được. Luật này đã có ở KB-502.

 Phần đoán lỗi theo NV-504: thực hiện chức năng quản lý đơn hàng bằng phiên đăng nhập customer rồi ghi lại phần phản hồi. Ca này chưa dùng để kết luận lỗi khi chưa có bằng chứng.
- **Cách tính.** 1 ca chưa đăng nhập (mở trang danh sách đơn hàng và chi tiết đơn hàng) + 1 ca customer mở chi tiết đơn hàng trên giao diện = 2. Bỏ ca thực hiện chức năng quản lý đơn hàng (NV-504).
- **Liên kết:** US-501, US-502, YC-503.

### KB-504 – Customer hủy đơn trên giao diện

- **Summary:** `[KB-504] Customer hủy đơn chờ xử lý và không thấy nút hủy ở đơn đang giao, đã hoàn thành, đã hủy`
- **Kỹ thuật:** Chuyển trạng thái
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Customer muốn hủy một đơn chưa giao. Ở đơn pending, customer bấm "Hủy đơn hàng", rồi chọn xác nhận hoặc bỏ. Ở đơn đã đi tiếp, customer không có cách hủy.
- **Vai.** Customer.
- **US và AC.** US-502-AC1, US-502-AC2.
- **YC liên quan.** YC-504 (LN-501).
- **Lý do chọn kỹ thuật.** Sự kiện "khách hủy" cho kết quả khác nhau tùy trạng thái hiện tại của đơn, nên dùng chuyển trạng thái (slide Bài 3, mục Kiểm thử chuyển trạng thái).
 - Chuyển hợp lệ là pending sang cancelled.
 - Ở shipped, completed và cancelled, sự kiện này không hợp lệ: giao diện phải không có nút.
 - Chuyển paid sang cancelled chưa tạo được dữ liệu, xem câu hỏi số 2.
- **Cách tính.** 1 ca pending sang cancelled, kiểm ở cả trang danh sách đơn hàng và trang hồ sơ cá nhân + 1 ca xem ba đơn 2, 3, 4 không có nút = 2. Bỏ ca bấm bỏ ở hộp xác nhận.
- **Liên kết:** US-502, YC-504.

### KB-505 – dịch vụ hệ thống hủy đơn kiểm người gọi và trạng thái

- **Summary:** `[KB-505] dịch vụ hệ thống hủy đơn từ chối khi không có phiên đăng nhập, sai trạng thái gửi lên, không phải chủ đơn hoặc đơn đã đi tiếp`
- **Kỹ thuật:** Bảng quyết định
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Trung bình
- **Tình huống.** Người gọi bỏ qua giao diện và gửi chức năng quản lý đơn hàng trực tiếp.
- **Vai.** Khách không có phiên đăng nhập, customer, vip.
- **US và AC.** US-502-AC3. YC mức Phỏng đoán.
- **YC liên quan.** YC-505 (LN-501).
- **Lý do chọn kỹ thuật.** Mã xét lần lượt bốn điều kiện:
 1. Có phiên đăng nhập hay không.
 2. Trạng thái gửi lên có phải cancelled.
 3. Người gọi có phải chủ đơn.
 4. Đơn đang ở pending hoặc paid hay không.

 Bảng đầy đủ có 16 luật. Mỗi điều kiện sai là dừng ngay, nên gộp còn 5 luật:
 - Không có phiên đăng nhập thì bị từ chối do chưa đăng nhập.
 - Gửi trạng thái khác cancelled thì bị từ chối do dữ liệu không hợp lệ.
 - Không phải chủ đơn thì bị từ chối do không đủ quyền "Không phải đơn hàng của bạn".
 - Chủ đơn nhưng đơn không ở pending hoặc paid thì bị 400.
 - Hợp lệ thì hủy được. Luật này đã có ở KB-504.
- **Cách tính.** 1 ca không phải chủ đơn bị từ chối do không đủ quyền + 1 ca chủ đơn hủy đơn đã đi tiếp bị 400 = 2. Bỏ ca không có phiên đăng nhập và ca gửi trạng thái khác cancelled.
- **Liên kết:** US-502, YC-505.

### KB-506 – Nhân viên xem và tìm đơn

- **Summary:** `[KB-506] Admin xem toàn bộ đơn và tìm theo mã đơn hoặc tên khách`
- **Kỹ thuật:** Lớp tương đương
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Trung bình
- **Tình huống.** Admin mở trang quản lý đơn hàng để tìm một đơn cần xử lý.
- **Vai.** Admin. CSKH và thủ kho thuộc cùng lớp vai được phép, được kiểm ở KB-509.
- **US và AC.** US-503-AC1.
- **YC liên quan.** YC-506.
- **Lý do chọn kỹ thuật.** Ô tìm kiếm nhận hai lớp đầu vào là mã đơn và tên khách. Lớp tên khách tách thêm chữ thường và chữ hoa, vì YC ghi rõ tìm không phân biệt hoa thường.
- **Cách tính.** 1 ca xem đơn của mọi khách và tìm "3" + 1 ca tìm "customer" và "Customer" = 2.
- **Liên kết:** US-503, YC-506.

### KB-507 – Nhân viên đổi trạng thái đơn trên giao diện

- **Summary:** `[KB-507] Nhân viên chuyển đơn qua các bước hợp lệ trên WebAdmin`
- **Kỹ thuật:** Chuyển trạng thái
- **Số ca dự kiến:** 3
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Admin mở chi tiết đơn và bấm nút đổi trạng thái để đưa đơn đi tiếp hoặc hủy.
- **Vai.** Admin.
- **US và AC.** US-503-AC2, US-503-AC3.
- **YC liên quan.** YC-507 (LN-502).
- **Lý do chọn kỹ thuật.** Giao diện cho bốn chuyển hợp lệ:
 - pending sang shipped, bằng nút "Xác nhận & Giao hàng".
 - pending sang cancelled.
 - shipped sang completed, bằng nút "Giao hàng thành công".
 - shipped sang cancelled.

 Theo tiêu chí phủ 0-switch, mỗi chuyển hợp lệ chạy ít nhất một lần (slide Bài 3). Hai trạng thái cuối completed và cancelled không được có nút nào. Ca hủy kiểm thêm thanh toán chuyển cancelled.
- **Cách tính.** Gộp bốn chuyển hợp lệ vào ba ca mà vẫn phủ 0-switch: ca 1 pending sang shipped rồi sang completed, cuối ca kiểm completed không còn nút; ca 2 pending sang cancelled, kiểm cancelled không còn nút; ca 3 shipped sang cancelled = 3.
- **Liên kết:** US-503, YC-507.

### KB-508 – dịch vụ hệ thống đổi trạng thái chặn chuyển lùi và chuyển bỏ bước

- **Summary:** `[KB-508] dịch vụ hệ thống quản trị từ chối đưa đơn về trạng thái trước hoặc bỏ qua bước đang giao`
- **Kỹ thuật:** Chuyển trạng thái; Đoán lỗi
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Nhân viên gọi thẳng chức năng quản lý đơn hàng với trạng thái mà giao diện không cho chọn.
- **Vai.** Admin.
- **US và AC.** US-503-AC4. YC mức Phỏng đoán, NV-506.
- **YC liên quan.** YC-508 (LN-502).
- **Lý do chọn kỹ thuật.** Bảng trạng thái có nhiều ô không hợp lệ. Bản này chọn ba ô quan trọng theo giả thuyết và quan sát P-C5-2 dòng 10:
 - completed về pending.
 - cancelled sang shipped.
 - pending thẳng sang completed.

 Bảng đầy đủ để ở B5.
- **Cách tính.** 1 ca completed về pending + 1 ca pending thẳng sang completed = 2. Bỏ ca cancelled sang shipped.
- **Liên kết:** US-503, YC-508.

### KB-509 – Phân quyền quản lý đơn trên WebAdmin

- **Summary:** `[KB-509] Chỉ admin, CSKH, thủ kho vào được quản lý đơn; shipper và customer bị chặn`
- **Kỹ thuật:** Bảng quyết định
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Từng vai đăng nhập WebAdmin và tìm cách mở quản lý đơn.
- **Vai.** CSKH, thủ kho, shipper, customer.
- **US và AC.** US-503-AC5. US-503-AC1 cũng dùng phần vai được phép.
- **YC liên quan.** YC-509.
- **Lý do chọn kỹ thuật.** Bảng có ba hành động: vào WebAdmin, thấy menu "Đơn hàng", được dịch vụ hệ thống trang quản lý đơn hàng chấp nhận. Gộp theo vai còn ba luật:
 - CSKH và thủ kho được cả ba.
 - Shipper vào được WebAdmin nhưng không có menu và bị dịch vụ hệ thống từ chối.
 - Customer không vào được WebAdmin.

 Ca shipper kèm phần đoán lỗi NV-507: gõ thẳng trang quản lý đơn hàng.
- **Cách tính.** 1 ca shipper (menu, đường dẫn, dịch vụ hệ thống) + 1 ca customer = 2. Vai CSKH và thủ kho được phép đã có trong KB-506 và KB-517.
- **Liên kết:** US-503, YC-509.

### KB-510 – Shipper xem đơn chờ nhận và đơn đang giao

- **Summary:** `[KB-510] Shipper xem đúng đơn ở tab chờ nhận và tab đang đi giao`
- **Kỹ thuật:** Lớp tương đương
- **Số ca dự kiến:** 1
- **Ưu tiên kiểm thử:** Trung bình
- **Tình huống.** Shipper mở Cổng Shipper để chọn đơn đi giao.
- **Vai.** Shipper, shipper2.
- **US và AC.** US-504-AC1.
- **YC liên quan.** YC-510.
- **Lý do chọn kỹ thuật.** Đơn chia thành các lớp theo trạng thái và người nhận:
 - pending chưa có shipper: hiện ở tab chờ nhận.
 - shipped của chính mình: hiện ở tab đang giao.
 - shipped của shipper khác: không hiện.
 - cancelled và completed: không hiện.

 Seed có sẵn đủ các lớp này: đơn 1 và 5 pending, đơn 2 shipped của shipper, đơn 3 completed, đơn 4 cancelled. Ca thứ ba đoán lỗi theo NV-508 về nhãn "Thu hộ COD" của đơn banking.
- **Cách tính.** 1 ca shipper xem cả tab chờ nhận và tab đang giao = 1. Bỏ ca shipper2 và ca nhãn thanh toán (NV-508).
- **Liên kết:** US-504, YC-510.

### KB-511 – Shipper nhận đơn, mỗi đơn một shipper

- **Summary:** `[KB-511] Shipper nhận đơn chờ giao và người khác không nhận lại được`
- **Kỹ thuật:** Chuyển trạng thái
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Shipper bấm "Nhận giao đơn này". Sau đó shipper khác hoặc admin cũng cố nhận đơn đó.
- **Vai.** Shipper, shipper2, admin.
- **US và AC.** US-504-AC2, US-504-AC3.
- **YC liên quan.** YC-511 (LN-503).
- **Lý do chọn kỹ thuật.** Sự kiện "nhận" đưa đơn từ pending sang shipped và gán shipper. Gặp lại sự kiện này ở đơn đã có shipper thì phải bị 400. Phần đoán lỗi theo và NV-509: hai yêu cầu nhận gần như đồng thời, lặp nhiều lần.
- **Cách tính.** 1 ca nhận đơn 1 + 1 ca nhận lại đơn đã có shipper = 2. Ca hai shipper nhận đồng thời chuyển sang khám phá vì cần lặp nhiều lần.
- **Liên kết:** US-504, YC-511.

### KB-512 – Shipper nhận đơn đã hủy hoặc không tồn tại

- **Summary:** `[KB-512] Shipper bị từ chối khi nhận đơn đã hủy hoặc đơn không tồn tại`
- **Kỹ thuật:** Chuyển trạng thái; Đoán lỗi
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Shipper thực hiện chức năng giao hàng của shipper với đơn 4 đã hủy và với đơn 9999.
- **Vai.** Shipper.
- **US và AC.** US-504-AC4. YC mức Phỏng đoán, NV-510, NV-511.
- **YC liên quan.** YC-512 (LN-503).
- **Lý do chọn kỹ thuật.** Ca đơn 4 là chuyển không hợp lệ cancelled sang shipped. Ca đơn 9999 đoán lỗi mã trả về theo : YC mong đợi không tìm thấy dữ liệu.
- **Cách tính.** 1 ca đơn đã hủy + 1 ca đơn không tồn tại = 2.
- **Liên kết:** US-504, YC-512.

### KB-513 – Shipper hoàn tất đơn đang giao

- **Summary:** `[KB-513] Shipper hoàn tất đơn mình đang giao và các bên thấy Hoàn thành`
- **Kỹ thuật:** Chuyển trạng thái
- **Số ca dự kiến:** 1
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Shipper bấm "Đã giao thành công" ở tab "Đang đi giao". Sau đó admin và customer cùng xem lại đơn.
- **Vai.** Shipper, admin, customer.
- **US và AC.** US-505-AC1.
- **YC liên quan.** YC-513 (LN-504).
- **Lý do chọn kỹ thuật.** Đây là chuyển hợp lệ shipped sang completed. Một ca kiểm cả bốn kết quả:
 - đơn sang completed.
 - thanh toán sang completed.
 - đơn rời tab đang giao.
 - admin và customer đều thấy "Hoàn thành".
- **Cách tính.** 1 chuyển hợp lệ = 1.
- **Liên kết:** US-505, YC-513.

### KB-514 – Shipper hoàn tất đơn không ở trạng thái đang giao

- **Summary:** `[KB-514] Từ chối hoàn tất đơn đã bị hủy hoặc còn chờ xử lý`
- **Kỹ thuật:** Chuyển trạng thái; Đoán lỗi
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Có hai trường hợp:
 - Admin hủy đơn đang giao, còn shipper vẫn bấm hoàn tất trên trang chưa tải lại.
 - Shipper gọi dịch vụ hệ thống hoàn tất một đơn pending đã gắn mình.
- **Vai.** Shipper, admin.
- **US và AC.** US-505-AC2, US-505-AC3. YC mức Phỏng đoán, NV-512, NV-513.
- **YC liên quan.** YC-514 (LN-504).
- **Lý do chọn kỹ thuật.** Hai ô không hợp lệ của sự kiện "hoàn tất" là cancelled sang completed và pending sang completed. Ca đầu dựng theo quan sát P-C5-2 dòng 12 đến 14. Ca sau dựng theo dòng 32.
- **Cách tính.** 2 chuyển không hợp lệ = 2.
- **Liên kết:** US-505, YC-514.

### KB-515 – Phân quyền cổng shipper

- **Summary:** `[KB-515] Chỉ shipper và admin dùng được cổng shipper; shipper không hoàn tất đơn của người khác`
- **Kỹ thuật:** Bảng quyết định
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Các vai khác nhau cùng dùng cổng shipper: CSKH mở cổng, shipper2 hoàn tất đơn của shipper, admin hoàn tất hộ.
- **Vai.** CSKH, shipper, shipper2, admin.
- **US và AC.** US-504-AC5, US-505-AC4.
- **YC liên quan.** YC-515 (LN-504).
- **Lý do chọn kỹ thuật.** Bảng có hai điều kiện:
 - Vai thuộc nhóm shipper hoặc admin.
 - Người gọi là người đã nhận đơn.

 Gộp lại còn ba luật cần ca:
 - Vai ngoài nhóm bị từ chối do không đủ quyền và không thấy menu "Shipper Portal".
 - Shipper không phải người nhận bị từ chối do không đủ quyền "Bạn không có quyền xử lý đơn hàng này".
 - Admin không phải người nhận hoàn tất được. Luật này chờ nhóm chốt (NV-514).
- **Cách tính.** 1 ca CSKH bị từ chối do không đủ quyền và không thấy menu + 1 ca shipper2 hoàn tất đơn của shipper bị từ chối do không đủ quyền = 2. Ca admin hoàn tất hộ chờ nhóm chốt NV-514 rồi mới viết.
- **Liên kết:** US-504, US-505, YC-515.

### KB-516 – Số liệu dashboard tổng quan

- **Summary:** `[KB-516] Dashboard hiện đủ ô và số đơn chờ xử lý, doanh thu đúng với dữ liệu`
- **Kỹ thuật:** Lớp tương đương và giá trị biên; Đoán lỗi
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Trung bình
- **Tình huống.** Admin mở trang quản trị WebAdmin trước và sau khi đơn đổi trạng thái để đối chiếu số liệu.
- **Vai.** Admin, customer (hủy đơn).
- **US và AC.** US-506-AC1, US-506-AC2, US-506-AC3.
- **YC liên quan.** YC-516.
- **Lý do chọn kỹ thuật.** Ô "Đơn hàng chờ xử lý" được kiểm quanh biên. Sau seed có 2 đơn pending. Sau khi customer hủy đơn 1 còn 1 đơn, đây là điểm sát biên 0. Phần đoán lỗi theo NV-515: ô này đã ghi 0 trong bốn lần quan sát. Ô "Doanh thu" chỉ cộng đơn completed, không cộng đơn đã hủy (NV-516).
- **Cách tính.** 1 ca đủ ô, biểu đồ và ô chờ xử lý bằng 2 sau seed + 1 ca doanh thu bằng 330,000₫ sau khi customer hủy đơn 1 = 2.
- **Liên kết:** US-506, YC-516.

### KB-517 – Phân quyền dashboard

- **Summary:** `[KB-517] Bốn vai nhân viên xem được dashboard, customer bị chặn`
- **Kỹ thuật:** Lớp tương đương
- **Số ca dự kiến:** 1
- **Ưu tiên kiểm thử:** Trung bình
- **Tình huống.** CSKH, thủ kho, shipper và customer lần lượt đăng nhập WebAdmin và mở trang quản trị WebAdmin.
- **Vai.** CSKH, thủ kho, shipper, customer.
- **US và AC.** US-506-AC4.
- **YC liên quan.** YC-517.
- **Lý do chọn kỹ thuật.** Vai chia hai lớp. Lớp nhân viên vào được và thấy cùng số liệu với admin. Lớp customer bị chặn. Việc vai không phải admin có được xem doanh thu hay không đang chờ nhóm chốt (NV-517), nên ca chỉ kiểm theo YC hiện tại.
- **Cách tính.** 1 ca ba vai nhân viên = 1. Customer bị chặn khỏi WebAdmin đã có ở KB-509.
- **Liên kết:** US-506, YC-517.

## 2. Bảng phủ YC → KB

| YC | Mức tin cậy | KB |
|---|---|---|
| YC-501 | Có tài liệu | KB-501 |
| YC-502 | Có tài liệu | KB-502 |
| YC-503 | Suy ra từ hành vi | KB-503 |
| YC-504 | Suy ra từ hành vi | KB-504 |
| YC-505 | Phỏng đoán | KB-505 |
| YC-506 | Có tài liệu | KB-506 |
| YC-507 | Suy ra từ hành vi | KB-507 |
| YC-508 | Phỏng đoán | KB-508 |
| YC-509 | Suy ra từ hành vi | KB-509 |
| YC-510 | Có tài liệu | KB-510 |
| YC-511 | Có tài liệu | KB-511 |
| YC-512 | Phỏng đoán | KB-512 |
| YC-513 | Có tài liệu | KB-513 |
| YC-514 | Phỏng đoán | KB-514 |
| YC-515 | Suy ra từ hành vi | KB-515 |
| YC-516 | Có tài liệu | KB-516 |
| YC-517 | Suy ra từ hành vi | KB-517 |

17 trên 17 YC có ít nhất một KB. Không có YC nào bị bỏ.

## 3. Bảng phủ US → AC → KB

| US | AC | KB |
|---|---|---|
| US-501 | AC1 | KB-501 |
| US-501 | AC2 | KB-502 |
| US-501 | AC3 | KB-503 |
| US-501 | AC4 | KB-503 |
| US-502 | AC1 | KB-504 |
| US-502 | AC2 | KB-504 |
| US-502 | AC3 | KB-505 |
| US-502 | AC4 | KB-503 |
| US-503 | AC1 | KB-506, KB-509 |
| US-503 | AC2 | KB-507 |
| US-503 | AC3 | KB-507 |
| US-503 | AC4 | KB-508 |
| US-503 | AC5 | KB-509 |
| US-504 | AC1 | KB-510 |
| US-504 | AC2 | KB-511 |
| US-504 | AC3 | KB-511 |
| US-504 | AC4 | KB-512 |
| US-504 | AC5 | KB-515 |
| US-505 | AC1 | KB-513 |
| US-505 | AC2 | KB-514 |
| US-505 | AC3 | KB-514 |
| US-505 | AC4 | KB-515 |
| US-506 | AC1 | KB-516 |
| US-506 | AC2 | KB-516 |
| US-506 | AC3 | KB-516 |
| US-506 | AC4 | KB-517, KB-509 (phần customer bị chặn) |

26 trên 26 AC của 6 Story có ít nhất một KB.

## 4. Tổng số ca dự kiến

Cụm C5 có 17 kịch bản với tổng 31 ca dự kiến, đã rút gọn từ 49 ca theo yêu cầu của Đăng ngày 19/12/2026. Chia theo ưu tiên, 10 kịch bản mức Cao có 20 ca, 7 kịch bản mức Trung bình có 11 ca. Chia theo kỹ thuật chính:

| Kỹ thuật chính | KB | Số ca |
|---|---|---|
| Chuyển trạng thái | KB-504, 507, 508, 511, 512, 513, 514 | 14 |
| Bảng quyết định | KB-503, 505, 509, 515 | 8 |
| Lớp tương đương (kể cả có giá trị biên) | KB-501, 502, 506, 510, 516, 517 | 9 |

Cách rút gọn: mỗi AC vẫn giữ ít nhất một ca; gộp các bước cùng một trạng thái vào một ca; bỏ các ca đoán lỗi phụ và các ca chỉ khác nhau ở mã lỗi. Chuyển hợp lệ của đơn hàng vẫn phủ đủ 0-switch. Những ca bị bỏ được ghi ở mục 9 để làm khám phá hoặc thêm lại khi còn thời gian.

## 5. Tự kiểm

| Tiêu chí ("Xong khi" của B4 và QUY TẮC CHUNG) | Kết quả |
|---|---|
| Mọi YC của cụm có ít nhất 1 KB | Đạt, 17/17 |
| Mọi AC của mọi US trong cụm có ít nhất 1 KB | Đạt, 26/26 |
| Mỗi KB xuất phát từ một US và có Summary dạng "[KB-xxx] …" | Đạt |
| Kỹ thuật, Ưu tiên kiểm thử lấy đúng giá trị D6 | Đạt |
| Số ca dự kiến có cách tính | Đạt, mỗi KB một dòng "Cách tính" |
| Liên kết KB với US và từng YC | Đạt, ghi ở dòng "Liên kết" |
| Không có nội dung Mobile App | Đạt. Khách tự xác nhận nhận hàng không có KB vì chỉ có trên mobile |
| Mọi khẳng định có nguồn | Đạt, dẫn file:dòng, YC, NV và dòng quan sát |
| KB dựa trên YC Phỏng đoán có ghi chú | Đạt: KB-505, 508, 512, 514 |
| Kịch bản đã có trên Jira | Đạt, 17 KB, tổng Số ca dự kiến trên Jira là 31 |

## 6. Nguồn đã đọc

- Snapshot Jira `HoSo_N07/jira/snapshot/latest/` lấy 20:32 ngày 19/12/2026, gồm:
 - Story: US-501 đến US-506.
 - Yêu cầu: YC-501 đến YC-517.
 - Luật nghiệp vụ: LN-501 đến LN-504.
 - Nghi vấn: NV-501 đến NV-517.
 - Phiên khám phá: P-C5-1, P-C5-2.
- `HoSo_N07/nhap/CHUNG/B3_ke_hoach.md` mục 5 (DOC-03, đã duyệt).
- Sổ tay mục B4, D2, D3, D5, D6, D7.
- Slide `SlideLyThuyet/TaiLieuPDF/Bai3_Phuong_phap_va_Ky_thuat_kiem_thu_TLU_Master.pdf`, phần Kiểm thử chuyển trạng thái (dẫn ISTQB CTFL v4.0 mục 4.2.4) và tiêu chí phủ 0-switch.
- Mã nguồn:
 - 
 - 
 - (năm đơn mẫu)

## 7. Câu hỏi cần chốt

1. **Tổng số ca của C5 vượt phần chia trong DOC-03.** Đã xử lý ngày 19/12/2026: Đăng chọn rút gọn còn 31 ca, xem mục 4 và mục 9.
 - C5 dự kiến 49 ca, trong khi DOC-03 mục 5 dự kiến 76 ca cho cả nhóm.
 - Nếu giữ 49 ca, B10 phải chạy nhiều ca hơn trước 16:00 ngày 20/12. Đề xuất chạy 28 ca mức Cao ở lượt L1 trước.
 - Cần nhóm chốt: giữ 49 ca, hay cắt các ca mức Trung bình.
2. **Không tạo được đơn paid.**
 - Seed không có đơn paid.
 - dịch vụ hệ thống quản trị chỉ nhận pending, shipped, completed, cancelled.
 - Vì vậy chuyển paid sang cancelled của LN-501 không tạo được dữ liệu trên web. KB-504 chưa có ca cho chuyển này.
 - Cần chốt: bỏ chuyển này, hay nhờ người giữ seed thêm một đơn paid.
3. **Trường của work type Kịch bản trên Jira.** Hai trường "Kỹ thuật" và "Số ca dự kiến" có trong D3, nhưng snapshot chưa có Kịch bản nào nên chưa biết ID trường. J-PUSH cần dò ID trước khi tạo. Nếu trường chưa có, phải dừng và báo.
4. **Câu hỏi đã có từ B2b.** Kỳ vọng của YC-508, YC-512, YC-514 (NV-506, NV-510, NV-512) và quyền admin hoàn tất hộ (NV-514) vẫn chờ nhóm chốt. Bản này giữ kỳ vọng như YC đang ghi. Nếu nhóm đổi kỳ vọng thì sửa KB-508, KB-512, KB-514, KB-515.

## 8. Đã đẩy lên Jira

Đẩy lúc 2026-12-19 20:45:12 sau khi Đăng đồng ý trong khung chat. Bỏ qua bước rà soát theo quyết định của Đăng. Tạo 17 Kịch bản và 36 liên kết relates to, chi tiết từng thao tác ở `HoSo_N07/jira/nhat_ky.md`.

| Mã | Khóa Jira |
|---|---|
| KB-501 | OMNI-270 |
| KB-502 | OMNI-278 |
| KB-503 | OMNI-280 |
| KB-504 | OMNI-281 |
| KB-505 | OMNI-282 |
| KB-506 | OMNI-283 |
| KB-507 | OMNI-284 |
| KB-508 | OMNI-285 |
| KB-509 | OMNI-286 |
| KB-510 | OMNI-287 |
| KB-511 | OMNI-288 |
| KB-512 | OMNI-289 |
| KB-513 | OMNI-292 |
| KB-514 | OMNI-303 |
| KB-515 | OMNI-304 |
| KB-516 | OMNI-305 |
| KB-517 | OMNI-306 |

## 9. Ca đã bỏ khi rút gọn

Các ca sau không nằm trong 31 ca dự kiến. Ghi lại để làm kiểm thử khám phá hoặc thêm lại ở B6 nếu còn thời gian.

| KB | Ca bỏ | Căn cứ liên quan |
|---|---|---|
| KB-501 | Thứ tự đơn khi ngày tạo khác nhau | NV-501 |
| KB-502 | So người nhận và cách thanh toán với đơn 4 | NV-503 |
| KB-503 | Gọi chức năng quản lý đơn hàng bằng phiên đăng nhập customer | NV-504 |
| KB-504 | Bấm bỏ ở hộp xác nhận hủy | YC-504 |
| KB-505 | Gọi dịch vụ hệ thống hủy không có phiên đăng nhập (từ chối do chưa đăng nhập); gửi trạng thái khác cancelled (400) | YC-505 |
| KB-507 | Tách riêng từng chuyển hợp lệ (đã gộp, vẫn đủ 0-switch) | LN-502 |
| KB-508 | cancelled sang shipped qua dịch vụ hệ thống | |
| KB-509 | CSKH và thủ kho vào quản lý đơn (đã có ở KB-506, KB-517) | YC-509 |
| KB-510 | Tab đang giao của shipper2; nhãn "Thu hộ COD" của đơn banking | NV-508 |
| KB-511 | Hai shipper nhận gần đồng thời, lặp nhiều lần | NV-509 |
| KB-515 | Admin hoàn tất hộ đơn của shipper khác (chờ nhóm chốt) | NV-514 |
| KB-516 | Ô chờ xử lý sau khi hủy đơn 1 (điểm sát biên 0) | NV-515 |
| KB-517 | Customer bị chặn (đã có ở KB-509) | YC-517 |

## Lịch sử sửa

- 2026-12-19 20:46: rút gọn số ca dự kiến từ 49 xuống 31 theo yêu cầu của Đăng. Sửa "Số ca dự kiến" và "Cách tính" của 14 KB, mục 4, mục 5, câu hỏi số 1, thêm mục 9. Đã đẩy phần sửa lên Jira lúc 2026-12-19 20:50:01 (14 thao tác sửa, Đăng đồng ý trong khung chat).
- 19/12/2026: Bỏ "Đoán lỗi" khỏi trường Kỹ thuật của KB-501, 503, 510, 511 vì ca đoán lỗi đã bỏ khi rút gọn; đã sửa trên Jira.