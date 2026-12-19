---
buoc: B4
cum: C1
nguoi_viet: Lê Quang Trường
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B4 – Kịch bản kiểm thử – Cụm C1 Tài khoản & phân quyền

Bản nháp này viết ngày 19/12/2026 từ dữ liệu cụm C1 đã có trên Jira. Căn cứ chính là:
- 5 Story US-101 đến US-105 (OMNI-319 đến OMNI-323), 26 tiêu chí chấp nhận.
- 25 YC từ YC-101 đến YC-125 (OMNI-253..269, OMNI-271..277, OMNI-279).
- 6 LN từ LN-101 đến LN-106 và 18 NV từ NV-101 đến NV-118.
- Giả thuyết H-12, H-13, H-17 ở mục D7 của sổ tay.

Nội dung trên Jira khớp với `B2b_yeu_cau.md` và `B2c_user_story.md` (cả hai `DA_DAY_JIRA`), nên bản này đọc lại hai tệp đó thay cho snapshot. Cách chọn kỹ thuật theo DOC-03 mục 5 (`HoSo_N07/nhap/CHUNG/B3_ke_hoach.md`) và slide Bài 3.

Mọi kịch bản dưới đây có work type Kịch bản, Parent là Epic `[C1] Tài khoản & phân quyền` (OMNI-60), Assignee là Lê Quang Trường, Labels là `c1`. Mỗi kịch bản liên kết relates to với Story và với từng YC ghi ở dòng "Liên kết".

Bản này chỉ nêu tình huống và số ca dự kiến. Bảng phân tích đầu vào, bảng quyết định và bảng chuyển trạng thái chi tiết làm ở B5. Kịch bản dựa trên YC mức Phỏng đoán (YC-119, YC-121) được ghi rõ và chưa dùng để kết luận lỗi.

**Lưu ý dữ liệu chung.** Chỉ khoá, mở khoá và đổi vai trên tài khoản `test_` tự tạo, không đụng tài khoản seed. Mật khẩu thử là `123456` của seed.

## 1. Danh sách kịch bản

### KB-101 – Khách đăng ký tài khoản thành công → `OMNI-335`

- **Summary:** `[KB-101] Khách đăng ký bằng họ tên, email mới, mật khẩu khớp và đăng nhập được ngay`
- **Kỹ thuật:** Lớp tương đương
- **Số ca dự kiến:** 1
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Khách chưa đăng nhập mở `/signup`, nhập Họ tên, một email chưa có tài khoản, Mật khẩu và Nhập lại mật khẩu khớp nhau, rồi bấm đăng ký. Sau đó khách đăng nhập bằng tài khoản vừa tạo.
- **Vai.** Khách chưa đăng nhập.
- **US và AC.** US-101-AC1.
- **YC liên quan.** YC-101 (LN-102).
- **Lý do chọn kỹ thuật.** Đây là lớp hợp lệ duy nhất của form đăng ký: mọi trường có giá trị, hai mật khẩu khớp, email chưa tồn tại. Các lớp không hợp lệ tách sang KB-102 và KB-103.
- **Cách tính.** 1 ca lớp hợp lệ, kiểm cả toast "Đăng ký thành công! Vui lòng đăng nhập.", chuyển sang `/login` và đăng nhập được = 1.
- **Liên kết:** US-101, YC-101.

### KB-102 – Dữ liệu đăng ký không hợp lệ hoặc nằm ở biên → `OMNI-336`

- **Summary:** `[KB-102] Đăng ký với mật khẩu nhập lại không khớp, mật khẩu 1 ký tự và họ tên toàn dấu cách`
- **Kỹ thuật:** Lớp tương đương và giá trị biên; Đoán lỗi
- **Số ca dự kiến:** 3
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Khách ở `/signup` nhập dữ liệu thuộc các lớp không hợp lệ hoặc sát biên của luật "tên, email, mật khẩu không rỗng; tên được cắt khoảng trắng" (LN-102).
- **Vai.** Khách chưa đăng nhập.
- **US và AC.** US-101-AC2, US-101-AC4.
- **YC liên quan.** YC-102, YC-104 (LN-102).
- **Lý do chọn kỹ thuật.**
  - Mật khẩu nhập lại khác mật khẩu là một lớp không hợp lệ riêng, chặn ở giao diện (`SignUp.jsx:20-33`).
  - Độ dài mật khẩu là miền số. Luật hiện tại chỉ là "không rỗng", nên biên là 0 và 1 ký tự. Điểm 1 ký tự cũng là giả thuyết H-13 (không kiểm độ dài).
  - Họ tên toàn dấu cách là lớp "không rỗng trước khi cắt, rỗng sau khi cắt", ứng với NV-102.
  - Ngưỡng độ dài mật khẩu và quy tắc tên CHƯA CÓ CĂN CỨ (YC-104). Hai ca biên ghi lại hành vi hiện tại, chưa dùng để kết luận lỗi.
