---
buoc: B8
cum: C5
nguoi_viet: Đặng Hải Đăng
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# Bản nháp B8 – Dữ liệu kiểm thử cụm C5 (Vòng đời đơn hàng)

## Căn cứ

J-PULL ngày 19/12/2026 trên space OMNI. Jira có 31 Ca kiểm thử của C5 (TC-501 đến TC-531, OMNI-368 đến OMNI-436) và 6 Bộ dữ liệu, tất cả của C3 (DL-301 đến DL-306, OMNI-499 đến OMNI-504). Chưa có DL chung DL-001 nào.

Dữ liệu C5 đến hoàn toàn từ `OmniMart_BTL-main/MobileApp/backend/supabase/seed_qa.sql`, chạy sau `init_schema.sql` và `seed.sql`. Bản nháp này không sửa seed.

Dùng lại một DL của C3 là DL-301 (tài khoản customer và vip cùng địa chỉ), vì C5 cần đúng hai tài khoản đó. Ba DL mới theo dải cụm là DL-501, DL-502, DL-503. DL-303 (sản phẩm `[QA] Tồn kho & biến thể`) chỉ là nguồn của dòng hàng trong đơn mẫu, không có TC nào của C5 thao tác trực tiếp lên sản phẩm, nên không liên kết.

Mọi DL có Work type Bộ dữ liệu, không có Parent (bảng D3), Assignee Hải Đăng Đặng, Labels c5. Giá trị Phải dọn và Riêng tư lấy đúng danh sách ở D6.

## 1. Bộ dữ liệu dùng lại

### DL-301 (OMNI-499) – thêm liên kết, không sửa nội dung

**Lý do dùng lại.** DL-301 đã mô tả `customer@gmail.com` (hai địa chỉ, mặc định là 12 Nguyễn Trãi) và `vip@gmail.com` (VIP còn 30 ngày, một địa chỉ). Đơn 1 đến 4 của C5 gắn địa chỉ mặc định của customer, đơn 5 gắn địa chỉ của vip. Các ca dưới đây đăng nhập hoặc lấy token bằng `customer@gmail.com`.

**Liên kết thêm (relates to, 11):** TC-501, TC-502, TC-503, TC-505, TC-506, TC-507, TC-508, TC-509, TC-518, TC-524, TC-530.

## 2. Bộ dữ liệu mới

### DL-501

- **Summary:** `[DL-501] Tài khoản nhân viên QA cho vòng đời đơn hàng (admin, cskh, thukho, shipper, shipper2)`
- **Phải dọn:** Không. **Riêng tư:** Có – đã ẩn danh.
- **Liên kết (relates to, 21):** TC-510, TC-511, TC-512, TC-513, TC-514, TC-515, TC-516, TC-517, TC-519, TC-520, TC-521, TC-522, TC-523, TC-524, TC-525, TC-526, TC-527, TC-528, TC-529, TC-530, TC-531.

**Description**

**Dùng cho ca.** TC-510, TC-511, TC-512, TC-513, TC-514, TC-515, TC-516, TC-517, TC-519, TC-520, TC-521, TC-522, TC-523, TC-524, TC-525, TC-526, TC-527, TC-528, TC-529, TC-530, TC-531.

**Bảng và màn hình.** Bảng `public.users`. WebAdmin `/login`, `/admin/orders`, `/admin/shipper`, trang Tổng quan. API `/admin/orders`, `/shipper/orders`.

**Nội dung.** Năm tài khoản, cùng mật khẩu `123456`, đều đang hoạt động. `dang@gmail.com` vai admin, tên "Admin OmniMart". `cskh@gmail.com` vai cskh. `thukho@gmail.com` vai thukho. `shipper@gmail.com` vai shipper, tên "Shipper Demo", là shipper của đơn 2 và đơn 3. `shipper2@gmail.com` vai shipper, tên "Shipper Hai", không gắn đơn nào. Tên và số điện thoại đều là dữ liệu giả của seed.

**Cách tạo.** Chạy `seed_qa.sql` mục 2 (dòng 26–48). Câu lệnh dùng `on conflict (email) do update`, nên chạy lại sẽ khôi phục cả vai, trạng thái khoá và mật khẩu.

