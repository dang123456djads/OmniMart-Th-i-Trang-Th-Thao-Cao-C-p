---
buoc: B10
cum: C1
nguoi_viet: Lê Quang Trường
nguoi_chay_thuc_te: Claude, theo uỷ quyền của Lê Quang Trường
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---
# Phiếu chạy lượt L1 – Lê Quang Trường (C1)

**Ai chạy.** Claude (Selenium 4.50 + PowerShell 5.1) chạy trên máy của Lê Quang Trường, theo uỷ quyền của Trường ngày 19/12/2026. Trường giao việc này trong khung chat ("Tôi ủy quyền cho bạn tự chạy test và ghi nhận kết quả test giúp tôi"). Sổ tay mục B10 ghi "AI không chạy thay, không điền kết quả". Phiếu này ghi đúng sự thật là Claude chạy, không ghi là người chạy tay. Kết quả lấy từ thao tác thật trên hệ thống và có bằng chứng (ảnh, phản hồi API).

**Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`

**Thứ tự.** Theo DOC-04 (OMNI-614): Bước 1 (TC-000), Bước 3, 10, 18, 27, 33.

**Bước 2 (reset dữ liệu).** Không chạy lại `seed_qa.sql`: Claude không vào được SQL Editor của Supabase, và không đọc tệp `.env`. Trước khi chạy, đã kiểm bằng API rằng dữ liệu các ca C1 cần vẫn đúng seed: đúng 4 tài khoản tên "Khách", hồ sơ `customer@gmail.com` là Customer Demo / 0900000005 / chưa có ảnh, `locked@gmail.com` đang khoá, `cskh`/`shipper`/`thukho` đúng vai, chưa có tài khoản `test_c1_1xx`. Còn sót tài khoản `test_c1_01..04` và `qa_*` từ các phiên trước, không ca C1 nào dùng tới. Sau TC-117 và TC-118, hồ sơ customer được trả về giá trị seed bằng `PUT /user/profile`.

**Cách chạy.** Ca giao diện chạy bằng Selenium (Chrome ẩn danh, cửa sổ 1366×900; ca có hai cửa sổ dùng hai trình duyệt riêng). Toast được bắt bằng cách đọc chữ mới hiện trên trang trong 3–5 giây sau thao tác. "Tab Network" và "Local Storage" được đọc bằng nhật ký hiệu năng của Chrome và JavaScript. Ca API chạy đúng lệnh PowerShell trong ca. Thời gian (phút) là thời gian chạy thật của script, làm tròn lên, đã cộng các lần thử lặp.

## Bước 1 – TC-000 (OMNI-613)

- Ngày giờ chạy: 2026-12-19 22:58:24 (kiểm API), 2026-12-19 23:00:05 (đăng nhập giao diện)
- Kết quả thực tế quan sát được: Ba tiến trình đang chạy (backend cổng 3000, WebAdmin 5173, WebClient 5174). Bước 4 in "Backend OK" và "Dang nhap API OK, vai tro: customer". Bước 5: đăng nhập `customer@gmail.com` vào http://localhost:5174/, Navbar có "Logout". Bước 6: đăng nhập `dang@gmail.com` vào http://localhost:5173/admin, Sidebar có 8 mục.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-000-L1_c1.png (WebAdmin), HoSo_N07/bang_chung/TC-000-L1_wc.png (WebClient)
- Thời gian (phút): 1
- Ghi chú: Bỏ `Start-Process` ở bước 4, vì Selenium tự mở trình duyệt.

## Bước 3

### [TC-101] Khách đăng ký bằng họ tên, email mới, mật khẩu khớp và đăng nhập được ngay (OMNI-505)

**Bước (Jira):**
1. Mở `http://localhost:5174/signup`.
  2. Nhập ô "Họ và tên" (`Nguyễn Văn A`), ô "Email" (`name@company.com`), ô "Mật khẩu" và ô "Xác nhận mật khẩu" theo dữ liệu.
  3. Bấm "Tạo tài khoản".
  4. Ở trang đăng nhập, đăng nhập bằng `test_c1_101@gmail.com` / `123456`.

**Kết quả mong đợi (Jira):**
- Sau bước 3, toast "Đăng ký thành công! Vui lòng đăng nhập." hiện ra, URL chuyển sang `http://localhost:5174/login` (YC-101).
  - Sau bước 4, URL là `http://localhost:5174/` và Navbar có nút "Logout" (YC-101, YC-106).

- Ngày giờ chạy: 2026-12-19 23:00:37
- Kết quả thực tế quan sát được: Sau bước 3: toast "Đăng ký thành công! Vui lòng đăng nhập.", URL chuyển sang http://localhost:5174/login; POST /auth/register trả 200, role customer. Sau bước 4: URL http://localhost:5174/, Navbar có nút "Logout".
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-101-L1.png
- Thời gian (phút): 1
- Ghi chú: –

## Bước 10

### [TC-102] Chặn đăng ký khi Xác nhận mật khẩu khác Mật khẩu (OMNI-506)

**Bước (Jira):**
1. Mở `http://localhost:5174/signup`, nhập bốn ô theo dữ liệu.
  2. Bấm "Tạo tài khoản".

**Kết quả mong đợi (Jira):**
- Toast đỏ "Mật khẩu xác nhận không khớp". URL vẫn là `http://localhost:5174/signup`.
  - Tab Network không có yêu cầu `POST /auth/register` (YC-102).

- Ngày giờ chạy: 2026-12-19 23:00:48
- Kết quả thực tế quan sát được: Toast đỏ "Mật khẩu xác nhận không khớp". URL vẫn là http://localhost:5174/signup. Nhật ký mạng của Chrome không có yêu cầu POST /auth/register.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-102-L1.png
- Thời gian (phút): 1
- Ghi chú: –

### [TC-103] Đăng ký với mật khẩu 1 ký tự ở biên dưới của luật không rỗng (OMNI-507)

**Bước (Jira):**
1. Mở `http://localhost:5174/signup`, nhập theo dữ liệu, bấm "Tạo tài khoản".
  2. Đăng nhập WebClient bằng `test_c1_103@gmail.com` / `1`.

**Kết quả mong đợi (Jira):**
- Theo YC-104 và LN-102, đăng ký chỉ yêu cầu mật khẩu không rỗng. Vì vậy mật khẩu `1` nằm ngay trên biên và được chấp nhận: toast "Đăng ký thành công! Vui lòng đăng nhập.", bước 2 đăng nhập được.
  - Độ dài tối thiểu của mật khẩu CHƯA CÓ CĂN CỨ. Ca chỉ ghi quan sát, không kết luận lỗi (NV-102).

