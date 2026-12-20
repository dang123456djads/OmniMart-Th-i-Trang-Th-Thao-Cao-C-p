---
buoc: B2c
cum: C1
nguoi_viet: Lê Quang Trường
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B2c – User Story – Cụm C1 (Tài khoản & phân quyền)

Căn cứ: `HoSo_N07/nhap/C1/B2b_yeu_cau.md` (trang_thai `DA_DAY_JIRA`, YC-101..125 = OMNI-253..279, LN-101..106, NV-101..118, P-C1-1 = OMNI-251, P-C1-2 = OMNI-252). Tiêu chí chấp nhận chỉ viết lại từ YC/LN đã có, không thêm hành vi mới.

## 1. Bảng quyết định theo backlog (cau_hinh_nhom.md mục 9.2)

| Mã backlog | Quyết định | Lý do |
|---|---|---|
| US-101 | Sửa | Giữ mục tiêu; sửa câu chữ cho đúng hành vi quan sát: đăng ký xong được chuyển sang trang đăng nhập (`YC-101`), vai luôn là customer (`YC-105`). Căn cứ `YC-101`..`YC-105`, `P-C1-1`. |
| US-102 | Sửa | Thêm đăng xuất vào cùng Story vì cùng mục tiêu "vào/ra phiên làm việc" và chỉ có 1 YC (`YC-110`), tách riêng thì Story quá nhỏ, không đủ 3 loại AC. Giả thuyết (quên mật khẩu) thuộc mục 9.3 – chuyển xuống "Ngoài phạm vi". Căn cứ `YC-106`..`YC-111`, `P-C1-1`, `P-C1-2`. |
| US-103 | Giữ | Đủ căn cứ `YC-112`..`YC-116`, `P-C1-1`. Đổi mật khẩu (`YC-116`) để chung vì cùng trang Hồ sơ, cùng vai; ghi nghi vấn `NV-110`. |
| US-104 | Giữ | Đủ căn cứ `YC-117`..`YC-121`, `P-C1-2`. AC phân quyền mượn `YC-124` (shipper gõ trang quản lý người dùng bị dịch vụ hệ thống từ chối do không đủ quyền) – không tạo YC mới. |
| US-105 | Giữ | Đủ căn cứ `YC-122`..`YC-125`, `P-C1-2`. Story theo mục tiêu "nhân viên chỉ vào chức năng đúng vai", không phải Story theo vai hay theo "Bảo mật". |

Không có Story Thêm/Tách/Gộp/Bỏ. Không viết Story cho quên mật khẩu, sellerphân hệ gian hàng (mục 9.3).

---

## 2. Danh sách User Story (Work type: Story)

Trường chung cho mọi US: **Parent** `[C1] Tài khoản & phân quyền` (OMNI-60) · **Assignee** Lê Quang Trường · **Labels** `c1`.

