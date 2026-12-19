---
buoc: B8
cum: C1
nguoi_viet: Lê Quang Trường
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# Bản nháp B8 – Dữ liệu kiểm thử cụm C1 (Tài khoản & phân quyền)

## Căn cứ

Đọc Jira (chỉ đọc) ngày 19/12/2026 trên space OMNI. Jira có 39 Ca kiểm thử của C1 (TC-101 đến TC-139, OMNI-505 đến OMNI-543). Có 15 Bộ dữ liệu, của C2, C3, C4, C5. Chưa có DL chung (DL-001…) và chưa có DL nào của C1.

Dữ liệu C1 lấy từ `OmniMart_BTL-main/MobileApp/backend/supabase/seed_qa.sql` (195 dòng). Tệp này chạy sau `init_schema.sql` và `seed.sql`. Phần còn lại người chạy tự tạo trong lúc chạy ca, với tiền tố `test_c1_`. Bản nháp này không sửa seed.

**Dùng lại 4 DL của cụm khác** (chỉ thêm liên kết, không sửa nội dung):

| DL | Khoá | Phần C1 dùng |
|---|---|---|
| DL-301 | OMNI-499 | Tài khoản khách `customer`, `vip`, `vipexpired`, `noaddress` |
| DL-501 | OMNI-556 | Tài khoản nhân viên `dang`, `cskh`, `shipper`, `thukho` |
| DL-303 | OMNI-501 | Sản phẩm `[QA] Tồn kho & biến thể` (TC-110 bỏ vào giỏ) |
| DL-502 | OMNI-557 | Năm đơn mẫu (TC-139 so doanh thu và số đơn) |

**Tạo 4 DL mới theo dải cụm:** DL-101 đến DL-104.

Quy ước chung cho mọi DL mới:
- Work type Bộ dữ liệu, không có Parent (bảng D3).
- Assignee là Trường Lê Quang. Labels `c1`.
- Giá trị Phải dọn và Riêng tư lấy đúng danh sách ở D6.

## 1. Bộ dữ liệu dùng lại

### DL-301 (OMNI-499) – thêm liên kết

**Lý do dùng lại.** DL-301 đã mô tả `customer@gmail.com` (tên "Customer Demo", số `0900000005`) và ba tài khoản khách có tên bắt đầu bằng "Khách": `vip`, `vipexpired`, `noaddress`. C1 dùng `customer@gmail.com` để đăng nhập, sửa hồ sơ và thử email trùng. Ba tên "Khách…" là ba trong bốn dòng TC-125 mong đợi.

**Liên kết thêm (relates to, 14):** TC-106, TC-107, TC-109, TC-110, TC-111, TC-113, TC-117, TC-118, TC-119, TC-120, TC-121, TC-122, TC-125, TC-136.

### DL-501 (OMNI-556) – thêm liên kết

**Lý do dùng lại.** DL-501 đã mô tả bốn tài khoản nhân viên C1 cần: `dang@gmail.com` (admin), `cskh@gmail.com`, `shipper@gmail.com`, `thukho@gmail.com`. Mật khẩu `123456`, khôi phục bằng `seed_qa.sql` mục 2.

**Liên kết thêm (relates to, 16):** TC-115, TC-116, TC-125, TC-126, TC-127, TC-128, TC-129, TC-130, TC-131, TC-132, TC-133, TC-134, TC-135, TC-137, TC-138, TC-139.

### DL-303 (OMNI-501) – thêm liên kết

**Lý do dùng lại.** TC-110 bỏ `[QA] Tồn kho & biến thể` size L vào giỏ trước khi đăng xuất, để kiểm giỏ hàng được giữ.

**Liên kết thêm (relates to, 1):** TC-110.

### DL-502 (OMNI-557) – thêm liên kết

**Lý do dùng lại.** TC-139 so doanh thu và số đơn trên trang Tổng quan giữa thủ kho và admin. Các số đó tính từ năm đơn mẫu của DL-502: 2 đơn chờ xử lý, doanh thu 330,000₫.

**Liên kết thêm (relates to, 1):** TC-139.

## 2. Bộ dữ liệu mới

### DL-101 → `OMNI-601`