- **Cách tính.** 1 ca mật khẩu không khớp + 1 ca mật khẩu 1 ký tự (biên dưới của "không rỗng") + 1 ca họ tên toàn dấu cách = 3. Bỏ ca để trống từng trường, xem mục 9.
- **Liên kết:** US-101, YC-102, YC-104.

### KB-103 – Đăng ký bằng email đã tồn tại, kể cả khác chữ hoa → `OMNI-337`

- **Summary:** `[KB-103] Đăng ký lại bằng email đã có, viết đúng nguyên chuỗi và viết khác chữ hoa`
- **Kỹ thuật:** Lớp tương đương; Đoán lỗi
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Đã có tài khoản `customer@gmail.com` từ seed. Khách đăng ký lại bằng `customer@gmail.com`, rồi bằng `CUSTOMER@gmail.com`.
- **Vai.** Khách chưa đăng nhập.
- **US và AC.** US-101-AC3.
- **YC liên quan.** YC-103 (LN-101).
- **Lý do chọn kỹ thuật.**
  - Email trùng chia hai lớp: trùng nguyên chuỗi, và chỉ khác chữ hoa.
  - Lớp thứ hai là giả thuyết H-12 (`auth.js:76-94`): email lưu chữ thường nhưng kiểm trùng bằng chuỗi gốc (LN-101).
  - Kỳ vọng của YC-103 là không tạo tài khoản mới ở cả hai lớp. Thông báo lỗi khác nhau ("Email đã tồn tại" và "Tạo tài khoản thất bại") được ghi lại để đối chiếu NV-101.
- **Cách tính.** 1 ca trùng nguyên chuỗi + 1 ca khác chữ hoa = 2.
- **Liên kết:** US-101, YC-103.

### KB-104 – Đăng ký công khai và vai luôn là customer → `OMNI-338`

- **Summary:** `[KB-104] Gửi yêu cầu đăng ký không có token kèm vai admin, tài khoản tạo ra vẫn là customer`
- **Kỹ thuật:** Lớp tương đương; Đoán lỗi
- **Số ca dự kiến:** 1
- **Ưu tiên kiểm thử:** Trung bình
- **Tình huống.** Người chưa đăng nhập gọi `POST /auth/register` không có token, thân yêu cầu có thêm trường `role: "admin"`. Sau đó đăng nhập WebAdmin bằng tài khoản vừa tạo.
- **Vai.** Khách chưa đăng nhập.
- **US và AC.** US-101-AC5.
- **YC liên quan.** YC-105.
- **Lý do chọn kỹ thuật.**
  - Lớp hợp lệ "đăng ký không cần token" đã được thực hiện qua giao diện ở KB-101.
  - Ca này đoán lỗi "người đăng ký tự chọn vai": nếu server nhận trường `role` thì khách tự nâng quyền được.
  - Kỳ vọng: tài khoản tạo ra có vai `customer` và bị giữ ở `/login` khi đăng nhập WebAdmin.
- **Cách tính.** 1 ca gửi kèm `role: "admin"` = 1.
- **Liên kết:** US-101, YC-105.

### KB-105 – Vòng đời phiên đăng nhập trên WebClient → `OMNI-339`

- **Summary:** `[KB-105] Customer đăng nhập WebClient rồi đăng xuất, phiên bị xoá và giỏ hàng cục bộ được giữ`
- **Kỹ thuật:** Chuyển trạng thái
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** `customer@gmail.com` đăng nhập ở `/login`, thêm một sản phẩm vào giỏ, rồi bấm "Logout".
- **Vai.** Customer.
- **US và AC.** US-102-AC1, US-102-AC2.
- **YC liên quan.** YC-106, YC-110 (LN-104).
- **Lý do chọn kỹ thuật.**
  - Phiên có hai trạng thái là "chưa đăng nhập" và "đã đăng nhập", với hai sự kiện là đăng nhập đúng và đăng xuất.
  - Mỗi chuyển hợp lệ một ca, đủ phủ 0-switch theo slide Bài 3.
  - Sau đăng xuất, kiểm `localStorage` không còn token và thông tin người dùng nhưng còn `omnimart_cart`.
- **Cách tính.** 1 ca chưa đăng nhập sang đã đăng nhập (JWT, về `/`, Navbar có "Logout") + 1 ca đã đăng nhập sang chưa đăng nhập = 2. Bỏ ca bấm Back sau đăng xuất (NV-105), xem mục 9.
- **Liên kết:** US-102, YC-106, YC-110.

### KB-106 – Đăng nhập với thông tin sai → `OMNI-340`