### [US-101] Là khách chưa đăng nhập, tôi muốn đăng ký tài khoản → `OMNI-319`
- **Work type:** Story · **Ưu tiên kiểm thử:** Cao
- **Description:**
 - **Câu chuyện:** Là khách chưa đăng nhập, tôi muốn đăng ký tài khoản bằng họ tên, email và mật khẩu trên WebClient, để đăng nhập mua hàng và quản lý hồ sơ của mình.
 - **Tiêu chí chấp nhận:**
 - `US-101-AC1` (Luồng chính): Cho trước khách ở trang đăng ký tài khoản với email chưa có tài khoản – Khi nhập Họ tên, Email, Mật khẩu, Nhập lại mật khẩu khớp nhau và bấm đăng ký – Thì hiện toast "Đăng ký thành công! Vui lòng đăng nhập.", chuyển sang trang đăng nhập và tài khoản mới đăng nhập được ngay (`YC-101` / `LN-102`).
 - `US-101-AC2` (Biên/lỗi): Cho trước khách ở trang đăng ký tài khoản – Khi Mật khẩu và Nhập lại mật khẩu khác nhau rồi bấm đăng ký – Thì hiện toast đỏ "Mật khẩu xác nhận không khớp", vẫn ở trang đăng ký tài khoản và không có yêu cầu đăng ký nào gửi lên server (`YC-102`).
 - `US-101-AC3` (Biên/lỗi): Cho trước đã có tài khoản `customer@gmail.com` – Khi đăng ký lại bằng `customer@gmail.com` hoặc `CUSTOMER@gmail.com` – Thì không tạo tài khoản mới (thực tế: từ chối do dữ liệu không hợp lệ với email trùng nguyên chuỗi; từ chối do dữ liệu không hợp lệ với email khác chữ hoa) (`YC-103` / `LN-101`).
 - `US-101-AC4` (Biên/lỗi): Cho trước khách ở trang đăng ký tài khoản – Khi để trống một trong Họ tên, Email, Mật khẩu – Thì bị từ chối; khi nhập mật khẩu 1 ký tự hoặc tên toàn dấu cách – Thì hệ thống hiện chấp nhận (tên lưu thành chuỗi rỗng); ngưỡng độ dài mật khẩu và quy tắc tên CHƯA CÓ CĂN CỨ (`YC-104` / `LN-102`).
 - `US-101-AC5` (Phân quyền): Cho trước khách chưa đăng nhập (không có phiên đăng nhập) – Khi mở trang đăng ký tài khoản và gửi chức năng đăng ký tài khoản – Thì được phép không cần phiên đăng nhập và tài khoản tạo ra luôn có vai `customer`; người đăng ký không tự chọn được vai khác (`YC-105`).
 - **Màn hình / chức năng liên quan:** trang đăng ký tài khoản · chức năng đăng ký tài khoản
 - **Ngoài phạm vi:** Đăng ký trên Mobile App.
 - **Nghi vấn liên quan:** `NV-101` ( – email khác chữ hoa bị chặn bằng lỗi CSDL, lộ chi tiết), `NV-102` ( – không có độ dài tối thiểu mật khẩu, tên rỗng).
 - **Nguồn:** CNPM mục 2.1 a, 4.3; Quan sát `P-C1-1 17:22–17:26`, `P-C1-1 17:52:22–17:52:27`, `P-C1-1 20:24:23–20:24:42`.

