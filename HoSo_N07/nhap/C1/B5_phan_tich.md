---
buoc: B5
cum: C1
nguoi_viet: Lê Quang Trường
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B5 – Phân tích đầu vào, bảng quyết định, chuyển trạng thái – Cụm C1 Tài khoản & phân quyền

Bản nháp này viết ngày 19/12/2026. Căn cứ gồm:
- 25 YC từ YC-101 đến YC-125 và LN-101 đến LN-106 (`B2b_yeu_cau.md`, `DA_DAY_JIRA`).
- 18 kịch bản KB-101 đến KB-118 (OMNI-335 đến 352, 33 ca dự kiến; `B4_kich_ban.md`, `DA_DAY_JIRA`).
- Mã backend, đường dẫn gốc `MobileApp/backend/src/`: `routes/auth.js`, `routes/user.js`, `routes/admin.js`, `routes/vouchers.js`, `routes/shipper.js`, `middlewares/auth.js`, `middlewares/upload.js`.
- Mã giao diện: `WebClient/src/pages/SignUp.jsx`, `Login.jsx`, `Profile.jsx`; `WebAdmin/src/App.jsx`, `components/Sidebar.jsx`, `pages/Users.jsx`.
- Lược đồ `MobileApp/backend/supabase/migrations/20261215000000_init_schema.sql:32-47` và seed `MobileApp/backend/supabase/seed_qa.sql:29-40`.

Bản này gồm ba phần:
- Mục 1: 10 phân tích đầu vào PT-101 đến PT-110.
- Mục 2: bảng quyết định của 2 kịch bản loại Bảng quyết định (KB-116, KB-117).
- Mục 3: bảng chuyển trạng thái của phiên đăng nhập và của tài khoản, dùng cho 3 kịch bản loại Chuyển trạng thái (KB-105, KB-107, KB-115).

Mục 2 và mục 3 sẽ được chép vào Description của kịch bản tương ứng khi J-PUSH (hành động "sửa" KB, thêm mục "Phân tích B5", giữ phần cũ). Mục 4 đề xuất 2 NV mới cho những hành vi mã cho phép mà CNPM không mô tả.

Kết quả mong đợi lấy theo YC và LN. Chỗ nào chỉ biết hành vi từ mã thì ghi "theo mã" và không dùng để kết luận lỗi. Mọi PT có work type Phân tích đầu vào, Parent là Epic `[C1] Tài khoản & phân quyền` (OMNI-60), Assignee là Lê Quang Trường, Labels là `c1`. Mục "Ca tương ứng" đã điền ở B6 (19/12/2026).

C1 không có miền tiền tệ, nên không có biên VND. Các biên ở đây là độ dài chuỗi, số dòng và giới hạn của thư viện.

## 1. Phân tích đầu vào

### PT-101 – Email khi đăng ký → `OMNI-408`

- **Summary:** `[PT-101] Email khách nhập khi đăng ký tài khoản`
- **Điều kiện.** Trường `email` ở form `/signup` (`SignUp.jsx:100-105`, `type="email"`, `required`) và trong body `POST /auth/register` (`auth.js:70-85`).
- **Miền hợp lệ.** Chuỗi email khác rỗng, chưa có tài khoản nào trùng khi so không phân biệt chữ hoa (YC-103). Cột `email` là `text not null unique` (`init_schema.sql:34`). Server lưu email đã cắt khoảng trắng và đổi chữ thường (`auth.js:94`).
- **Lớp hợp lệ.**
  - V1: email mới, viết thường (`test_c1_b5@gmail.com`).
  - V2: email mới, có chữ hoa (`Test_C1_B5@Gmail.com`). Theo LN-101 email được lưu chữ thường.
- **Lớp không hợp lệ.**
  - X1: rỗng.
  - X2: sai định dạng (`abc`). Giao diện chặn bằng `type="email"`, server không kiểm định dạng (theo mã).
  - X3: trùng nguyên chuỗi với tài khoản đã có (`customer@gmail.com`).
  - X4: trùng nhưng khác chữ hoa (`CUSTOMER@gmail.com`, H-12).
  - X5: toàn dấu cách khi gửi thẳng API. Theo mã qua được kiểm `!email` (`auth.js:72`) rồi lưu thành chuỗi rỗng.
- **Giá trị biên.** Không có ngưỡng độ dài trong YC và lược đồ (CHƯA CÓ CĂN CỨ). Biên chuỗi rỗng: `""` (dưới, không hợp lệ), `"a@b.co"` (tại, ngắn nhất hợp lệ theo trình duyệt), `"ab@b.co"` (trên).
- **Giá trị đại diện.** `test_c1_b5@gmail.com`, `CUSTOMER@gmail.com`, `customer@gmail.com`, `abc`.
- **Kết quả mong đợi theo YC.**
  - V1, V2 thì tạo tài khoản, chuyển sang `/login` (YC-101).
  - X3, X4 thì không tạo tài khoản mới (YC-103).
- **Theo mã, chưa có YC.**
  - X3 trả 400 "Email đã tồn tại" (`auth.js:83-85`).
  - X4 vượt bước kiểm trùng vì so chuỗi gốc (`auth.js:80`), rồi bị ràng buộc `unique` chặn, trả 400 "Tạo tài khoản thất bại" kèm `details` lỗi CSDL (`auth.js:103-108`, NV-101).
  - X5 chưa có YC. Đề xuất ghi quan sát, không kết luận lỗi.
- **Ca tương ứng.** V1 → TC-101 (OMNI-505); X3 → TC-106 (OMNI-510); X4 → TC-107 (OMNI-511). X1, X2, V2, X5 không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-101, YC-103.

### PT-102 – Mật khẩu và nhập lại mật khẩu khi đăng ký → `OMNI-409`