- **Summary:** `[KB-106] Đăng nhập sai mật khẩu và đăng nhập bằng email khác chữ hoa bị từ chối`
- **Kỹ thuật:** Lớp tương đương; Đoán lỗi
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Người dùng ở `/login` WebClient nhập `customer@gmail.com` với mật khẩu sai, rồi nhập `Customer@Gmail.com` với mật khẩu đúng.
- **Vai.** Người dùng đã có tài khoản.
- **US và AC.** US-102-AC3, US-102-AC4.
- **YC liên quan.** YC-107, YC-109 (LN-101).
- **Lý do chọn kỹ thuật.**
  - Thông tin đăng nhập chia ba lớp không hợp lệ: sai mật khẩu, email chưa đăng ký, email đúng nhưng khác chữ hoa.
  - Lớp khác chữ hoa là đoán lỗi theo NV-104: email lưu chữ thường, đăng nhập so khớp nguyên chuỗi (LN-101).
  - Thông báo hiện ra ("Request failed with status code 400") được ghi lại để đối chiếu NV-103.
- **Cách tính.** 1 ca sai mật khẩu + 1 ca email khác chữ hoa = 2. Bỏ ca email chưa đăng ký, xem mục 9.
- **Liên kết:** US-102, YC-107, YC-109.

### KB-107 – Vòng đời tài khoản bị khoá và mở khoá với đăng nhập mới → `OMNI-341`

- **Summary:** `[KB-107] Tài khoản bị khoá không đăng nhập được; admin khoá rồi mở khoá tài khoản test_ có hiệu lực ngay`
- **Kỹ thuật:** Chuyển trạng thái
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.**
  - `locked@gmail.com` (`is_active = false`) đăng nhập WebClient bằng đúng mật khẩu.
  - Admin `dang@gmail.com` khoá một tài khoản `test_` ở `/admin/users`. Tài khoản đó thử đăng nhập. Admin mở khoá, tài khoản đăng nhập lại.
- **Vai.** Customer, admin.
- **US và AC.** US-102-AC5, US-104-AC2.
- **YC liên quan.** YC-108, YC-118 (LN-103).
- **Lý do chọn kỹ thuật.**
  - Tài khoản có hai trạng thái là "hoạt động" và "bị khoá", với hai sự kiện là "khoá" và "mở khoá" do admin bấm.
  - Sự kiện "đăng nhập" cho kết quả khác nhau tùy trạng thái: được cấp JWT, hoặc 403 "Account locked".
  - Ca thứ hai đi hết vòng hoạt động sang khoá sang hoạt động, phủ đủ hai chuyển hợp lệ.
  - Phần phiên đang mở khi bị khoá thuộc YC-119 Phỏng đoán, tách sang KB-115.
- **Cách tính.** 1 ca `locked@gmail.com` bị 403 ở WebClient + 1 ca vòng khoá rồi mở với tài khoản `test_` = 2. Bỏ ca `locked@gmail.com` đăng nhập WebAdmin, xem mục 9.
- **Liên kết:** US-102, US-104, YC-108, YC-118.

### KB-108 – Tài khoản nội bộ đăng nhập WebClient → `OMNI-342`

- **Summary:** `[KB-108] Admin đăng nhập WebClient được đối xử như khách, không có lối vào trang quản trị`
- **Kỹ thuật:** Lớp tương đương
- **Số ca dự kiến:** 1
- **Ưu tiên kiểm thử:** Trung bình
- **Tình huống.** `dang@gmail.com` (admin) đăng nhập `/login` của WebClient.
- **Vai.** Admin.
- **US và AC.** US-102-AC6.
- **YC liên quan.** YC-111.
- **Lý do chọn kỹ thuật.** Các vai nội bộ (admin, cskh, thukho, shipper) cùng một lớp: WebClient không phân biệt vai (NV-106). Chọn admin làm đại diện vì là vai có quyền cao nhất.
- **Cách tính.** 1 ca đại diện lớp vai nội bộ = 1.
- **Liên kết:** US-102, YC-111.

### KB-109 – Customer cập nhật hồ sơ → `OMNI-343`

- **Summary:** `[KB-109] Customer sửa họ tên và số điện thoại; số điện thoại không đúng định dạng`
- **Kỹ thuật:** Lớp tương đương; Đoán lỗi
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** `customer@gmail.com` mở tab "Hồ sơ cá nhân" ở `/profile`, sửa Họ và tên, Số điện thoại, bấm "Lưu thay đổi".
- **Vai.** Customer.
- **US và AC.** US-103-AC1, US-103-AC3.
- **YC liên quan.** YC-113, YC-114 (LN-105).
- **Lý do chọn kỹ thuật.**
  - Lớp hợp lệ gồm họ tên khác rỗng và số điện thoại 10 chữ số. Ca này kiểm luôn ô Email bị khoá.
  - Lớp số điện thoại không phải số (`abc`) là đoán lỗi theo NV-108. Định dạng số điện thoại CHƯA CÓ CĂN CỨ, nên ca ghi lại hành vi hiện tại, chưa kết luận lỗi.