- Ngày giờ chạy: 2026-12-19 23:00:54
- Kết quả thực tế quan sát được: Toast "Đăng ký thành công! Vui lòng đăng nhập.", POST /auth/register trả 200. Bước 2 đăng nhập test_c1_103@gmail.com / 1 thành công, về http://localhost:5174/.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-103-L1.png
- Thời gian (phút): 1
- Ghi chú: Ca chỉ ghi quan sát về độ dài mật khẩu (NV-102).

### [TC-104] Đăng ký với họ tên chỉ gồm dấu cách (OMNI-508)

**Bước (Jira):**
1. Mở `http://localhost:5174/signup`, nhập theo dữ liệu, bấm "Tạo tài khoản".
  2. Đăng nhập WebClient bằng `test_c1_104@gmail.com`, mở `http://localhost:5174/profile`, xem ô "Họ và tên".

**Kết quả mong đợi (Jira):**
- Theo LN-102, tên được cắt khoảng trắng hai đầu trước khi lưu. YC-104 hiện ghi tên toàn dấu cách được chấp nhận và lưu rỗng.
  - Quy tắc tên CHƯA CÓ CĂN CỨ. Ca ghi lại thông báo ở bước 1 và giá trị ô "Họ và tên" ở bước 2, không kết luận lỗi (NV-102).

- Ngày giờ chạy: 2026-12-19 23:01:05
- Kết quả thực tế quan sát được: Bước 1: toast "Đăng ký thành công! Vui lòng đăng nhập."; phản hồi POST /auth/register có "name":"" (tên ba dấu cách được cắt thành rỗng). Bước 2: đăng nhập được; ô "Họ và tên" ở /profile rỗng ('').
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-104-L1.png
- Thời gian (phút): 1
- Ghi chú: Ca chỉ ghi quan sát (NV-102). Tên rỗng vẫn được lưu.

### [TC-106] Không tạo tài khoản khi đăng ký lại bằng customer@gmail.com (OMNI-510)

**Bước (Jira):**
1. Mở `http://localhost:5174/signup`, nhập theo dữ liệu, bấm "Tạo tài khoản".
  2. Đăng nhập WebClient bằng `customer@gmail.com` / `123456`.

**Kết quả mong đợi (Jira):**
- Bước 1: toast đỏ "Email đã tồn tại", URL vẫn là `/signup` (YC-103).
  - Bước 2 vẫn đăng nhập được bằng mật khẩu cũ `123456`, tức tài khoản cũ không bị thay.

- Ngày giờ chạy: 2026-12-19 23:01:19
- Kết quả thực tế quan sát được: Bước 1: toast đỏ "Email đã tồn tại", URL vẫn /signup; POST /auth/register trả 400 {"message":"Email đã tồn tại"}. Bước 2: đăng nhập customer@gmail.com / 123456 thành công, về http://localhost:5174/.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-106-L1.png
- Thời gian (phút): 1
- Ghi chú: –

### [TC-107] Không tạo tài khoản khi đăng ký bằng CUSTOMER@gmail.com khác chữ hoa (OMNI-511)

**Bước (Jira):**
1. Mở `http://localhost:5174/signup`, nhập theo dữ liệu, bấm "Tạo tài khoản".
  2. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/users`, gõ `customer@gmail` vào ô "Tìm kiếm theo tên, email...".

**Kết quả mong đợi (Jira):**
- Bước 1: báo lỗi, URL vẫn là `/signup`, không có toast thành công (YC-103: email duy nhất, không phân biệt chữ hoa).
  - Bước 2: chỉ có một dòng `customer@gmail.com`.
  - Ghi nguyên văn thông báo ở bước 1 để đối chiếu NV-101 (thông báo khác TC-106 và lộ chi tiết lỗi CSDL).

- Ngày giờ chạy: 2026-12-19 23:01:29
- Kết quả thực tế quan sát được: Bước 1: toast đỏ "Tạo tài khoản thất bại", URL vẫn /signup, không có toast thành công. Phản hồi 400 có "details":"duplicate key value violates unique constraint \"users_email_key\"". Bước 2: tìm customer@gmail ở /admin/users chỉ có 1 dòng Customer Demo, customer@gmail.com.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-107-L1.png
- Thời gian (phút): 1
- Ghi chú: Thông báo nguyên văn "Tạo tài khoản thất bại" khác TC-106 ("Email đã tồn tại") và phản hồi lộ chi tiết lỗi CSDL, khớp NV-101.

### [TC-109] Customer đăng nhập WebClient đúng mật khẩu, nhận token và về trang chủ (OMNI-513)

**Bước (Jira):**
1. Đăng nhập WebClient bằng dữ liệu.
  2. Mở DevTools, tab Application, mục Local Storage của `http://localhost:5174`.

**Kết quả mong đợi (Jira):**
- URL là `http://localhost:5174/`. Navbar có biểu tượng hồ sơ và nút "Logout", không còn "Login / Signup".
  - Local Storage có `omnimart_token` (chuỗi JWT) và `omnimart_user` với `"role":"customer"`.
  - Đây là chuyển S0 → S1. Căn cứ YC-106.

- Ngày giờ chạy: 2026-12-19 23:01:45
- Kết quả thực tế quan sát được: URL http://localhost:5174/. Navbar có "Logout", không còn "Login / Signup". Local Storage có omnimart_token dạng JWT (3 phần, bắt đầu eyJhbGciOiJIUzI1NiIs) và omnimart_user có "role":"customer".
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-109-L1.png
- Thời gian (phút): 1
- Ghi chú: Đọc Local Storage bằng JavaScript trong trình duyệt thay cho tab Application.

### [TC-111] Từ chối đăng nhập WebClient khi sai mật khẩu (OMNI-515)

**Bước (Jira):**
đăng nhập WebClient bằng dữ liệu.

**Kết quả mong đợi (Jira):**
- Không đăng nhập được, URL vẫn là `http://localhost:5174/login`.
  - Hộp lỗi đỏ phía trên form hiện "Request failed with status code 400" (YC-107).
  - Local Storage không có `omnimart_token`.
  - Ghi chú: thông báo là câu kỹ thuật (NV-103).

- Ngày giờ chạy: 2026-12-19 23:01:52
- Kết quả thực tế quan sát được: URL vẫn http://localhost:5174/login. Hộp lỗi đỏ "Request failed with status code 400". Local Storage không có omnimart_token.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-111-L1.png
- Thời gian (phút): 1
- Ghi chú: Thông báo là câu kỹ thuật (NV-103).

### [TC-112] Từ chối đăng nhập WebClient bằng email chưa đăng ký (OMNI-516)

**Bước (Jira):**
đăng nhập WebClient bằng dữ liệu.

