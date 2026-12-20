---
buoc: B2c
cum: C7
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B2c – User Story – Cụm C7 (Đánh giá & chat hỗ trợ)

> Parent chung: Epic `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`). Assignee: `Phan Anh Nguyễn` (Nguyễn Phan Anh). Labels: `c7`.
> Mọi tiêu chí chấp nhận (AC) chỉ viết lại từ `YC-701`–`YC-709` và `LN-701`–`LN-703` đã đẩy Jira (`OMNI-217`–`OMNI-235`).

---

## 1. Bảng quyết định theo backlog (`cau_hinh_nhom.md` mục 9.2)

| Mã backlog | Quyết định | Lý do |
|---|---|---|
| `US-701` | Giữ | Đầy đủ căn cứ từ `YC-701`, `YC-702`, `YC-703`, `LN-701` và quan sát `P-C7-1`. |
| `US-702` | Giữ | Đầy đủ căn cứ từ `YC-704`, `YC-705`, `YC-706`, `LN-702`, `LN-703` và quan sát `P-C7-2`. |
| `US-703` | Giữ | Đầy đủ căn cứ từ `YC-707`, `YC-708`, `YC-709`, `LN-702`, `LN-703` và quan sát `P-C7-2`. |

---

## 2. Danh sách User Story (3 Story: `US-701` → `US-703`)

### US-701
- **Work type:** Story
- **Summary:** `[US-701] Là customer, tôi muốn đánh giá sản phẩm từ chi tiết đơn hàng đã hoàn thành và xem đánh giá hiển thị trên trang sản phẩm`
- **Trường = giá trị:** `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`)
- **Labels:** `c7`
- **Description:**
 - **Câu chuyện:** Là customer, tôi muốn gửi đánh giá (1–5 sao và nhận xét) cho sản phẩm từ chi tiết đơn hàng đã hoàn thành trên trang chi tiết đơn hàng, để chia sẻ trải nghiệm mua hàng hiển thị công khai trên trang chi tiết sản phẩm.
 - **Tiêu chí chấp nhận:**
 - `US-701-AC1` *(Luồng chính)*: Cho trước customer có đơn hàng ở trạng thái `completed` với sản phẩm chưa đánh giá – Khi mở trang chi tiết đơn hàng, bấm `"Viết đánh giá"`, chọn 1–5 sao, nhập nhận xét hợp lệ và bấm `"Gửi đánh giá"` (chức năng đánh giá sản phẩm) – Thì hệ thống báo thành công, đổi nút thành `"Đã đánh giá"`, đồng thời hiển thị đánh giá và cập nhật điểm trung bình công khai trên trang chi tiết sản phẩm (chức năng đánh giá sản phẩm) (`YC-701`, `LN-701`).
 - `US-701-AC2` *(Biên/lỗi – dữ liệu nhập)*: Cho trước customer gửi đánh giá qua giao diện hoặc chức năng đánh giá sản phẩm – Khi để thiếu trường, nhập nhận xét rỗng/toàn khoảng trắng, chọn `rating` ngoài `[1, 5]` (VD `0`, `6`) hoặc `order_id` không tồn tại – Thì hệ thống từ chối kèm thông báo lỗi trên UI hoặc HTTP `400` trên dịch vụ hệ thống (`YC-702`, `LN-701`).
 - `US-701-AC3` *(Biên/lỗi – trùng lặp)*: Cho trước customer đã đánh giá sản phẩm trong một đơn hàng – Khi gọi lại chức năng đánh giá sản phẩm cho cùng `(user, product, order)` – Thì backend từ chối với HTTP `400` (`YC-702`, `LN-701`).
 - `US-701-AC4` *(Biên/lỗi – trạng thái đơn)*: Cho trước đơn hàng ở trạng thái chưa hoàn thành (`pending`, `shipped`, `cancelled`) – Khi mở trang chi tiết đơn hàng hoặc thực hiện chức năng đánh giá sản phẩm – Thì giao diện không hiện nút `"Viết đánh giá"` và backend phải từ chối yêu cầu đánh giá (`YC-701`, `YC-703`, `LN-701`).
 - `US-701-AC5` *(Phân quyền)*: Cho trước khách chưa đăng nhập thực hiện chức năng đánh giá sản phẩm – Thì bị từ chối HTTP `từ chối do chưa đăng nhập` (trong khi chức năng đánh giá sản phẩm vẫn mở công khai); Khi người dùng gửi đánh giá cho đơn không thuộc `req.user.id` hoặc không phải vai `customer` – Thì backend phải từ chối (`YC-701`, `YC-703`).
 - **Trang / chức năng dịch vụ:** trang chi tiết đơn hàng, trang chi tiết sản phẩm · chức năng đánh giá sản phẩm, chức năng đánh giá sản phẩm
 - **Ngoài phạm vi:** Mobile App; sửa hoặc xoá đánh giá (web không có chức năng).
 - **Nghi vấn liên quan:** `NV-701`, `NV-702`, `NV-703`.
 - **Nguồn:** README mục Kiến trúc; CNPM mục 2.1a (tr. 7), mục 4.2 (tr. 19), mục 4.3 (tr. 20); Quan sát `P-C7-1` dòng 1–9;.

