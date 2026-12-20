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
- Mã backend, đường dẫn gốc :.
- Mã giao diện:.
- Lược đồ và seed.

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
- **Điều kiện.** Trường `email` ở form trang đăng ký tài khoản (`type="email"`, `required`) và trong body chức năng đăng ký tài khoản.
- **Miền hợp lệ.** Chuỗi email khác rỗng, chưa có tài khoản nào trùng khi so không phân biệt chữ hoa (YC-103). Cột `email` là `text not null unique`. Server lưu email đã cắt khoảng trắng và đổi chữ thường.
- **Lớp hợp lệ.**
 - V1: email mới, viết thường (`test_c1_b5@gmail.com`).
 - V2: email mới, có chữ hoa (`Test_C1_B5@Gmail.com`). Theo LN-101 email được lưu chữ thường.
- **Lớp không hợp lệ.**
 - X1: rỗng.
 - X2: sai định dạng (`abc`). Giao diện chặn bằng `type="email"`, server không kiểm định dạng (theo mã).
 - X3: trùng nguyên chuỗi với tài khoản đã có (`customer@gmail.com`).
 - X4: trùng nhưng khác chữ hoa (`CUSTOMER@gmail.com`, ).
 - X5: toàn dấu cách khi gửi thẳng dịch vụ hệ thống. Theo mã qua được kiểm `!email` rồi lưu thành chuỗi rỗng.
- **Giá trị biên.** Không có ngưỡng độ dài trong YC và lược đồ (CHƯA CÓ CĂN CỨ). Biên chuỗi rỗng: `""` (dưới, không hợp lệ), `"a@b.co"` (tại, ngắn nhất hợp lệ theo trình duyệt), `"ab@b.co"` (trên).
- **Giá trị đại diện.** `test_c1_b5@gmail.com`, `CUSTOMER@gmail.com`, `customer@gmail.com`, `abc`.
- **Kết quả mong đợi theo YC.**
 - V1, V2 thì tạo tài khoản, chuyển sang trang đăng nhập (YC-101).
 - X3, X4 thì không tạo tài khoản mới (YC-103).
- **Theo mã, chưa có YC.**
 - X3 trả từ chối do dữ liệu không hợp lệ.
 - X4 vượt bước kiểm trùng vì so chuỗi gốc, rồi bị ràng buộc `unique` chặn, trả từ chối do dữ liệu không hợp lệ kèm `details` lỗi CSDL (NV-101).
 - X5 chưa có YC. Đề xuất ghi quan sát, không kết luận lỗi.
- **Ca tương ứng.** V1 → TC-101 (OMNI-505); X3 → TC-106 (OMNI-510); X4 → TC-107 (OMNI-511). X1, X2, V2, X5 không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-101, YC-103.

### PT-102 – Mật khẩu và nhập lại mật khẩu khi đăng ký → `OMNI-409`

- **Summary:** `[PT-102] Mật khẩu và Nhập lại mật khẩu khi đăng ký`
- **Điều kiện.** Hai trường `password`, `confirmPassword` ở trang đăng ký tài khoản. Chỉ `password` được gửi lên dịch vụ hệ thống.
- **Miền hợp lệ.** Chuỗi khác rỗng (LN-102), hai trường giống hệt nhau (YC-102). Ngưỡng độ dài tối thiểu CHƯA CÓ CĂN CỨ (YC-104).
- **Lớp hợp lệ.** V1: hai trường khớp, độ dài ≥ 1 (`123456`).
- **Lớp không hợp lệ.**
 - X1: hai trường khác nhau.
 - X2: rỗng.
 - X3: khớp nhau nhưng chỉ có dấu cách. Theo mã server nhận vì không cắt khoảng trắng mật khẩu.
- **Giá trị biên.**
 - Biên dưới độ dài: 0 ký tự (dưới, không hợp lệ), 1 ký tự (tại, ), 2 ký tự (trên).
 - Biên trên do thư viện băm: mã hoá mật khẩu chỉ dùng 72 byte đầu. Thử 71, 72, 73 ký tự: với 73 ký tự, đăng nhập bằng 72 ký tự đầu cũng có thể thành công. Đây là đoán lỗi theo đặc tính mã hoá mật khẩu, YC chưa nêu ngưỡng trên (CHƯA CÓ CĂN CỨ), chỉ để khám phá.
- **Giá trị đại diện.** `123456` / `123456`; `123456` / `1234567`; `a`.
- **Kết quả mong đợi theo YC.**
 - X1: toast đỏ "Mật khẩu xác nhận không khớp", không gửi yêu cầu (YC-102).
 - X2: bị từ chối (YC-104, LN-102).
 - 1 ký tự: hệ thống hiện chấp nhận. Chỉ ghi hành vi vì ngưỡng CHƯA CÓ CĂN CỨ (NV-102).