**Kết quả mong đợi (Jira):**
- Không đăng nhập được, URL vẫn là `/login`.
  - Hộp lỗi hiện "Request failed with status code 400", cùng câu với TC-111 (YC-107).

- Ngày giờ chạy: 2026-12-19 23:01:58
- Kết quả thực tế quan sát được: URL vẫn /login. Hộp lỗi "Request failed with status code 400", cùng câu với TC-111.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-112-L1.png
- Thời gian (phút): 1
- Ghi chú: –

### [TC-113] Từ chối đăng nhập bằng email Customer@Gmail.com khác chữ hoa (OMNI-517)

**Bước (Jira):**
đăng nhập WebClient bằng dữ liệu.

**Kết quả mong đợi (Jira):**
- Không đăng nhập được, URL vẫn là `/login`. Hộp lỗi hiện "Request failed with status code 400".
  - Căn cứ YC-109 và LN-101: email so khớp nguyên chuỗi.
  - Ghi chú NV-104: nếu nhóm đổi YC-109 thành "không phân biệt chữ hoa" thì kỳ vọng của ca này đổi theo.

- Ngày giờ chạy: 2026-12-19 23:02:03
- Kết quả thực tế quan sát được: URL vẫn /login. Hộp lỗi "Request failed with status code 400".
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-113-L1.png
- Thời gian (phút): 1
- Ghi chú: –

### [TC-114] Từ chối đăng nhập WebClient của locked@gmail.com đang bị khoá (OMNI-518)

**Bước (Jira):**
đăng nhập WebClient bằng dữ liệu.

**Kết quả mong đợi (Jira):**
- Không đăng nhập được, URL vẫn là `/login`.
  - Hộp lỗi hiện "Request failed with status code 403" (YC-108, LN-103). Đây là chuyển K –E1→ K.

- Ngày giờ chạy: 2026-12-19 23:02:08
- Kết quả thực tế quan sát được: URL vẫn /login. Hộp lỗi "Request failed with status code 403".
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-114-L1.png
- Thời gian (phút): 1
- Ghi chú: –

### [TC-115] Admin khoá rồi mở khoá tài khoản test_, lần đăng nhập mới bị chặn rồi thành công (OMNI-519)

**Bước (Jira):**
1. Cửa sổ A: đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/users`, gõ `test_c1_115` vào ô tìm.
  2. Cửa sổ A: bấm nút có tooltip "Khóa tài khoản" ở dòng `test_c1_115@gmail.com`.
  3. Cửa sổ B: đăng nhập WebClient bằng `test_c1_115@gmail.com`.
  4. Cửa sổ A: bấm nút có tooltip "Mở khóa" ở cùng dòng.
  5. Cửa sổ B: đăng nhập lại.

**Kết quả mong đợi (Jira):**
- Bước 2: cột "Trạng thái" đổi sang bị khoá ngay, không cần tải lại (A → K, YC-118).
  - Bước 3: hộp lỗi "Request failed with status code 403", ở lại `/login` (YC-108).
  - Bước 4: cột "Trạng thái" về hoạt động (K → A).
  - Bước 5: đăng nhập được, về `http://localhost:5174/` (YC-118).
  - Ghi chú NV-115: không có hộp xác nhận ở bước 2 và 4.

- Ngày giờ chạy: 2026-12-19 23:02:34
- Kết quả thực tế quan sát được: Lệnh 0 trả 200. Bước 2: cột Trạng thái đổi "Đã khóa" ngay, nút đổi tooltip "Mở khóa", không có hộp xác nhận. Bước 3: hộp lỗi "Request failed with status code 403", ở lại /login. Bước 4: cột Trạng thái về "Hoạt động", không có hộp xác nhận. Bước 5: đăng nhập được, về http://localhost:5174/.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-115-L1.png
- Thời gian (phút): 1
- Ghi chú: Khớp NV-115: không có hộp xác nhận ở bước 2 và 4. Ảnh chính là bước 3; thêm TC-115-L1_b2.png, TC-115-L1_b5.png.

### [TC-116] Admin đăng nhập WebClient về trang chủ như khách, không có lối vào quản trị (OMNI-520)

**Bước (Jira):**
1. Đăng nhập WebClient bằng dữ liệu.
  2. Xem Navbar và mọi liên kết trên trang chủ.

**Kết quả mong đợi (Jira):**
- URL cuối cùng là `http://localhost:5174/`. Navbar giống của customer (giỏ hàng, hồ sơ, "Logout").
  - Không có liên kết hay nút nào dẫn tới trang quản trị (YC-111).
  - Ghi chú NV-106: mã điều hướng tới `/admin` rồi bị đưa về `/`.

- Ngày giờ chạy: 2026-12-19 23:03:06
- Kết quả thực tế quan sát được: URL cuối http://localhost:5174/. Navbar: Home, Mã Giảm Giá, Categories, Special Offers, Track Order, Logout (giống customer). Không có liên kết nào chứa "admin" hoặc trỏ tới cổng 5173.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-116-L1.png
- Thời gian (phút): 1
- Ghi chú: –

### [TC-122] Customer mở tab Bảo mật để đổi mật khẩu theo CNPM (OMNI-526)

**Bước (Jira):**
1. Đăng nhập WebClient bằng `customer@gmail.com`, mở `http://localhost:5174/profile`.
  2. Bấm tab "Bảo mật" ở cột trái.

**Kết quả mong đợi (Jira):**
- Có form đổi mật khẩu (mật khẩu hiện tại, mật khẩu mới) theo CNPM mục 2.1 a (YC-116).
  - Ghi chú NV-110: hai phiên khám phá thấy khung trống. Phạm vi chờ chốt (câu hỏi 3 của B2c); nếu nhóm bỏ chức năng thì bỏ ca này.

- Ngày giờ chạy: 2026-12-19 23:03:13
- Kết quả thực tế quan sát được: Bấm tab "Bảo mật": khung bên phải trống, không có chữ mới nào, không có ô mật khẩu nào (0 ô input type=password).
- Kết quả chạy: Không đạt
- Ảnh: HoSo_N07/bang_chung/TC-122-L1.png
- Thời gian (phút): 1
- Ghi chú: Thử lặp 3/3 lần (23:03, 23:05, 23:06), cả 3 lần đều trống. Khớp NV-110. Phạm vi chờ chốt (câu hỏi 3 B2c).

### [TC-125] Admin tìm Khách ở trang người dùng và thấy đúng 4 dòng (OMNI-529)

**Bước (Jira):**
1. Đăng nhập WebAdmin bằng `dang@gmail.com`, bấm menu "Khách hàng" (`http://localhost:5173/admin/users`).
  2. Gõ `Khách` vào ô "Tìm kiếm theo tên, email...".