- **Summary:** `[PT-102] Mật khẩu và Nhập lại mật khẩu khi đăng ký`
- **Điều kiện.** Hai trường `password`, `confirmPassword` ở `/signup` (`SignUp.jsx:115-135`). Chỉ `password` được gửi lên API (`SignUp.jsx:27-31`).
- **Miền hợp lệ.** Chuỗi khác rỗng (LN-102), hai trường giống hệt nhau (YC-102). Ngưỡng độ dài tối thiểu CHƯA CÓ CĂN CỨ (YC-104).
- **Lớp hợp lệ.** V1: hai trường khớp, độ dài ≥ 1 (`123456`).
- **Lớp không hợp lệ.**
  - X1: hai trường khác nhau.
  - X2: rỗng.
  - X3: khớp nhau nhưng chỉ có dấu cách. Theo mã server nhận vì không cắt khoảng trắng mật khẩu.
- **Giá trị biên.**
  - Biên dưới độ dài: 0 ký tự (dưới, không hợp lệ), 1 ký tự (tại, H-13), 2 ký tự (trên).
  - Biên trên do thư viện băm: bcrypt chỉ dùng 72 byte đầu (`auth.js:87`). Thử 71, 72, 73 ký tự: với 73 ký tự, đăng nhập bằng 72 ký tự đầu cũng có thể thành công. Đây là đoán lỗi theo đặc tính bcrypt, YC chưa nêu ngưỡng trên (CHƯA CÓ CĂN CỨ), chỉ để khám phá.
- **Giá trị đại diện.** `123456` / `123456`; `123456` / `1234567`; `a`.
- **Kết quả mong đợi theo YC.**
  - X1: toast đỏ "Mật khẩu xác nhận không khớp", không gửi yêu cầu (YC-102).
  - X2: bị từ chối (YC-104, LN-102).
  - 1 ký tự: hệ thống hiện chấp nhận. Chỉ ghi hành vi vì ngưỡng CHƯA CÓ CĂN CỨ (NV-102).
- **Chỗ chỉ chặn ở giao diện.** So khớp X1 chỉ có ở `SignUp.jsx:20-23`. API không có trường nhập lại nên không áp dụng.
- **Ca tương ứng.** V1 → TC-101 (OMNI-505); X1 → TC-102 (OMNI-506); biên 1 ký tự → TC-103 (OMNI-507). Biên 72/73 byte và X3 không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-102, YC-104.

### PT-103 – Họ tên khi đăng ký → `OMNI-410`

- **Summary:** `[PT-103] Họ tên khách nhập khi đăng ký`
- **Điều kiện.** Trường `name` ở `/signup` (`SignUp.jsx:85-90`, `required`) và trong body `POST /auth/register`.
- **Miền hợp lệ.** Chuỗi khác rỗng; server cắt khoảng trắng hai đầu trước khi lưu (`auth.js:96`, LN-102). Cột `name text not null` (`init_schema.sql:36`). Ngưỡng độ dài và bộ ký tự CHƯA CÓ CĂN CỨ.
- **Lớp hợp lệ.**
  - V1: tên có chữ, có dấu tiếng Việt (`Lê Văn Thử`).
  - V2: tên có khoảng trắng hai đầu (`  Lê Văn Thử  `), lưu thành `Lê Văn Thử`.
- **Lớp không hợp lệ.**
  - X1: rỗng. Giao diện chặn bằng `required`, server trả 400 "Thiếu email, password hoặc name" (`auth.js:72-74`).
  - X2: toàn dấu cách. Qua `required` và `!name`, lưu thành chuỗi rỗng (NV-102).
- **Giá trị biên.** Độ dài sau khi cắt: 0 (dưới, X2), 1 (tại, `A`), 2 (trên, `AB`).
- **Giá trị đại diện.** `Lê Văn Thử`, `   `, `A`.
- **Kết quả mong đợi theo YC.** Trống thì bị từ chối (YC-104). Toàn dấu cách hiện được chấp nhận; quy tắc tên CHƯA CÓ CĂN CỨ, chỉ ghi hành vi.
- **Ca tương ứng.** V1 → TC-101 (OMNI-505); X1 → TC-105 (OMNI-509, qua API); X2 → TC-104 (OMNI-508).
- **Liên kết:** YC-104.

### PT-104 – Email và mật khẩu khi đăng nhập → `OMNI-411`

- **Summary:** `[PT-104] Email và mật khẩu người dùng nhập khi đăng nhập`
- **Điều kiện.** Cặp `email`, `password` ở `/login` WebClient, WebAdmin và trong body `POST /auth/login` (`auth.js:10-36`).
- **Miền hợp lệ.** Email trùng nguyên chuỗi với email đã lưu (LN-101, YC-109), tài khoản `is_active = true`, mật khẩu đúng.
- **Lớp hợp lệ.** V1: `customer@gmail.com` / `123456`.
- **Lớp không hợp lệ.**
  - X1: thiếu email hoặc mật khẩu khi gửi thẳng API. Theo mã trả 400 "Missing email or password" (`auth.js:13-14`).
  - X2: email chưa đăng ký. 400 "User not found" (`auth.js:22-23`).
  - X3: email đúng, mật khẩu sai. 400 "Wrong password" (`auth.js:29-30`).
  - X4: email khác chữ hoa (`Customer@Gmail.com`). 400 "User not found" vì so `eq` nguyên chuỗi (`auth.js:19`, YC-109).
  - X5: email có dấu cách đầu hoặc cuối khi gửi thẳng API. Theo mã cũng 400 "User not found" vì không cắt khoảng trắng.
  - X6: tài khoản bị khoá (`locked@gmail.com`). 403 "Account locked" (`auth.js:25-26`, YC-108).
- **Giá trị biên.** Không có biên số. Thứ tự kiểm trong mã là: tồn tại, rồi khoá, rồi mật khẩu. Vì vậy `locked@gmail.com` với mật khẩu sai vẫn nhận 403 "Account locked" (theo mã). Hệ quả là API cho biết tài khoản bị khoá mà không cần mật khẩu, cùng loại với NV-103.
- **Giá trị đại diện.** `customer@gmail.com`/`123456`; `customer@gmail.com`/`654321`; `Customer@Gmail.com`/`123456`; `locked@gmail.com`/`123456`.
- **Kết quả mong đợi theo YC.**
  - V1: cấp JWT, về `/` (YC-106).
  - X2, X3: bị từ chối, ở lại `/login` (YC-107).
  - X4: bị từ chối (YC-109).
  - X6: bị từ chối ở cả hai web (YC-108).
