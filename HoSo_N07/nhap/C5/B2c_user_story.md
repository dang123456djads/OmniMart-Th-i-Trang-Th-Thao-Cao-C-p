---
buoc: B2c
cum: C5
nguoi_viet: Đặng Hải Đăng
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# B2c – User Story – Cụm C5 Vòng đời đơn hàng

Mọi Story dưới đây có work type Story, Parent là Epic `[C5] Vòng đời đơn hàng` (OMNI-64), Assignee là Đặng Hải Đăng, Labels là `c5`. Tiêu chí chấp nhận chỉ viết lại từ YC và LN trong `B2b_yeu_cau.md` (đã DA_DAY_JIRA), không thêm hành vi mới. AC dựa trên YC mức Phỏng đoán có ghi chú riêng ở cuối AC.

## 1. Quyết định theo backlog (cau_hinh_nhom.md mục 9.2)

| Mã backlog | Quyết định | Lý do |
|---|---|---|
| US-501 | Sửa | Giữ mục tiêu, đổi "khách" thành "customer" cho đúng vai được xem đơn. Căn cứ YC-501, YC-502, YC-503. |
| US-502 | Giữ | Căn cứ YC-503, YC-504, YC-505 và LN-501. Hủy đơn paid chưa thử được vì seed không có đơn paid, xem câu hỏi số 2. |
| US-503 | Giữ | Căn cứ YC-506 đến YC-509 và LN-502. |
| US-504 | Giữ | Căn cứ YC-510, YC-511, YC-512, YC-515 và LN-503. |
| US-505 | Giữ | Căn cứ YC-513, YC-514, YC-515 và LN-504. |
| US-506 | Giữ | Căn cứ YC-516, YC-517. |

Không thêm, tách, gộp hay bỏ Story nào: mỗi Story có 4 hoặc 5 AC, nằm trong khoảng 3 đến 6, và mọi YC của cụm đều thuộc một Story trong backlog. Không viết Story cho việc khách tự xác nhận nhận hàng (mục 9.3).

## 2. Danh sách User Story

### [US-501] Là customer, tôi muốn xem lịch sử và chi tiết đơn hàng của mình
Ưu tiên kiểm thử: Cao.

**Câu chuyện.** Là customer, tôi muốn xem danh sách đơn hàng của mình và mở chi tiết từng đơn trên web, để biết đơn đang ở trạng thái nào và đã mua những gì.

**Tiêu chí chấp nhận.**

- US-501-AC1 (luồng chính). Cho trước đã chạy và customer@gmail.com đã đăng nhập WebClient – Khi mở trang danh sách đơn hàng – Thì thấy đủ bốn đơn của mình, mỗi đơn có mã, ngày đặt, trạng thái và tổng tiền, đơn mới nhất đứng trước (YC-501).
- US-501-AC2 (luồng chính). Cho trước customer đã đăng nhập – Khi mở chi tiết đơn hàng rồi chi tiết đơn hàng – Thì thấy trạng thái, từng sản phẩm với size, màu, đơn giá, số lượng, phần tạm tính và tổng cộng; đơn 3 đã hoàn thành có nút "Viết đánh giá" và không có nút hủy (YC-502).
- US-501-AC3 (biên/lỗi). Cho trước customer đã đăng nhập – Khi gõ thẳng chi tiết đơn hàng (đơn của vip) – Thì trang không hiện chi tiết đơn 5 (YC-503).
- US-501-AC4 (phân quyền). Cho trước chưa đăng nhập – Khi mở trang danh sách đơn hàng hoặc chi tiết đơn hàng – Thì bị chuyển về trang đăng nhập (YC-503).

**Trang và chức năng dịch vụ.** trang danh sách đơn hàng, trang chi tiết đơn hàng. chức năng quản lý đơn hàng, chức năng quản lý đơn hàng.

**Ngoài phạm vi.** Khách tự xác nhận nhận hàng (chức năng quản lý đơn hàng, mục 9.3). Mobile App.

**Nghi vấn liên quan.** NV-501 (thứ tự và nhãn danh sách không ổn định), NV-502 (phí ship ghi "Miễn phí"), NV-503 (thông tin nhận hàng ghi cứng), NV-504 (dịch vụ hệ thống trả 200 với đơn của người khác).

**Nguồn.** CNPM phần Quản lý đơn hàng của khách.. Quan sát P-C5-1 dòng 1, 2, 4, 5, 6.