- **Summary:** `[DL-101] Tài khoản bị khoá locked@gmail.com và bộ thông tin đăng nhập sai`
- **Phải dọn:** Không. **Riêng tư:** Có – đã ẩn danh.
- **Liên kết (relates to, 5):** TC-111, TC-112, TC-113, TC-114, TC-125.

**Description**

**Dùng cho ca.** TC-111, TC-112, TC-113, TC-114, TC-125.

**Bảng và màn hình.** Bảng `public.users`. WebClient `/login`. WebAdmin `/admin/users` (TC-125). API `POST /auth/login`.

**Nội dung.**

| Ca | Email | Mật khẩu | Ý nghĩa |
|---|---|---|---|
| TC-111 | `customer@gmail.com` | `654321` | Email đúng, mật khẩu sai |
| TC-112 | `khongtontai_c1@gmail.com` | `123456` | Email không có trong `users` |
| TC-113 | `Customer@Gmail.com` | `123456` | Email đúng nhưng khác chữ hoa |
| TC-114 | `locked@gmail.com` | `123456` | Tài khoản có `is_active = false` |

Tài khoản `locked@gmail.com`:
- Tên "Khách Bị Khóa", số `0900000008`.
- Vai customer, hạng normal, không có địa chỉ.

Tên này là dòng thứ tư TC-125 mong đợi khi tìm "Khách", cùng ba tên của DL-301. Bốn dòng đó là "Khách VIP Demo", "Khách VIP Hết Hạn", "Khách Chưa Có ĐC", "Khách Bị Khóa". Mọi tên và số điện thoại đều là dữ liệu giả của seed.

**Cách tạo.**
- `locked@gmail.com`: chạy `seed_qa.sql` mục 2 (dòng 26–48, tài khoản ở dòng 39). Câu lệnh `on conflict (email) do update` đặt lại `is_active = false` nếu ai đó đã mở khoá.
- `khongtontai_c1@gmail.com`: không tạo. Trước khi chạy TC-112, kiểm ở `/admin/users` rằng tìm `khongtontai_c1` ra "Không tìm thấy người dùng".

**Cách dọn.** Không cần dọn. Các ca trên chỉ đăng nhập thất bại, không ghi gì vào CSDL.

**Phụ thuộc thời gian.** Không.

### DL-102 → `OMNI-602`

- **Summary:** `[DL-102] Dữ liệu đăng ký và tài khoản thử tiền tố test_c1_ cho khoá, mở khoá, đổi vai`
- **Phải dọn:** Có. **Riêng tư:** Không.
- **Liên kết (relates to, 14):** TC-101, TC-102, TC-103, TC-104, TC-105, TC-106, TC-107, TC-108, TC-115, TC-127, TC-128, TC-129, TC-130, TC-131.

**Description**

**Dùng cho ca.** TC-101, TC-102, TC-103, TC-104, TC-105, TC-106, TC-107, TC-108, TC-115, TC-127, TC-128, TC-129, TC-130, TC-131.

**Bảng và màn hình.** Bảng `public.users`. WebClient `/register`. WebAdmin `/admin/users`. API `POST /auth/register`.

**Nội dung.** Dữ liệu nhập vào form đăng ký (TC-101 đến TC-107). Mọi họ tên bắt đầu bằng "Test C1" và không chứa chữ "Khách", để không lẫn vào kết quả TC-125.

| Ca | Họ và tên | Email | Mật khẩu | Xác nhận mật khẩu | Lớp |
|---|---|---|---|---|---|
| TC-101 | `Test C1 Đăng Ký` | `test_c1_101@gmail.com` | `123456` | `123456` | Hợp lệ |
| TC-102 | `Test C1 Không Khớp` | `test_c1_102@gmail.com` | `123456` | `1234567` | Xác nhận khác |
| TC-103 | `Test C1 Một Ký Tự` | `test_c1_103@gmail.com` | `1` | `1` | Biên 1 ký tự |
| TC-104 | ba dấu cách | `test_c1_104@gmail.com` | `123456` | `123456` | Tên toàn dấu cách |
| TC-106 | `Test C1 Trùng` | `customer@gmail.com` | `654321` | `654321` | Email đã có |
| TC-107 | `Test C1 Chữ Hoa` | `CUSTOMER@gmail.com` | `654321` | `654321` | Email trùng khác chữ hoa |