- **Chỗ chỉ chặn ở giao diện.** So khớp X1 chỉ có ở. dịch vụ hệ thống không có trường nhập lại nên không áp dụng.
- **Ca tương ứng.** V1 → TC-101 (OMNI-505); X1 → TC-102 (OMNI-506); biên 1 ký tự → TC-103 (OMNI-507). Biên 72/73 byte và X3 không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-102, YC-104.

### PT-103 – Họ tên khi đăng ký → `OMNI-410`

- **Summary:** `[PT-103] Họ tên khách nhập khi đăng ký`
- **Điều kiện.** Trường `name` ở trang đăng ký tài khoản (`required`) và trong body chức năng đăng ký tài khoản.
- **Miền hợp lệ.** Chuỗi khác rỗng; server cắt khoảng trắng hai đầu trước khi lưu (LN-102). Cột `name text not null`. Ngưỡng độ dài và bộ ký tự CHƯA CÓ CĂN CỨ.
- **Lớp hợp lệ.**
 - V1: tên có chữ, có dấu tiếng Việt (`Lê Văn Thử`).
 - V2: tên có khoảng trắng hai đầu (` Lê Văn Thử `), lưu thành `Lê Văn Thử`.
- **Lớp không hợp lệ.**
 - X1: rỗng. Giao diện chặn bằng `required`, server trả từ chối do dữ liệu không hợp lệ.
 - X2: toàn dấu cách. Qua `required` và `!name`, lưu thành chuỗi rỗng (NV-102).
- **Giá trị biên.** Độ dài sau khi cắt: 0 (dưới, X2), 1 (tại, `A`), 2 (trên, `AB`).
- **Giá trị đại diện.** `Lê Văn Thử`, ` `, `A`.
- **Kết quả mong đợi theo YC.** Trống thì bị từ chối (YC-104). Toàn dấu cách hiện được chấp nhận; quy tắc tên CHƯA CÓ CĂN CỨ, chỉ ghi hành vi.
- **Ca tương ứng.** V1 → TC-101 (OMNI-505); X1 → TC-105 (OMNI-509, qua dịch vụ hệ thống); X2 → TC-104 (OMNI-508).
- **Liên kết:** YC-104.

### PT-104 – Email và mật khẩu khi đăng nhập → `OMNI-411`

- **Summary:** `[PT-104] Email và mật khẩu người dùng nhập khi đăng nhập`
- **Điều kiện.** Cặp `email`, `password` ở trang đăng nhập WebClient, WebAdmin và trong body chức năng đăng nhập.
- **Miền hợp lệ.** Email trùng nguyên chuỗi với email đã lưu (LN-101, YC-109), tài khoản trạng thái hoạt động tài khoản = true`, mật khẩu đúng.
- **Lớp hợp lệ.** V1: `customer@gmail.com` / `123456`.
- **Lớp không hợp lệ.**
 - X1: thiếu email hoặc mật khẩu khi gửi thẳng dịch vụ hệ thống. Theo mã trả từ chối do dữ liệu không hợp lệ.
 - X2: email chưa đăng ký. từ chối do dữ liệu không hợp lệ.
 - X3: email đúng, mật khẩu sai. từ chối do dữ liệu không hợp lệ.
 - X4: email khác chữ hoa (`Customer@Gmail.com`). từ chối do dữ liệu không hợp lệ vì so `eq` nguyên chuỗi (YC-109).
 - X5: email có dấu cách đầu hoặc cuối khi gửi thẳng dịch vụ hệ thống. Theo mã cũng từ chối do dữ liệu không hợp lệ vì không cắt khoảng trắng.
 - X6: tài khoản bị khoá (`locked@gmail.com`). từ chối đăng nhập do tài khoản bị khoá (YC-108).
- **Giá trị biên.** Không có biên số. Thứ tự kiểm trong mã là: tồn tại, rồi khoá, rồi mật khẩu. Vì vậy `locked@gmail.com` với mật khẩu sai vẫn nhận từ chối đăng nhập do tài khoản bị khoá (theo mã). Hệ quả là dịch vụ hệ thống cho biết tài khoản bị khoá mà không cần mật khẩu, cùng loại với NV-103.
- **Giá trị đại diện.** `customer@gmail.comtrang chủ123456`; `customer@gmail.comtrang chủ654321`; `Customer@Gmail.comtrang chủ123456`; `locked@gmail.comtrang chủ123456`.
- **Kết quả mong đợi theo YC.**
 - V1: cấp phiên đăng nhập, về trang chủ (YC-106).
 - X2, X3: bị từ chối, ở lại trang đăng nhập (YC-107).
 - X4: bị từ chối (YC-109).
 - X6: bị từ chối ở cả hai web (YC-108).
- **Ca tương ứng.** V1 → TC-109 (OMNI-513), TC-116 (OMNI-520); X2 → TC-112 (OMNI-516); X3 → TC-111 (OMNI-515); X4 → TC-113 (OMNI-517); X6 → TC-114 (OMNI-518), TC-115 (OMNI-519). X1, X5 và trường hợp khoá kèm sai mật khẩu không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-106, YC-107, YC-108, YC-109.

### PT-105 – Phiên đăng nhập và vai của người gọi dịch vụ hệ thống cần đăng nhập → `OMNI-413`

- **Summary:** `[PT-105] Header Authorization và vai trong phiên đăng nhập khi gọi dịch vụ hệ thống hồ sơ và dịch vụ hệ thống quản trị`
- **Điều kiện.** Header `Authorization: xác thực phiên đăng nhập <phiên đăng nhập>` mà cơ chế kiểm tra xác thực đọc. Phiên đăng nhập chứa `id` và `role`, hạn 7 ngày.
- **Miền hợp lệ.** Header có dạng `xác thực phiên đăng nhập <phiên đăng nhập>`, phiên đăng nhập ký bằng `JWT_SECRET`, còn hạn; nếu đường dẫn chức năng có danh sách vai thì `role` trong phiên đăng nhập phải nằm trong danh sách.
- **Lớp hợp lệ.**
 - V1: phiên đăng nhập hợp lệ, đường dẫn chức năng không giới hạn vai (` chức năng tương ứng hồ sơ cá nhân, ` chức năng tương ứng`).
 - V2: phiên đăng nhập hợp lệ, vai nằm trong danh sách của đường dẫn chức năng (admin gọi trang quản lý người dùng).