### [US-502] Là customer, tôi muốn hủy đơn đang chờ xử lý hoặc đã thanh toán
Ưu tiên kiểm thử: Cao.

**Câu chuyện.** Là customer, tôi muốn tự hủy đơn khi đơn chưa được giao, để không phải nhận hàng mình không cần nữa.

**Tiêu chí chấp nhận.**

- US-502-AC1 (luồng chính). Cho trước customer đã đăng nhập và đơn 1 đang chờ xử lý – Khi bấm "Hủy đơn hàng" ở trang danh sách đơn hàng và xác nhận – Thì thấy hộp hỏi "Bạn có chắc chắn muốn hủy đơn hàng #1? Thao tác này không thể hoàn tác.", sau đó báo "Đơn hàng đã được hủy" và đơn 1 hiện "Đã hủy" ở cả trang danh sách đơn hàng lẫn trang hồ sơ cá nhân (YC-504 / LN-501).
- US-502-AC2 (biên/lỗi). Cho trước customer có đơn 2 đang giao, đơn 3 đã hoàn thành, đơn 4 đã hủy – Khi xem ba đơn này ở trang danh sách đơn hàng và trang chi tiết – Thì không đơn nào có nút hủy (YC-504 / LN-501).
- US-502-AC3 (phân quyền). Cho trước customer đã đăng nhập – Khi gọi dịch vụ hệ thống hủy đơn 5 của vip – Thì bị từ chối với từ chối do không đủ quyền và thông báo "Không phải đơn hàng của bạn" (YC-505 / LN-501) (Phỏng đoán – chưa có quan sát, xem câu hỏi số 1).
- US-502-AC4 (phân quyền). Cho trước chưa đăng nhập – Khi mở trang danh sách đơn hàng để tìm nút hủy – Thì bị chuyển về trang đăng nhập (YC-503).

**Trang và chức năng dịch vụ.** trang danh sách đơn hàng, trang chi tiết đơn hàng, trang hồ sơ cá nhân (tab Đơn hàng của tôi). chức năng quản lý đơn hàng.

**Ngoài phạm vi.** Mobile App.

**Nghi vấn liên quan.** NV-501 (thứ tự và nhãn ở trang danh sách đơn hàng và trang hồ sơ cá nhân khác nhau), NV-506 (đơn bị admin đưa về pending lại có nút hủy dù đã thanh toán).

**Nguồn.**. Quan sát P-C5-1 dòng 1, 3, 5, 7, 8.

### [US-503] Là admin, CSKH hoặc thủ kho, tôi muốn xem và đổi trạng thái đơn
Ưu tiên kiểm thử: Cao.

**Câu chuyện.** Là admin, CSKH hoặc thủ kho, tôi muốn tìm đơn và chuyển đơn sang bước xử lý tiếp theo trên WebAdmin, để đơn đi đúng luồng từ chờ xử lý tới giao xong hoặc hủy.

**Tiêu chí chấp nhận.**

- US-503-AC1 (luồng chính). Cho trước dang@gmail.com, cskh@gmail.com hoặc thukho@gmail.com đã đăng nhập WebAdmin – Khi mở trang quản lý đơn hàng, tìm "3" rồi tìm "customer" và "Customer" – Thì thấy đơn của mọi khách; tìm "3" ra đơn #3, tìm "customer" hay "Customer" đều ra bốn đơn của customer (YC-506).
- US-503-AC2 (luồng chính). Cho trước admin mở chi tiết một đơn đang chờ xử lý và một đơn đang giao – Khi xem nút rồi bấm "Hủy đơn" ở đơn đang giao – Thì đơn chờ xử lý có "Xác nhận & Giao hàng" và "Hủy đơn", đơn đang giao có "Giao hàng thành công" và "Hủy đơn"; bấm xong hệ thống báo "Cập nhật trạng thái thành công!" và trạng thái mới hiện ngay (YC-507 / LN-502).
- US-503-AC3 (biên/lỗi). Cho trước đơn 3 đã hoàn thành – Khi admin mở chi tiết đơn 3 – Thì chỉ còn tiêu đề "Cập nhật trạng thái", không có nút đổi trạng thái nào (YC-507 / LN-502).
- US-503-AC4 (biên/lỗi). Cho trước đơn 3 đã hoàn thành – Khi admin gọi dịch vụ hệ thống đổi đơn 3 về pending – Thì bị từ chối và đơn vẫn completed (YC-508 / LN-502) (Phỏng đoán – NV-506).
- US-503-AC5 (phân quyền). Cho trước shipper@gmail.com và customer@gmail.com – Khi shipper xem menu WebAdmin và customer đăng nhập WebAdmin – Thì shipper không thấy mục "Đơn hàng" và dịch vụ hệ thống quản lý đơn từ chối shipper; customer không vào được trang nào và vẫn ở trang đăng nhập (YC-509).