**Cách dọn.** Không cần dọn. Ca C5 không đổi tài khoản; nếu ca cụm khác đổi vai hoặc khoá tài khoản thì chạy lại `seed_qa.sql` là về chuẩn.

**Phụ thuộc thời gian.** Không.

### DL-502

- **Summary:** `[DL-502] Năm đơn hàng mẫu ở bốn trạng thái pending, shipped, completed, cancelled`
- **Phải dọn:** Có. **Riêng tư:** Không.
- **Liên kết (relates to, 30):** TC-501, TC-502, TC-503, TC-504, TC-505, TC-506, TC-507, TC-508, TC-509, TC-510, TC-511, TC-512, TC-513, TC-514, TC-515, TC-516, TC-517, TC-519, TC-520, TC-521, TC-522, TC-523, TC-524, TC-525, TC-526, TC-527, TC-528, TC-529, TC-530, TC-531.

**Description**

**Dùng cho ca.** Mọi ca của C5 trừ TC-518, tức TC-501, TC-502, TC-503, TC-504, TC-505, TC-506, TC-507, TC-508, TC-509, TC-510, TC-511, TC-512, TC-513, TC-514, TC-515, TC-516, TC-517, TC-519, TC-520, TC-521, TC-522, TC-523, TC-524, TC-525, TC-526, TC-527, TC-528, TC-529, TC-530, TC-531.

**Bảng và màn hình.** Bảng `public.orders`, `public.order_items`, `public.payments`. WebClient `/orders`, `/orders/:id`, `/profile`. WebAdmin `/admin/orders`, `/admin/shipper`, trang Tổng quan.

**Nội dung.** Sau seed có đúng năm đơn, mã từ 1 đến 5, bộ đếm mã dừng ở 5 nên không có đơn 9999.

| Đơn | Chủ đơn | Trạng thái | Shipper | Thanh toán | Tổng tiền | Giá dòng hàng |
|---|---|---|---|---|---|---|
| 1 | customer | pending | chưa có | cod, pending | 330,000₫ | 300,000₫ |
| 2 | customer | shipped | shipper | cod, pending | 330,000₫ | 300,000₫ |
| 3 | customer | completed | shipper | cod, completed | 330,000₫ | 300,000₫ |
| 4 | customer | cancelled | chưa có | banking, cancelled | 330,000₫ | 300,000₫ |
| 5 | vip | pending | chưa có | cod, pending | 300,000₫ | 270,000₫ |

Mỗi đơn có một dòng hàng là `[QA] Tồn kho & biến thể` size L, số lượng 1, phí ship 30,000₫. Mỗi đơn có một dòng trong `payments` cùng phương thức, trạng thái theo đơn. Từ bảng này suy ra số liệu mà TC-529 đến TC-531 kiểm: 2 đơn chờ xử lý (đơn 1 và 5), doanh thu 330,000₫ (chỉ đơn 3).

**Cách tạo.** Chạy `seed_qa.sql` mục 7 (dòng 151–182). Mục này cần mục 2 (tài khoản), mục 3 (địa chỉ) và mục 5 (sản phẩm) chạy trước, nên luôn chạy cả tệp.

**Cách dọn.** Chạy lại `seed_qa.sql`. Mục 1 xoá sạch `orders`, `order_items`, `payments` và đặt lại mã về 1, rồi mục 7 nạp lại năm đơn. Phải chạy lại sau mỗi ca đổi trạng thái đơn (TC-506, 512, 513, 514, 520, 524, 525, 526, 530) trước khi sang ca khác cần đơn ở trạng thái gốc.

**Phụ thuộc thời gian.** Cột `created_at` của đơn lấy `now()` lúc chạy seed. Biểu đồ doanh thu 7 ngày ở trang Tổng quan tính từ hôm nay lùi 6 ngày (`admin.js:106-112`), nên chạy lại seed trong ngày của buổi chạy.

### DL-503

- **Summary:** `[DL-503] Bộ lệnh gọi API đơn hàng, quản trị và cổng shipper của cụm C5`
- **Phải dọn:** Có. **Riêng tư:** Không.
- **Liên kết (relates to, 13):** TC-508, TC-509, TC-515, TC-516, TC-517, TC-518, TC-521, TC-522, TC-523, TC-526, TC-527, TC-528, TC-530.