- **Lớp không hợp lệ.**
 - X1: không có header. từ chối truy cập do chưa đăng nhập (YC-112).
 - X2: có header nhưng phiên đăng nhập sai hoặc bị sửa. từ chối do chưa đăng nhập "Invalid phiên đăng nhập".
 - X3: header thiếu tiền tố `xác thực phiên đăng nhập ` (chỉ có phiên đăng nhập). `split(" ")[1]` không có giá trị, nên cũng từ chối do chưa đăng nhập "Invalid phiên đăng nhập" (theo mã).
 - X4: phiên đăng nhập hợp lệ nhưng vai không nằm trong danh sách. từ chối truy cập do không đủ quyền (YC-124).
 - X5: phiên đăng nhập hợp lệ của tài khoản đã bị khoá sau khi đăng nhập. Theo mã vẫn qua vì middleware không đọc trạng thái hoạt động tài khoản (LN-103). YC-119 mong đợi bị từ chối (Phỏng đoán, NV-112).
 - X6: phiên đăng nhập hợp lệ nhưng vai trong phiên đăng nhập đã cũ vì admin vừa đổi vai. Theo mã vẫn dùng vai cũ (LN-104). YC-121 mong đợi theo vai mới (Phỏng đoán, NV-113).
- **Giá trị biên.** Hạn phiên đăng nhập 7 ngày: 7 ngày trừ 1 giây, đúng 7 ngày, 7 ngày cộng 1 giây. Không kiểm được nếu không đổi đồng hồ máy chủ, đề xuất để ngoài phạm vi L1 (câu hỏi 3).
- **Giá trị đại diện.** Không header; `xác thực phiên đăng nhập abc`; phiên đăng nhập của customer gọi trang quản lý người dùng; phiên đăng nhập của `test_` vừa bị khoá.
- **Kết quả mong đợi theo YC.** X1 thì từ chối do chưa đăng nhập (YC-112). X4 thì từ chối do không đủ quyền, không có dữ liệu (YC-124). X5, X6 theo YC-119, YC-121 mức Phỏng đoán, chưa dùng kết luận lỗi.
- **Ca tương ứng.** X1 → TC-123 (OMNI-527); X2 → TC-124 (OMNI-528); X4 → TC-137 (OMNI-541), TC-138 (OMNI-542); X5 → TC-130 (OMNI-534); X6 → TC-131 (OMNI-535). X3 và biên hạn 7 ngày không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-112, YC-119, YC-121, YC-124.

### PT-106 – Họ tên và số điện thoại khi cập nhật hồ sơ → `OMNI-414`

- **Summary:** `[PT-106] Họ tên và số điện thoại customer nhập ở trang Hồ sơ`
- **Điều kiện.** Hai trường `name`, `phone` ở tab "Hồ sơ cá nhân" gửi qua chức năng hồ sơ cá nhân. Ô email bị khoá, không gửi lên.
- **Miền hợp lệ.** `name` khác rỗng (LN-105). `phone` là chuỗi tự do, cột `phone text`. Định dạng số điện thoại CHƯA CÓ CĂN CỨ (YC-114).
- **Lớp hợp lệ.**
 - V1: tên có chữ, số điện thoại 10 chữ số bắt đầu bằng 0 (`0912345678`).
 - V2: số điện thoại để trống.
- **Lớp không hợp lệ (hoặc chưa rõ).**
 - X1: tên rỗng. Giao diện chặn bằng `required` ("Please fill out this field."); dịch vụ hệ thống trả từ chối do dữ liệu không hợp lệ.
 - X2: tên toàn dấu cách. Qua `required` và `!name`, server không cắt khoảng trắng nên lưu nguyên dấu cách (theo mã).
 - X3: số điện thoại có chữ (`abc`). Hiện lưu thành công (NV-108).
 - X4: số điện thoại rất dài (50 chữ số). Không có giới hạn trong lược đồ (theo mã).