- **Cách tính.** 1 ca hợp lệ + 1 ca số điện thoại `abc` = 2. Bỏ ca để trống họ tên (trình duyệt chặn bằng `required`), xem mục 9.
- **Liên kết:** US-103, YC-113, YC-114.

### KB-110 – Customer tải ảnh đại diện → `OMNI-344`

- **Summary:** `[KB-110] Customer tải ảnh đại diện bằng tệp ảnh và bằng tệp không phải ảnh`
- **Kỹ thuật:** Lớp tương đương; Đoán lỗi
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Customer ở `/profile` bấm biểu tượng máy ảnh và chọn tệp.
- **Vai.** Customer.
- **US và AC.** US-103-AC2.
- **YC liên quan.** YC-115.
- **Lý do chọn kỹ thuật.**
  - Tệp tải lên chia hai lớp: tệp ảnh (`.jpg`) và tệp không phải ảnh (`.txt`).
  - Lớp thứ hai là đoán lỗi theo NV-109: `upload.js:3` không lọc loại tệp.
- **Cách tính.** 1 ca tệp `.jpg` (toast "Cập nhật ảnh đại diện thành công!", ảnh được thay) + 1 ca tệp `.txt` = 2.
- **Liên kết:** US-103, YC-115.
- **Lưu ý dữ liệu.** Tệp tải lên còn lại trong kho `avatars` của Supabase, seed không xoá. Người chạy ghi tên tệp vào lần chạy để dọn sau.

### KB-111 – Đổi mật khẩu ở tab Bảo mật → `OMNI-345`

- **Summary:** `[KB-111] Customer mở tab Bảo mật để đổi mật khẩu theo CNPM`
- **Kỹ thuật:** Đoán lỗi
- **Số ca dự kiến:** 1
- **Ưu tiên kiểm thử:** Trung bình
- **Tình huống.** Customer ở `/profile` mở tab "Bảo mật" để đổi mật khẩu.
- **Vai.** Customer.
- **US và AC.** US-103-AC4.
- **YC liên quan.** YC-116.
- **Lý do chọn kỹ thuật.**
  - CNPM mô tả chức năng đổi mật khẩu (YC-116, mức Có tài liệu), nhưng hai phiên khám phá thấy khung nội dung trống (NV-110).
  - Không có đầu vào nào để chia lớp, nên dùng đoán lỗi: một ca đối chiếu giao diện với CNPM.
  - Đổi mật khẩu có thuộc phạm vi kiểm hay không vẫn chờ chốt (câu hỏi 3 của B2c). Nếu nhóm bỏ, KB này bỏ theo.
- **Cách tính.** 1 ca = 1.
- **Liên kết:** US-103, YC-116.

### KB-112 – API hồ sơ khi chưa đăng nhập → `OMNI-346`

- **Summary:** `[KB-112] Gọi API xem, sửa hồ sơ và tải ảnh không có token bị trả 401`
- **Kỹ thuật:** Lớp tương đương
- **Số ca dự kiến:** 1
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Người chưa đăng nhập gọi lần lượt `GET /user/profile`, `PUT /user/profile`, `POST /user/upload-avatar` không có token.
- **Vai.** Khách chưa đăng nhập.
- **US và AC.** US-103-AC5.
- **YC liên quan.** YC-112.
- **Lý do chọn kỹ thuật.** Ba endpoint cùng một lớp "cần JWT" (`authMiddleware`), kỳ vọng chung là 401 "Unauthorized". Lớp "có token" đã có ở KB-109 và KB-110.
- **Cách tính.** 1 ca gồm ba yêu cầu cùng lớp = 1. Bỏ ca mở `/profile` trên giao diện khi chưa đăng nhập (NV-105), xem mục 9.
- **Liên kết:** US-103, YC-112.

### KB-113 – Admin tìm người dùng → `OMNI-347`

- **Summary:** `[KB-113] Admin tìm người dùng theo một phần tên hoặc email ở trang quản lý người dùng`
- **Kỹ thuật:** Lớp tương đương
- **Số ca dự kiến:** 1
- **Ưu tiên kiểm thử:** Trung bình
- **Tình huống.** Admin `dang@gmail.com` mở `/admin/users`, gõ `Khách` vào ô tìm.
- **Vai.** Admin.
- **US và AC.** US-104-AC1.
- **YC liên quan.** YC-117.
- **Lý do chọn kỹ thuật.** Chuỗi tìm chia hai lớp: có khớp và không khớp. Lớp có khớp là luồng chính. Kỳ vọng 4 dòng theo dữ liệu seed (P-C1-2).
- **Cách tính.** 1 ca chuỗi có khớp = 1. Bỏ ca chuỗi không khớp (`zzz`), xem mục 9.
- **Liên kết:** US-104, YC-117.

### KB-114 – Admin đổi vai người dùng → `OMNI-348`