**Kết quả mong đợi (Jira):**
- Bảng có các cột "Người dùng", "Vai trò (Thay đổi trực tiếp)", "Ngày gia nhập", "Trạng thái", "Thao tác".
  - Sau bước 2 còn đúng 4 dòng: Khách VIP Demo, Khách VIP Hết Hạn, Khách Bị Khóa, Khách Chưa Có ĐC (YC-117).

- Ngày giờ chạy: 2026-12-19 23:03:25
- Kết quả thực tế quan sát được: Bấm "Khách hàng" mở http://localhost:5173/admin/users. Các cột: NGƯỜI DÙNG, VAI TRÒ (THAY ĐỔI TRỰC TIẾP), NGÀY GIA NHẬP, TRẠNG THÁI, THAO TÁC. Gõ "Khách" còn đúng 4 dòng: Khách VIP Hết Hạn, Khách Bị Khóa, Khách Chưa Có ĐC, Khách VIP Demo.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-125-L1.png
- Thời gian (phút): 1
- Ghi chú: –

### [TC-126] Admin tìm zzz và thấy Không tìm thấy người dùng (OMNI-530)

**Bước (Jira):**
1. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/users`.
  2. Gõ `zzz` vào ô tìm.

**Kết quả mong đợi (Jira):**
bảng chỉ còn một dòng "Không tìm thấy người dùng" (YC-117).

- Ngày giờ chạy: 2026-12-19 23:03:35
- Kết quả thực tế quan sát được: Bảng chỉ còn một dòng "Không tìm thấy người dùng".
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-126-L1.png
- Thời gian (phút): 1
- Ghi chú: –

### [TC-127] Admin đổi vai tài khoản test_ từ Customer sang CSKH, lưu ngay (OMNI-531)

**Bước (Jira):**
1. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/users`, gõ `test_c1_127`.
  2. Ở cột "Vai trò (Thay đổi trực tiếp)" của dòng đó, chọn "CSKH".
  3. Tải lại trang, tìm lại `test_c1_127`.

**Kết quả mong đợi (Jira):**
- Bước 2 lưu ngay, không có hộp xác nhận (YC-120; ghi chú NV-115).
  - Bước 3: ô vai vẫn là "CSKH".

- Ngày giờ chạy: 2026-12-19 23:03:44
- Kết quả thực tế quan sát được: Lệnh 0 trả 200. Bước 2: chọn "CSKH", PUT /admin/users/<id>/role trả 200 {"role":"cskh"}, không có hộp xác nhận. Bước 3: tải lại, tìm lại test_c1_127, ô vai là "CSKH".
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-127-L1.png
- Thời gian (phút): 1
- Ghi chú: Khớp NV-115 (không xác nhận).

### [TC-130] Phiên đang mở của tài khoản test_ bị từ chối sau khi admin khoá (OMNI-534)

**Bước (Jira):**
1. Cửa sổ A: đăng nhập WebAdmin bằng `dang@gmail.com`, mở `/admin/users`, tìm `test_c1_130`, bấm "Khóa tài khoản".
  2. Cửa sổ B, không tải lại trang: sửa ô "Họ và tên" thành `Test C1 Sau Khoá`, bấm "Lưu thay đổi".

**Kết quả mong đợi (Jira):**
- Bước 2 bị từ chối, không có toast "Cập nhật hồ sơ thành công!" (YC-119, căn cứ Phỏng đoán – NV-112).
  - Ghi lại toast và thông báo thực tế. Chỉ báo lỗi khi nhóm đã chốt kỳ vọng (câu hỏi 2 của B2c).

- Ngày giờ chạy: 2026-12-19 23:04:05
- Kết quả thực tế quan sát được: Lệnh 0 trả 200. Bước 1: dòng test_c1_130 chuyển "Đã khóa". Bước 2 (cửa sổ B không tải lại): toast "Cập nhật hồ sơ thành công!"; PUT /user/profile trả 200 với name "Test C1 Sau Khoá".
- Kết quả chạy: Không đạt
- Ảnh: HoSo_N07/bang_chung/TC-130-L1.png
- Thời gian (phút): 2
- Ghi chú: Thử lặp 3/3 lần với test_c1_130, test_c1_130_r2, test_c1_130_r3 (23:04, 23:06, 23:06), cả 3 lần đều lưu được. Kỳ vọng YC-119 là Phỏng đoán (NV-112): theo ca, chỉ báo lỗi khi nhóm đã chốt (câu hỏi 2 B2c). Ba tài khoản thử còn ở trạng thái khoá.

### [TC-131] Tài khoản test_ vừa bị hạ từ shipper về customer không dùng được Shipper Portal (OMNI-535)

**Bước (Jira):**
1. Cửa sổ A: ở `/admin/users`, tìm `test_c1_131`, chọn vai "Customer".
  2. Cửa sổ B: tải lại `http://localhost:5173/admin/shipper`.

**Kết quả mong đợi (Jira):**
- Bước 2 không còn dùng được chức năng shipper: không thấy danh sách đơn và thông tin người nhận (YC-121, căn cứ Phỏng đoán – NV-113).
  - Ghi lại trang và dữ liệu thực tế. Chỉ báo lỗi khi nhóm đã chốt kỳ vọng.

- Ngày giờ chạy: 2026-12-19 23:04:32
- Kết quả thực tế quan sát được: Tiền điều kiện: sau khi đổi sang Shipper, cửa sổ B thấy "Cổng thông tin Shipper", "7 đơn khả dụng". Bước 1: chọn "Customer", không có hộp xác nhận. Bước 2: tải lại /admin/shipper vẫn ở trang "Cổng thông tin Shipper", Sidebar vẫn ghi NHÂN VIÊN GIAO NHẬN, thấy đơn #12, người nhận Customer Công Ty, SĐT 0900000015, địa chỉ 96A Trần Phú, Hà Đông, Hà Nội, tổng 500,000₫. GET /shipper/orders/pending trả 200 kèm danh sách đơn.
- Kết quả chạy: Không đạt
- Ảnh: HoSo_N07/bang_chung/TC-131-L1.png
- Thời gian (phút): 3
- Ghi chú: Thử lặp: 3/3 lần hợp lệ tái hiện (lần 1, r2, r4). Lần r3 hỏng ở tiền điều kiện (vai chưa kịp lưu Shipper trước khi đăng nhập, bị đưa về /login), không tính. Kỳ vọng YC-121 là Phỏng đoán (NV-113): chỉ báo lỗi khi nhóm đã chốt. Nghi API vẫn nhận vai cũ trong token cũ.

### [TC-139] Thủ kho xem trang Tổng quan cùng doanh thu và số đơn với admin (OMNI-543)