**Description**

**Dùng cho ca.** TC-508, TC-509, TC-515, TC-516, TC-517, TC-518, TC-521, TC-522, TC-523, TC-526, TC-527, TC-528, TC-530.

**Bảng và màn hình.** API backend ở `http://localhost:3000`: `POST /auth/login`, `PUT /orders/:id/status`, `GET /admin/orders`, `PUT /admin/orders/:id/status`, `GET /shipper/orders/pending`, `PUT /shipper/orders/:id/claim`, `PUT /shipper/orders/:id/complete`.

**Nội dung.** Token lấy bằng `POST /auth/login` với email của ca và mật khẩu `123456`. Các lời gọi theo ca:

| Ca | Người gọi | Phương thức và đường dẫn | Body |
|---|---|---|---|
| TC-508 | customer | PUT `/orders/5/status` | `{"status":"cancelled"}` |
| TC-509 | customer | PUT `/orders/2/status` | `{"status":"cancelled"}` |
| TC-515 | dang | PUT `/admin/orders/3/status` | `{"status":"pending"}` |
| TC-516 | dang | PUT `/admin/orders/1/status` | `{"status":"completed"}` |
| TC-517 | shipper | GET `/admin/orders`, rồi PUT `/admin/orders/1/status` | không có, rồi `{"status":"shipped"}` |
| TC-518 | customer | GET `/admin/orders` | không có |
| TC-521 | shipper2 | PUT `/shipper/orders/2/claim` | `{}` |
| TC-522 | shipper | PUT `/shipper/orders/4/claim` | `{}` |
| TC-523 | shipper | PUT `/shipper/orders/9999/claim` | `{}` |
| TC-526 | dang, rồi shipper | PUT `/admin/orders/3/status`, rồi PUT `/shipper/orders/3/complete` | `{"status":"pending"}`, rồi `{}` |
| TC-527 | cskh | GET `/shipper/orders/pending`, rồi PUT `/shipper/orders/1/claim` | không có, rồi `{}` |
| TC-528 | shipper2 | PUT `/shipper/orders/2/complete` | `{}` |
| TC-530 | customer | PUT `/orders/1/status` | `{"status":"cancelled"}` |

Câu lệnh PowerShell đầy đủ đã ghi trong Description của từng TC trên Jira.

**Cách tạo.** Không cần tạo trước. Người chạy gõ lệnh theo TC, sau khi đã chạy `seed_qa.sql`.

**Cách dọn.** Chạy lại `seed_qa.sql`. Lời gọi được chấp nhận đổi trạng thái đơn (TC-526 bước dựng, TC-530). Lời gọi lẽ ra bị từ chối mà lại được chấp nhận cũng làm đổi đơn, nên dù kết quả thế nào vẫn chạy lại seed.

**Phụ thuộc thời gian.** Token có hạn dùng; nếu nghỉ lâu giữa các bước thì lấy token mới.

## 3. Bảng phủ TC – DL

| TC | Bộ dữ liệu |
|---|---|
| TC-501 | DL-301, DL-502 |
| TC-502 | DL-301, DL-502 |
| TC-503 | DL-301, DL-502 |
| TC-504 | DL-502 |
| TC-505 | DL-301, DL-502 |
| TC-506 | DL-301, DL-502 |
| TC-507 | DL-301, DL-502 |
| TC-508 | DL-301, DL-502, DL-503 |
| TC-509 | DL-301, DL-502, DL-503 |
| TC-510 | DL-501, DL-502 |
| TC-511 | DL-501, DL-502 |
| TC-512 | DL-501, DL-502 |
| TC-513 | DL-501, DL-502 |
| TC-514 | DL-501, DL-502 |
| TC-515 | DL-501, DL-502, DL-503 |
| TC-516 | DL-501, DL-502, DL-503 |
| TC-517 | DL-501, DL-502, DL-503 |
| TC-518 | DL-301, DL-503 |
| TC-519 | DL-501, DL-502 |
| TC-520 | DL-501, DL-502 |
| TC-521 | DL-501, DL-502, DL-503 |
| TC-522 | DL-501, DL-502, DL-503 |
| TC-523 | DL-501, DL-502, DL-503 |
| TC-524 | DL-301, DL-501, DL-502 |
| TC-525 | DL-501, DL-502 |
| TC-526 | DL-501, DL-502, DL-503 |
| TC-527 | DL-501, DL-502, DL-503 |
| TC-528 | DL-501, DL-502, DL-503 |
| TC-529 | DL-501, DL-502 |
| TC-530 | DL-301, DL-501, DL-502, DL-503 |
| TC-531 | DL-501, DL-502 |