### [US-102] Là người dùng đã có tài khoản, tôi muốn đăng nhập và đăng xuất → `OMNI-320`
- **Work type:** Story · **Ưu tiên kiểm thử:** Cao
- **Description:**
 - **Câu chuyện:** Là người dùng đã có tài khoản (customer, VIP, admin, cskh, thukho, shipper), tôi muốn đăng nhập bằng email và mật khẩu trên WebClient/WebAdmin và đăng xuất khi xong, để dùng các chức năng của mình và không để lại phiên trên máy.
 - **Tiêu chí chấp nhận:**
 - `US-102-AC1` (Luồng chính): Cho trước tài khoản `customer@gmail.com` đang hoạt động – Khi nhập đúng email, mật khẩu ở trang đăng nhập WebClient – Thì được cấp phiên đăng nhập, chuyển về trang chủ và Navbar hiện nút "Logout" (`YC-106` / `LN-104`).
 - `US-102-AC2` (Luồng chính): Cho trước người dùng đang đăng nhập WebClient – Khi bấm "Logout" – Thì phiên đăng nhập và thông tin người dùng bị xoá khỏi bộ nhớ trình duyệt, chuyển sang trang đăng nhập, giỏ hàng cục bộ giỏ hàng lưu trên trình duyệt được giữ (`YC-110`).
 - `US-102-AC3` (Biên/lỗi): Cho trước người dùng ở trang đăng nhập – Khi nhập sai mật khẩu hoặc email chưa đăng ký – Thì bị từ chối, ở lại trang đăng nhập; web hiện "Request failed with status code từ chối do dữ liệu không hợp lệWrong password" / "User not found" (`YC-107`).
 - `US-102-AC4` (Biên/lỗi): Cho trước tài khoản lưu là `customer@gmail.com` – Khi đăng nhập bằng `Customer@Gmail.com` với đúng mật khẩu – Thì dịch vụ hệ thống trả từ chối do dữ liệu không hợp lệ (email so khớp nguyên chuỗi) (`YC-109` / `LN-101`).
 - `US-102-AC5` (Phân quyền): Cho trước tài khoản bị khoá (`locked@gmail.com`, tài khoản đang bị khoá) – Khi đăng nhập WebClient hoặc WebAdmin bằng đúng mật khẩu – Thì bị từ chối, dịch vụ hệ thống trả từ chối đăng nhập do tài khoản bị khoá, web hiện "Request failed with status code từ chối do không đủ quyền" (`YC-108` / `LN-103`).
 - `US-102-AC6` (Phân quyền): Cho trước tài khoản `admin` hoặc `cskh` – Khi đăng nhập WebClient – Thì vào trang chủ với menu khách hàng, không có lối vào trang quản trị (`YC-111`).
 - **Màn hình / chức năng liên quan:** trang đăng nhập (WebClient, WebAdmin) · chức năng đăng nhập; Navbar Logout.
 - **Ngoài phạm vi:** Quên mật khẩu (mục 9.3, giả thuyết – chỉ ghi nhận ở `NV-107`); đăng nhập Mobile App.
 - **Nghi vấn liên quan:** `NV-103` (thông báo lỗi kỹ thuật tiếng Anh; dịch vụ hệ thống lộ email có tồn tại), `NV-104` (phân biệt chữ hoa), `NV-105` (Back sau Logout vẫn thấy hồ sơ), `NV-106` (tài khoản nội bộ vào WebClient như khách), `NV-107` (nút quên mật khẩu không tác dụng).
 - **Nguồn:** CNPM mục 3.2, 7.2 TC-001..003; Quan sát `P-C1-1 17:22–17:46`, `P-C1-1 17:52:30–17:52:33`, `P-C1-1 20:24:46–20:25:06`, `P-C1-2 20:04:16`, `P-C1-2 20:05:34–20:05:44`.

### [US-103] Là customer, tôi muốn cập nhật hồ sơ và ảnh đại diện → `OMNI-321`
- **Work type:** Story · **Ưu tiên kiểm thử:** Cao
- **Description:**
 - **Câu chuyện:** Là customer (hoặc VIP), tôi muốn sửa họ tên, số điện thoại, ảnh đại diện và mật khẩu ở trang Hồ sơ trên WebClient, để thông tin tài khoản luôn đúng.
 - **Tiêu chí chấp nhận:**
 - `US-103-AC1` (Luồng chính): Cho trước customer đã đăng nhập ở tab "Hồ sơ cá nhân" – Khi sửa Họ và tên, Số điện thoại và bấm "Lưu thay đổi" – Thì lưu qua chức năng hồ sơ cá nhân, hiện toast "Cập nhật hồ sơ thành công!"; ô Email bị khoá, không sửa được (`YC-113` / `LN-105`).
 - `US-103-AC2` (Luồng chính): Cho trước customer ở trang Hồ sơ – Khi chọn một tệp ảnh qua biểu tượng máy ảnh – Thì ảnh được tải lên kho `avatars`, hiện toast "Cập nhật ảnh đại diện thành công!" và ảnh đại diện được thay (`YC-115`).
 - `US-103-AC3` (Biên/lỗi): Cho trước customer ở tab "Hồ sơ cá nhân" – Khi để trống Họ và tên rồi lưu – Thì trình duyệt chặn bằng "Please fill out this field." và không gọi dịch vụ hệ thống; khi nhập số điện thoại `abc` – Thì hệ thống hiện vẫn lưu thành công (định dạng SĐT CHƯA CÓ CĂN CỨ) (`YC-114` / `LN-105`).
 - `US-103-AC4` (Biên/lỗi): Cho trước customer ở trang Hồ sơ – Khi mở tab "Bảo mật" – Thì có chức năng đổi mật khẩu theo CNPM; thực tế khung nội dung trống (`YC-116`, nghi vấn `NV-110`).
 - `US-103-AC5` (Phân quyền): Cho trước khách chưa đăng nhập (không có phiên đăng nhập) – Khi thực hiện chức năng hồ sơ cá nhân hoặc chức năng tải ảnh đại diện – Thì dịch vụ hệ thống trả từ chối truy cập do chưa đăng nhập; giao diện trang hồ sơ cá nhân hiện vẫn mở form, bấm Lưu không có phản hồi (`YC-112`, nghi vấn `NV-105`).
 - **Màn hình / chức năng liên quan:** trang hồ sơ cá nhân · chức năng hồ sơ cá nhân, chức năng tải ảnh đại diện
 - **Ngoài phạm vi:** Tab yêu thích (thuộc C2 – `US-203`); nâng cấp VIP (thuộc C6 – `US-601`); Mobile App.
 - **Nghi vấn liên quan:** `NV-105` (trang hồ sơ cá nhân không được bảo vệ ở giao diện), `NV-108` (SĐT không hiện lại sau F5, không kiểm định dạng), `NV-109` (nhận tệp không phải ảnh), `NV-110` (tab Bảo mật trống).
 - **Nguồn:** CNPM mục 2.1 a, 4.3, 5.1, 7.2 TC-004; Quan sát `P-C1-1 17:47–17:48`, `P-C1-1 17:52:41–17:52:49`, `P-C1-1 20:25:12–20:25:14`, `P-C1-2 20:05:57`.