- **Giá trị biên.**
 - Độ dài tên: 0 (dưới, X1), 1 (tại), 2 (trên).
 - Độ dài số điện thoại, nếu nhóm chốt quy tắc 10 chữ số: 9, 10, 11 chữ số. Hiện CHƯA CÓ CĂN CỨ nên chỉ ghi hành vi.
- **Giá trị đại diện.** `Customer Sửa` / `0912345678`; `Customer Sửa` / `abc`; `""`.
- **Kết quả mong đợi theo YC.** V1 thì lưu và hiện toast "Cập nhật hồ sơ thành công!" (YC-113). X1 bị chặn (YC-114). X3 hiện được chấp nhận, chỉ ghi hành vi.
- **Ca tương ứng.** V1 → TC-117 (OMNI-521); X1 → TC-119 (OMNI-523, qua dịch vụ hệ thống); X3 → TC-118 (OMNI-522). V2, X2, X4 không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-113, YC-114.

### PT-107 – Tệp ảnh đại diện → `OMNI-415`

- **Summary:** `[PT-107] Tệp customer chọn để làm ảnh đại diện`
- **Điều kiện.** Tệp chọn qua ô `<input type="file" accept="image/*">`, gửi dạng `multipart/form-data`, trường `avatar`, tới chức năng tải ảnh đại diện. Multer lưu tạm trong bộ nhớ, không lọc loại tệp và không giới hạn kích thước.
- **Miền hợp lệ.** Một tệp ảnh. Loại ảnh được chấp nhận và kích thước tối đa CHƯA CÓ CĂN CỨ.
- **Lớp hợp lệ.** V1: tệp `.jpg` hoặc `.png` nhỏ (dưới 1 MB).
- **Lớp không hợp lệ (hoặc chưa rõ).**
 - X1: tệp không phải ảnh (`.txt`). Giao diện lọc theo `accept="image/*"`, nhưng người dùng có thể chọn "All files". Server nhận và báo thành công (NV-109).
 - X2: không có tệp (gửi thẳng dịch vụ hệ thống). từ chối do dữ liệu không hợp lệ.
 - X3: tệp ảnh rất lớn (khoảng 20 MB). Không có giới hạn (theo mã). Kết quả phụ thuộc giới hạn của kho cơ sở dữ liệu.
- **Giá trị biên.** Không có ngưỡng kích thước trong YC hay mã (CHƯA CÓ CĂN CỨ). Không đặt biên số.
- **Giá trị đại diện.** `avatar.jpg` 100 KB; `note.txt`; không tệp.
- **Kết quả mong đợi theo YC.** V1 thì toast "Cập nhật ảnh đại diện thành công!" và ảnh được thay (YC-115). X1 chưa có YC, chỉ ghi hành vi.
- **Theo mã, cần lưu ý ở B6.** URL ảnh mới chỉ được gán vào trạng thái trang. Không có lệnh nào ghi URL vào cột `users.avatar`, vì chức năng hồ sơ cá nhân chỉ gửi `name`, `phone`. Ca của KB-110 nên tải lại trang sau khi tải ảnh để quan sát. Xem NV-119 ở mục 4.
- **Ca tương ứng.** V1 → TC-120 (OMNI-524); X1 → TC-121 (OMNI-525). X2, X3 không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-115.

### PT-108 – Chuỗi tìm kiếm người dùng → `OMNI-416`

- **Summary:** `[PT-108] Chuỗi admin gõ vào ô tìm ở trang quản lý người dùng`
- **Điều kiện.** Ô tìm ở trang quản lý người dùng. Giao diện gửi chức năng quản lý người dùng sau mỗi lần gõ, không mã hoá chuỗi. Server ghép chuỗi vào bộ lọc `email.ilike.%<chuỗi>%,name.ilike.%<chuỗi>%` và lấy tối đa 20 dòng.
- **Miền hợp lệ.** Chuỗi bất kỳ. So khớp không phân biệt chữ hoa, theo phần chuỗi của email hoặc tên.
- **Lớp hợp lệ.**
 - V1: rỗng, hiện người dùng mới nhất, tối đa 20 dòng.
 - V2: khớp một phần tên (`Khách`, khớp 4 tài khoản seed ).
 - V3: khớp một phần email (`shipper`, khớp 2 tài khoản).
 - V4: khác chữ hoa (`khách`). `ilike` không phân biệt chữ hoa, cho cùng kết quả như V2.