31/31 TC có ít nhất một DL. Tổng 75 liên kết: DL-301 11, DL-501 21, DL-502 30, DL-503 13.

## 4. Thiếu dữ liệu

1. **Đơn pending đã gắn shipper (TC-526).** Seed không có đơn nào như vậy. Hiện ca dựng bằng cách gọi API quản trị đưa đơn 3 về pending, tức dựa vào đúng hành vi mà TC-515 coi là lỗi. Đề xuất cho người giữ seed: thêm đơn 6 của customer, `status = 'pending'`, `shipper_id` là shipper, cùng địa chỉ và dòng hàng như đơn 1, rồi đổi bộ đếm mã sang 6. Nếu thêm, cần sửa lại số "2 đơn chờ xử lý" ở TC-529, TC-530, TC-531. Bản nháp này không sửa `seed_qa.sql`.
2. **Đơn ở trạng thái paid.** Schema cho phép `paid` nhưng seed không có và API quản trị không nhận giá trị này. Hàng paid trong bảng chuyển trạng thái ở B5 vì thế không có ca. Nếu nhóm muốn phủ, đề xuất thêm một đơn paid vào seed; hiện để "Để khám phá" như B5 đã ghi.

## 5. Tự kiểm

| # | Tiêu chí | Kết quả |
|---|---|---|
| 1 | Mọi TC của C5 liên kết ít nhất một DL | Đạt, 31/31 |
| 2 | Đã dùng lại DL có sẵn trước khi tạo mới | Đạt, dùng lại DL-301; DL-303 chỉ nhắc làm nguồn |
| 3 | Mã mới theo dải cụm C5 | Đạt, DL-501 đến DL-503 |
| 4 | Mỗi DL mới đủ sáu mục Description, Phải dọn và Riêng tư đúng D6 | Đạt |
| 5 | Số dòng seed trích đúng | Đạt, đã mở lại `seed_qa.sql` (195 dòng) |
| 6 | Không sửa `seed_qa.sql`, không có thông tin cá nhân thật, không có Mobile App | Đạt |

## 6. Nguồn đã đọc

`testing-deliverables-workflow-v2.md` (B8, D3, D5, D6), `HoSo_N07/nhap/C5/B6_ca_kiem_thu.md`, `HoSo_N07/nhap/C5/B5_phan_tich.md`, `HoSo_N07/nhap/C3/B8_du_lieu.md`, `seed_qa.sql`, `migrations/20261215000000_init_schema.sql` (bảng orders), Jira OMNI (31 TC c5, 6 DL c3).

## 7. Câu hỏi cần chốt

1. Có nhờ người giữ seed thêm đơn pending đã gắn shipper (mục 4.1) không? Câu này trùng câu hỏi 3 của B6.
2. DL-301 là của Nguyên. Thêm 11 liên kết từ DL-301 sang TC của C5 chỉ chạm vào liên kết, không sửa nội dung, nhưng có cần báo Nguyên trước không?

## 8. Đã đẩy lên Jira

Ngày 19/12/2026, J-PUSH đã tạo DL-501 (OMNI-556), DL-502 (OMNI-557), DL-503 (OMNI-563) và 75 liên kết relates to: DL-301 (OMNI-499) 11, DL-501 21, DL-502 30, DL-503 13. Nội dung DL-301 giữ nguyên. Từng thao tác ghi ở `HoSo_N07/jira/nhat_ky.md`, ánh xạ ở `HoSo_N07/jira/id_map.json`.

## Lịch sử sửa

- 19/12/2026: Tạo bản nháp, 3 DL mới, dùng lại DL-301, 75 liên kết.
- 19/12/2026: Bỏ qua rà soát theo yêu cầu, J-PUSH tạo 3 DL và 75 liên kết. Trạng thái về DA_DAY_JIRA.