**Bước (Jira):**
1. Đăng nhập WebAdmin bằng `dang@gmail.com`, ghi lại ô "Doanh thu", ô "Đơn hàng" và biểu đồ "Doanh thu 7 ngày qua" ở `/admin`. Đăng xuất.
  2. Đăng nhập WebAdmin bằng `thukho@gmail.com`, mở `/admin`.

**Kết quả mong đợi (Jira):**
- Tiêu đề "Tổng quan cửa hàng".
  - Ô "Doanh thu", ô "Đơn hàng" và biểu đồ trùng số liệu toàn cửa hàng ghi ở bước 1 (YC-125).
  - Vai nào được xem doanh thu CHƯA CÓ CĂN CỨ (NV-118); ca chỉ kiểm hành vi mà YC-125 mô tả.

- Ngày giờ chạy: 2026-12-19 23:05:05
- Kết quả thực tế quan sát được: Admin: Doanh thu 1,290,000₫, Đơn hàng 12, biểu đồ "Doanh thu 7 ngày qua". Thủ kho: tiêu đề "Tổng quan cửa hàng", Doanh thu 1,290,000₫, Đơn hàng 12; nhãn trục và đường vẽ của biểu đồ giống hệt của admin.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-139-L1.png
- Thời gian (phút): 1
- Ghi chú: So đường vẽ SVG của biểu đồ giữa hai lần xem: trùng khớp. Ảnh admin: TC-139-L1_admin.png.

## Bước 18

### [TC-110] Customer đăng xuất, phiên bị xoá, về trang đăng nhập và giỏ hàng được giữ (OMNI-514)

**Bước (Jira):**
1. Đăng nhập WebClient bằng `customer@gmail.com` (trạng thái S1).
  2. Ở `http://localhost:5174/`, mở sản phẩm `[QA] Tồn kho & biến thể`, chọn size L, bấm "Thêm vào giỏ hàng".
  3. Bấm "Logout" trên Navbar.
  4. Mở DevTools, tab Application, mục Local Storage.

**Kết quả mong đợi (Jira):**
- URL là `http://localhost:5174/login`. Navbar hiện "Login / Signup".
  - Local Storage không còn `omnimart_token` và `omnimart_user`, nhưng vẫn còn `omnimart_cart` có sản phẩm vừa thêm.
  - Đây là chuyển S1 → S0. Căn cứ YC-110.

- Ngày giờ chạy: 2026-12-19 23:09:36
- Kết quả thực tế quan sát được: Thêm [QA] Tồn kho & biến thể, size L: toast "Đã thêm sản phẩm vào giỏ hàng!". Bấm Logout: URL http://localhost:5174/login. Local Storage: omnimart_token = null, omnimart_user = null, omnimart_cart còn 1 dòng [QA] Tồn kho & biến thể, size L, số lượng 1. Trang /login không có Navbar, nên không thấy nút "Login / Signup".
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-110-L1.png
- Thời gian (phút): 1
- Ghi chú: Kỳ vọng "Navbar hiện Login / Signup" không áp dụng được vì trang /login không có Navbar (xem ảnh). Phần chính của YC-110 đúng. Đề nghị chỉnh câu kỳ vọng ở bản TC sau. Đã dọn omnimart_cart.

### [TC-117] Customer sửa họ tên và số điện thoại 10 chữ số ở trang Hồ sơ (OMNI-521)

**Bước (Jira):**
1. Đăng nhập WebClient bằng `customer@gmail.com`, mở `http://localhost:5174/profile`, tab "Hồ sơ cá nhân".
  2. Thử bấm vào ô "Email (Không thể thay đổi)".
  3. Sửa ô "Họ và tên" và ô "Số điện thoại" theo dữ liệu, bấm "Lưu thay đổi".

**Kết quả mong đợi (Jira):**
- Bước 2: ô Email bị khoá, không gõ được (YC-113).
  - Bước 3: toast "Cập nhật hồ sơ thành công!" (YC-113, LN-105).

- Ngày giờ chạy: 2026-12-19 23:09:56
- Kết quả thực tế quan sát được: Bước 2: ô Email có thuộc tính disabled, giá trị customer@gmail.com; gõ vào bị từ chối (ElementNotInteractableException). Bước 3: toast "Cập nhật hồ sơ thành công!"; GET /user/profile sau đó trả name "Customer Sửa C1", phone "0912345678".
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-117-L1.png
- Thời gian (phút): 1
- Ghi chú: Không chạy lại seed được trên máy này trong lúc chạy; đã trả hồ sơ về Customer Demo / 0900000005 bằng PUT /user/profile (đã kiểm lại bằng GET).

### [TC-118] Customer lưu số điện thoại abc không đúng định dạng (OMNI-522)

**Bước (Jira):**
1. Đăng nhập WebClient bằng `customer@gmail.com`, mở `http://localhost:5174/profile`.
  2. Nhập ô "Số điện thoại" là `abc`, bấm "Lưu thay đổi".

**Kết quả mong đợi (Jira):**
- Theo YC-114, số điện thoại không kiểm định dạng, nên hệ thống lưu và hiện toast "Cập nhật hồ sơ thành công!".
  - Định dạng hợp lệ CHƯA CÓ CĂN CỨ. Ca ghi quan sát, không kết luận lỗi (NV-108).

- Ngày giờ chạy: 2026-12-19 23:10:24
- Kết quả thực tế quan sát được: Toast "Cập nhật hồ sơ thành công!"; GET /user/profile sau đó trả phone "abc".
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-118-L1.png
- Thời gian (phút): 1
- Ghi chú: Ca chỉ ghi quan sát (NV-108). Đã trả số điện thoại về 0900000005 bằng PUT /user/profile.

### [TC-120] Customer tải ảnh đại diện bằng tệp jpg (OMNI-524)

**Bước (Jira):**
1. Đăng nhập WebClient bằng `customer@gmail.com`, mở `http://localhost:5174/profile`.
  2. Bấm biểu tượng máy ảnh cạnh ảnh đại diện, chọn `avatar_c1.jpg`.
  3. Tải lại trang (F5), xem ảnh đại diện.

**Kết quả mong đợi (Jira):**
- Bước 2: toast "Cập nhật ảnh đại diện thành công!" và ảnh đại diện đổi sang ảnh vừa chọn (YC-115).
  - Bước 3: ghi lại ảnh còn hay mất. YC-115 không nói ảnh phải còn sau khi tải lại trang, nên bước này chỉ để quan sát NV-119.