**Trang và chức năng dịch vụ.** trang quản lý đơn hàng. chức năng quản lý đơn hàng, chức năng quản lý đơn hàng.

**Ngoài phạm vi.** Mobile App.

**Nghi vấn liên quan.** NV-505 (customer bị chặn mà không có thông báo), NV-506 (backend cho lùi trạng thái, ), NV-507 (shipper gõ thẳng trang quản lý đơn hàng vẫn mở được khung trang).

**Nguồn.** CNPM phần Quản lý đơn hàng của WebAdmin.. Quan sát P-C5-1 dòng 9, 11 đến 14; P-C5-2 dòng 10, 12, 27.

### [US-504] Là shipper, tôi muốn nhận đơn đang chờ giao
Ưu tiên kiểm thử: Cao.

**Câu chuyện.** Là shipper, tôi muốn xem các đơn chưa ai nhận và nhận đơn về mình trên cổng shipper, để biết mình phải đi giao đơn nào.

**Tiêu chí chấp nhận.**

- US-504-AC1 (luồng chính). Cho trước đã chạy và shipper@gmail.com đã đăng nhập WebAdmin – Khi mở Cổng Shipper, tab "Đơn hàng chờ nhận" – Thì thấy đơn 1 và đơn 5, mỗi đơn có tên, số điện thoại, địa chỉ người nhận, tổng tiền và hình thức thanh toán; đơn 4 đã hủy không hiện (YC-510).
- US-504-AC2 (luồng chính). Cho trước shipper đang xem đơn 1 trong tab chờ nhận – Khi bấm "Nhận giao đơn này" – Thì hệ thống báo "Bạn đã nhận giao đơn hàng thành công! Hãy chuẩn bị đi giao.", đơn 1 sang tab đang giao của shipper, admin thấy đơn 1 "Đang giao" và shipper2 không còn thấy đơn 1 trong danh sách chờ (YC-511 / LN-503).
- US-504-AC3 (biên/lỗi). Cho trước một đơn đã có shipper nhận – Khi shipper khác hoặc admin gọi nhận đơn đó – Thì bị từ chối với mã 400 và thông báo "Đơn hàng này đã có shipper khác nhận giao từ trước" (YC-511 / LN-503).
- US-504-AC4 (biên/lỗi). Cho trước đơn 4 đã hủy và đơn 9999 không tồn tại – Khi shipper gọi nhận hai đơn này – Thì đơn 4 bị từ chối và vẫn cancelled, đơn 9999 trả không tìm thấy dữ liệu (YC-512 / LN-503) (Phỏng đoán – NV-510, NV-511).
- US-504-AC5 (phân quyền). Cho trước cskh@gmail.com đã đăng nhập WebAdmin – Khi xem menu và gọi dịch vụ hệ thống lấy danh sách đơn chờ nhận – Thì không thấy mục "Shipper Portal" (chỉ shipper và admin thấy) và dịch vụ hệ thống trả từ chối do không đủ quyền (YC-515).

**Trang và chức năng dịch vụ.** Cổng Shipper. chức năng giao hàng của shipper, chức năng giao hàng của shipper.

**Ngoài phạm vi.** Mobile App.

**Nghi vấn liên quan.** NV-507 (CSKH gõ thẳng Cổng Shipper vẫn mở khung trang với hai thông báo trái nhau), NV-508 (đơn chuyển khoản ghi "Thu hộ COD"), NV-509 (hai shipper nhận cùng lúc, ), NV-510 (nhận được đơn đã hủy, ), NV-511 (mã 442, ).

**Nguồn.** CNPM phần Cổng Giao vận.. Quan sát P-C5-2 dòng 1 đến 6, 15, 16, 18, 21.