- **Summary:** `[KB-114] Admin đổi vai tài khoản test_ trong danh sách; API từ chối vai ngoài danh sách`
- **Kỹ thuật:** Lớp tương đương; Đoán lỗi
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.** Admin chọn vai khác trong ô vai của một tài khoản `test_` ở `/admin/users`. Sau đó gọi `PUT /admin/users/:id/role` với vai `superadmin`.
- **Vai.** Admin.
- **US và AC.** US-104-AC3.
- **YC liên quan.** YC-120 (LN-104).
- **Lý do chọn kỹ thuật.**
  - Giá trị vai chia hai lớp: trong danh sách cho phép và ngoài danh sách.
  - Lớp trong danh sách kiểm trên giao diện: lưu ngay, không hỏi xác nhận (NV-115).
  - Lớp ngoài danh sách chỉ gửi được qua API. Kỳ vọng 400 "Invalid role".
- **Cách tính.** 1 ca vai hợp lệ + 1 ca vai ngoài danh sách = 2.
- **Liên kết:** US-104, YC-120.

### KB-115 – Khoá hoặc đổi vai khi phiên đang mở (Phỏng đoán) → `OMNI-349`

- **Summary:** `[KB-115] Tài khoản test_ đang đăng nhập bị khoá hoặc bị hạ vai, phiên đang mở có còn dùng được không`
- **Kỹ thuật:** Chuyển trạng thái; Đoán lỗi
- **Số ca dự kiến:** 2
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.**
  - Một tài khoản `test_` đang đăng nhập WebClient. Admin khoá tài khoản đó. Người dùng tiếp tục xem và sửa hồ sơ.
  - Một tài khoản `test_` vai shipper đang đăng nhập WebAdmin. Admin hạ vai về customer. Người dùng tiếp tục mở Shipper Portal.
- **Vai.** Admin, customer, shipper.
- **US và AC.** US-104-AC4, US-104-AC5.
- **YC liên quan.** YC-119, YC-121 (LN-103, LN-104). **Cả hai YC ở mức Phỏng đoán** (NV-112, NV-113).
- **Lý do chọn kỹ thuật.**
  - Sự kiện "khoá" và "đổi vai" xảy ra trong khi phiên đang ở trạng thái "đã đăng nhập". Câu hỏi là phiên có chuyển sang "bị chặn" hay không.
  - Mã cho thấy khoá chỉ được kiểm ở bước đăng nhập (LN-103) và vai nằm trong JWT 7 ngày (LN-104). Vì vậy đây là đoán lỗi có căn cứ.
  - Ca chỉ ghi lại hành vi. Chưa báo lỗi cho tới khi nhóm chốt kỳ vọng (câu hỏi 2 của B2c).
- **Cách tính.** 1 ca khoá khi đang đăng nhập + 1 ca hạ vai khi đang đăng nhập = 2.
- **Liên kết:** US-104, YC-119, YC-121.

### KB-116 – Sidebar WebAdmin theo vai → `OMNI-350`

- **Summary:** `[KB-116] Sidebar WebAdmin hiện đúng mục cho từng vai admin, cskh, thukho, shipper`
- **Kỹ thuật:** Bảng quyết định
- **Số ca dự kiến:** 4
- **Ưu tiên kiểm thử:** Trung bình
- **Tình huống.** Lần lượt `dang@gmail.com`, `cskh@gmail.com`, `thukho@gmail.com`, `shipper@gmail.com` đăng nhập WebAdmin và xem Sidebar ở `/admin`.
- **Vai.** Admin, cskh, thukho, shipper.
- **US và AC.** US-105-AC1.
- **YC liên quan.** YC-123 (LN-106).
- **Lý do chọn kỹ thuật.**
  - Điều kiện là vai, hành động là từng mục menu hiện hay ẩn (`Sidebar.jsx:27-43`).
  - Bảng có 4 luật, mỗi vai nội bộ một luật. Kỳ vọng:
    - cskh: Tổng quan, Đơn hàng, CSKH Chat.
    - shipper: Tổng quan, Shipper Portal.
    - thukho: Tổng quan, Danh mục, Sản phẩm, Đơn hàng.
    - admin: 8 mục.
  - Đây là một phần của "ma trận vai và chức năng" trong DOC-03 mục 5.
- **Cách tính.** 4 luật × 1 ca = 4.
- **Liên kết:** US-105, YC-123.

### KB-117 – Chặn vào WebAdmin và chặn URL ngoài quyền → `OMNI-351`

- **Summary:** `[KB-117] Customer bị giữ ở trang đăng nhập WebAdmin; shipper, cskh gõ thẳng URL ngoài quyền bị API 403`
- **Kỹ thuật:** Bảng quyết định; Đoán lỗi
- **Số ca dự kiến:** 3
- **Ưu tiên kiểm thử:** Cao
- **Tình huống.**
  - `customer@gmail.com` đăng nhập WebAdmin bằng đúng mật khẩu.
  - `shipper@gmail.com` đã đăng nhập gõ thẳng `/admin/users`.
  - `cskh@gmail.com` đã đăng nhập gõ thẳng `/admin/products` và `/admin/vouchers`.