- **Ca tương ứng.** V1 → TC-109 (OMNI-513), TC-116 (OMNI-520); X2 → TC-112 (OMNI-516); X3 → TC-111 (OMNI-515); X4 → TC-113 (OMNI-517); X6 → TC-114 (OMNI-518), TC-115 (OMNI-519). X1, X5 và trường hợp khoá kèm sai mật khẩu không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-106, YC-107, YC-108, YC-109.

### PT-105 – Token và vai của người gọi API cần đăng nhập → `OMNI-413`

- **Summary:** `[PT-105] Header Authorization và vai trong token khi gọi API hồ sơ và API quản trị`
- **Điều kiện.** Header `Authorization: Bearer <JWT>` mà `authMiddleware` đọc (`middlewares/auth.js:8-24`). Token chứa `id` và `role`, hạn 7 ngày (`auth.js:32-36`).
- **Miền hợp lệ.** Header có dạng `Bearer <token>`, token ký bằng `JWT_SECRET`, còn hạn; nếu route có danh sách vai thì `role` trong token phải nằm trong danh sách.
- **Lớp hợp lệ.**
  - V1: token hợp lệ, route không giới hạn vai (`/user/profile`, `/user/upload-avatar`).
  - V2: token hợp lệ, vai nằm trong danh sách của route (admin gọi `/admin/users`).
- **Lớp không hợp lệ.**
  - X1: không có header. 401 "Unauthorized" (`middlewares/auth.js:11`, YC-112).
  - X2: có header nhưng token sai hoặc bị sửa. 401 "Invalid token" (`middlewares/auth.js:21-22`).
  - X3: header thiếu tiền tố `Bearer ` (chỉ có token). `split(" ")[1]` không có giá trị, nên cũng 401 "Invalid token" (theo mã).
  - X4: token hợp lệ nhưng vai không nằm trong danh sách. 403 "Forbidden" (`middlewares/auth.js:17-19`, YC-124).
  - X5: token hợp lệ của tài khoản đã bị khoá sau khi đăng nhập. Theo mã vẫn qua vì middleware không đọc `is_active` (LN-103). YC-119 mong đợi bị từ chối (Phỏng đoán, NV-112).
  - X6: token hợp lệ nhưng vai trong token đã cũ vì admin vừa đổi vai. Theo mã vẫn dùng vai cũ (LN-104). YC-121 mong đợi theo vai mới (Phỏng đoán, NV-113).
- **Giá trị biên.** Hạn token 7 ngày: 7 ngày trừ 1 giây, đúng 7 ngày, 7 ngày cộng 1 giây. Không kiểm được nếu không đổi đồng hồ máy chủ, đề xuất để ngoài phạm vi L1 (câu hỏi 3).
- **Giá trị đại diện.** Không header; `Bearer abc`; token của customer gọi `/admin/users`; token của `test_` vừa bị khoá.
- **Kết quả mong đợi theo YC.** X1 thì 401 (YC-112). X4 thì 403, không có dữ liệu (YC-124). X5, X6 theo YC-119, YC-121 mức Phỏng đoán, chưa dùng kết luận lỗi.
- **Ca tương ứng.** X1 → TC-123 (OMNI-527); X2 → TC-124 (OMNI-528); X4 → TC-137 (OMNI-541), TC-138 (OMNI-542); X5 → TC-130 (OMNI-534); X6 → TC-131 (OMNI-535). X3 và biên hạn 7 ngày không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-112, YC-119, YC-121, YC-124.

### PT-106 – Họ tên và số điện thoại khi cập nhật hồ sơ → `OMNI-414`

- **Summary:** `[PT-106] Họ tên và số điện thoại customer nhập ở trang Hồ sơ`
- **Điều kiện.** Hai trường `name`, `phone` ở tab "Hồ sơ cá nhân" (`Profile.jsx:184-205`) gửi qua `PUT /user/profile` (`Profile.jsx:84-98`, `user.js:28-53`). Ô email bị khoá, không gửi lên.
- **Miền hợp lệ.** `name` khác rỗng (`user.js:32-34`, LN-105). `phone` là chuỗi tự do, cột `phone text` (`init_schema.sql:37`). Định dạng số điện thoại CHƯA CÓ CĂN CỨ (YC-114).
- **Lớp hợp lệ.**
  - V1: tên có chữ, số điện thoại 10 chữ số bắt đầu bằng 0 (`0912345678`).
  - V2: số điện thoại để trống.
- **Lớp không hợp lệ (hoặc chưa rõ).**
  - X1: tên rỗng. Giao diện chặn bằng `required` ("Please fill out this field."); API trả 400 "Name is required".
  - X2: tên toàn dấu cách. Qua `required` và `!name`, server không cắt khoảng trắng nên lưu nguyên dấu cách (theo mã).
  - X3: số điện thoại có chữ (`abc`). Hiện lưu thành công (NV-108).
  - X4: số điện thoại rất dài (50 chữ số). Không có giới hạn trong lược đồ (theo mã).
- **Giá trị biên.**
  - Độ dài tên: 0 (dưới, X1), 1 (tại), 2 (trên).
  - Độ dài số điện thoại, nếu nhóm chốt quy tắc 10 chữ số: 9, 10, 11 chữ số. Hiện CHƯA CÓ CĂN CỨ nên chỉ ghi hành vi.
- **Giá trị đại diện.** `Customer Sửa` / `0912345678`; `Customer Sửa` / `abc`; `""`.
- **Kết quả mong đợi theo YC.** V1 thì lưu và hiện toast "Cập nhật hồ sơ thành công!" (YC-113). X1 bị chặn (YC-114). X3 hiện được chấp nhận, chỉ ghi hành vi.
- **Ca tương ứng.** V1 → TC-117 (OMNI-521); X1 → TC-119 (OMNI-523, qua API); X3 → TC-118 (OMNI-522). V2, X2, X4 không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-113, YC-114.

### PT-107 – Tệp ảnh đại diện → `OMNI-415`