### [US-505] Là shipper, tôi muốn hoàn tất đơn mình đang giao
Ưu tiên kiểm thử: Cao.

**Câu chuyện.** Là shipper, tôi muốn đánh dấu đơn đã giao xong trên cổng shipper, để admin và khách biết đơn đã hoàn thành.

**Tiêu chí chấp nhận.**

- US-505-AC1 (luồng chính). Cho trước shipper đã nhận đơn 1 và đơn 1 nằm trong tab "Đang đi giao" – Khi bấm "Đã giao thành công" – Thì hệ thống báo "Tuyệt vời! Đã cập nhật giao hàng thành công.", đơn và thanh toán chuyển sang completed, đơn rời tab đang giao, admin và customer đều thấy "Hoàn thành" (YC-513 / LN-504).
- US-505-AC2 (biên/lỗi). Cho trước admin đã hủy một đơn đang giao mà trang shipper chưa tải lại – Khi shipper bấm "Đã giao thành công" ở đơn đó trên trang cũ – Thì bị từ chối và đơn vẫn cancelled (YC-514 / LN-504) (Phỏng đoán – NV-512).
- US-505-AC3 (biên/lỗi). Cho trước một đơn đang chờ xử lý đã gắn shipper – Khi shipper gọi dịch vụ hệ thống hoàn tất đơn đó – Thì bị từ chối và đơn không chuyển sang completed (YC-514 / LN-504) (Phỏng đoán – NV-513).
- US-505-AC4 (phân quyền). Cho trước đơn 2 do shipper@gmail.com nhận – Khi shipper2@gmail.com gọi dịch vụ hệ thống hoàn tất đơn 2, và CSKH gọi dịch vụ hệ thống của cổng shipper – Thì shipper2 bị từ chối từ chối do không đủ quyền với thông báo "Bạn không có quyền xử lý đơn hàng này", CSKH bị từ chối từ chối do không đủ quyền (YC-515 / LN-504).

**Trang và chức năng dịch vụ.** Cổng Shipper (tab Đang đi giao). chức năng giao hàng của shipper, chức năng giao hàng của shipper.

**Ngoài phạm vi.** Khách tự xác nhận nhận hàng (mục 9.3). Mobile App.

**Nghi vấn liên quan.** NV-512 (hoàn tất được đơn admin đã hủy), NV-513 (hoàn tất được đơn đang chờ, ), NV-514 (admin hoàn tất hộ đơn của shipper khác).

**Nguồn.** CNPM phần Cổng Giao vận.. Quan sát P-C5-2 dòng 7, 8, 9, 12 đến 14, 18, 22, 32.

### [US-506] Là nhân viên WebAdmin, tôi muốn xem dashboard tổng quan
Ưu tiên kiểm thử: Trung bình.

**Câu chuyện.** Là admin, CSKH, thủ kho hoặc shipper, tôi muốn xem số liệu đơn hàng và doanh thu trên trang tổng quan, để nắm nhanh tình hình bán hàng và số đơn cần xử lý.

**Tiêu chí chấp nhận.**

- US-506-AC1 (luồng chính). Cho trước dang@gmail.com đã đăng nhập WebAdmin – Khi mở trang quản trị WebAdmin – Thì thấy các ô doanh thu, tổng số đơn, số đơn chờ xử lý, số đơn thành công và biểu đồ doanh thu 7 ngày (YC-516).
- US-506-AC2 (biên/lỗi). Cho trước đã chạy có đơn 1 và đơn 5 đang chờ xử lý – Khi admin mở trang quản trị WebAdmin – Thì ô "Đơn hàng chờ xử lý" ghi 2, bằng số đơn pending hiện có (YC-516).
- US-506-AC3 (biên/lỗi). Cho trước khách vừa hủy đơn 1 và chỉ đơn 3 đã hoàn thành – Khi admin mở trang quản trị WebAdmin – Thì ô "Doanh thu" bằng tổng tiền các đơn completed, tức 330,000₫, không cộng đơn đã hủy (YC-516).
- US-506-AC4 (phân quyền). Cho trước cskh@gmail.com, thukho@gmail.com, shipper@gmail.com và customer@gmail.com – Khi lần lượt đăng nhập WebAdmin – Thì ba vai nhân viên vào được trang quản trị WebAdmin và thấy cùng bộ số liệu; customer không vào được WebAdmin (YC-517).