### [US-104] Là admin, tôi muốn tìm, khoá/mở và đổi vai người dùng → `OMNI-322`
- **Work type:** Story · **Ưu tiên kiểm thử:** Cao
- **Description:**
 - **Câu chuyện:** Là admin, tôi muốn tìm người dùng, khoá/mở khoá tài khoản và đổi vai trên WebAdmin, để kiểm soát ai được dùng hệ thống và với quyền gì.
 - **Tiêu chí chấp nhận:**
 - `US-104-AC1` (Luồng chính): Cho trước admin `dang@gmail.com` ở trang quản lý người dùng – Khi gõ một phần email hoặc tên vào ô tìm (VD `Khách`) – Thì bảng lọc đúng người dùng khớp (4 dòng); gõ chuỗi không khớp (`zzz`) – Thì hiện "Không tìm thấy người dùng" (`YC-117`).
 - `US-104-AC2` (Luồng chính): Cho trước tài khoản `test_` đang hoạt động – Khi admin bấm "Khóa tài khoản" rồi "Mở khóa" – Thì trạng thái hoạt động tài khoản đảo ngay; lần đăng nhập ngay sau khi khoá bị chặn từ chối do không đủ quyền, sau khi mở thì đăng nhập được (`YC-118` / `LN-103`).
 - `US-104-AC3` (Biên/lỗi): Cho trước admin ở trang quản lý người dùng – Khi chọn vai khác trong ô vai của tài khoản `test_` – Thì lưu ngay qua chức năng quản lý người dùng, không hỏi xác nhận; gửi vai ngoài danh sách – Thì dịch vụ hệ thống trả từ chối do dữ liệu không hợp lệ (`YC-120` / `LN-104`).
 - `US-104-AC4` (Biên/lỗi): Cho trước tài khoản `test_` đang đăng nhập – Khi admin khoá tài khoản đó – Thì các yêu cầu tiếp theo bằng phiên đang mở (xem, sửa hồ sơ) cần bị từ chối (`YC-119` / `LN-103`) (Phỏng đoán – `NV-112`).
 - `US-104-AC5` (Biên/lỗi): Cho trước tài khoản `test_` vai shipper đang đăng nhập WebAdmin – Khi admin hạ vai về customer – Thì tài khoản cần mất quyền shipper ngay, không chờ đăng nhập lại (`YC-121` / `LN-104`) (Phỏng đoán – `NV-113`).
 - `US-104-AC6` (Phân quyền): Cho trước `shipper@gmail.com` đã đăng nhập WebAdmin – Khi gõ thẳng trang quản lý người dùng – Thì dịch vụ hệ thống trả từ chối truy cập do không đủ quyền và không có dữ liệu người dùng nào hiện ra (`YC-124` / `LN-106`).
 - **Màn hình / chức năng liên quan:** trang quản lý người dùng · chức năng quản lý người dùng, chức năng quản lý người dùng, chức năng quản lý người dùng
 - **Ngoài phạm vi:** Vai Seller và shop (mục 9.3 – chỉ ghi nhận ở `NV-114`); duyệt yêu cầu đặt lại mật khẩu (chức năng duyệt yêu cầu đặt lại mật khẩu, mục 9.3).
 - **Nghi vấn liên quan:** `NV-111` (chỉ 20 dòng, không phân trang), `NV-112`, `NV-113`, `NV-114`, `NV-115` (không hỏi xác nhận; admin tự khoá được mình), `NV-117`.
 - **Nguồn:** CNPM mục 2.1 b, 4.3; Quan sát `P-C1-2 20:04:34`, `P-C1-2 20:04:47–20:06:44`.
 - **Lưu ý dữ liệu:** chỉ khoá/đổi vai tài khoản `test_`, không dùng tài khoản seed.