- **Lớp không hợp lệ (hoặc chưa rõ).**
 - X1: không khớp (`zzz`). Hiện "Không tìm thấy người dùng" (YC-117).
 - X2: chứa ký tự có nghĩa trong bộ lọc PostgREST (`a,b`, `(`, `%`) hoặc trong URL (`&`, `#`). Theo mã chuỗi được ghép thẳng, có thể làm hỏng bộ lọc. Kết quả mong đợi CHƯA CÓ CĂN CỨ. Đây là đoán lỗi, chỉ để khám phá.
- **Giá trị biên.** Số dòng hiện ra quanh giới hạn 20 (NV-111): 19, 20, 21 người dùng. Seed có 10 tài khoản. Muốn chạm biên phải tạo thêm tài khoản `test_`, nên đề xuất để khám phá.
- **Giá trị đại diện.** `Khách`, `khách`, `zzz`, `a,b`.
- **Kết quả mong đợi theo YC.** V2 lọc ra đúng 4 dòng; X1 hiện "Không tìm thấy người dùng" (YC-117).
- **Ca tương ứng.** V2 → TC-125 (OMNI-529); X1 → TC-126 (OMNI-530). V1, V3, V4, X2 và biên 20 dòng không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-117.

### PT-109 – Giá trị vai khi đổi vai → `OMNI-417`

- **Summary:** `[PT-109] Giá trị role admin gửi khi đổi vai người dùng`
- **Điều kiện.** Trường `role` trong body chức năng quản lý người dùng. Giao diện chỉ cho chọn trong ô chọn.
- **Miền hợp lệ.** Một trong 6 chuỗi `customer`, `seller`, `admin`, `cskh`, `shipper`, `thukho` (cùng danh sách với CHECK ở ).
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
- **Kết quả mong đợi theo YC.** V1 đến V3 thì lưu ngay, không hỏi xác nhận (YC-120). X1 đến X4 thì từ chối do dữ liệu không hợp lệ (YC-120, LN-104).
- **Ca tương ứng.** V1 → TC-127 (OMNI-531); X1 → TC-128 (OMNI-532); X2 → TC-129 (OMNI-533); V2 → TC-131 (OMNI-535, bước chuẩn bị). V3, X3, X4 không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-120.

### PT-110 – Mã người dùng trong dịch vụ hệ thống khoá và đổi vai → `OMNI-418`

- **Summary:** `[PT-110] Mã người dùng :id trong dịch vụ hệ thống khoá/mở khoá và đổi vai`
- **Điều kiện.** Tham số `:id` của chức năng quản lý người dùng và chức năng quản lý người dùng. Cột `id` là `uuid`.
- **Miền hợp lệ.** UUID của một người dùng đang có.
- **Lớp hợp lệ.**
 - V1: UUID của tài khoản `test_` đang hoạt động hoặc đang khoá.
- **Lớp không hợp lệ (hoặc chưa rõ).**
 - X1: UUID đúng dạng nhưng không có người dùng. Theo mã, khoá trả lỗi xử lý hệ thống "Server error" vì đọc `user.trạng thái hoạt động tài khoản của giá trị rỗng; đổi vai trả 200 với dữ liệu rỗng vì không kiểm lỗi.
 - X2: không phải UUID (`abc`). Theo mã đi vào cùng nhánh như X1.
 - X3: UUID của chính admin đang đăng nhập. Theo mã admin tự khoá hoặc tự hạ vai được (NV-115).
- **Giá trị biên.** Không có biên số.
- **Giá trị đại diện.** UUID của `test_c1_b5`; `00000000-0000-0000-0000-000000000000`; `abc`.
- **Kết quả mong đợi theo YC.** V1: khoá thì trạng thái hoạt động tài khoản đảo ngay; đổi vai thì lưu ngay (YC-118, YC-120). X1, X2, X3 chưa có YC, chỉ ghi hành vi. Không thử X3 trên tài khoản seed `dang@gmail.com`; nếu cần thì dùng một tài khoản `test_` vai admin.
- **Ca tương ứng.** V1 → TC-115 (OMNI-519), TC-127 (OMNI-531). X1, X2, X3 không thành ca, lý do ở B6 mục 3.1.
- **Liên kết:** YC-118, YC-120.

## 2. Bảng quyết định

Mỗi bảng ghi đủ luật trước, sau đó là bảng đã gộp. Ký hiệu: Đ là đúng, S là sai, "–" là không xét.

### 2.1 KB-116 – Sidebar WebAdmin theo vai (OMNI-350)

Điều kiện: vai người dùng đã vào được WebAdmin, một điều kiện nhiều giá trị. Hành động: mỗi mục menu hiện hay ẩn. Ký hiệu "x" là hiện.

| Luật | Vai | Tổng quan | Khách hàng | Danh mục | Sản phẩm | Đơn hàng | Mã giảm giá | CSKH Chat | Shipper Portal | Căn cứ |
|---|---|---|---|---|---|---|---|---|---|---|
| R1 | admin | x | x | x | x | x | x | x | x | YC-123, |
| R2 | cskh | x | | | | x | | x | | YC-123, |
| R3 | shipper | x | | | | | | | x | YC-123, |
| R4 | thukho | x | | x | x | x | | | | YC-123, |

Số luật trước 6 (một luật mỗi vai trong CHECK của lược đồ), sau 4. Lý do gộp: customer và seller không bao giờ thấy Sidebar vì bị chặn ở trước khi Sidebar hiện. Hai luật đó chuyển sang KB-117. KB-116 chạy cả 4 luật.

### 2.2 KB-117 – Chặn vào WebAdmin và chặn URL ngoài quyền (OMNI-351)

Điều kiện theo thứ tự xét:
- C1: đã đăng nhập WebAdmin.
- C2: vai thuộc nhóm nội bộ admin, cskh, shipper, thukho.
- C3: vai nằm trong danh sách vai của dịch vụ hệ thống mà trang gọi (cơ chế kiểm tra xác thực).

Bảng đầy đủ có 2³ = 8 luật.

| Luật | C1 | C2 | C3 | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|
| R1 | S | – | – | Mọi URL trang quản trị WebAdmin/*` chuyển về trang đăng nhập | |
| R2 | Đ | S | – | Bị giữ ở trang đăng nhập, không vào được trang quản trị WebAdmin | YC-122, |
| R3 | Đ | Đ | S | dịch vụ hệ thống trả từ chối truy cập do không đủ quyền, không có dữ liệu. Khung trang vẫn mở (NV-117) | YC-124, LN-106 |
| R4 | Đ | Đ | Đ | Vào được, có dữ liệu (phủ ở KB-116 và các cụm sở hữu trang) | LN-106 |