**Trang và chức năng dịch vụ.** trang quản trị WebAdmin. chức năng tổng quan quản trị.

**Ngoài phạm vi.** Mobile App.

**Nghi vấn liên quan.** NV-515 (ô chờ xử lý luôn ghi 0), NV-516 (ô doanh thu là tổng mọi ngày, trang tải lâu), NV-517 (vai không phải admin xem được doanh thu).

**Nguồn.** CNPM phần Dashboard tổng quan.. Quan sát P-C5-1 dòng 9, 10, 16; P-C5-2 dòng 17, 26, 31.

## 3. Kiểm INVEST

| US | Độc lập | Thương lượng được | Có giá trị | Ước lượng được | Nhỏ | Kiểm thử được | Kết luận |
|---|---|---|---|---|---|---|---|
| US-501 | Đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt | Đạt |
| US-502 | Chưa đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt | Đạt có điều kiện |
| US-503 | Đạt | Đạt | Đạt | Đạt | Đạt (5 AC) | Đạt | Đạt |
| US-504 | Đạt | Đạt | Đạt | Đạt | Đạt (5 AC) | Đạt | Đạt |
| US-505 | Chưa đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt | Đạt có điều kiện |
| US-506 | Đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt | Đạt |

US-502 cần US-501 có trước, vì nút hủy nằm trên trang danh sách và chi tiết đơn. US-505 cần US-504 có trước, vì shipper chỉ hoàn tất được đơn đã nhận. Đây là phụ thuộc tự nhiên của vòng đời đơn, không tách được; khi kiểm, ca của US-502 và US-505 dùng seed để có sẵn tình trạng đầu.

## 4. Liên kết cần tạo và bảng phủ YC

### Liên kết cần tạo trên Jira

Mọi liên kết là relates to. Khoá Jira của YC và phiên khám phá lấy từ mục 7 của `B2b_yeu_cau.md`.

US-501 với YC-501, YC-502, YC-503 và P-C5-1. US-502 với YC-503, YC-504, YC-505 và P-C5-1. US-503 với YC-506, YC-507, YC-508, YC-509, P-C5-1 và P-C5-2. US-504 với YC-510, YC-511, YC-512, YC-515 và P-C5-2. US-505 với YC-513, YC-514, YC-515 và P-C5-2. US-506 với YC-516, YC-517, P-C5-1 và P-C5-2.

Tổng cộng 27 liên kết: 19 liên kết với YC và 8 liên kết với phiên khám phá.

### Bảng phủ YC sang US (17 trên 17 YC của cụm)

| Mã YC | Loại YC | Mức tin cậy | US phủ |
|---|---|---|---|
| YC-501 | Chức năng | Có tài liệu | US-501 |
| YC-502 | Chức năng | Có tài liệu | US-501 |
| YC-503 | Bảo mật và phân quyền | Suy ra từ hành vi | US-501, US-502 |
| YC-504 | Chức năng | Suy ra từ hành vi | US-502 |
| YC-505 | Bảo mật và phân quyền | Phỏng đoán | US-502 |
| YC-506 | Chức năng | Có tài liệu | US-503 |
| YC-507 | Chức năng | Suy ra từ hành vi | US-503 |
| YC-508 | Luật nghiệp vụ | Phỏng đoán | US-503 |
| YC-509 | Bảo mật và phân quyền | Suy ra từ hành vi | US-503 |
| YC-510 | Chức năng | Có tài liệu | US-504 |
| YC-511 | Chức năng | Có tài liệu | US-504 |
| YC-512 | Luật nghiệp vụ | Phỏng đoán | US-504 |
| YC-513 | Chức năng | Có tài liệu | US-505 |
| YC-514 | Luật nghiệp vụ | Phỏng đoán | US-505 |
| YC-515 | Bảo mật và phân quyền | Suy ra từ hành vi | US-504, US-505 |
| YC-516 | Chức năng | Có tài liệu | US-506 |
| YC-517 | Bảo mật và phân quyền | Suy ra từ hành vi | US-506 |

Cụm không có YC Phi chức năng nên không có YC nào để riêng.

## 5. Thống kê, tự kiểm và câu hỏi cần chốt

### Thống kê