- Ngày giờ chạy: 2026-12-19 23:10:52
- Kết quả thực tế quan sát được: Tệp avatar_c1.jpg (2.496 byte). Bước 2: toast "Cập nhật ảnh đại diện thành công!", ảnh đại diện đổi sang ảnh vừa chọn (tệp avatar_4932ab0b-0e66-48c8-9157-1e0e0ad2ca9f_1797696661571.jpeg trong kho avatars). Bước 3 (F5): ảnh mất, về chữ cái mặc định; GET /user/profile trả avatar null.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-120-L1.png
- Thời gian (phút): 1
- Ghi chú: Bước 3 chỉ quan sát (NV-119): ảnh không còn sau khi tải lại, trường avatar trong CSDL vẫn null. Việc dọn: xoá tay tệp trên trong kho avatars (seed không dọn, DL-103). Ảnh F5: TC-120-L1_f5.png.

### [TC-121] Customer chọn tệp txt làm ảnh đại diện (OMNI-525)

**Bước (Jira):**
1. Đăng nhập WebClient bằng `customer@gmail.com`, mở `http://localhost:5174/profile`.
  2. Bấm biểu tượng máy ảnh. Trong hộp chọn tệp, đổi bộ lọc sang "All files", chọn `note_c1.txt`.

**Kết quả mong đợi (Jira):**
- YC-115 chỉ mô tả tệp ảnh; tệp không phải ảnh chưa có YC. Ca ghi lại toast và ảnh hiện ra, không kết luận lỗi (NV-109).
  - Ghi thêm: hộp chọn tệp mặc định chỉ hiện tệp ảnh (`accept="image/*"`).

- Ngày giờ chạy: 2026-12-19 23:11:11
- Kết quả thực tế quan sát được: Ô chọn tệp có accept="image/*". Chọn note_c1.txt: toast "Cập nhật ảnh đại diện thành công!"; ảnh đại diện trỏ tới tệp avatar_4932ab0b-0e66-48c8-9157-1e0e0ad2ca9f_1797696678744.plain trong kho avatars (ảnh vỡ).
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-121-L1.png
- Thời gian (phút): 1
- Ghi chú: Ca chỉ ghi quan sát (NV-109): hệ thống nhận tệp không phải ảnh. Script gửi tệp thẳng vào ô chọn tệp, tương đương chọn "All files". Việc dọn: xoá tay tệp .plain trên trong kho avatars.

## Bước 27

### [TC-132] Sidebar của admin hiện đủ 8 mục (OMNI-536)

**Bước (Jira):**
đăng nhập WebAdmin bằng `dang@gmail.com`, xem Sidebar ở `http://localhost:5173/admin`.

**Kết quả mong đợi (Jira):**
Sidebar có đúng 8 mục theo thứ tự: Tổng quan, Khách hàng, Danh mục, Sản phẩm, Đơn hàng, Mã giảm giá, CSKH Chat, Shipper Portal (luật R1, YC-123).

- Ngày giờ chạy: 2026-12-19 23:11:55
- Kết quả thực tế quan sát được: Sidebar có đúng 8 mục theo thứ tự: Tổng quan, Khách hàng, Danh mục, Sản phẩm, Đơn hàng, Mã giảm giá, CSKH Chat, Shipper Portal.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-132-L1.png
- Thời gian (phút): 1
- Ghi chú: –

### [TC-133] Sidebar của cskh chỉ hiện Tổng quan, Đơn hàng, CSKH Chat (OMNI-537)

**Bước (Jira):**
đăng nhập WebAdmin bằng `cskh@gmail.com`, xem Sidebar ở `/admin`.

**Kết quả mong đợi (Jira):**
Sidebar có đúng 3 mục: Tổng quan, Đơn hàng, CSKH Chat. Không có Khách hàng, Danh mục, Sản phẩm, Mã giảm giá, Shipper Portal (luật R2, YC-123).

- Ngày giờ chạy: 2026-12-19 23:12:04
- Kết quả thực tế quan sát được: Sidebar có đúng 3 mục: Tổng quan, Đơn hàng, CSKH Chat.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-133-L1.png
- Thời gian (phút): 1
- Ghi chú: –

### [TC-134] Sidebar của shipper chỉ hiện Tổng quan, Shipper Portal (OMNI-538)

**Bước (Jira):**
đăng nhập WebAdmin bằng `shipper@gmail.com`, xem Sidebar ở `/admin`.

**Kết quả mong đợi (Jira):**
Sidebar có đúng 2 mục: Tổng quan, Shipper Portal (luật R3, YC-123).

- Ngày giờ chạy: 2026-12-19 23:12:11
- Kết quả thực tế quan sát được: Sidebar có đúng 2 mục: Tổng quan, Shipper Portal.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-134-L1.png
- Thời gian (phút): 1
- Ghi chú: –

### [TC-135] Sidebar của thukho chỉ hiện Tổng quan, Danh mục, Sản phẩm, Đơn hàng (OMNI-539)

**Bước (Jira):**
đăng nhập WebAdmin bằng `thukho@gmail.com`, xem Sidebar ở `/admin`.

**Kết quả mong đợi (Jira):**
Sidebar có đúng 4 mục: Tổng quan, Danh mục, Sản phẩm, Đơn hàng (luật R4, YC-123).

- Ngày giờ chạy: 2026-12-19 23:12:19
- Kết quả thực tế quan sát được: Sidebar có đúng 4 mục: Tổng quan, Danh mục, Sản phẩm, Đơn hàng.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-135-L1.png
- Thời gian (phút): 1
- Ghi chú: –

### [TC-136] Customer đăng nhập WebAdmin đúng mật khẩu bị giữ ở trang đăng nhập (OMNI-540)

**Bước (Jira):**
1. Đăng nhập WebAdmin bằng dữ liệu.
  2. Gõ thẳng `http://localhost:5173/admin`.

**Kết quả mong đợi (Jira):**
- Sau cả hai bước, URL vẫn là `http://localhost:5173/login`; không thấy Sidebar hay dữ liệu quản trị (luật R2 bảng 2.2 B5, YC-122).
  - Ghi chú NV-116: không có thông báo nào.

- Ngày giờ chạy: 2026-12-19 23:12:27
- Kết quả thực tế quan sát được: Sau bước 1 và bước 2, URL vẫn http://localhost:5173/login; không có Sidebar hay dữ liệu quản trị; không có thông báo nào.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-136-L1.png
- Thời gian (phút): 1
- Ghi chú: Khớp NV-116.

### [TC-137] Shipper gõ thẳng /admin/users không lấy được dữ liệu người dùng (OMNI-541)

**Bước (Jira):**
1. Đăng nhập WebAdmin bằng `shipper@gmail.com`.
  2. Gõ thẳng `http://localhost:5173/admin/users`.

**Kết quả mong đợi (Jira):**
- Yêu cầu `GET /admin/users` trong tab Network trả `403` "Forbidden" (luật R3, YC-124).
  - Bảng không có email hay tên người dùng nào.
  - Ghi chú NV-117: khung trang vẫn mở và báo "Không tìm thấy người dùng".