- **Summary:** `[PT-107] Tệp customer chọn để làm ảnh đại diện`
- **Điều kiện.** Tệp chọn qua ô `<input type="file" accept="image/*">` (`Profile.jsx:172`), gửi dạng `multipart/form-data`, trường `avatar`, tới `POST /user/upload-avatar` (`Profile.jsx:100-119`, `user.js:56-98`). Multer lưu tạm trong bộ nhớ, không lọc loại tệp và không giới hạn kích thước (`upload.js:3`).
- **Miền hợp lệ.** Một tệp ảnh. Loại ảnh được chấp nhận và kích thước tối đa CHƯA CÓ CĂN CỨ.
- **Lớp hợp lệ.** V1: tệp `.jpg` hoặc `.png` nhỏ (dưới 1 MB).
- **Lớp không hợp lệ (hoặc chưa rõ).**
  - X1: tệp không phải ảnh (`.txt`). Giao diện lọc theo `accept="image/*"`, nhưng người dùng có thể chọn "All files". Server nhận và báo thành công (NV-109).
  - X2: không có tệp (gửi thẳng API). 400 "Không có file được gửi lên" (`user.js:62-64`).
  - X3: tệp ảnh rất lớn (khoảng 20 MB). Không có giới hạn (theo mã). Kết quả phụ thuộc giới hạn của kho Supabase.
- **Giá trị biên.** Không có ngưỡng kích thước trong YC hay mã (CHƯA CÓ CĂN CỨ). Không đặt biên số.
- **Giá trị đại diện.** `avatar.jpg` 100 KB; `note.txt`; không tệp.
- **Kết quả mong đợi theo YC.** V1 thì toast "Cập nhật ảnh đại diện thành công!" và ảnh được thay (YC-115). X1 chưa có YC, chỉ ghi hành vi.
- **Theo mã, cần lưu ý ở B6.** URL ảnh mới chỉ được gán vào trạng thái trang (`Profile.jsx:112`). Không có lệnh nào ghi URL vào cột `users.avatar`, vì `PUT /user/profile` chỉ gửi `name`, `phone` (`Profile.jsx:88-91`). Ca của KB-110 nên tải lại trang sau khi tải ảnh để quan sát. Xem NV-119 ở mục 4.
- **Ca tương ứng.** V1 → TC-120 (OMNI-524); X1 → TC-121 (OMNI-525). X2, X3 không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-115.

### PT-108 – Chuỗi tìm kiếm người dùng → `OMNI-416`

- **Summary:** `[PT-108] Chuỗi admin gõ vào ô tìm ở trang quản lý người dùng`
- **Điều kiện.** Ô tìm ở `/admin/users`. Giao diện gửi `GET /admin/users?search=<chuỗi>` sau mỗi lần gõ, không mã hoá chuỗi (`Users.jsx:17-33`). Server ghép chuỗi vào bộ lọc `email.ilike.%<chuỗi>%,name.ilike.%<chuỗi>%` và lấy tối đa 20 dòng (`admin.js:146-157`).
- **Miền hợp lệ.** Chuỗi bất kỳ. So khớp không phân biệt chữ hoa, theo phần chuỗi của email hoặc tên.
- **Lớp hợp lệ.**
  - V1: rỗng, hiện người dùng mới nhất, tối đa 20 dòng.
  - V2: khớp một phần tên (`Khách`, khớp 4 tài khoản seed `seed_qa.sql:37-40`).
  - V3: khớp một phần email (`shipper`, khớp 2 tài khoản).
  - V4: khác chữ hoa (`khách`). `ilike` không phân biệt chữ hoa, cho cùng kết quả như V2.
- **Lớp không hợp lệ (hoặc chưa rõ).**
  - X1: không khớp (`zzz`). Hiện "Không tìm thấy người dùng" (YC-117).
  - X2: chứa ký tự có nghĩa trong bộ lọc PostgREST (`a,b`, `(`, `%`) hoặc trong URL (`&`, `#`). Theo mã chuỗi được ghép thẳng, có thể làm hỏng bộ lọc. Kết quả mong đợi CHƯA CÓ CĂN CỨ. Đây là đoán lỗi, chỉ để khám phá.
- **Giá trị biên.** Số dòng hiện ra quanh giới hạn 20 (`admin.js:146`, NV-111): 19, 20, 21 người dùng. Seed có 10 tài khoản. Muốn chạm biên phải tạo thêm tài khoản `test_`, nên đề xuất để khám phá.
- **Giá trị đại diện.** `Khách`, `khách`, `zzz`, `a,b`.
- **Kết quả mong đợi theo YC.** V2 lọc ra đúng 4 dòng; X1 hiện "Không tìm thấy người dùng" (YC-117).
- **Ca tương ứng.** V2 → TC-125 (OMNI-529); X1 → TC-126 (OMNI-530). V1, V3, V4, X2 và biên 20 dòng không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-117.

### PT-109 – Giá trị vai khi đổi vai → `OMNI-417`

- **Summary:** `[PT-109] Giá trị role admin gửi khi đổi vai người dùng`
- **Điều kiện.** Trường `role` trong body `PUT /admin/users/:id/role` (`admin.js:184-196`). Giao diện chỉ cho chọn trong ô chọn (`Users.jsx:46`).
- **Miền hợp lệ.** Một trong 6 chuỗi `customer`, `seller`, `admin`, `cskh`, `shipper`, `thukho` (`admin.js:186`; cùng danh sách với CHECK ở `init_schema.sql:39-40`).
- **Lớp hợp lệ.**
  - V1: vai nội bộ (`cskh`).
  - V2: `customer`.
  - V3: `seller`. Hợp lệ theo mã, nhưng hệ thống chỉ có một người bán (NV-114).
- **Lớp không hợp lệ.**
  - X1: chuỗi ngoài danh sách (`superadmin`).
  - X2: đúng tên nhưng khác chữ hoa (`Admin`).
  - X3: rỗng hoặc thiếu trường.
  - X4: sai kiểu (`1`, `null`).