Có 6 Story (US-501 đến US-506) với 26 AC: US-503 và US-504 mỗi Story 5 AC, bốn Story còn lại mỗi Story 4 AC. Phủ 17 trên 17 YC của cụm. Có 5 AC dựa trên YC mức Phỏng đoán: US-502-AC3, US-503-AC4, US-504-AC4, US-505-AC2, US-505-AC3. Ưu tiên kiểm thử: 5 Story Cao, 1 Story Trung bình.

### Tự kiểm

| Tiêu chí | Kết quả | Ghi chú |
|---|---|---|
| Mọi Story trong backlog 9.2 của C5 có quyết định và lý do | Đạt | 1 Sửa, 5 Giữ |
| Mỗi Story có 3 đến 6 AC | Đạt | 4 hoặc 5 AC |
| Mỗi Story có ít nhất một AC luồng chính, một AC biên/lỗi, một AC phân quyền | Đạt | Xem nhãn trong ngoặc ở từng AC |
| Mỗi AC trích YC hoặc LN có thật trong B2b | Đạt | Chỉ dùng YC-501 đến 517 và LN-501 đến 504 |
| AC không thêm hành vi ngoài YC và LN | Đạt | Số liệu cụ thể (đơn 1, 5, 330,000₫) lấy từ seed và quan sát đã dẫn trong YC |
| AC dựa trên YC Phỏng đoán có ghi chú | Đạt | Ghi "Phỏng đoán" kèm NV, riêng US-502-AC3 chưa có NV |
| Mọi YC loại Chức năng, Luật nghiệp vụ, Bảo mật và phân quyền thuộc ít nhất một Story | Đạt | 17 trên 17 |
| Vai chỉ lấy trong danh sách cho phép, không viết Story cho mục 9.3 | Đạt | customer, admin, cskh, thukho, shipper, khách chưa đăng nhập |

### Nguồn đã đọc

`cau_hinh_nhom.md` mục 1, 2, 9. Sổ tay mục B2c, D5. `B2b_yeu_cau.md`, `B2b_yeu_cau_ra_soat.md`, `B2a_hien_chuong.md`, `B2a_ghi_chep_P-C5-1.md`, `B2a_ghi_chep_P-C5-2.md` của C5. Bản B2c C2 đã DA_DAY_JIRA để theo cùng khuôn. Chưa có snapshot Jira trong `HoSo_N07/jira/snapshot/latest/`; khoá Jira lấy từ mục 7 của B2b.

### Câu hỏi cần chốt

1. US-502-AC3 dựa trên YC-505 mức Phỏng đoán, không có NV đi kèm vì chưa có quan sát nào trái với mã. Có cần gọi thử dịch vụ hệ thống hủy đơn của người khác trước B6 để nâng mức YC-505 không?
2. YC-504 nói khách hủy được cả đơn paid, nhưng seed không có đơn paid nên không có AC nào cho trường hợp này. Có thêm đơn paid vào dữ liệu thử (B8) để viết thêm AC không?
3. Bốn AC biên/lỗi về luật trạng thái đơn (US-503-AC4, US-504-AC4, US-505-AC2, US-505-AC3) và US-502-AC3 dựa trên YC Phỏng đoán. Ca kiểm thử từ các AC này chỉ kết luận được lỗi sau khi nhóm chốt kỳ vọng (câu hỏi số 3 của B2b).
4. US-506-AC2 và AC3 lấy kỳ vọng từ YC-516 (Có tài liệu), trong khi quan sát cho thấy ô chờ xử lý luôn ghi 0 (NV-515). Ca kiểm thử từ US-506-AC2 dự kiến sẽ Không đạt.
5. C5 không có Story riêng cho vai VIP. VIP xem và hủy đơn giống customer nhưng chưa có YC nào nói vậy. Để B2d kiểm vai VIP ở cụm C6, hay bổ sung YC cho C5?

## 6. Đã đẩy lên Jira

J-PUSH chạy lúc 19:20 ngày 19/12/2026 sau khi Đăng đồng ý trong chat. Đã tạo 6 Story dưới Epic OMNI-64 và 27 liên kết relates to, tất cả thành công, không có lỗi. Nhật ký ở `HoSo_N07/jira/nhat_ky.md`.

| Mã | Khóa Jira |
|---|---|
| US-501 | OMNI-190 |
| US-502 | OMNI-191 |
| US-503 | OMNI-192 |
| US-504 | OMNI-193 |
| US-505 | OMNI-194 |
| US-506 | OMNI-195 |
