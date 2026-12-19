---
buoc: B8
cum: C6
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Bỏ qua theo yêu cầu chủ nhóm
---

# B8 – Dữ liệu kiểm thử – Cụm C6 (VIP)

> Parent chung: Epic `[C6] VIP` (`OMNI-65`). Assignee: `Phan Anh Nguyễn`. Labels: `c6`.
> Tuân thủ tái sử dụng `Bộ dữ liệu` đã có trên Jira (`DL-301`, `DL-302`, `DL-303`, `DL-304`, `DL-401`, `DL-501`) và chỉ tạo mới 1 bộ dữ liệu đặc thù cụm C6 (`DL-601`). KHÔNG sửa `seed_qa.sql`.

---

## 1. Bộ dữ liệu tái sử dụng từ các cụm khác (chỉ thêm liên kết `relates to`)

| Mã DL | Jira key | Nội dung tái sử dụng cho C6 | Liên kết tới TC cụm C6 |
|---|---|---|---|
| `DL-301` | `OMNI-499` | Tài khoản `customer@gmail.com`, `vip@gmail.com` (`now() + 30 days`), `vipexpired@gmail.com` (`now() - 1 day`) kèm địa chỉ mẫu (`seed_qa.sql:29-65`) | `TC-601`, `TC-602`, `TC-603`, `TC-604`, `TC-605`, `TC-606`, `TC-607`, `TC-608`, `TC-609`, `TC-610`, `TC-611`, `TC-612`, `TC-613`, `TC-614`, `TC-615` |
| `DL-302` | `OMNI-500` | Sản phẩm biên VIP `[QA] Biên VIP 499.999`, `[QA] Biên VIP 500.000` (`/product/26`), `[QA] Biên VIP 500.001` (`seed_qa.sql:80-118`) | `TC-604`, `TC-607`, `TC-608`, `TC-609`, `TC-610`, `TC-611`, `TC-612`, `TC-615` |
| `DL-303` | `OMNI-501` | Sản phẩm `[QA] Tồn kho & biến thể` (`/product/28`) có biến thể size `XL` giá `350.000₫` khác giá gốc `300.000₫` (`seed_qa.sql:89, 111`) | `TC-614` |
| `DL-304` | `OMNI-502` | Mã voucher `VALID10` giảm 10% (`seed_qa.sql:139`) | `TC-612` |
| `DL-401` | `OMNI-598` | Sản phẩm `[QA] Không có giá VIP` (`/product/29`, `price = 200.000₫`, `vip_price = null`, `seed_qa.sql:90, 96-97`) | `TC-605`, `TC-613` |
| `DL-501` | `OMNI-556` | Tài khoản `shipper@gmail.com` / `123456` để thử phân quyền gọi `POST /user/upgrade-vip` (`seed_qa.sql:33`) | `TC-603` |

---

## 2. Bộ dữ liệu tạo mới cụm C6 (1 DL: `DL-601`)

### DL-601
- **Work type:** Bộ dữ liệu
- **Summary:** `[DL-601] Bộ payload API nâng cấp VIP và kiểm thử bảo toàn giá VIP (/user/upgrade-vip, /checkout)`
- **Trường:** `Phải dọn = Có`; `Riêng tư = Không`; `Assignee = Phan Anh Nguyễn`; `Parent = OMNI-65`; `Labels = c6`
- **Liên kết (`relates to`):** `TC-601`, `TC-602`, `TC-603`, `TC-615`
- **Description:**
  - **Dùng cho ca:** `TC-601`, `TC-602`, `TC-603`, `TC-615`.
  - **Bảng / màn hình:** `/profile` (tab Thành viên VIP), `POST /user/upgrade-vip`, `POST /checkout`, bảng `users`, `orders`, `order_items`, `payments`.
  - **Nội dung (giá trị cụ thể):**
    - Nâng cấp / gia hạn VIP: `POST http://localhost:3000/user/upgrade-vip` với body `{"plan":"Gói 1 tháng"}` (dùng token `customer@gmail.com` ở `TC-601`/`TC-603`, token `vip@gmail.com` ở `TC-602`, token `shipper@gmail.com` và không token ở `TC-603`).
    - Giả mạo giá client: `POST http://localhost:3000/checkout` với body `{"address_id":1,"payment_method":"cod","items":[{"original_id":26,"price":100000,"quantity":1}]}` (token `customer@gmail.com`) và không token `{"address_id":1,"items":[]}` (`TC-615`).
  - **Cách tạo:** Khởi tạo nền bằng `OmniMart_BTL-main/MobileApp/backend/supabase/seed_qa.sql` (khối 2 dòng 29–49 cho tài khoản QA, khối 3 dòng 54–65 cho địa chỉ, khối 5 dòng 80–118 cho sản phẩm `[QA]`); các request API chạy trực tiếp qua PowerShell `Invoke-RestMethod` hoặc thao tác UI trên `/profile`.
  - **Cách dọn:** Chạy lại toàn bộ `seed_qa.sql` sau lượt chạy để đặt lại `customer@gmail.com` về `membership_type = 'normal'`, `vip@gmail.com` về `now() + 30 days`, và `truncate` các bảng `orders`, `order_items`, `payments`, `subscriptions`.
  - **Phụ thuộc thời gian:** `vip@gmail.com` có `vip_expire_at = now() + interval '30 days'` và `vipexpired@gmail.com` có `vip_expire_at = now() - interval '1 day'` (`seed_qa.sql:37-38`) — cần chạy lại `seed_qa.sql` ngay trước buổi thực thi L1 để giữ đúng mốc thời gian tương đối.

---

## 3. Thiếu dữ liệu
- Không có dữ liệu thiếu chặn thực thi. *(Lưu ý: `seed_qa.sql` không có tài khoản có `vip_expire_at` trùng chính xác giây hiện tại, nhưng cặp `vip@gmail.com` (+30 ngày) và `vipexpired@gmail.com` (-1 ngày) đã phủ đủ mọi ca kiểm thử của cụm C6).*