- **Giá trị biên.** Không có biên số. Biên chuỗi: `admin` (tại), `admi` (thiếu một ký tự), `admin ` (thừa khoảng trắng). So sánh trong `includes` là so tuyệt đối nên hai giá trị sau bị từ chối.
- **Giá trị đại diện.** `cskh`, `superadmin`, `Admin`.
- **Kết quả mong đợi theo YC.** V1 đến V3 thì lưu ngay, không hỏi xác nhận (YC-120). X1 đến X4 thì 400 "Invalid role" (YC-120, LN-104).
- **Ca tương ứng.** V1 → TC-127 (OMNI-531); X1 → TC-128 (OMNI-532); X2 → TC-129 (OMNI-533); V2 → TC-131 (OMNI-535, bước chuẩn bị). V3, X3, X4 không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-120.

### PT-110 – Mã người dùng trong API khoá và đổi vai → `OMNI-418`

- **Summary:** `[PT-110] Mã người dùng :id trong API khoá/mở khoá và đổi vai`
- **Điều kiện.** Tham số `:id` của `PUT /admin/users/:id/toggle-active` (`admin.js:165-182`) và `PUT /admin/users/:id/role` (`admin.js:184-196`). Cột `id` là `uuid` (`init_schema.sql:33`).
- **Miền hợp lệ.** UUID của một người dùng đang có.
- **Lớp hợp lệ.**
  - V1: UUID của tài khoản `test_` đang hoạt động hoặc đang khoá.
- **Lớp không hợp lệ (hoặc chưa rõ).**
  - X1: UUID đúng dạng nhưng không có người dùng. Theo mã, khoá trả 500 "Server error" vì đọc `user.is_active` của giá trị rỗng; đổi vai trả 200 với dữ liệu rỗng vì không kiểm lỗi.
  - X2: không phải UUID (`abc`). Theo mã đi vào cùng nhánh như X1.
  - X3: UUID của chính admin đang đăng nhập. Theo mã admin tự khoá hoặc tự hạ vai được (NV-115).
- **Giá trị biên.** Không có biên số.
- **Giá trị đại diện.** UUID của `test_c1_b5`; `00000000-0000-0000-0000-000000000000`; `abc`.
- **Kết quả mong đợi theo YC.** V1: khoá thì `is_active` đảo ngay; đổi vai thì lưu ngay (YC-118, YC-120). X1, X2, X3 chưa có YC, chỉ ghi hành vi. Không thử X3 trên tài khoản seed `dang@gmail.com`; nếu cần thì dùng một tài khoản `test_` vai admin.
- **Ca tương ứng.** V1 → TC-115 (OMNI-519), TC-127 (OMNI-531). X1, X2, X3 không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-118, YC-120.

## 2. Bảng quyết định

Mỗi bảng ghi đủ luật trước, sau đó là bảng đã gộp. Ký hiệu: Đ là đúng, S là sai, "–" là không xét.

### 2.1 KB-116 – Sidebar WebAdmin theo vai (OMNI-350)

Điều kiện: vai người dùng đã vào được WebAdmin, một điều kiện nhiều giá trị (`Sidebar.jsx:20-44`). Hành động: mỗi mục menu hiện hay ẩn. Ký hiệu "x" là hiện.

| Luật | Vai | Tổng quan | Khách hàng | Danh mục | Sản phẩm | Đơn hàng | Mã giảm giá | CSKH Chat | Shipper Portal | Căn cứ |
|---|---|---|---|---|---|---|---|---|---|---|
| R1 | admin | x | x | x | x | x | x | x | x | YC-123, `Sidebar.jsx:27-34` |
| R2 | cskh | x | | | | x | | x | | YC-123, `Sidebar.jsx:35-37` |
| R3 | shipper | x | | | | | | | x | YC-123, `Sidebar.jsx:38-39` |
| R4 | thukho | x | | x | x | x | | | | YC-123, `Sidebar.jsx:40-43` |

Số luật trước 6 (một luật mỗi vai trong CHECK của lược đồ), sau 4. Lý do gộp: customer và seller không bao giờ thấy Sidebar vì bị chặn ở `App.jsx:23-26` trước khi Sidebar hiện. Hai luật đó chuyển sang KB-117. KB-116 chạy cả 4 luật.

### 2.2 KB-117 – Chặn vào WebAdmin và chặn URL ngoài quyền (OMNI-351)

Điều kiện theo thứ tự xét:
- C1: đã đăng nhập WebAdmin (`App.jsx:20`).
- C2: vai thuộc nhóm nội bộ admin, cskh, shipper, thukho (`App.jsx:23-26`).
- C3: vai nằm trong danh sách vai của API mà trang gọi (`authMiddleware([...])`).

Bảng đầy đủ có 2³ = 8 luật.

| Luật | C1 | C2 | C3 | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|
| R1 | S | – | – | Mọi URL `/admin/*` chuyển về `/login` | `App.jsx:20` |
| R2 | Đ | S | – | Bị giữ ở `/login`, không vào được `/admin` | YC-122, `App.jsx:23-26` |
| R3 | Đ | Đ | S | API trả 403 "Forbidden", không có dữ liệu. Khung trang vẫn mở (NV-117) | YC-124, LN-106 |
| R4 | Đ | Đ | Đ | Vào được, có dữ liệu (phủ ở KB-116 và các cụm sở hữu trang) | LN-106 |

Số luật trước 8, sau 4. Lý do gộp: giao diện dừng ở điều kiện sai đầu tiên. Chưa đăng nhập thì không có vai để xét C2, C3. Không phải vai nội bộ thì giao diện không gọi API của trang nên C3 không xét. KB-117 chạy R2 (customer) và R3 (shipper mở `/admin/users`, cskh mở `/admin/products` và `/admin/vouchers`). R1 ghi lại để làm khám phá.

**Bảng phụ: vai được API nhận theo từng trang**, lấy từ mã để xác định C3 khi viết ca ở B6.