Số luật trước 8, sau 4. Lý do gộp: giao diện dừng ở điều kiện sai đầu tiên. Chưa đăng nhập thì không có vai để xét C2, C3. Không phải vai nội bộ thì giao diện không gọi dịch vụ hệ thống của trang nên C3 không xét. KB-117 chạy R2 (customer) và R3 (shipper mở trang quản lý người dùng, cskh mở trang quản lý sản phẩm và trang quản lý mã giảm giá). R1 ghi lại để làm khám phá.

**Bảng phụ: vai được dịch vụ hệ thống nhận theo từng trang**, lấy từ mã để xác định C3 khi viết ca ở B6.

| Trang WebAdmin | dịch vụ hệ thống chính | Vai dịch vụ hệ thống nhận | Căn cứ |
|---|---|---|---|
| Tổng quan trang quản trị WebAdmin | chức năng tổng quan quản trị | admin, seller, thukho, cskh, shipper | |
| Khách hàng trang quản lý người dùng | chức năng quản lý người dùng | admin | |
| Sản phẩm trang quản lý sản phẩm | chức năng quản lý sản phẩm | admin, seller, thukho | |
| Danh mục trang quản lý danh mục | chức năng quản lý danh mục | admin, seller, thukho | |
| Đơn hàng trang quản lý đơn hàng | chức năng quản lý đơn hàng | admin, cskh, thukho | |
| Mã giảm giá trang quản lý mã giảm giá | chức năng quản lý mã giảm giá | admin | |
| CSKH Chat trang hỗ trợ chat CSKH | chức năng chat hỗ trợ trực tuyến | admin, cskh | |
| Shipper Portal Cổng Shipper | chức năng giao hàng của shipper | shipper, admin | |

Bảng phụ cho thấy vai `seller` bị giao diện chặn (R2) nhưng được bốn dịch vụ hệ thống nhận: dashboard, sản phẩm, danh mục, tạo sản phẩm. Điểm này không có trong CNPM, xem NV-120 ở mục 4.

## 3. Bảng chuyển trạng thái

C1 không có vòng đời đơn hàng. Hai đối tượng có trạng thái là phiên đăng nhập trên trình duyệt và tài khoản người dùng. Không có sự kiện nào của Mobile App.

### 3.1 Phiên đăng nhập trên WebClient (KB-105)

**Trạng thái.**
- S0: chưa đăng nhập. bộ nhớ trình duyệt không có phiên đăng nhập.
- S1: đã đăng nhập. bộ nhớ trình duyệt có phiên đăng nhập và thông tin người dùng.

**Sự kiện.**
- E1: đăng nhập đúng email và mật khẩu, tài khoản đang hoạt động.
- E2: đăng nhập sai (PT-104 lớp X2 đến X6).
- E3: bấm "Logout".
- E4: bấm Back của trình duyệt.
- E5: phiên đăng nhập hết hạn sau 7 ngày (không kiểm ở L1).

| Trạng thái \ Sự kiện | E1 | E2 | E3 | E4 | E5 |
|---|---|---|---|---|---|
| S0 | S1 (YC-106) | S0, báo lỗi (YC-107) | KHL: không có nút Logout | S0. Trang trước có thể còn hiện dữ liệu cũ (NV-105) | – |
| S1 | – (không xét) | – (không xét) | S0, giữ giỏ hàng lưu trên trình duyệt (YC-110) | S1 | S0 khi gọi dịch vụ hệ thống (từ chối do chưa đăng nhập) |