### US-702
- **Work type:** Story
- **Summary:** `[US-702] Là customer, tôi muốn chat trực tuyến với bộ phận hỗ trợ qua hộp chat nổi trên WebClient`
- **Trường = giá trị:** `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`)
- **Labels:** `c7`
- **Description:**
 - **Câu chuyện:** Là customer (hoặc VIP), tôi muốn mở hộp chat nổi hộp chat hỗ trợ nổi trên WebClient để gửi câu hỏi, xem lịch sử hội thoại và nhận phản hồi tự động từ CSKH, để được hỗ trợ kịp thời trong quá trình mua sắm.
 - **Tiêu chí chấp nhận:**
 - `US-702-AC1` *(Luồng chính)*: Cho trước customer/VIP đã đăng nhập trên WebClient – Khi mở hộp chat hỗ trợ nổi, nhập tin nhắn hợp lệ (bao gồm ký tự đặc biệt/HTML) và bấm gửi (chức năng chat hỗ trợ trực tuyến, `receiver_id: null`) – Thì tin nhắn hiển thị an toàn dạng văn bản kèm giờ gửi và vẫn giữ nguyên sau khi tải lại trang (`YC-704`, `LN-702`).
 - `US-702-AC2` *(Luồng chính – tự động làm mới định kỳ & badge)*: Cho trước CSKH/Admin gửi phản hồi cho customer – Khi customer đang mở hộp chat hỗ trợ nổi – Thì tin nhắn tự động xuất hiện qua tự động làm mới định kỳ không cần F5; Khi customer đang đóng hộp chat hỗ trợ nổi – Thì nút chat nổi hiển thị badge đếm số tin chưa đọc và mất badge khi mở khung chat (`YC-705`).
 - `US-702-AC3` *(Biên/lỗi)*: Cho trước customer mở hộp chat hỗ trợ nổi hoặc thực hiện chức năng chat hỗ trợ trực tuyến – Khi nội dung tin nhắn rỗng hoặc toàn khoảng trắng (`" "`) – Thì nút gửi trên UI bị vô hiệu hoá và dịch vụ hệ thống trả HTTP `400` (`YC-704`, `LN-702`).
 - `US-702-AC4` *(Phân quyền)*: Cho trước khách chưa đăng nhập – Khi mở hộp chat hỗ trợ nổi thì chỉ hiện thông báo yêu cầu đăng nhập kèm link trang đăng nhập (không có ô nhập) và gọi dịch vụ hệ thống không phiên đăng nhập bị HTTP `từ chối do chưa đăng nhập`; Khi customer thực hiện chức năng chat hỗ trợ trực tuyến của người khác hoặc gửi chức năng chat hỗ trợ trực tuyến kèm `receiver_id` khác `null` – Thì backend từ chối HTTP `từ chối do không đủ quyền` (`YC-706`, `LN-703`).
 - **Trang / chức năng dịch vụ:** (mọi trang WebClient) · chức năng chat hỗ trợ trực tuyến, chức năng chat hỗ trợ trực tuyến
 - **Ngoài phạm vi:** Mobile App; chat theo sản phẩm (chức năng chat theo sản phẩm, chức năng gửi tin nhắn theo sản phẩm, danh sách hội thoại theo sản phẩm – mục 9.3).
 - **Nghi vấn liên quan:** `NV-704`.
 - **Nguồn:** README mục Tính năng nổi bật; CNPM mục 1.2 (tr. 5), mục 2.1a (tr. 7), mục 2.2 (tr. 9), mục 4.3 (tr. 20); Quan sát `P-C7-2` dòng 1–2, 4–5, 7–8;.