| Trang WebAdmin | API chính | Vai API nhận | Căn cứ |
|---|---|---|---|
| Tổng quan `/admin` | `GET /admin/dashboard` | admin, seller, thukho, cskh, shipper | `admin.js:9` |
| Khách hàng `/admin/users` | `GET /admin/users` | admin | `admin.js:144` |
| Sản phẩm `/admin/products` | `GET /admin/products` | admin, seller, thukho | `admin.js:239` |
| Danh mục `/admin/categories` | `GET /admin/categories` | admin, seller, thukho | `admin.js:721` |
| Đơn hàng `/admin/orders` | `GET /admin/orders` | admin, cskh, thukho | `admin.js:512` |
| Mã giảm giá `/admin/vouchers` | `GET /admin/vouchers` | admin | `admin.js:689`, `vouchers.js:30` |
| CSKH Chat `/admin/chat` | `GET /chat/support/sessions` | admin, cskh | `chat.js:194` |
| Shipper Portal `/admin/shipper` | `/shipper/*` | shipper, admin | `shipper.js:7` |

Bảng phụ cho thấy vai `seller` bị giao diện chặn (R2) nhưng được bốn API nhận: dashboard, sản phẩm, danh mục, tạo sản phẩm (`admin.js:198`). Điểm này không có trong CNPM, xem NV-120 ở mục 4.

## 3. Bảng chuyển trạng thái

C1 không có vòng đời đơn hàng. Hai đối tượng có trạng thái là phiên đăng nhập trên trình duyệt và tài khoản người dùng. Không có sự kiện nào của Mobile App.

### 3.1 Phiên đăng nhập trên WebClient (KB-105)

**Trạng thái.**
- S0: chưa đăng nhập. `localStorage` không có token.
- S1: đã đăng nhập. `localStorage` có token và thông tin người dùng.

**Sự kiện.**
- E1: đăng nhập đúng email và mật khẩu, tài khoản đang hoạt động.
- E2: đăng nhập sai (PT-104 lớp X2 đến X6).
- E3: bấm "Logout".
- E4: bấm Back của trình duyệt.
- E5: token hết hạn sau 7 ngày (không kiểm ở L1).

| Trạng thái \ Sự kiện | E1 | E2 | E3 | E4 | E5 |
|---|---|---|---|---|---|
| S0 | S1 (YC-106) | S0, báo lỗi (YC-107) | KHL: không có nút Logout | S0. Trang trước có thể còn hiện dữ liệu cũ (NV-105) | – |
| S1 | – (không xét) | – (không xét) | S0, giữ `omnimart_cart` (YC-110) | S1 | S0 khi gọi API (401) |

**Chuyển hợp lệ và kịch bản phủ.**

| Chuyển | KB | Ghi chú |
|---|---|---|
| S0 –E1→ S1 | KB-105 ca 1 | Kiểm JWT, về `/`, Navbar có "Logout" |
| S1 –E3→ S0 | KB-105 ca 2 | Kiểm `localStorage` mất token, còn giỏ |
| S0 –E2→ S0 | KB-106 | Đã có ca ở KB-106 |

Phủ 0-switch: 2 chuyển đổi trạng thái hợp lệ (S0→S1, S1→S0) có 2 ca. Chuyển không hợp lệ quan trọng là S0 × E4 sau đăng xuất (NV-105); ca này đã bỏ ở B4, để khám phá.

### 3.2 Tài khoản và đăng nhập mới (KB-107)

**Trạng thái.**
- A: hoạt động (`is_active = true`).
- K: bị khoá (`is_active = false`).

**Sự kiện.**
- T: admin bấm nút khoá/mở. Cùng một API đảo giá trị (`admin.js:165-182`), nên ở A là "Khóa tài khoản", ở K là "Mở khóa".
- E1: người dùng đăng nhập đúng mật khẩu.

| Trạng thái \ Sự kiện | T | E1 |
|---|---|---|
| A | K (YC-118) | A, được cấp JWT (YC-106) |
| K | A (YC-118) | K, 403 "Account locked" (YC-108, LN-103) |

**Chuyển hợp lệ và kịch bản phủ.**

| Chuyển | KB | Ghi chú |
|---|---|---|
| A –T→ K | KB-107 ca 2 | Đăng nhập ngay sau đó bị 403 |
| K –T→ A | KB-107 ca 2 | Đăng nhập lại thành công |
| K –E1→ K (bị chặn) | KB-107 ca 1 | `locked@gmail.com` ở WebClient |

Phủ 0-switch: 2/2 chuyển hợp lệ. Vì T là sự kiện đảo, bấm hai lần liền sẽ đưa tài khoản về trạng thái cũ mà không hỏi xác nhận (NV-115). B6 ghi rõ trạng thái trước mỗi lần bấm.

### 3.3 Phiên đang mở khi tài khoản bị khoá hoặc đổi vai (KB-115, Phỏng đoán)

Bảng này ghép trạng thái của phiên với sự kiện do admin gây ra trong lúc phiên đang mở.

**Trạng thái.**
- P1: phiên đang mở của tài khoản hoạt động, vai X.
- P2: phiên bị chặn (mọi API cần đăng nhập trả 401 hoặc 403).

**Sự kiện.**
- T: admin khoá tài khoản.
- R: admin đổi vai từ X sang Y.
- U: người dùng gọi tiếp một API cần đăng nhập (xem hồ sơ, mở Shipper Portal).

| Trạng thái \ Sự kiện | T rồi U | R rồi U |
|---|---|---|
| P1 | Mong đợi theo YC-119: P2. **Theo mã:** vẫn P1 tới khi token hết hạn, vì middleware không đọc `is_active` (LN-103) | Mong đợi theo YC-121: quyền theo vai Y ngay. **Theo mã:** vẫn dùng vai X trong token (LN-104) |
| P2 | – | – |

**Kịch bản phủ.** KB-115 ca 1 phủ ô T (khoá `test_` vai customer đang mở `/profile`). KB-115 ca 2 phủ ô R (hạ `test_` vai shipper về customer đang mở Shipper Portal). Cả hai YC ở mức Phỏng đoán, nên kết quả chỉ ghi quan sát; báo lỗi chỉ khi nhóm chốt kỳ vọng (câu hỏi 2 của B2c).

### 3.4 Phần chép vào Description từng KB khi J-PUSH