### [US-105] Là nhân viên nội bộ, tôi muốn chỉ thấy và dùng chức năng đúng vai trên WebAdmin → `OMNI-323`
- **Work type:** Story · **Ưu tiên kiểm thử:** Cao
- **Description:**
 - **Câu chuyện:** Là nhân viên nội bộ (admin, cskh, thukho, shipper), tôi muốn WebAdmin chỉ cho tôi vào và hiện đúng các chức năng của vai mình, còn customer bị chặn khỏi WebAdmin, để dữ liệu quản trị không lọt ra ngoài vai được phép.
 - **Tiêu chí chấp nhận:**
 - `US-105-AC1` (Luồng chính): Cho trước nhân viên đăng nhập WebAdmin – Khi vào trang quản trị WebAdmin – Thì Sidebar hiện đúng theo vai: cskh – Tổng quan, Đơn hàng, CSKH Chat; shipper – Tổng quan, Shipper Portal; thukho – Tổng quan, Danh mục, Sản phẩm, Đơn hàng; admin – 8 mục (`YC-123` / `LN-106`).
 - `US-105-AC2` (Phân quyền): Cho trước `customer@gmail.com` (hoặc tài khoản `test_` vai seller) – Khi đăng nhập WebAdmin bằng đúng mật khẩu – Thì không vào được trang quản trị WebAdmin, bị giữ ở trang đăng nhập (`YC-122` / `LN-106`).
 - `US-105-AC3` (Biên/lỗi): Cho trước `shipper@gmail.com` hoặc `cskh@gmail.com` đã đăng nhập – Khi gõ thẳng URL trang không có trên Sidebar (trang quản lý người dùng, trang quản lý mã giảm giá, trang quản lý sản phẩm) – Thì dịch vụ hệ thống của trang trả từ chối truy cập do không đủ quyền và không có dữ liệu nào hiện ra (`YC-124` / `LN-106`).
 - `US-105-AC4` (Phân quyền): Cho trước `cskh`, `shipper` hoặc `thukho` đăng nhập WebAdmin – Khi vào trang quản trị WebAdmin – Thì hệ thống không hiển thị số liệu doanh thu tổng và biểu đồ doanh thu kinh doanh của toàn cửa hàng; chỉ vai `admin` mới được xem (`YC-125`).
 - **Màn hình / chức năng liên quan:** trang quản trị WebAdmin · chức năng tổng quan quản trị
 - **Ngoài phạm vi:** Nội dung từng trang chức năng (Đơn hàng – C5, Sản phẩm/Danh mục – C2, Voucher – C4, Chat – C7, Shipper Portal – C5); Mobile App.
 - **Nghi vấn liên quan:** `NV-116` (chặn customer/seller không thông báo), `NV-117` (URL ngoài quyền mở khung trang, trùng `NV-405` của C4), `NV-118` (mọi vai nội bộ xem doanh thu).
 - **Nguồn:** CNPM mục 7.2 TC-005; Quan sát `P-C1-2 20:04:13–20:04:40`, `P-C1-2 20:06:32`.