### US-703
- **Work type:** Story
- **Summary:** `[US-703] Là CSKHtrang quản trị WebAdmin, tôi muốn xem danh sách phiên chat hỗ trợ và trả lời trực tiếp cho khách hàng trên WebAdmin`
- **Trường = giá trị:** `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C7] Đánh giá & chat hỗ trợ` (`OMNI-66`)
- **Labels:** `c7`
- **Description:**
 - **Câu chuyện:** Là CSKHtrang quản trị WebAdmin, tôi muốn xem toàn bộ phiên chat của khách hàng, tìm kiếm theo tên, theo dõi tin chưa đọc và gửi phản hồi tại trang hỗ trợ chat CSKH, để giải đáp yêu cầu khách hàng nhanh chóng.
 - **Tiêu chí chấp nhận:**
 - `US-703-AC1` *(Luồng chính)*: Cho trước `cskh` hoặc `admin` đã đăng nhập WebAdmin và mở trang hỗ trợ chat CSKH – Khi có khách hàng gửi tin hỗ trợ – Thì danh sách phiên hiển thị đúng thứ tự tin mới nhất lên trên kèm badge `unread_count`; tìm kiếm theo tên khách không phân biệt hoa thường; bấm chọn phiên thì tải đủ lịch sử và xoá badge chưa đọc (`YC-707`, `LN-702`).
 - `US-703-AC2` *(Luồng chính)*: Cho trước `cskh` hoặc `admin` đang mở một phiên khách hàng trên trang hỗ trợ chat CSKH – Khi nhập phản hồi hợp lệ và gửi (chức năng chat hỗ trợ trực tuyến kèm `receiver_id = customer_id`) – Thì tin nhắn hiện ngay trong khung chat, cập nhật preview ở danh sách phiên và đồng bộ sang hộp chat hỗ trợ nổi của khách (`YC-708`, `LN-702`).
 - `US-703-AC3` *(Biên/lỗi)*: Cho trước `cskhtrang chủadmin` tìm từ khoá không khớp khách hàng nào hoặc gửi tin nhắn rỗng/khoảng trắng – Khi thao tác – Thì hiển thị thông báo `"Không tìm thấy cuộc trò chuyện nào"` cho tìm kiếm, và chặn gửi tin nhắn rỗng trên UI/dịch vụ hệ thống (`400`) (`YC-707`, `YC-708`, `LN-702`).
 - `US-703-AC4` *(Phân quyền)*: Cho trước tài khoản vai `shipper`, `thukho` hoặc `customer` – Khi mở WebAdmin (Sidebar ẩn mục `CSKH Chat`) hoặc thực hiện chức năng chat hỗ trợ trực tuyến – Thì backend từ chối HTTP `từ chối do không đủ quyền`; Khi chưa đăng nhập gọi dịch vụ hệ thống thì bị từ chối HTTP `từ chối do chưa đăng nhập` (`YC-709`, `LN-703`).
 - **Trang / chức năng dịch vụ:** trang hỗ trợ chat CSKH · chức năng chat hỗ trợ trực tuyến, chức năng chat hỗ trợ trực tuyến, chức năng chat hỗ trợ trực tuyến
 - **Ngoài phạm vi:** Mobile App; chat theo sản phẩm (chức năng chat theo sản phẩm, chức năng gửi tin nhắn theo sản phẩm, danh sách hội thoại theo sản phẩm – mục 9.3).
 - **Nghi vấn liên quan:** `NV-705`.
 - **Nguồn:** README mục Tính năng nổi bật; CNPM mục 2.1b (tr. 8), mục 4.3 (tr. 21), mục 5.2 (tr. 23); Quan sát `P-C7-2` dòng 3–8;.