- **KB-105 (OMNI-339):** chép bảng 3.1 và hai dòng chuyển hợp lệ S0→S1, S1→S0.
- **KB-107 (OMNI-341):** chép bảng 3.2, ba dòng chuyển và ghi chú về sự kiện đảo.
- **KB-115 (OMNI-349):** chép bảng 3.3 kèm dòng "Phỏng đoán, chỉ ghi quan sát".
- **KB-116 (OMNI-350):** chép bảng 2.1 và dòng "số luật trước 6, sau 4, lý do gộp".
- **KB-117 (OMNI-351):** chép bảng 2.2 sau gộp, dòng "số luật trước 8, sau 4, lý do gộp" và bảng phụ vai theo trang.

## 4. Nghi vấn mới đề xuất

Theo B5, hành vi mã cho phép mà CNPM không mô tả thì thêm NV, không kết luận lỗi. Hai NV dưới đây tiếp nối dải NV-101 đến NV-118 của C1.

### NV-119 – Ảnh đại diện tải lên không được lưu vào hồ sơ → `OMNI-419`

- **Summary:** `[NV-119] Ảnh đại diện tải lên thành công nhưng không được ghi vào hồ sơ người dùng`
- **Điểm chưa rõ.**
  - API tải ảnh chỉ đưa tệp lên kho `avatars` rồi trả URL (`user.js:85-92`). API này không cập nhật cột `users.avatar`.
  - Giao diện gán URL vào trạng thái trang (`Profile.jsx:112`), nhưng lệnh lưu hồ sơ chỉ gửi `name`, `phone` (`Profile.jsx:88-91`).
  - Phản hồi đăng nhập cũng không có trường `avatar` (`auth.js:51-59`).
  - Theo mã, ảnh mới có thể mất sau khi tải lại trang hoặc đăng nhập lại. Điều này chưa được quan sát ở P-C1-1.
- **Vì sao.** CNPM và YC-115 nói "ảnh đại diện được thay" nhưng không nói ảnh phải còn sau khi tải lại trang.
- **Cách xử lý.** KB-110 ca 1 thêm bước tải lại trang và đăng nhập lại, chỉ ghi quan sát. Hỏi nhóm có cần YC "ảnh đại diện được lưu lâu dài" không.
- **Ảnh hưởng.** Người dùng tưởng đã đổi ảnh nhưng ảnh không còn; tệp vẫn chiếm chỗ trong kho.
- **YC liên quan.** YC-115.

### NV-120 – Vai seller bị chặn ở giao diện WebAdmin nhưng API quản trị vẫn nhận → `OMNI-420`

- **Summary:** `[NV-120] Tài khoản vai seller bị WebAdmin chặn nhưng vẫn gọi được API dashboard, sản phẩm, danh mục bằng token`
- **Điểm chưa rõ.**
  - Giao diện chỉ cho admin, cskh, shipper, thukho vào (`App.jsx:23-26`, YC-122).
  - Bốn API quản trị vẫn có `seller` trong danh sách vai: `GET /admin/dashboard` (`admin.js:9`), `POST /admin/products` (`admin.js:198`), `GET /admin/products` (`admin.js:239`), `GET /admin/categories` (`admin.js:721`).
  - Admin đổi được vai sang seller (`admin.js:186`, NV-114). Từ đó, token seller lấy bằng `POST /auth/login` gọi thẳng được các API trên.
- **Vì sao.** Mục 9.3 của cấu hình nhóm để seller và shop ngoài phạm vi, CNPM không mô tả quyền của seller. Mã còn sót quyền seller từ kiến trúc nhiều shop (`auth.js:38-47`, `auth.js:111`).
- **Cách xử lý.** Không thêm ca ở L1 vì seller ngoài phạm vi. Ghi để nhóm quyết định có cần YC "API quản trị từ chối vai không được vào WebAdmin" không. Nếu có thì thêm một luật vào KB-117.
- **Ảnh hưởng.** Một tài khoản bị chặn khỏi WebAdmin vẫn xem được doanh thu và tạo được sản phẩm qua API.
- **YC liên quan.** YC-122, YC-124.

## 5. Chỗ chỉ chặn ở giao diện

C1 không có ngưỡng tiền chỉ tính ở giao diện như phí ship ở `Checkout.jsx:85`. Nhưng có bảy chỗ chỉ chặn ở giao diện, còn server không chặn hoặc chặn khác. Khi viết B6, các chỗ này cần ca kiểm cả giao diện lẫn API (hoặc ghi rõ chỉ kiểm giao diện):

| Chỗ chặn ở giao diện | Server | PT / KB |
|---|---|---|
| Mật khẩu nhập lại phải khớp (`SignUp.jsx:20-23`) | Không có trường nhập lại | PT-102 / KB-102 (chỉ giao diện) |
| Định dạng email `type="email"` (`SignUp.jsx:100`) | Không kiểm định dạng | PT-101 / KB-101, KB-103 |
| Họ tên bắt buộc `required` khi đăng ký và ở Hồ sơ | Kiểm `!name`, không cắt khoảng trắng ở Hồ sơ (`user.js:32`) | PT-103, PT-106 / KB-102, KB-109 |
| Chỉ chọn tệp ảnh `accept="image/*"` (`Profile.jsx:172`) | Nhận mọi loại tệp (`upload.js:3`) | PT-107 / KB-110 |
| Ô chọn vai chỉ có giá trị hợp lệ (`Users.jsx`) | Có kiểm danh sách (`admin.js:186`) | PT-109 / KB-114 (ca API) |
| Chặn customer, seller khỏi WebAdmin (`App.jsx:23-26`) | Phân quyền theo từng API; seller lọt bốn API | PT-105 / KB-117, NV-120 |
| Ẩn mục Sidebar ngoài quyền (`Sidebar.jsx:27-44`) | API trả 403, nhưng khung trang vẫn mở khi gõ URL | KB-116, KB-117, NV-117 |

## 6. Tự kiểm