Hai ca gọi thẳng API đăng ký, body ghi ở DL-104:

| Ca | Email | Đặc điểm body |
|---|---|---|
| TC-105 | `test_c1_105@gmail.com` | Thiếu `name` |
| TC-108 | `test_c1_108@gmail.com` | Kèm `"role":"admin"` |

Tài khoản thử tạo trước bằng Lệnh 0 của B6, mật khẩu `123456`. Chỉ các tài khoản này được khoá, mở khoá, đổi vai.

| Ca | Email | Họ tên | Trạng thái cần có trước ca |
|---|---|---|---|
| TC-115 | `test_c1_115@gmail.com` | `Test C1 Khoá` | Hoạt động, vai customer |
| TC-127 | `test_c1_127@gmail.com` | `Test C1 Đổi Vai` | Hoạt động, vai customer |
| TC-128, TC-129 | `test_c1_127@gmail.com` | `Test C1 Đổi Vai` | Đã có. Tạo bằng Lệnh 0 nếu chưa có |
| TC-130 | `test_c1_130@gmail.com` | `Test C1 Phiên Khoá` | Hoạt động, đang đăng nhập WebClient ở cửa sổ ẩn danh |
| TC-131 | `test_c1_131@gmail.com` | `Test C1 Hạ Vai` | Đã đổi sang shipper, đang mở Shipper Portal ở cửa sổ ẩn danh |

**Cách tạo.**
- Dữ liệu form: người chạy gõ tay theo bảng.
- Tài khoản thử: Lệnh 0 (`POST /auth/register`) với email và họ tên của ca.
- TC-131: sau Lệnh 0, admin đổi vai sang "Shipper" ở `/admin/users`, như các bước của TC-127.

**Cách dọn.**
- Chạy lại `seed_qa.sql`. Mục 1 dòng 22 xoá mọi `users` có email bắt đầu bằng `test_`, nên các tài khoản trên mất hết, kể cả tài khoản bị khoá hoặc đổi vai.
- Nếu chưa chạy lại seed mà cần chạy lại ca, đăng ký trùng email sẽ bị từ chối. Khi đó thêm hậu tố giờ chạy, ví dụ `test_c1_115_2101@gmail.com`.

**Phụ thuộc thời gian.** Không.

### DL-103 → `OMNI-603`

- **Summary:** `[DL-103] Dữ liệu sửa hồ sơ và tệp ảnh đại diện avatar_c1.jpg, note_c1.txt`
- **Phải dọn:** Có. **Riêng tư:** Không.
- **Liên kết (relates to, 5):** TC-117, TC-118, TC-119, TC-120, TC-121.

**Description**

**Dùng cho ca.** TC-117, TC-118, TC-119, TC-120, TC-121.

**Bảng và màn hình.** Bảng `public.users` (cột `name`, `phone`, `avatar`). Kho Supabase Storage `avatars`. WebClient `/profile`. API `PUT /user/profile`, `POST /user/upload-avatar`.

**Nội dung.** Mọi ca dùng `customer@gmail.com`. Giá trị gốc theo seed là tên "Customer Demo", số `0900000005`.

| Ca | Họ và tên | Số điện thoại | Tệp | Lớp |
|---|---|---|---|---|
| TC-117 | `Customer Sửa C1` | `0912345678` | – | Hợp lệ, 10 chữ số |
| TC-118 | `Customer Demo` | `abc` | – | Số điện thoại sai định dạng |
| TC-119 | rỗng | `0900000005` | – | Tên rỗng, gọi qua API (DL-104) |
| TC-120 | – | – | `avatar_c1.jpg` | Ảnh jpg dưới 1 MB |
| TC-121 | – | – | `note_c1.txt` | Tệp văn bản, không phải ảnh |

Tệp `avatar_c1.jpg`: ảnh jpg bất kỳ, không có mặt người thật, dưới 1 MB. Tệp `note_c1.txt`: một dòng chữ `test c1`.