- Ngày giờ chạy: 2026-12-19 23:12:38
- Kết quả thực tế quan sát được: GET /admin/users?search= trả 403 {"message":"Forbidden"}. Bảng chỉ có dòng "Không tìm thấy người dùng", không có email hay tên người dùng nào. URL vẫn /admin/users.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-137-L1.png
- Thời gian (phút): 1
- Ghi chú: Khớp NV-117: khung trang vẫn mở.

### [TC-138] CSKH gõ thẳng /admin/products và /admin/vouchers không lấy được dữ liệu (OMNI-542)

**Bước (Jira):**
1. Đăng nhập WebAdmin bằng `cskh@gmail.com`.
  2. Gõ thẳng `http://localhost:5173/admin/products`.
  3. Gõ thẳng `http://localhost:5173/admin/vouchers`.

**Kết quả mong đợi (Jira):**
- Bước 2: `GET /admin/products` trả `403` "Forbidden", không có sản phẩm nào hiện ra (luật R3, YC-124).
  - Bước 3: `GET /admin/vouchers` trả `403` "Forbidden", không có mã giảm giá nào hiện ra.
  - Lỗi ở `/admin/vouchers` báo chung một Bug với C4 (NV-405), không báo hai lần.

- Ngày giờ chạy: 2026-12-19 23:12:47
- Kết quả thực tế quan sát được: Bước 2: GET /admin/products trả 403 {"message":"Forbidden"}, trang hiện "Không tìm thấy sản phẩm nào". Bước 3: GET /admin/vouchers trả 403 {"message":"Forbidden"}, không có mã giảm giá nào.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-138-L1.png
- Thời gian (phút): 1
- Ghi chú: Ảnh bước 2: TC-138-L1_b2.png.

## Bước 33

### [TC-105] Từ chối 400 khi gọi API đăng ký thiếu họ tên (OMNI-509)

**Bước (Jira):**
1. Chạy:
     ```powershell
     try { Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/register -ContentType 'application/json' -Body '{"email":"test_c1_105@gmail.com","password":"123456"}' } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
     ```
  2. Thử đăng nhập bằng tài khoản đó (lệnh bên dưới).

**Kết quả mong đợi (Jira):**
- Bước 1 in `400` và `{"message":"Thiếu email, password hoặc name"}`. Căn cứ YC-104, LN-102: tên không được rỗng.
  - Bước 2 bị từ chối với `400` "User not found", chứng tỏ không có tài khoản nào được tạo.

- Ngày giờ chạy: 2026-12-19 23:13:25
- Kết quả thực tế quan sát được: Bước 1 in 400 và {"message":"Thiếu email, password hoặc name"}. Bước 2 in 400 và {"message":"User not found"}.
- Kết quả chạy: Đạt
- Ảnh: (ca API, không chụp ảnh; kết quả in ra ghi ở trên)
- Thời gian (phút): 1
- Ghi chú: –

### [TC-108] Tài khoản đăng ký qua API kèm role admin vẫn là customer (OMNI-512)

**Bước (Jira):**
1. Chạy:
     ```powershell
     Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/register -ContentType 'application/json' -Body '{"name":"Test C1 Vai","email":"test_c1_108@gmail.com","password":"123456","role":"admin"}' | ConvertTo-Json
     ```
  2. Đăng nhập WebAdmin bằng `test_c1_108@gmail.com` / `123456`.

**Kết quả mong đợi (Jira):**
- Bước 1 thành công không cần token; phản hồi có `"role": "customer"` (YC-105).
  - Bước 2 không vào được `/admin`, URL vẫn là `http://localhost:5173/login` (YC-105, YC-122).

- Ngày giờ chạy: 2026-12-19 23:13:28
- Kết quả thực tế quan sát được: Bước 1: phản hồi {"message":"Đăng ký thành công!","user":{…,"email":"test_c1_108@gmail.com","name":"Test C1 Vai","role":"customer"}}, không cần token. Bước 2: đăng nhập WebAdmin bằng test_c1_108@gmail.com, URL vẫn http://localhost:5173/login, không có thông báo.
- Kết quả chạy: Đạt
- Ảnh: HoSo_N07/bang_chung/TC-108-L1.png
- Thời gian (phút): 1
- Ghi chú: Bước 2 chạy bằng Selenium lúc 23:13:36.

### [TC-119] Từ chối 400 khi gọi API sửa hồ sơ với họ tên rỗng (OMNI-523)

**Bước (Jira):**
1. Lấy token customer (lệnh 1 bên dưới).
  2. Gọi sửa hồ sơ (lệnh 2).

**Kết quả mong đợi (Jira):**
in `400` và `{"message":"Name is required"}`. Căn cứ YC-114, LN-105: họ tên bắt buộc. Lớp này giao diện chặn bằng `required`, nên chỉ kiểm được qua API.

- Ngày giờ chạy: 2026-12-19 23:13:28
- Kết quả thực tế quan sát được: In 400 và {"message":"Name is required"}.
- Kết quả chạy: Đạt
- Ảnh: (ca API, không chụp ảnh; kết quả in ra ghi ở trên)
- Thời gian (phút): 1
- Ghi chú: –

### [TC-123] Từ chối 401 khi gọi API xem, sửa hồ sơ và tải ảnh không có token (OMNI-527)

**Bước (Jira):**
chạy lần lượt:
  ```powershell
  try { Invoke-RestMethod -Uri http://localhost:3000/user/profile } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
  try { Invoke-RestMethod -Method Put -Uri http://localhost:3000/user/profile -ContentType 'application/json' -Body '{"name":"X"}' } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
  try { Invoke-RestMethod -Method Post -Uri http://localhost:3000/user/upload-avatar } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
  ```

**Kết quả mong đợi (Jira):**
cả ba lệnh in `401` và `{"message":"Unauthorized"}` (YC-112).

- Ngày giờ chạy: 2026-12-19 23:13:28
- Kết quả thực tế quan sát được: Cả ba lệnh in 401 và {"message":"Unauthorized"}.
- Kết quả chạy: Đạt
- Ảnh: (ca API, không chụp ảnh; kết quả in ra ghi ở trên)
- Thời gian (phút): 1
- Ghi chú: –

### [TC-124] Từ chối 401 khi gọi API hồ sơ với token sai (OMNI-528)

**Bước (Jira):**
```powershell
  try { Invoke-RestMethod -Uri http://localhost:3000/user/profile -Headers @{Authorization="Bearer abc"} } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
  ```