- **Vai.** Customer, shipper, cskh.
- **US và AC.** US-105-AC2, US-105-AC3, US-104-AC6.
- **YC liên quan.** YC-122, YC-124 (LN-106).
- **Lý do chọn kỹ thuật.**
  - Phân quyền WebAdmin có hai lớp (LN-106): giao diện kiểm "có phải vai nội bộ", API kiểm từng chức năng.
  - Bảng hai điều kiện "vai nội bộ" và "chức năng có trong quyền của vai", gộp lại còn 3 luật:
    - Không phải vai nội bộ thì bị giữ ở `/login`.
    - Vai nội bộ, chức năng ngoài quyền thì API trả 403 "Forbidden", không có dữ liệu.
    - Vai nội bộ, chức năng trong quyền thì vào được. Luật này đã có ở KB-116.
  - Phần đoán lỗi theo NV-117: khung trang ngoài quyền vẫn mở dù không có dữ liệu. Ca ghi lại hành vi này.
- **Cách tính.** 1 ca customer vào WebAdmin + 1 ca shipper mở `/admin/users` + 1 ca cskh mở `/admin/products`, `/admin/vouchers` = 3. Bỏ ca tài khoản `test_` vai seller, xem mục 9.
- **Liên kết:** US-104, US-105, YC-122, YC-124.
- **Phối hợp.** `/admin/vouchers` trùng ý với NV-405 của C4 (B2d mục 6). Lỗi phát hiện ở đây báo chung một Bug với C4, không báo hai lần.

### KB-118 – Doanh thu toàn cửa hàng trên trang Tổng quan → `OMNI-352`

- **Summary:** `[KB-118] Thủ kho mở trang Tổng quan WebAdmin và thấy doanh thu toàn cửa hàng`
- **Kỹ thuật:** Lớp tương đương
- **Số ca dự kiến:** 1
- **Ưu tiên kiểm thử:** Trung bình
- **Tình huống.** `thukho@gmail.com` đăng nhập WebAdmin, mở `/admin`, so ô Doanh thu, số Đơn hàng và biểu đồ 7 ngày với màn hình của admin.
- **Vai.** Thủ kho, admin.
- **US và AC.** US-105-AC4.
- **YC liên quan.** YC-125.
- **Lý do chọn kỹ thuật.**
  - Vai không phải admin là một lớp. Chọn thukho làm đại diện.
  - Vai nào được xem doanh thu CHƯA CÓ CĂN CỨ (NV-118). Ca chỉ ghi lại hành vi theo YC hiện tại.
- **Cách tính.** 1 ca = 1.
- **Liên kết:** US-105, YC-125.
- **Phối hợp.** KB-517 của C5 (OMNI-306) đã cho ba vai nhân viên mở dashboard. Ở B6, nếu hai ca trùng bước, C1 dùng lại ca của C5 và ghi rõ, không chạy hai lần.

## 2. Bảng phủ YC → KB

| YC | Mức tin cậy | KB |
|---|---|---|
| YC-101 | Đã kiểm chứng | KB-101 |
| YC-102 | Đã kiểm chứng | KB-102 |
| YC-103 | Đã kiểm chứng | KB-103 |
| YC-104 | Suy ra từ hành vi | KB-102 |
| YC-105 | Suy ra từ hành vi | KB-104 |
| YC-106 | Đã kiểm chứng | KB-105 |
| YC-107 | Đã kiểm chứng | KB-106 |
| YC-108 | Đã kiểm chứng | KB-107 |
| YC-109 | Đã kiểm chứng | KB-106 |
| YC-110 | Suy ra từ hành vi | KB-105 |
| YC-111 | Đã kiểm chứng | KB-108 |
| YC-112 | Có tài liệu | KB-112 |
| YC-113 | Suy ra từ hành vi | KB-109 |
| YC-114 | Suy ra từ hành vi | KB-109 |
| YC-115 | Suy ra từ hành vi | KB-110 |
| YC-116 | Có tài liệu | KB-111 |
| YC-117 | Suy ra từ hành vi | KB-113 |
| YC-118 | Đã kiểm chứng | KB-107 |
| YC-119 | Phỏng đoán | KB-115 |
| YC-120 | Đã kiểm chứng | KB-114 |
| YC-121 | Phỏng đoán | KB-115 |
| YC-122 | Đã kiểm chứng | KB-117 |
| YC-123 | Suy ra từ hành vi | KB-116 |
| YC-124 | Đã kiểm chứng | KB-117 |
| YC-125 | Đã kiểm chứng | KB-118 |

25 trên 25 YC có ít nhất một KB. Không có YC nào bị bỏ.