**Cách tạo.**
- Họ tên và số điện thoại: gõ tay ở `/profile`.
- Hai tệp: người chạy tự tạo trên máy chạy trước buổi chạy. Có thể dùng lệnh PowerShell dưới đây cho tệp txt:

```powershell
Set-Content -Encoding UTF8 note_c1.txt "test c1"
```

**Cách dọn.**
- Tên và số điện thoại: chạy lại `seed_qa.sql`. Mục 2 trả `name` về "Customer Demo" và `phone` về `0900000005`.
- Ảnh đại diện: seed **không** đặt lại cột `avatar` và không xoá tệp trong kho `avatars`. Sau TC-120 và TC-121, ghi tên tệp đã tải lên vào lần chạy. Dọn tay ở Supabase Studio: Storage, kho `avatars`, xoá tệp đó. Đề xuất sửa seed ghi ở bản nháp B8 cụm C1, mục 4.

**Phụ thuộc thời gian.** Không.

### DL-104 → `OMNI-604`

- **Summary:** `[DL-104] Bộ lệnh gọi API đăng ký, hồ sơ và đổi vai của cụm C1`
- **Phải dọn:** Có. **Riêng tư:** Không.
- **Liên kết (relates to, 7):** TC-105, TC-108, TC-119, TC-123, TC-124, TC-128, TC-129.

**Description**

**Dùng cho ca.** TC-105, TC-108, TC-119, TC-123, TC-124, TC-128, TC-129.

**Bảng và màn hình.** API backend ở `http://localhost:3000`:
- `POST /auth/register`, `POST /auth/login`
- `GET /user/profile`, `PUT /user/profile`, `POST /user/upload-avatar`
- `GET /admin/users`, `PUT /admin/users/:id/role`

**Nội dung.** Token lấy bằng Lệnh 1 (`POST /auth/login`) với email của ca và mật khẩu `123456`. `id` tài khoản thử lấy bằng Lệnh 3.

| Ca | Người gọi | Phương thức và đường dẫn | Header Authorization | Body |
|---|---|---|---|---|
| TC-105 | không đăng nhập | POST `/auth/register` | không có | `{"email":"test_c1_105@gmail.com","password":"123456"}` |
| TC-108 | không đăng nhập | POST `/auth/register` | không có | `{"name":"Test C1 Vai","email":"test_c1_108@gmail.com","password":"123456","role":"admin"}` |
| TC-119 | customer | PUT `/user/profile` | `Bearer <token customer>` | `{"name":"","phone":"0900000005"}` |
| TC-123 | không đăng nhập | GET `/user/profile`, PUT `/user/profile`, POST `/user/upload-avatar` | không có | không có, `{"name":"X"}`, không có |
| TC-124 | không đăng nhập | GET `/user/profile` | `Bearer abc` | không có |
| TC-128 | dang | PUT `/admin/users/<id test_c1_127>/role` | `Bearer <token dang>` | `{"role":"superadmin"}` |
| TC-129 | dang | PUT `/admin/users/<id test_c1_127>/role` | `Bearer <token dang>` | `{"role":"Admin"}` |

Câu lệnh PowerShell đầy đủ ghi trong Description của từng TC trên Jira.

**Cách tạo.** Không cần tạo trước. Người chạy gõ lệnh theo TC, sau khi đã chạy `seed_qa.sql`. TC-128, TC-129 cần `test_c1_127@gmail.com` của DL-102.

**Cách dọn.**
- Chạy lại `seed_qa.sql`.
- TC-108 tạo `test_c1_108@gmail.com`; seed xoá nó.
- Nếu TC-119 được chấp nhận ngoài mong đợi, tên customer thành rỗng; seed trả về "Customer Demo".
- Nếu TC-128, TC-129 được chấp nhận ngoài mong đợi, vai tài khoản thử bị đổi; seed xoá tài khoản đó.
- Vì vậy dù kết quả thế nào vẫn chạy lại seed sau nhóm ca này.

**Phụ thuộc thời gian.** Token có hạn dùng. Nếu nghỉ lâu giữa các bước thì chạy lại Lệnh 1 để lấy token mới.

## 3. Bảng phủ TC – DL