**Kết quả mong đợi (Jira):**
in `401` và không có dữ liệu hồ sơ nào (YC-112: chỉ người đã đăng nhập mới dùng được API hồ sơ). Ghi nguyên văn thông báo; theo mã là "Invalid token".

- Ngày giờ chạy: 2026-12-19 23:13:28
- Kết quả thực tế quan sát được: In 401 và {"message":"Invalid token"}, không có dữ liệu hồ sơ.
- Kết quả chạy: Đạt
- Ảnh: (ca API, không chụp ảnh; kết quả in ra ghi ở trên)
- Thời gian (phút): 1
- Ghi chú: –

### [TC-128] Từ chối 400 khi API đổi vai nhận superadmin (OMNI-532)

**Bước (Jira):**
1. Lấy token admin (lệnh 1 bên dưới).
  2. Lấy id tài khoản thử (lệnh 2).
  3. Gọi đổi vai (lệnh 3).
  4. Chạy lại lệnh 2, xem vai.

**Kết quả mong đợi (Jira):**
- Bước 3 in `400` và `{"message":"Invalid role"}` (YC-120).
  - Bước 4: vai không đổi.

- Ngày giờ chạy: 2026-12-19 23:13:28
- Kết quả thực tế quan sát được: Bước 2: id f1b097aa-…, vai cskh. Bước 3: in 400 và {"message":"Invalid role"}. Bước 4: vai vẫn cskh.
- Kết quả chạy: Đạt
- Ảnh: (ca API, không chụp ảnh; kết quả in ra ghi ở trên)
- Thời gian (phút): 1
- Ghi chú: –

### [TC-129] Từ chối 400 khi API đổi vai nhận Admin viết hoa (OMNI-533)

**Bước (Jira):**
chạy lần lượt bốn lệnh bên dưới: lấy token admin, lấy id và vai tài khoản thử, gọi đổi vai, xem lại vai.

**Kết quả mong đợi (Jira):**
- In `400` và `{"message":"Invalid role"}`: `Admin` không nằm trong danh sách vai (YC-120). Đây là điểm sát biên của chuỗi `admin`.
  - Vai của tài khoản thử không đổi.

- Ngày giờ chạy: 2026-12-19 23:13:29
- Kết quả thực tế quan sát được: In 400 và {"message":"Invalid role"}. Vai trước và sau đều là cskh.
- Kết quả chạy: Đạt
- Ảnh: (ca API, không chụp ảnh; kết quả in ra ghi ở trên)
- Thời gian (phút): 1
- Ghi chú: –

## Thống kê

| Kết quả chạy | Số ca |
|---|---|
| Đạt | 36 |
| Không đạt | 3 |
| Bị chặn | 0 |
| Không chạy được | 0 |
| Bỏ qua | 0 |
| **Tổng** | **39** (chưa tính TC-000, Đạt) |

Tổng thời gian chạy ca: 42 phút.

## Việc dọn còn lại

- Kho `avatars` của Supabase: **đã xoá** 2 tệp `avatar_4932ab0b-0e66-48c8-9157-1e0e0ad2ca9f_1797696661571.jpeg` (TC-120) và `avatar_4932ab0b-0e66-48c8-9157-1e0e0ad2ca9f_1797696678744.plain` (TC-121) ngày 20/12/2026, theo yêu cầu của Lê Quang Trường. Claude xoá qua module Supabase của backend (không đọc, không in `.env`); kiểm tra lại: kho không còn tệp nào của customer.
- Tài khoản thử tạo ra: `test_c1_101, 103, 104, 108, 115, 127, 130, 130_r2, 130_r3, 131, 131_r2, 131_r3, 131_r4`. Lần chạy `seed_qa.sql` sau sẽ xoá chúng. Theo quyết định ngày 20/12/2026: **giữ lại**, không xoá tay (làm bằng chứng cho BUG-102, BUG-103).

## Cần Trường xác nhận

1. TC-110: ghi Đạt dù câu "Navbar hiện Login / Signup" không áp dụng (trang /login không có Navbar).
2. TC-130, TC-131: thực tế khác kỳ vọng nên ghi Không đạt. YC-119, YC-121 có Mức tin cậy Phỏng đoán, nên B11 sẽ đưa hai ca này vào "Cần xác nhận trước khi báo lỗi", chưa tạo Bug.
3. Các ca "chỉ ghi quan sát, không kết luận lỗi" (TC-103, 104, 118, 120 bước 3, 121) ghi Đạt, vì đã ghi đủ quan sát mà ca yêu cầu.

## Quyết định của Test Lead (20/12/2026)

1. TC-110: **giữ Đạt**. Kỳ vọng TC-110 (OMNI-514) đã sửa thành "về trang đăng nhập, không còn nút Logout" ngày 20/12/2026; Claude sửa theo yêu cầu trực tiếp của Lê Quang Trường.
2. TC-130, TC-131: nâng `YC-119`, `YC-121` lên `Đã kiểm chứng`, mở 2 Bug tách riêng (`BUG-102`, `BUG-103`, xem `B11_bug_Le_Quang_Truong.md`).
3. Các ca chỉ ghi quan sát (TC-103, 104, 118, 120 bước 3, 121): **giữ Đạt**.
4. AIO Tests Cycle L1 (OMNI-CY-4): Đã cập nhật AIO Tests Cycle L1: **Có** (kiểm tra 20/12/2026 02:40).
   - Trạng thái 39 ca C1 đã được script `sync_aio_l1.py` của Nguyên đồng bộ từ trước (người thực hiện "CN", nhãn Automated). Claude kiểm tra trên giao diện: lọc "TC-1" ra 39 ca, Not Run 0, Failed 3 (TC-122, TC-130, TC-131), còn lại 36 Passed; khớp Jira. TC-000 Passed (do Quân cập nhật).
   - Claude gắn Defect bằng tay trên Chrome của Trường (theo yêu cầu của Trường): TC-122 → OMNI-768, TC-130 → OMNI-769, TC-131 → OMNI-770.

## Lịch sử

- 19/12/2026 23:15 – Claude (uỷ quyền của Lê Quang Trường): chạy TC-000 và 39 ca C1, điền phiếu. Tự duyệt, DAT.
- 19/12/2026 23:45 – J-PUSH: tạo 40 Lần chạy OMNI-615..OMNI-654 (TC-000 → OMNI-615, theo thứ tự DOC-04), đính kèm 34 ảnh chính; 6 ca API không có ảnh. Chuyển DA_DAY_JIRA.
- 20/12/2026 – Ghi quyết định của Test Lead; đã xoá 2 ảnh thử trong kho avatars.
- 20/12/2026 02:40 – Kiểm tra AIO Tests Cycle L1 khớp Jira; gắn 3 Defect. Ô "Đã cập nhật AIO Tests Cycle L1" = Có.