---

## 3. Kiểm INVEST

| US | Độc lập | Thương lượng được | Có giá trị | Ước lượng được | Nhỏ | Kiểm thử được | Kết luận |
|---|---|---|---|---|---|---|---|
| US-101 | Đạt | Đạt | Đạt | Đạt | Đạt (5 AC) | Đạt – AC4 có phần CHƯA CÓ CĂN CỨ về ngưỡng, kiểm được hành vi hiện tại | Đạt |
| US-102 | Đạt – cần tài khoản có sẵn từ seed, không phụ thuộc US-101 | Đạt | Đạt | Đạt | Đạt (6 AC, chạm trần) | Đạt | Đạt |
| US-103 | Đạt – chỉ cần đăng nhập (seed) | Đạt | Đạt | Đạt | Đạt (5 AC) | Đạt – AC4 kỳ vọng theo CNPM, cần chốt phạm vi (Câu hỏi 3) | Đạt |
| US-104 | Đạt | Đạt | Đạt | Đạt | Đạt (6 AC, chạm trần) | Chưa đạt một phần – AC4, AC5 Phỏng đoán, chưa dùng kết luận lỗi khi chưa chốt (Câu hỏi 2) | Đạt có điều kiện |
| US-105 | Đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt – AC4 cần chốt vai được xem doanh thu (Câu hỏi 4) | Đạt |

---

## 4. Liên kết cần tạo & Bảng phủ YC → US

### Liên kết cần tạo trên Jira (32 liên kết `relates to`)
- `US-101` relates to `YC-101`, `YC-102`, `YC-103`, `YC-104`, `YC-105`, `P-C1-1`
- `US-102` relates to `YC-106`, `YC-107`, `YC-108`, `YC-109`, `YC-110`, `YC-111`, `P-C1-1`, `P-C1-2`
- `US-103` relates to `YC-112`, `YC-113`, `YC-114`, `YC-115`, `YC-116`, `P-C1-1`
- `US-104` relates to `YC-117`, `YC-118`, `YC-119`, `YC-120`, `YC-121`, `YC-124`, `P-C1-2`
- `US-105` relates to `YC-122`, `YC-123`, `YC-124`, `YC-125`, `P-C1-2`

### Bảng phủ YC → US (25/25 YC cụm C1)
| Mã YC | Loại YC | US phủ |
|---|---|---|
| YC-101 | Chức năng | US-101 |
| YC-102 | Luật nghiệp vụ | US-101 |
| YC-103 | Luật nghiệp vụ | US-101 |
| YC-104 | Luật nghiệp vụ | US-101 |
| YC-105 | Bảo mật và phân quyền | US-101 |
| YC-106 | Chức năng | US-102 |
| YC-107 | Luật nghiệp vụ | US-102 |
| YC-108 | Bảo mật và phân quyền | US-102 |
| YC-109 | Luật nghiệp vụ | US-102 |
| YC-110 | Chức năng | US-102 |
| YC-111 | Bảo mật và phân quyền | US-102 |
| YC-112 | Bảo mật và phân quyền | US-103 |
| YC-113 | Chức năng | US-103 |
| YC-114 | Luật nghiệp vụ | US-103 |
| YC-115 | Chức năng | US-103 |
| YC-116 | Chức năng | US-103 |
| YC-117 | Chức năng | US-104 |
| YC-118 | Chức năng | US-104 |
| YC-119 | Bảo mật và phân quyền | US-104 |
| YC-120 | Chức năng | US-104 |
| YC-121 | Bảo mật và phân quyền | US-104 |
| YC-122 | Bảo mật và phân quyền | US-105 |
| YC-123 | Bảo mật và phân quyền | US-105 |
| YC-124 | Bảo mật và phân quyền | US-104, US-105 |
| YC-125 | Bảo mật và phân quyền | US-105 |