## 3. Bảng phủ US → AC → KB

| US | AC | KB |
|---|---|---|
| US-101 | AC1 | KB-101 |
| US-101 | AC2 | KB-102 |
| US-101 | AC3 | KB-103 |
| US-101 | AC4 | KB-102 |
| US-101 | AC5 | KB-104 |
| US-102 | AC1 | KB-105 |
| US-102 | AC2 | KB-105 |
| US-102 | AC3 | KB-106 |
| US-102 | AC4 | KB-106 |
| US-102 | AC5 | KB-107 |
| US-102 | AC6 | KB-108 |
| US-103 | AC1 | KB-109 |
| US-103 | AC2 | KB-110 |
| US-103 | AC3 | KB-109 |
| US-103 | AC4 | KB-111 |
| US-103 | AC5 | KB-112 |
| US-104 | AC1 | KB-113 |
| US-104 | AC2 | KB-107 |
| US-104 | AC3 | KB-114 |
| US-104 | AC4 | KB-115 |
| US-104 | AC5 | KB-115 |
| US-104 | AC6 | KB-117 |
| US-105 | AC1 | KB-116 |
| US-105 | AC2 | KB-117 |
| US-105 | AC3 | KB-117 |
| US-105 | AC4 | KB-118 |

26 trên 26 AC của 5 Story có ít nhất một KB.

## 4. Tổng số ca dự kiến

Cụm C1 có 18 kịch bản với tổng **33 ca dự kiến**. Chia theo ưu tiên, 12 kịch bản mức Cao có 24 ca, 6 kịch bản mức Trung bình có 9 ca. Chia theo kỹ thuật chính:

| Kỹ thuật chính | KB | Số ca |
|---|---|---|
| Lớp tương đương (kể cả có giá trị biên) | KB-101, 102, 104, 106, 108, 109, 110, 112, 113, 114, 118 | 17 |
| Bảng quyết định | KB-116, 117 | 7 |
| Chuyển trạng thái | KB-105, 107, 115 | 6 |
| Đoán lỗi | KB-103, 111 | 3 |

Cách giữ số ca vừa phải:
- Mỗi AC vẫn có ít nhất một ca.
- Mỗi lớp tương đương một ca đại diện.
- Chuyển hợp lệ của phiên và của tài khoản phủ đủ 0-switch.
- Bỏ các ca chỉ khác thông báo lỗi hoặc đã có trình duyệt chặn sẵn. Những ca bị bỏ ghi ở mục 9 để làm khám phá hoặc thêm lại ở B6.

## 5. Tự kiểm

| Tiêu chí ("Xong khi" của B4 và QUY TẮC CHUNG) | Kết quả |
|---|---|
| Mọi YC của cụm có ít nhất 1 KB | Đạt, 25/25 |
| Mọi AC của mọi US trong cụm có ít nhất 1 KB | Đạt, 26/26 |
| Mỗi KB xuất phát từ một US và có Summary dạng "[KB-xxx] …" | Đạt |
| Kỹ thuật, Ưu tiên kiểm thử lấy đúng giá trị D6 | Đạt. Ưu tiên của KB lấy mức cao nhất của các YC liên quan |
| Số ca dự kiến có cách tính | Đạt, mỗi KB một dòng "Cách tính" |
| Liên kết KB với US và từng YC | Đạt, 45 liên kết ghi ở dòng "Liên kết" |
| Không có nội dung Mobile App | Đạt |
| Mọi khẳng định có nguồn | Đạt, dẫn YC, LN, NV, H và file:dòng |
| KB dựa trên YC Phỏng đoán có ghi chú | Đạt: KB-115 (YC-119, YC-121) |
| Chỉ dùng tài khoản `test_` cho khoá và đổi vai | Đạt: KB-107, KB-114, KB-115 |
| Không ghi gì lên Jira trước khi người dùng đồng ý | Đạt. Đã J-PUSH 19/12/2026 sau khi người dùng đồng ý: 18 Kịch bản OMNI-335..352, 45 liên kết relates to |
| Kịch bản đã có trên Jira | Đạt, 18 KB, tổng Số ca dự kiến trên Jira là 33 |

## 6. Nguồn đã đọc

- `HoSo_N07/nhap/C1/B2b_yeu_cau.md` và `B2c_user_story.md` (`DA_DAY_JIRA`, khớp dữ liệu trên Jira).
- `HoSo_N07/nhap/CHUNG/B3_ke_hoach.md` mục 5 (DOC-03) và `HoSo_N07/nhap/CHUNG/B2d_dac_ta.md` mục 6 (điểm giao thoa giữa các cụm).
- `HoSo_N07/nhap/C5/B4_kich_ban.md`: mẫu trình bày và KB-517 để tránh trùng.
- Sổ tay mục B4, D5, D6, D7.
- Slide `SlideLyThuyet/TaiLieuPDF/Bai3_Phuong_phap_va_Ky_thuat_kiem_thu_TLU_Master.pdf`: lớp tương đương, giá trị biên, bảng quyết định, chuyển trạng thái (0-switch), đoán lỗi.
- Căn cứ mã đã trích ở B2b: `BE/routes/auth.js:10-126`, `BE/routes/user.js:8-98`, `BE/middlewares/upload.js:3`, `BE/middlewares/auth.js:8-24`, `BE/routes/admin.js:144-196`, `WC/pages/SignUp.jsx:20-33`, `WA/components/Sidebar.jsx:27-43`, `WA/App.jsx:16-26`.