| TC | Bộ dữ liệu |
|---|---|
| TC-101 | DL-102 |
| TC-102 | DL-102 |
| TC-103 | DL-102 |
| TC-104 | DL-102 |
| TC-105 | DL-102, DL-104 |
| TC-106 | DL-301, DL-102 |
| TC-107 | DL-301, DL-102 |
| TC-108 | DL-102, DL-104 |
| TC-109 | DL-301 |
| TC-110 | DL-301, DL-303 |
| TC-111 | DL-301, DL-101 |
| TC-112 | DL-101 |
| TC-113 | DL-301, DL-101 |
| TC-114 | DL-101 |
| TC-115 | DL-501, DL-102 |
| TC-116 | DL-501 |
| TC-117 | DL-301, DL-103 |
| TC-118 | DL-301, DL-103 |
| TC-119 | DL-301, DL-103, DL-104 |
| TC-120 | DL-301, DL-103 |
| TC-121 | DL-301, DL-103 |
| TC-122 | DL-301 |
| TC-123 | DL-104 |
| TC-124 | DL-104 |
| TC-125 | DL-301, DL-501, DL-101 |
| TC-126 | DL-501 |
| TC-127 | DL-501, DL-102 |
| TC-128 | DL-501, DL-102, DL-104 |
| TC-129 | DL-501, DL-102, DL-104 |
| TC-130 | DL-501, DL-102 |
| TC-131 | DL-501, DL-102 |
| TC-132 | DL-501 |
| TC-133 | DL-501 |
| TC-134 | DL-501 |
| TC-135 | DL-501 |
| TC-136 | DL-301 |
| TC-137 | DL-501 |
| TC-138 | DL-501 |
| TC-139 | DL-501, DL-502 |

39/39 TC có ít nhất một DL. Tổng 63 liên kết:

| DL | Số liên kết |
|---|---|
| DL-301 | 14 |
| DL-501 | 16 |
| DL-303 | 1 |
| DL-502 | 1 |
| DL-101 | 5 |
| DL-102 | 14 |
| DL-103 | 5 |
| DL-104 | 7 |

## 4. Thiếu dữ liệu và điểm lệch

1. **Ảnh đại diện không được seed đặt lại (TC-120, TC-121).** Mục 2 của `seed_qa.sql` cập nhật tên, số, vai, trạng thái, nhưng không đụng cột `avatar`. Kho `avatars` cũng không được dọn. Sau TC-120, `customer@gmail.com` giữ ảnh mới sang các lần chạy sau.
   - Đề xuất cho người giữ seed: thêm `avatar = null` vào câu `insert` mục 2 (cột và `do update set`).
   - Bản nháp này không sửa `seed_qa.sql`. Trước khi có seed mới thì dọn tay như DL-103.
2. **B6 ghi sai về việc dọn tài khoản thử.** Mục "Tài khoản thử" của B6 ghi "`seed_qa.sql` không xoá tài khoản thử". Thực tế `seed_qa.sql` dòng 22 xoá mọi `users` có email `test_%`.
   - Hệ quả: chạy lại seed là dọn sạch tài khoản thử, không cần hậu tố giờ chạy nếu đã reset trước ca.
   - Kết luận này rút từ việc đọc mã seed, chưa chạy thử để xác nhận.
   - Đề xuất sửa câu đó ở B6 và Description các TC liên quan trên Jira trong một lần J-PUSH sau. Bản nháp này không sửa B6.
3. **Không có tài khoản thử dựng sẵn trong seed.** TC-115, TC-127 đến TC-131 phải tạo tài khoản bằng Lệnh 0 trước mỗi ca. Đề xuất cho người giữ seed: thêm sẵn `test_c1_lock@gmail.com` và `test_c1_role@gmail.com`. Chưa làm vì seed đang xoá mọi `test_` ở mục 1, nên phải chèn sau đó.

## 5. Tự kiểm