Cụm C1 không có YC Phi chức năng (xem Câu hỏi 2 của B2b).

---

## 5. Thống kê, Tự kiểm & Câu hỏi cần chốt

### Thống kê
- 5 US (`US-101`..`US-105`), 26 AC (5 + 6 + 5 + 6 + 4).
- Phủ 25/25 YC của cụm C1 (100%); 6/6 LN được trích trong AC.
- Liên kết cần tạo: 32 (`relates to`).

### Bảng quyết định backlog
Xem mục 1: Sửa 2 (US-101, US-102), Giữ 3 (US-103, US-104, US-105); không Thêm/Tách/Gộp/Bỏ.

### Tự kiểm
| Tiêu chí | Đạt / Chưa | Ghi chú |
|---|---|---|
| Mỗi US 3–6 AC, dạng Cho trước – Khi – Thì, mã `US-xxx-ACn` | Đạt | 4–6 AC mỗi US |
| Mỗi US có ≥ 1 AC luồng chính, ≥ 1 biên/lỗi, ≥ 1 phân quyền | Đạt | US-101: AC1/AC2–4/AC5 · US-102: AC1–2/AC3–4/AC5–6 · US-103: AC1–2/AC3–4/AC5 · US-104: AC1–2/AC3–5/AC6 · US-105: AC1/AC3/AC2, AC4 |
| Mọi AC trích YC/LN có thật trong B2b | Đạt | Đã đối chiếu mã với `B2b_yeu_cau.md` |
| Không thêm hành vi ngoài YC/LN | Đạt | AC nào thiếu căn cứ ngưỡng ghi CHƯA CÓ CĂN CỨ như YC gốc |
| AC từ YC Phỏng đoán có ghi "(Phỏng đoán – NV-xxx)" | Đạt | US-104-AC4 (`NV-112`), US-104-AC5 (`NV-113`) |
| Ưu tiên kiểm thử = mức cao nhất của YC trong US | Đạt | Mọi US đều có ≥ 1 YC Cao → Cao |
| Vai chỉ lấy trong danh sách cho phép | Đạt | Seller chỉ xuất hiện như tài khoản thử bị chặn (`YC-122`), không làm vai của Story |
| Không viết Story cho mục 9.3, không có Mobile App | Đạt | Quên mật khẩu, sellerphân hệ gian hàng chỉ ở "Ngoài phạm vi" |
| Không ghi gì lên Jira trước khi đồng ý | Đạt | Đã J-PUSH 19/12/2026 sau khi người dùng đồng ý: 5 Story OMNI-319..323, 32 liên kết relates to |

### Câu hỏi cần chốt
1. **Nguồn quan sát** (kế thừa Câu hỏi 1 của B2b): phần lớn quan sát do Claude chạy bằng script; người rà soát quyết định có chấp nhận làm căn cứ cho AC không.
2. **Phạm vi khoá/đổi vai với phiên đang mở:** `US-104-AC4`, `US-104-AC5` dựa trên YC Phỏng đoán (`YC-119`, `YC-121`). Cần nhóm chốt trước khi dùng làm căn cứ báo lỗi `NV-112`, `NV-113`.
3. **Đổi mật khẩu** (`US-103-AC4`, `YC-116`): có thuộc phạm vi kiểm không. Nếu không, bỏ AC4 (US-103 vẫn đủ 3 loại AC).
4. **Vai được xem doanh thu** (`US-105-AC4`, `NV-118`): nhóm chốt. Story `US-506` (C5 – dashboard) cũng đụng tới, cần thống nhất với cụm C5 để không kiểm trùng.
5. **YC-124 dùng chung** cho US-104 và US-105: chấp nhận được (một YC thuộc nhiều Story); nếu nhóm muốn mỗi YC một Story thì đề xuất bổ sung ở B2b một YC riêng "vai không phải admin gọi dịch vụ hệ thống quản lý người dùng bị từ chối do không đủ quyền".