**Chuyển hợp lệ và kịch bản phủ.**

| Chuyển | KB | Ghi chú |
|---|---|---|
| S0 –E1→ S1 | KB-105 ca 1 | Kiểm phiên đăng nhập, về trang chủ, Navbar có "Logout" |
| S1 –E3→ S0 | KB-105 ca 2 | Kiểm bộ nhớ trình duyệt mất phiên đăng nhập, còn giỏ |
| S0 –E2→ S0 | KB-106 | Đã có ca ở KB-106 |

Phủ 0-switch: 2 chuyển đổi trạng thái hợp lệ (S0→S1, S1→S0) có 2 ca. Chuyển không hợp lệ quan trọng là S0 × E4 sau đăng xuất (NV-105); ca này đã bỏ ở B4, để khám phá.

### 3.2 Tài khoản và đăng nhập mới (KB-107)

**Trạng thái.**
- A: hoạt động (trạng thái hoạt động tài khoản = true`).
- K: bị khoá (tài khoản đang bị khoá).

**Sự kiện.**
- T: admin bấm nút khoá/mở. Cùng một dịch vụ hệ thống đảo giá trị, nên ở A là "Khóa tài khoản", ở K là "Mở khóa".
- E1: người dùng đăng nhập đúng mật khẩu.

| Trạng thái \ Sự kiện | T | E1 |
|---|---|---|
| A | K (YC-118) | A, được cấp phiên đăng nhập (YC-106) |
| K | A (YC-118) | K, từ chối đăng nhập do tài khoản bị khoá (YC-108, LN-103) |

**Chuyển hợp lệ và kịch bản phủ.**

| Chuyển | KB | Ghi chú |
|---|---|---|
| A –T→ K | KB-107 ca 2 | Đăng nhập ngay sau đó bị từ chối do không đủ quyền |
| K –T→ A | KB-107 ca 2 | Đăng nhập lại thành công |
| K –E1→ K (bị chặn) | KB-107 ca 1 | `locked@gmail.com` ở WebClient |

Phủ 0-switch: 2/2 chuyển hợp lệ. Vì T là sự kiện đảo, bấm hai lần liền sẽ đưa tài khoản về trạng thái cũ mà không hỏi xác nhận (NV-115). B6 ghi rõ trạng thái trước mỗi lần bấm.

### 3.3 Phiên đang mở khi tài khoản bị khoá hoặc đổi vai (KB-115, Phỏng đoán)

Bảng này ghép trạng thái của phiên với sự kiện do admin gây ra trong lúc phiên đang mở.

**Trạng thái.**
- P1: phiên đang mở của tài khoản hoạt động, vai X.
- P2: phiên bị chặn (mọi dịch vụ hệ thống cần đăng nhập trả từ chối do chưa đăng nhập hoặc từ chối do không đủ quyền).

**Sự kiện.**
- T: admin khoá tài khoản.
- R: admin đổi vai từ X sang Y.
- U: người dùng gọi tiếp một dịch vụ hệ thống cần đăng nhập (xem hồ sơ, mở Shipper Portal).

| Trạng thái \ Sự kiện | T rồi U | R rồi U |
|---|---|---|
| P1 | Mong đợi theo YC-119: P2. **Theo mã:** vẫn P1 tới khi phiên đăng nhập hết hạn, vì middleware không đọc trạng thái hoạt động tài khoản (LN-103) | Mong đợi theo YC-121: quyền theo vai Y ngay. **Theo mã:** vẫn dùng vai X trong phiên đăng nhập (LN-104) |
| P2 | – | – |

**Kịch bản phủ.** KB-115 ca 1 phủ ô T (khoá `test_` vai customer đang mở trang hồ sơ cá nhân). KB-115 ca 2 phủ ô R (hạ `test_` vai shipper về customer đang mở Shipper Portal). Cả hai YC ở mức Phỏng đoán, nên kết quả chỉ ghi quan sát; báo lỗi chỉ khi nhóm chốt kỳ vọng (câu hỏi 2 của B2c).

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
 - dịch vụ hệ thống tải ảnh chỉ đưa tệp lên kho `avatars` rồi trả URL. dịch vụ hệ thống này không cập nhật cột `users.avatar`.
 - Giao diện gán URL vào trạng thái trang, nhưng lệnh lưu hồ sơ chỉ gửi `name`, `phone`.
 - Phản hồi đăng nhập cũng không có trường `avatar`.
 - Theo mã, ảnh mới có thể mất sau khi tải lại trang hoặc đăng nhập lại. Điều này chưa được quan sát ở P-C1-1.
- **Vì sao.** CNPM và YC-115 nói "ảnh đại diện được thay" nhưng không nói ảnh phải còn sau khi tải lại trang.
- **Cách xử lý.** KB-110 ca 1 thêm bước tải lại trang và đăng nhập lại, chỉ ghi quan sát. Hỏi nhóm có cần YC "ảnh đại diện được lưu lâu dài" không.
- **Ảnh hưởng.** Người dùng tưởng đã đổi ảnh nhưng ảnh không còn; tệp vẫn chiếm chỗ trong kho.
- **YC liên quan.** YC-115.

### NV-120 – Vai seller bị chặn ở giao diện WebAdmin nhưng dịch vụ hệ thống quản trị vẫn nhận → `OMNI-420`

- **Summary:** `[NV-120] Tài khoản vai seller bị WebAdmin chặn nhưng vẫn gọi được dịch vụ hệ thống dashboard, sản phẩm, danh mục bằng phiên đăng nhập`
- **Điểm chưa rõ.**
 - Giao diện chỉ cho admin, cskh, shipper, thukho vào (YC-122).
 - Bốn dịch vụ hệ thống quản trị vẫn có `seller` trong danh sách vai: chức năng tổng quan quản trị, chức năng quản lý sản phẩm, chức năng quản lý sản phẩm, chức năng quản lý danh mục.
 - Admin đổi được vai sang seller (NV-114). Từ đó, phiên đăng nhập seller lấy bằng chức năng đăng nhập gọi thẳng được các dịch vụ hệ thống trên.
- **Vì sao.** Mục 9.3 của cấu hình nhóm để seller và shop ngoài phạm vi, CNPM không mô tả quyền của seller. Mã còn sót quyền seller từ kiến trúc nhiều shop.
- **Cách xử lý.** Không thêm ca ở L1 vì seller ngoài phạm vi. Ghi để nhóm quyết định có cần YC "dịch vụ hệ thống quản trị từ chối vai không được vào WebAdmin" không. Nếu có thì thêm một luật vào KB-117.
- **Ảnh hưởng.** Một tài khoản bị chặn khỏi WebAdmin vẫn xem được doanh thu và tạo được sản phẩm qua dịch vụ hệ thống.
- **YC liên quan.** YC-122, YC-124.

## 5. Chỗ chỉ chặn ở giao diện

C1 không có ngưỡng tiền chỉ tính ở giao diện như phí ship ở. Nhưng có bảy chỗ chỉ chặn ở giao diện, còn server không chặn hoặc chặn khác. Khi viết B6, các chỗ này cần ca kiểm cả giao diện lẫn dịch vụ hệ thống (hoặc ghi rõ chỉ kiểm giao diện):

| Chỗ chặn ở giao diện | Server | PT / KB |
|---|---|---|
| Mật khẩu nhập lại phải khớp | Không có trường nhập lại | PT-102 / KB-102 (chỉ giao diện) |
| Định dạng email `type="email"` | Không kiểm định dạng | PT-101 / KB-101, KB-103 |
| Họ tên bắt buộc `required` khi đăng ký và ở Hồ sơ | Kiểm `!name`, không cắt khoảng trắng ở Hồ sơ | PT-103, PT-106 / KB-102, KB-109 |
| Chỉ chọn tệp ảnh `accept="image/*"` | Nhận mọi loại tệp | PT-107 / KB-110 |
| Ô chọn vai chỉ có giá trị hợp lệ | Có kiểm danh sách | PT-109 / KB-114 (ca dịch vụ hệ thống) |
| Chặn customer, seller khỏi WebAdmin | Phân quyền theo từng dịch vụ hệ thống; seller lọt bốn dịch vụ hệ thống | PT-105 / KB-117, NV-120 |
| Ẩn mục Sidebar ngoài quyền | dịch vụ hệ thống trả từ chối do không đủ quyền, nhưng khung trang vẫn mở khi gõ URL | KB-116, KB-117, NV-117 |

## 6. Tự kiểm

| Tiêu chí ("Xong khi" của B5 và QUY TẮC CHUNG) | Kết quả |
|---|---|
| Mỗi điều kiện đầu vào quan trọng có PT | Đạt, 10 PT: email đăng ký, mật khẩu, họ tên đăng ký, thông tin đăng nhập, phiên đăng nhập và vai, hồ sơ, tệp ảnh, chuỗi tìm, giá trị vai, mã người dùng |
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
- Mã backend, đường dẫn gốc :
 - 
 - 
 - 
 - 
 - 
- Mã giao diện:
 - 
 - 
 - 
 - 
 - 
- Lược đồ.
- Seed.

## 8. Câu hỏi cần chốt

1. **NV-119 và NV-120.** Đã chốt ngày 19/12/2026: Trường đồng ý đẩy Jira kèm hai NV (OMNI-419, OMNI-420).
2. **Biên 72 byte của mã hoá mật khẩu (PT-102).** Đây là giới hạn của thư viện, không có trong YC. Đề xuất chỉ làm khám phá, không viết ca ở B6.
3. **Thời hạn phiên đăng nhập 7 ngày (PT-105).** Không kiểm được nếu không đổi đồng hồ máy chủ. Đề xuất để ngoài phạm vi L1.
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