| Tiêu chí ("Xong khi" của B5 và QUY TẮC CHUNG) | Kết quả |
|---|---|
| Mỗi điều kiện đầu vào quan trọng có PT | Đạt, 10 PT: email đăng ký, mật khẩu, họ tên đăng ký, thông tin đăng nhập, token và vai, hồ sơ, tệp ảnh, chuỗi tìm, giá trị vai, mã người dùng |
| PT có miền, lớp hợp lệ, lớp không hợp lệ mỗi lớp một dòng, biên 3 điểm, đại diện, ca tương ứng để trống | Đạt. PT-107, 109, 110 không có biên số và có ghi rõ |
| PT liên kết tới YC | Đạt, 20 liên kết |
| Mọi YC có thể nhập liệu của C1 có PT | Đạt, 18/25 YC có PT. 7 YC còn lại (YC-105, 110, 111, 116, 122, 123, 125) không có đầu vào người dùng nhập. Các YC này được phủ bằng bảng ở mục 2, mục 3 hoặc bằng KB có sẵn |
| KB loại Bảng quyết định có bảng đủ luật và bảng gộp, ghi số luật trước/sau và lý do | Đạt, 2 KB: 116, 117 |
| KB loại Chuyển trạng thái có bảng trạng thái × sự kiện | Đạt, 3 bảng cho KB-105, 107, 115 |
| Phủ mọi chuyển hợp lệ và các chuyển không hợp lệ quan trọng | Đạt: 4/4 chuyển hợp lệ của phiên và tài khoản; ô không hợp lệ quan trọng S0 × E4, K × E1 có ghi |
| Hành vi mã cho phép mà CNPM không tả thì thêm NV, không kết luận lỗi | Đạt, NV-119, NV-120 |
| Dùng dữ liệu seed | Đạt: 10 tài khoản seed, mật khẩu `123456`; khoá và đổi vai chỉ dùng tài khoản `test_` |
| Mọi khẳng định có nguồn | Đạt, chỗ không có căn cứ ghi "CHƯA CÓ CĂN CỨ" hoặc "theo mã" |
| Không có nội dung Mobile App | Đạt |
| PT và phần sửa KB đã có trên Jira | Đạt. J-PUSH 19/12/2026: 10 PT, 2 NV, 23 liên kết, sửa 5 KB |

## 7. Nguồn đã đọc

- `HoSo_N07/nhap/C1/B2b_yeu_cau.md`, `B2c_user_story.md`, `B4_kich_ban.md` (đều `DA_DAY_JIRA`).
- `HoSo_N07/nhap/C5/B5_phan_tich.md`: mẫu trình bày.
- Sổ tay mục B5, D2, D5, D6, D7.
- Slide Bài 3: lớp tương đương, giá trị biên, bảng quyết định, chuyển trạng thái (0-switch).
- Mã backend, đường dẫn gốc `MobileApp/backend/src/`:
  - `routes/auth.js:9-126`
  - `routes/user.js:7-98`
  - `routes/admin.js:9-20, 143-198, 239, 512, 689, 721`
  - `routes/vouchers.js:30`, `routes/shipper.js:7`, `routes/chat.js:194`
  - `middlewares/auth.js:1-26`, `middlewares/upload.js:1-5`
- Mã giao diện:
  - `WebClient/src/pages/SignUp.jsx:18-39, 85-135`
  - `WebClient/src/pages/Profile.jsx:43-55, 84-119, 172-205`
  - `WebAdmin/src/App.jsx:16-60`
  - `WebAdmin/src/components/Sidebar.jsx:20-44`
  - `WebAdmin/src/pages/Users.jsx:17-50`
- Lược đồ `MobileApp/backend/supabase/migrations/20261215000000_init_schema.sql:32-47`.
- Seed `MobileApp/backend/supabase/seed_qa.sql:29-40`.

## 8. Câu hỏi cần chốt

1. **NV-119 và NV-120.** Đã chốt ngày 19/12/2026: Trường đồng ý đẩy Jira kèm hai NV (OMNI-419, OMNI-420).
2. **Biên 72 byte của bcrypt (PT-102).** Đây là giới hạn của thư viện, không có trong YC. Đề xuất chỉ làm khám phá, không viết ca ở B6.
3. **Thời hạn token 7 ngày (PT-105).** Không kiểm được nếu không đổi đồng hồ máy chủ. Đề xuất để ngoài phạm vi L1.
4. **Chuỗi tìm có ký tự đặc biệt (PT-108 lớp X2).** Chưa có căn cứ về kết quả mong đợi. Đề xuất làm khám phá; nếu thấy lỗi thật thì mới thêm YC.
5. **Kỳ vọng của KB-115** vẫn chờ câu hỏi 2 của B2c (YC-119, YC-121 mức Phỏng đoán).

## 9. Đã đẩy lên Jira

J-PUSH lúc 21:30 ngày 19/12/2026, Trường đồng ý trong khung chat. Việc đồng ý này cũng chốt câu hỏi số 1: tạo NV-119 và NV-120. 40 thao tác, không có lỗi; chi tiết ở `HoSo_N07/jira/nhat_ky.md`.

| Mã | Khoá | Mã | Khoá |
|---|---|---|---|
| PT-101 | OMNI-408 | PT-107 | OMNI-415 |
| PT-102 | OMNI-409 | PT-108 | OMNI-416 |
| PT-103 | OMNI-410 | PT-109 | OMNI-417 |
| PT-104 | OMNI-411 | PT-110 | OMNI-418 |
| PT-105 | OMNI-413 | NV-119 | OMNI-419 |
| PT-106 | OMNI-414 | NV-120 | OMNI-420 |

OMNI-412 không thuộc lượt đẩy này (khoá do người khác tạo xen giữa). Có 23 liên kết relates to từ PT và NV tới YC. Description của 5 kịch bản KB-105 (OMNI-339), KB-107 (OMNI-341), KB-115 (OMNI-349), KB-116 (OMNI-350), KB-117 (OMNI-351) được thêm mục "Phân tích B5" sau đường kẻ ngang; phần cũ giữ nguyên.

## Lịch sử sửa

- 19/12/2026 – Lê Quang Trường: bản đầu, 10 PT, 2 bảng quyết định, 3 bảng chuyển trạng thái, 2 NV đề xuất. Bỏ qua rà soát theo yêu cầu, tự chuyển DAT.
- 19/12/2026 21:30 – Lê Quang Trường: J-PUSH 40 thao tác (10 PT, 2 NV, 23 liên kết, sửa 5 KB), chuyển DA_DAY_JIRA.