| # | Tiêu chí | Kết quả |
|---|---|---|
| 1 | Mọi TC của C1 liên kết ít nhất một DL | Đạt, 39/39 |
| 2 | Đã dùng lại DL có sẵn trước khi tạo mới | Đạt, dùng lại DL-301, DL-303, DL-501, DL-502 |
| 3 | Mã mới theo dải cụm C1 | Đạt, DL-101 đến DL-104 |
| 4 | Mỗi DL mới đủ sáu mục Description, Phải dọn và Riêng tư đúng D6 | Đạt |
| 5 | Số dòng seed trích đúng | Đạt, đã mở lại `seed_qa.sql` (195 dòng): mục 1 dòng 12–24, mục 2 dòng 26–48 |
| 6 | Không sửa `seed_qa.sql`, chỉ khoá hoặc đổi vai tài khoản `test_`, mật khẩu chỉ là `123456` | Đạt |

## 6. Nguồn đã đọc

- `testing-deliverables-workflow-v2.md` (B8, D3, D5, D6)
- `HoSo_N07/nhap/C1/B6_ca_kiem_thu.md`
- `HoSo_N07/nhap/C5/B8_du_lieu.md` (mẫu cách viết, DL-501, DL-502)
- `seed_qa.sql`; `migrations/20261215000000_init_schema.sql` (cột `users.avatar`, kho `avatars`)
- `src/routes/user.js`, `src/routes/upload.js`
- Jira OMNI: 39 TC c1, 15 Bộ dữ liệu

## 7. Câu hỏi cần chốt

1. Có nhờ người giữ seed thêm `avatar = null` (mục 4.1) không?
2. Có sửa câu "seed không xoá tài khoản thử" ở B6 và trên Jira (mục 4.2) không?
3. DL-301 là của Nguyên, DL-501 và DL-502 là của Đăng, DL-303 là của Nguyên. Thêm liên kết chỉ chạm vào liên kết, không sửa nội dung. Có cần báo họ trước không?

## 8. Đã đẩy lên Jira

Ngày 19/12/2026, J-PUSH đã làm:

| DL | Khoá | Hành động | Liên kết |
|---|---|---|---|
| DL-101 | OMNI-601 | Tạo; Phải dọn Không, Riêng tư Có – đã ẩn danh | 5 |
| DL-102 | OMNI-602 | Tạo; Phải dọn Có, Riêng tư Không | 14 |
| DL-103 | OMNI-603 | Tạo; Phải dọn Có, Riêng tư Không | 5 |
| DL-104 | OMNI-604 | Tạo; Phải dọn Có, Riêng tư Không | 7 |
| DL-301 | OMNI-499 | Thêm liên kết, giữ nguyên nội dung | 14 |
| DL-501 | OMNI-556 | Thêm liên kết, giữ nguyên nội dung | 16 |
| DL-303 | OMNI-501 | Thêm liên kết, giữ nguyên nội dung | 1 |
| DL-502 | OMNI-557 | Thêm liên kết, giữ nguyên nội dung | 1 |

- Tổng 4 work item mới và 63 liên kết relates to, tất cả trả về "Issue link created". Không gặp lỗi 429.
- Lần tạo đầu của DL-101 bị Jira từ chối vì Phải dọn và Riêng tư truyền theo tên. Gửi lại theo mã lựa chọn thì được; không có work item thừa.
- Kiểm bằng JQL: 4 DL nhãn `c1` đúng trường, Assignee Trường Lê Quang. Truy vấn TC của OMNI-60 không liên kết với DL nào trong 8 DL trên trả về 0.
- Description DL-103 trên Jira ghi "Đề xuất sửa seed ghi ở bản nháp B8 cụm C1, mục 4" thay cho "Xem thêm mục 4", để đọc riêng vẫn hiểu.
- Từng thao tác ghi ở `HoSo_N07/jira/nhat_ky.md`, ánh xạ ở `HoSo_N07/jira/id_map.json`.

## Lịch sử sửa

- 19/12/2026: Tạo bản nháp, 4 DL mới, dùng lại 4 DL, 63 liên kết. Bỏ qua rà soát theo yêu cầu, trạng thái DAT.
- 19/12/2026 23:05 – Lê Quang Trường: J-PUSH B8, tạo DL-101 đến DL-104 (OMNI-601 đến OMNI-604), 63 liên kết. Chuyển DA_DAY_JIRA.