## 7. Câu hỏi cần chốt

1. **Kỳ vọng của KB-115.** YC-119 và YC-121 vẫn ở mức Phỏng đoán (câu hỏi 2 của B2c). Cần nhóm chốt: khoá hoặc đổi vai có phải chặn ngay phiên đang mở không. Nếu không chốt, KB-115 chỉ ghi hành vi.
2. **Phạm vi đổi mật khẩu.** Nếu nhóm bỏ đổi mật khẩu khỏi phạm vi (câu hỏi 3 của B2c) thì bỏ KB-111 và trừ 1 ca.
3. **Trùng với C5 ở dashboard.** KB-118 và KB-517 của C5 gần nhau. Đề xuất ở B6 dùng chung một ca, C1 chỉ thêm bước so doanh thu với admin.
4. **YC Phi chức năng.** B2d mục 2 đề xuất C1 bổ sung một YC Phi chức năng (thời gian phản hồi `POST /auth/login`) để nhóm đạt cổng "≥ 3 YC Phi chức năng". Nếu nhóm đồng ý, phải sửa B2b, rồi thêm một KB ở B4.
5. **Tổng số ca của nhóm.** C1 có 33 ca, C5 có 31 ca, cộng đã 64 ca, gần hết mức 76 ca của DOC-03 mục 5. Đăng cần xem lại tổng khi các cụm còn lại xong B4.

## 8. Đã đẩy lên Jira

Đẩy lúc 2026-12-19 21:20 sau khi Trường đồng ý trong khung chat. Bỏ qua bước rà soát theo quyết định của Trường. Tạo 18 Kịch bản (Parent OMNI-60, Labels `c1`, trường Kỹ thuật `customfield_10087`, Số ca dự kiến `customfield_10088`, Ưu tiên kiểm thử) và 45 liên kết relates to, không có lỗi. Chi tiết từng thao tác ở `HoSo_N07/jira/nhat_ky.md`.

| Mã | Khóa Jira |
|---|---|
| KB-101 | OMNI-335 |
| KB-102 | OMNI-336 |
| KB-103 | OMNI-337 |
| KB-104 | OMNI-338 |
| KB-105 | OMNI-339 |
| KB-106 | OMNI-340 |
| KB-107 | OMNI-341 |
| KB-108 | OMNI-342 |
| KB-109 | OMNI-343 |
| KB-110 | OMNI-344 |
| KB-111 | OMNI-345 |
| KB-112 | OMNI-346 |
| KB-113 | OMNI-347 |
| KB-114 | OMNI-348 |
| KB-115 | OMNI-349 |
| KB-116 | OMNI-350 |
| KB-117 | OMNI-351 |
| KB-118 | OMNI-352 |

## 9. Ca đã bỏ khi rút gọn

Các ca sau không nằm trong 33 ca dự kiến. Ghi lại để làm kiểm thử khám phá hoặc thêm lại ở B6 nếu còn thời gian.

| KB | Ca bỏ | Căn cứ liên quan |
|---|---|---|
| KB-102 | Để trống từng trường Họ tên, Email, Mật khẩu (trình duyệt chặn bằng `required`) | YC-104, LN-102 |
| KB-105 | Bấm Back sau đăng xuất vẫn thấy trang hồ sơ | NV-105 |
| KB-106 | Đăng nhập bằng email chưa đăng ký | YC-107, NV-103 |
| KB-107 | `locked@gmail.com` đăng nhập WebAdmin | YC-108 |
| KB-109 | Để trống Họ và tên (trình duyệt chặn) | YC-114 |
| KB-112 | Mở `/profile` trên giao diện khi chưa đăng nhập | NV-105 |
| KB-113 | Tìm chuỗi không khớp `zzz` | YC-117 |
| KB-117 | Tài khoản `test_` vai seller đăng nhập WebAdmin | YC-122, NV-116 |

## Lịch sử sửa

- 19/12/2026 – Lê Quang Trường: bản đầu, 18 KB, 33 ca. Bỏ qua rà soát theo yêu cầu, tự chuyển DAT.
- 19/12/2026 – Lê Quang Trường: J-PUSH 18 KB (OMNI-335..352) và 45 liên kết, chuyển DA_DAY_JIRA.