---

## 3. Kiểm tra INVEST

| US | Độc lập (I) | Thương lượng được (N) | Có giá trị (V) | Ước lượng được (E) | Nhỏ (S) | Kiểm thử được (T) | Ghi chú |
|---|---|---|---|---|---|---|---|
| `US-701` | Đạt | Đạt | Đạt | Đạt | Đạt (5 AC) | Đạt | Luồng đánh giá đơn hoàn thành tách biệt, kiểm rõ UI và dịch vụ hệ thống |
| `US-702` | Đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt | Phía khách hàng trên hộp chat hỗ trợ nổi, kiểm được tự động làm mới định kỳ, XSS và `401trang chủ403` |
| `US-703` | Đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt | Phía CSKH/Admin trên trang hỗ trợ chat CSKH, kiểm được tìm kiếm, phản hồi và RBAC |

---

## 4. Liên kết cần tạo trên Jira

| Nguồn | Loại liên kết | Đích |
|---|---|---|
| `US-701` | `relates to` | `YC-701`, `YC-702`, `YC-703`, `P-C7-1` |
| `US-702` | `relates to` | `YC-704`, `YC-705`, `YC-706`, `P-C7-2` |
| `US-703` | `relates to` | `YC-707`, `YC-708`, `YC-709`, `P-C7-2` |

---

## 5. Bảng phủ YC → US (Cụm C7)

| Mã YC | Loại YC | Thuộc Story |
|---|---|---|
| `YC-701` | Chức năng | `US-701` |
| `YC-702` | Luật nghiệp vụ | `US-701` |
| `YC-703` | Bảo mật và phân quyền | `US-701` |
| `YC-704` | Chức năng | `US-702` |
| `YC-705` | Giao diện | `US-702` |
| `YC-706` | Bảo mật và phân quyền | `US-702` |
| `YC-707` | Chức năng | `US-703` |
| `YC-708` | Chức năng | `US-703` |
| `YC-709` | Bảo mật và phân quyền | `US-703` |

---

## 6. Thống kê, tự kiểm & câu hỏi cần chốt

- **Thống kê:** `3` User Story (`US-701`–`US-703`) · `13` AC (`US-701`: 5, `US-702`: 4, `US-703`: 4) · YC được phủ: **`9/9` (100%)**.
- **Tự kiểm:** Mọi Story có 4–5 AC, đủ 3 loại AC bắt buộc (luồng chính, biên/lỗi, phân quyền); mọi AC chỉ trích `YC-701`–`YC-709` / `LN-701`–`LN-703` đã có; không có Mobile App hay chat sản phẩm (mục 9.3); INVEST đạt 3/3.
- **Nguồn đã đọc:** `HoSo_N07/cau_hinh_nhom.md` (mục 1, 2, 9), `HoSo_N07/nhap/C7/B2b_yeu_cau.md` (`DA_DAY_JIRA`), `B2a_hien_chuong.md`, `B2a_ghi_chep_P-C7-1.md`, `B2a_ghi_chep_P-C7-2.md`.
- **Câu hỏi cần chốt:** Không có (mọi YC cần thiết cho AC luồng chính, biên/lỗi, phân quyền đều đã có đủ ở B2b).
