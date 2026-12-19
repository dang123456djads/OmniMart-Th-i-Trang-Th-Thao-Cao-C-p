---
buoc: B6
cum: C5
nguoi_viet: Đặng Hải Đăng
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# B6 – Ca kiểm thử hộp đen – Cụm C5 Vòng đời đơn hàng

## Căn cứ

Bản nháp này viết từ snapshot Jira lấy lúc 21:25 ngày 19/12/2026 (J-PULL, 275 work item, chưa có Ca kiểm thử nào). Căn cứ gồm:
- Story US-501 đến US-506, YC-501 đến YC-517, LN-501 đến LN-504.
- Kịch bản KB-501 đến KB-517 và phân tích đầu vào PT-501 đến PT-508.
- Seed `MobileApp/backend/supabase/seed_qa.sql`.
- Giao diện `WebClient/src/pages/` và `WebAdmin/src/pages/`.

## Quy ước

- **Số ca và mã.** 31 ca, TC-501 đến TC-531, đúng số ca dự kiến của 17 kịch bản sau khi rút gọn ở B4. Dải mã C5 bắt đầu từ 501 vì Jira chưa có TC nào.
- **Trường trên Jira.** Mọi TC có Parent là Epic `[C5] Vòng đời đơn hàng` (OMNI-64), Assignee Đặng Hải Đăng, Labels `c5`. Ưu tiên kiểm thử lấy theo kịch bản của ca.
- **Kết quả mong đợi** lấy theo YC và LN, không theo hành vi hiện tại của mã. Ca dựa trên YC mức Phỏng đoán ghi thêm "(căn cứ Phỏng đoán – NV-xxx)". Những ca này chưa dùng để kết luận lỗi.

**Tiền điều kiện chung**, mọi ca đều có:
- Backend chạy ở `http://localhost:3000`, WebClient ở `http://localhost:5174`, WebAdmin ở `http://localhost:5173`.
- Vừa chạy lại `seed_qa.sql`, trừ khi ca ghi khác.
- Mọi tài khoản dùng mật khẩu `123456`.

**Sau seed có năm đơn** (`seed_qa.sql:162-176`). Mỗi đơn có một dòng sản phẩm `[QA] Tồn kho & biến thể` size L.

| Đơn | Chủ đơn | Trạng thái | Shipper | Thanh toán | Tổng tiền | Giá dòng hàng |
|---|---|---|---|---|---|---|
| 1 | customer | pending | chưa có | cod, pending | 330,000₫ | 300,000₫ |
| 2 | customer | shipped | shipper | cod, pending | 330,000₫ | 300,000₫ |
| 3 | customer | completed | shipper | cod, completed | 330,000₫ | 300,000₫ |
| 4 | customer | cancelled | chưa có | banking, cancelled | 330,000₫ | 300,000₫ |
| 5 | vip | pending | chưa có | cod, pending | 300,000₫ | 270,000₫ |

**Đăng nhập trên giao diện.**
- WebClient: mở `http://localhost:5174/login`, nhập email vào ô `name@company.com`, mật khẩu vào ô `••••••••`, bấm "Đăng nhập".
- WebAdmin: mở `http://localhost:5173/login`, nhập vào ô `admin@omnimart.com` và ô `••••••••`, bấm "Vào hệ thống quản trị".

**Ca gọi API** dùng PowerShell 5.1 và hai lệnh sau. Lệnh 1 lấy token, thay email theo ca:

```powershell
$t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType 'application/json' -Body '{"email":"customer@gmail.com","password":"123456"}').token
```

Lệnh 2 gọi API và in mã lỗi kèm thông báo khi bị từ chối. Thay `<PHƯƠNG THỨC>`, `<ĐƯỜNG DẪN>`, `<BODY>` theo ca:

```powershell
try { Invoke-RestMethod -Method <PHƯƠNG THỨC> -Uri http://localhost:3000<ĐƯỜNG DẪN> -Headers @{Authorization="Bearer $t"} -ContentType 'application/json' -Body '<BODY>' } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
```

Khi đẩy Jira, mỗi TC ghi đủ cả hai lệnh đã thay giá trị, để ca tự đọc được. Trong bản nháp này, bước API ghi gọn là "Lệnh 1 với <email>" và "Lệnh 2 với <phương thức> <đường dẫn> <body>".

## 1. Danh sách ca

| Mã | Summary | KB | Loại ca | Ưu tiên | Tự động |
|---|---|---|---|---|---|
| TC-501 | Customer xem đủ bốn đơn của mình ở trang Đơn hàng | KB-501 | Luồng chính | Trung bình | Có |
| TC-502 | Customer xem chi tiết đơn 1 đang chờ xử lý có nút hủy, không có nút đánh giá | KB-502 | Luồng chính | Trung bình | Có |
| TC-503 | Customer xem chi tiết đơn 3 đã hoàn thành có nút đánh giá, không có nút hủy | KB-502 | Luồng thay thế | Trung bình | Có |
| TC-504 | Chuyển về trang đăng nhập khi chưa đăng nhập mà mở danh sách hoặc chi tiết đơn | KB-503 | Bảng quyết định | Cao | Có |
| TC-505 | Không hiện chi tiết khi customer mở đơn 5 của vip | KB-503 | Bảng quyết định | Cao | Có |
| TC-506 | Customer hủy đơn 1 đang chờ xử lý và thấy Đã hủy ở hai trang | KB-504 | Chuyển trạng thái | Cao | Có |
| TC-507 | Không có nút hủy ở đơn đang giao, đã hoàn thành, đã hủy | KB-504 | Chuyển trạng thái | Cao | Có |
| TC-508 | Từ chối 403 khi customer gọi API hủy đơn 5 của vip | KB-505 | Bảng quyết định | Trung bình | Không |
| TC-509 | Từ chối 400 khi customer gọi API hủy đơn 2 đang giao | KB-505 | Bảng quyết định | Trung bình | Không |
| TC-510 | Admin xem đơn của mọi khách và tìm theo mã đơn 3 | KB-506 | Luồng chính | Trung bình | Có |
| TC-511 | Admin tìm đơn theo tên khách chữ thường và chữ hoa | KB-506 | Luồng thay thế | Trung bình | Có |
| TC-512 | Admin chuyển đơn 1 từ chờ xử lý sang đang giao rồi hoàn thành | KB-507 | Chuyển trạng thái | Cao | Có |
| TC-513 | Admin hủy đơn 5 đang chờ xử lý | KB-507 | Chuyển trạng thái | Cao | Có |
| TC-514 | Admin hủy đơn 2 đang giao | KB-507 | Chuyển trạng thái | Cao | Có |
| TC-515 | Từ chối khi API quản trị đưa đơn 3 đã hoàn thành về chờ xử lý | KB-508 | Chuyển trạng thái | Cao | Không |
| TC-516 | Từ chối khi API quản trị chuyển đơn 1 chờ xử lý thẳng sang hoàn thành | KB-508 | Chuyển trạng thái | Cao | Không |
| TC-517 | Chặn shipper khỏi quản lý đơn ở menu và API | KB-509 | Bảng quyết định | Cao | Không |
| TC-518 | Chặn customer khỏi WebAdmin và API quản lý đơn | KB-509 | Bảng quyết định | Cao | Không |
| TC-519 | Shipper thấy đúng đơn ở tab chờ nhận và tab đang đi giao | KB-510 | Luồng chính | Trung bình | Có |
| TC-520 | Shipper nhận đơn 1 và đơn rời danh sách chờ của shipper khác | KB-511 | Luồng chính | Cao | Có |
| TC-521 | Từ chối 400 khi shipper2 nhận đơn 2 đã có shipper | KB-511 | Ngoại lệ | Cao | Không |
| TC-522 | Từ chối khi shipper nhận đơn 4 đã hủy | KB-512 | Chuyển trạng thái | Cao | Không |
| TC-523 | Trả 404 khi shipper nhận đơn 9999 không tồn tại | KB-512 | Lớp tương đương không hợp lệ | Cao | Không |
| TC-524 | Shipper hoàn tất đơn 2 đang giao và các bên thấy Hoàn thành | KB-513 | Chuyển trạng thái | Cao | Có |
| TC-525 | Từ chối khi shipper hoàn tất đơn 2 đã bị admin hủy từ trang chưa tải lại | KB-514 | Chuyển trạng thái | Cao | Không |
| TC-526 | Từ chối khi shipper gọi API hoàn tất đơn đang chờ xử lý | KB-514 | Chuyển trạng thái | Cao | Không |
| TC-527 | Chặn CSKH khỏi cổng shipper ở menu và API | KB-515 | Bảng quyết định | Cao | Không |
| TC-528 | Từ chối 403 khi shipper2 hoàn tất đơn 2 của shipper | KB-515 | Bảng quyết định | Cao | Không |
| TC-529 | Dashboard hiện đủ ô và ô chờ xử lý bằng 2 sau seed | KB-516 | Luồng chính | Trung bình | Có |
| TC-530 | Dashboard giữ doanh thu 330,000₫ và chờ xử lý 1 sau khi khách hủy đơn 1 | KB-516 | Biên | Trung bình | Không |
| TC-531 | CSKH, thủ kho, shipper xem dashboard cùng số liệu với admin | KB-517 | Luồng thay thế | Trung bình | Có |

Tổng: 20 ca Cao, 11 ca Trung bình; 17 ca tự động hoá được, 14 ca không.

## 2. Chi tiết từng ca

### TC-501 – Customer xem đủ bốn đơn của mình

- **Summary:** `[TC-501] Customer xem đủ bốn đơn của mình ở trang Đơn hàng`
- **AC phủ:** US-501-AC1.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `customer@gmail.com`.
- **Bước:**
  1. Đăng nhập WebClient bằng `customer@gmail.com`.
  2. Mở `http://localhost:5174/orders`.
- **Kết quả mong đợi:**
  - Có đúng bốn đơn #1, #2, #3, #4. Không có đơn #5 của vip.
  - Mỗi đơn có mã, ngày đặt, trạng thái và tổng tiền 330,000₫.
  - Nhãn trạng thái lần lượt: #1 "Đang xử lý", #2 "Đang giao", #3 "Hoàn thành", #4 "Đã hủy" (`OrderHistory.jsx:58-62`).
  - Căn cứ YC-501. Không xét thứ tự giữa bốn đơn vì cùng ngày tạo (NV-501).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-501, YC-501, US-501.

### TC-502 – Chi tiết đơn 1 đang chờ xử lý

- **Summary:** `[TC-502] Customer xem chi tiết đơn 1 đang chờ xử lý có nút hủy, không có nút đánh giá`
- **AC phủ:** US-501-AC2.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `customer@gmail.com`, đơn 1.
- **Bước:**
  1. Đăng nhập WebClient bằng `customer@gmail.com`.
  2. Mở `http://localhost:5174/orders`, bấm "Xem chi tiết" ở đơn #1.
- **Kết quả mong đợi:**
  - URL là `http://localhost:5174/orders/1`.
  - Trang hiện trạng thái đơn và dòng sản phẩm `[QA] Tồn kho & biến thể` với size L, màu, đơn giá 300,000₫, số lượng 1.
  - Có "Tạm tính" và "Tổng cộng: 330,000₫".
  - Có nút "Hủy đơn hàng" (LN-501). Không có nút "Viết đánh giá".
  - Căn cứ YC-502.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-502, YC-502, US-501, PT-501.

### TC-503 – Chi tiết đơn 3 đã hoàn thành

- **Summary:** `[TC-503] Customer xem chi tiết đơn 3 đã hoàn thành có nút đánh giá, không có nút hủy`
- **AC phủ:** US-501-AC2.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `customer@gmail.com`, đơn 3.
- **Bước:**
  1. Đăng nhập WebClient bằng `customer@gmail.com`.
  2. Mở `http://localhost:5174/orders/3`.
  3. Đọc ba dòng "Tạm tính", "Phí vận chuyển", "Tổng cộng".
- **Kết quả mong đợi:**
  - Có nút "Viết đánh giá" cạnh sản phẩm. Không có nút "Hủy đơn hàng" (YC-502, LN-501).
  - Dòng sản phẩm có size L, đơn giá 300,000₫, số lượng 1. "Tổng cộng: 330,000₫".
  - Ghi lại nguyên văn ba dòng tiền. Seed có giá sản phẩm 300,000₫ và phí ship 30,000₫. Phần tạm tính và phí ship chỉ ghi quan sát, chưa có YC (NV-502).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-502, YC-502, US-501, PT-501.

### TC-504 – Chưa đăng nhập mở trang đơn

- **Summary:** `[TC-504] Chuyển về trang đăng nhập khi chưa đăng nhập mà mở danh sách hoặc chi tiết đơn`
- **AC phủ:** US-501-AC4, US-502-AC4.
- **Tiền điều kiện:** tiền điều kiện chung, trình duyệt chưa đăng nhập WebClient (đã đăng xuất hoặc dùng cửa sổ ẩn danh).
- **Dữ liệu:** đường dẫn `/orders`, `/orders/1`.
- **Bước:**
  1. Mở `http://localhost:5174/orders`.
  2. Mở `http://localhost:5174/orders/1`.
- **Kết quả mong đợi:**
  - Cả hai lần đều bị chuyển về `http://localhost:5174/login`, không thấy đơn nào và không thấy nút hủy.
  - Căn cứ YC-503, luật R1 của bảng quyết định KB-503.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-503, YC-503, US-501, US-502, PT-505.

### TC-505 – Customer mở đơn của vip

- **Summary:** `[TC-505] Không hiện chi tiết khi customer mở đơn 5 của vip`
- **AC phủ:** US-501-AC3.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `customer@gmail.com`, đơn 5 (chủ đơn là vip).
- **Bước:**
  1. Đăng nhập WebClient bằng `customer@gmail.com`.
  2. Gõ thẳng `http://localhost:5174/orders/5` vào thanh địa chỉ.
- **Kết quả mong đợi:**
  - Trang không hiện trạng thái, sản phẩm hay tổng tiền của đơn 5.
  - Căn cứ YC-503, luật R2 của KB-503. Phản hồi của API `GET /orders/5` không xét ở ca này (NV-504).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-503, YC-503, US-501, PT-501.

### TC-506 – Customer hủy đơn 1

- **Summary:** `[TC-506] Customer hủy đơn 1 đang chờ xử lý và thấy Đã hủy ở hai trang`
- **AC phủ:** US-502-AC1.
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 1 đang pending.
- **Dữ liệu:** `customer@gmail.com`, đơn 1.
- **Bước:**
  1. Đăng nhập WebClient bằng `customer@gmail.com`.
  2. Mở `http://localhost:5174/orders`, bấm "Hủy đơn hàng" ở đơn #1.
  3. Đọc hộp "Xác nhận hủy đơn hàng", bấm "Xác nhận hủy".
  4. Mở `http://localhost:5174/profile`, chọn "Đơn hàng của tôi".
- **Kết quả mong đợi:**
  - Bước 3: hộp ghi "Bạn có chắc chắn muốn hủy đơn hàng #1? Thao tác này không thể hoàn tác.". Bấm xong, hệ thống báo "Đơn hàng đã được hủy".
  - Đơn #1 hiện "Đã hủy" và không còn nút hủy.
  - Bước 4: đơn #1 cũng hiện là đã hủy.
  - Căn cứ YC-504, LN-501, chuyển pending –E1→ cancelled ở KB-504.
- **Hậu điều kiện:** chạy lại `seed_qa.sql`.
- **Liên kết:** KB-504, YC-504, US-502.

### TC-507 – Không có nút hủy ở đơn đã đi tiếp

- **Summary:** `[TC-507] Không có nút hủy ở đơn đang giao, đã hoàn thành, đã hủy`
- **AC phủ:** US-502-AC2.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `customer@gmail.com`, đơn 2 (shipped), đơn 3 (completed), đơn 4 (cancelled).
- **Bước:**
  1. Đăng nhập WebClient bằng `customer@gmail.com`.
  2. Mở `http://localhost:5174/orders`, xem hàng của đơn #2, #3, #4.
  3. Lần lượt mở `http://localhost:5174/orders/2`, `/orders/3`, `/orders/4`.
- **Kết quả mong đợi:**
  - Ở cả danh sách và ba trang chi tiết, không đơn nào có nút "Hủy đơn hàng".
  - Căn cứ YC-504, LN-501, ba ô không hợp lệ shipped, completed, cancelled × E1 ở KB-504.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-504, YC-504, US-502.

### TC-508 – API hủy đơn của người khác

- **Summary:** `[TC-508] Từ chối 403 khi customer gọi API hủy đơn 5 của vip`
- **AC phủ:** US-502-AC3.
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 5 đang pending.
- **Dữ liệu:** token của `customer@gmail.com`, đơn 5, body `{"status":"cancelled"}`.
- **Bước:**
  1. Lệnh 1 với `customer@gmail.com`.
  2. Lệnh 2 với `Put` `/orders/5/status` `{"status":"cancelled"}`.
  3. Đăng nhập WebClient bằng `vip@gmail.com`, mở `http://localhost:5174/orders/5`.
- **Kết quả mong đợi:**
  - Bước 2 in `403` và `{"message":"Không phải đơn hàng của bạn"}`.
  - Bước 3: đơn 5 vẫn đang chờ xử lý.
  - Căn cứ YC-505, luật R4 của KB-505 (căn cứ Phỏng đoán – YC-505 chưa có quan sát).
- **Hậu điều kiện:** nếu đơn 5 bị đổi, chạy lại `seed_qa.sql`.
- **Liên kết:** KB-505, YC-505, US-502, PT-501, PT-502, PT-505.

### TC-509 – API hủy đơn đã đi tiếp

- **Summary:** `[TC-509] Từ chối 400 khi customer gọi API hủy đơn 2 đang giao`
- **AC phủ:** US-502-AC2 (phía API).
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 2 đang shipped.
- **Dữ liệu:** token của `customer@gmail.com`, đơn 2, body `{"status":"cancelled"}`.
- **Bước:**
  1. Lệnh 1 với `customer@gmail.com`.
  2. Lệnh 2 với `Put` `/orders/2/status` `{"status":"cancelled"}`.
  3. Mở `http://localhost:5174/orders/2` bằng `customer@gmail.com`.
- **Kết quả mong đợi:**
  - Bước 2 in `400` và `{"message":"Chỉ hủy được đơn đang chờ xử lý hoặc đã thanh toán"}`.
  - Bước 3: đơn 2 vẫn "Đang giao".
  - Căn cứ LN-501, luật R5 của KB-505.
- **Hậu điều kiện:** nếu đơn 2 bị đổi, chạy lại `seed_qa.sql`.
- **Liên kết:** KB-505, YC-505, YC-504, US-502, PT-501, PT-502.

### TC-510 – Admin xem mọi đơn và tìm theo mã

- **Summary:** `[TC-510] Admin xem đơn của mọi khách và tìm theo mã đơn 3`
- **AC phủ:** US-503-AC1.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `dang@gmail.com`, chuỗi tìm `3`.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `dang@gmail.com`.
  2. Mở `http://localhost:5173/admin/orders`.
  3. Gõ `3` vào ô "Tìm theo Mã đơn hoặc Tên khách hàng...".
- **Kết quả mong đợi:**
  - Bước 2: trang "Quản lý đơn hàng" có đủ năm đơn #1 đến #5, gồm đơn của Customer Demo và Khách VIP Demo.
  - Bước 3: chỉ còn đơn #3.
  - Căn cứ YC-506, PT-504 lớp V1 và V2.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-506, YC-506, US-503, PT-504.

### TC-511 – Admin tìm theo tên khách

- **Summary:** `[TC-511] Admin tìm đơn theo tên khách chữ thường và chữ hoa`
- **AC phủ:** US-503-AC1.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `dang@gmail.com`, chuỗi tìm `customer` và `Customer`.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/orders`.
  2. Gõ `customer` vào ô tìm kiếm.
  3. Xoá ô, gõ `Customer`.
- **Kết quả mong đợi:**
  - Cả hai lần đều ra đúng bốn đơn #1 đến #4 của Customer Demo, không có đơn #5.
  - Căn cứ YC-506 (không phân biệt hoa thường), PT-504 lớp V3 và V4.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-506, YC-506, US-503, PT-504.

### TC-512 – Admin chuyển đơn 1 qua đủ luồng

- **Summary:** `[TC-512] Admin chuyển đơn 1 từ chờ xử lý sang đang giao rồi hoàn thành`
- **AC phủ:** US-503-AC2, US-503-AC3.
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 1 đang pending.
- **Dữ liệu:** `dang@gmail.com`, đơn 1.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/orders`.
  2. Bấm "Chi tiết" ở đơn #1. Xem các nút dưới "Cập nhật trạng thái:".
  3. Bấm "Xác nhận & Giao hàng".
  4. Mở lại "Chi tiết" đơn #1, xem các nút, bấm "Giao hàng thành công".
  5. Mở lại "Chi tiết" đơn #1.
- **Kết quả mong đợi:**
  - Bước 2: có "Xác nhận & Giao hàng" và "Hủy đơn".
  - Bước 3: hệ thống báo "Cập nhật trạng thái thành công!", đơn #1 hiện "Đang giao".
  - Bước 4: chỉ có "Giao hàng thành công" và "Hủy đơn". Bấm xong báo "Cập nhật trạng thái thành công!", đơn #1 hiện "Hoàn thành".
  - Bước 5: chỉ còn tiêu đề "Cập nhật trạng thái:", không có nút nào.
  - Căn cứ YC-507, LN-502, chuyển pending –E2→ shipped và shipped –E3→ completed ở KB-507.
  - Ghi thêm hai quan sát, không dùng để kết luận lỗi. Sau bước 3, đơn #1 có hiện ở cổng shipper không (NV-518). Sau bước 4, thanh toán của đơn #1 ở trạng thái nào (NV-519).
- **Hậu điều kiện:** chạy lại `seed_qa.sql`.
- **Liên kết:** KB-507, YC-507, US-503, PT-503.

### TC-513 – Admin hủy đơn chờ xử lý

- **Summary:** `[TC-513] Admin hủy đơn 5 đang chờ xử lý`
- **AC phủ:** US-503-AC2.
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 5 đang pending.
- **Dữ liệu:** `dang@gmail.com`, đơn 5.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/orders`.
  2. Bấm "Chi tiết" ở đơn #5, bấm "Hủy đơn".
  3. Mở lại "Chi tiết" đơn #5.
  4. Đăng nhập WebClient bằng `vip@gmail.com`, mở `http://localhost:5174/orders/5`.
- **Kết quả mong đợi:**
  - Bước 2: hệ thống báo "Cập nhật trạng thái thành công!", đơn #5 hiện "Đã hủy".
  - Bước 3: không còn nút đổi trạng thái nào.
  - Bước 4: vip thấy đơn 5 đã hủy.
  - Thanh toán cũng sang cancelled (LN-502).
  - Căn cứ YC-507, LN-502, chuyển pending –E4→ cancelled.
- **Hậu điều kiện:** chạy lại `seed_qa.sql`.
- **Liên kết:** KB-507, YC-507, US-503, PT-503.

### TC-514 – Admin hủy đơn đang giao

- **Summary:** `[TC-514] Admin hủy đơn 2 đang giao`
- **AC phủ:** US-503-AC2.
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 2 đang shipped.
- **Dữ liệu:** `dang@gmail.com`, đơn 2.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/orders`.
  2. Bấm "Chi tiết" ở đơn #2, xem các nút, bấm "Hủy đơn".
  3. Mở lại "Chi tiết" đơn #2.
- **Kết quả mong đợi:**
  - Bước 2: chỉ có "Giao hàng thành công" và "Hủy đơn". Bấm xong báo "Cập nhật trạng thái thành công!", đơn #2 hiện "Đã hủy".
  - Bước 3: không còn nút nào.
  - Căn cứ YC-507, LN-502, chuyển shipped –E4→ cancelled.
- **Hậu điều kiện:** chạy lại `seed_qa.sql`.
- **Liên kết:** KB-507, YC-507, US-503, PT-503.

### TC-515 – API quản trị đưa đơn hoàn thành về chờ xử lý

- **Summary:** `[TC-515] Từ chối khi API quản trị đưa đơn 3 đã hoàn thành về chờ xử lý`
- **AC phủ:** US-503-AC4.
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 3 đang completed.
- **Dữ liệu:** token của `dang@gmail.com`, đơn 3, body `{"status":"pending"}`.
- **Bước:**
  1. Lệnh 1 với `dang@gmail.com`.
  2. Lệnh 2 với `Put` `/admin/orders/3/status` `{"status":"pending"}`.
  3. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/orders`, xem trạng thái đơn #3.
- **Kết quả mong đợi:**
  - Bước 2 bị từ chối. YC chưa nêu mã lỗi.
  - Bước 3: đơn #3 vẫn "Hoàn thành".
  - Căn cứ YC-508, ô completed × E7 ở KB-508 (căn cứ Phỏng đoán – NV-506).
- **Hậu điều kiện:** chạy lại `seed_qa.sql`.
- **Liên kết:** KB-508, YC-508, US-503, PT-503, PT-501.

### TC-516 – API quản trị bỏ bước đang giao

- **Summary:** `[TC-516] Từ chối khi API quản trị chuyển đơn 1 chờ xử lý thẳng sang hoàn thành`
- **AC phủ:** US-503-AC4.
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 1 đang pending.
- **Dữ liệu:** token của `dang@gmail.com`, đơn 1, body `{"status":"completed"}`.
- **Bước:**
  1. Lệnh 1 với `dang@gmail.com`.
  2. Lệnh 2 với `Put` `/admin/orders/1/status` `{"status":"completed"}`.
  3. Mở `http://localhost:5173/admin/orders`, xem trạng thái đơn #1.
- **Kết quả mong đợi:**
  - Bước 2 bị từ chối.
  - Bước 3: đơn #1 vẫn "Chờ xử lý".
  - Căn cứ YC-508, ô pending × E3 ở KB-508 (căn cứ Phỏng đoán – NV-506).
- **Hậu điều kiện:** chạy lại `seed_qa.sql`.
- **Liên kết:** KB-508, YC-508, US-503, PT-503.

### TC-517 – Shipper bị chặn khỏi quản lý đơn

- **Summary:** `[TC-517] Chặn shipper khỏi quản lý đơn ở menu và API`
- **AC phủ:** US-503-AC5.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `shipper@gmail.com`.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `shipper@gmail.com`, xem menu bên trái.
  2. Lệnh 1 với `shipper@gmail.com`.
  3. Lệnh 2 với `Get` `/admin/orders`, bỏ phần `-ContentType` và `-Body`.
  4. Lệnh 2 với `Put` `/admin/orders/1/status` `{"status":"shipped"}`.
- **Kết quả mong đợi:**
  - Bước 1: menu không có mục "Đơn hàng".
  - Bước 3 và bước 4 đều in `403` và `{"message":"Forbidden"}`. Đơn 1 vẫn pending.
  - Căn cứ YC-509, luật R2 của KB-509, PT-505 lớp X3.
  - Phần gõ thẳng `http://localhost:5173/admin/orders` chỉ ghi quan sát (NV-507).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-509, YC-509, US-503, PT-505.

### TC-518 – Customer bị chặn khỏi WebAdmin

- **Summary:** `[TC-518] Chặn customer khỏi WebAdmin và API quản lý đơn`
- **AC phủ:** US-503-AC5, US-506-AC4 (phần customer).
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `customer@gmail.com`.
- **Bước:**
  1. Mở `http://localhost:5173/login`, đăng nhập bằng `customer@gmail.com`.
  2. Gõ `http://localhost:5173/admin` rồi `http://localhost:5173/admin/orders`.
  3. Lệnh 1 với `customer@gmail.com`.
  4. Lệnh 2 với `Get` `/admin/orders`, bỏ phần `-ContentType` và `-Body`.
- **Kết quả mong đợi:**
  - Bước 1 và 2: vẫn ở `http://localhost:5173/login`, không vào được trang nào của WebAdmin.
  - Bước 4 in `403` và `{"message":"Forbidden"}`.
  - Căn cứ YC-509, YC-517, luật R3 của KB-509.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-509, YC-509, YC-517, US-503, US-506, PT-505.

### TC-519 – Shipper xem hai tab

- **Summary:** `[TC-519] Shipper thấy đúng đơn ở tab chờ nhận và tab đang đi giao`
- **AC phủ:** US-504-AC1.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `shipper@gmail.com`.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `shipper@gmail.com`.
  2. Mở `http://localhost:5173/admin/shipper`, tab "Đơn hàng chờ nhận".
  3. Chọn tab "Đang đi giao".
- **Kết quả mong đợi:**
  - Bước 2: có đơn 1 và đơn 5, mỗi đơn có tên, số điện thoại, địa chỉ người nhận, tổng tiền và hình thức thanh toán. Không có đơn 2, 3, 4.
  - Bước 3: chỉ có đơn 2.
  - Căn cứ YC-510, PT-508 lớp L1, L3, L6.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-510, YC-510, US-504, PT-508.

### TC-520 – Shipper nhận đơn 1

- **Summary:** `[TC-520] Shipper nhận đơn 1 và đơn rời danh sách chờ của shipper khác`
- **AC phủ:** US-504-AC2.
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 1 pending, chưa có shipper.
- **Dữ liệu:** `shipper@gmail.com`, `shipper2@gmail.com`, `dang@gmail.com`, đơn 1.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `shipper@gmail.com`, mở `http://localhost:5173/admin/shipper`.
  2. Ở tab "Đơn hàng chờ nhận", bấm "Nhận giao đơn này" ở đơn 1.
  3. Chọn tab "Đang đi giao".
  4. Đăng xuất, đăng nhập bằng `shipper2@gmail.com`, mở `http://localhost:5173/admin/shipper`.
  5. Đăng xuất, đăng nhập bằng `dang@gmail.com`, mở `http://localhost:5173/admin/orders`.
- **Kết quả mong đợi:**
  - Bước 2: hệ thống báo "Bạn đã nhận giao đơn hàng thành công! Hãy chuẩn bị đi giao.".
  - Bước 3: có đơn 1.
  - Bước 4: tab chờ nhận của shipper2 không còn đơn 1.
  - Bước 5: đơn #1 hiện "Đang giao".
  - Căn cứ YC-511, LN-503, ô pending × E5 có điều kiện "chưa có shipper".
- **Hậu điều kiện:** chạy lại `seed_qa.sql`.
- **Liên kết:** KB-511, YC-511, US-504, PT-508.

### TC-521 – Nhận lại đơn đã có shipper

- **Summary:** `[TC-521] Từ chối 400 khi shipper2 nhận đơn 2 đã có shipper`
- **AC phủ:** US-504-AC3.
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 2 đã do `shipper@gmail.com` nhận.
- **Dữ liệu:** token của `shipper2@gmail.com`, đơn 2.
- **Bước:**
  1. Lệnh 1 với `shipper2@gmail.com`.
  2. Lệnh 2 với `Put` `/shipper/orders/2/claim` `{}`.
  3. Đăng nhập WebAdmin bằng `shipper@gmail.com`, mở tab "Đang đi giao" ở `http://localhost:5173/admin/shipper`.
- **Kết quả mong đợi:**
  - Bước 2 in `400` và `{"message":"Đơn hàng này đã có shipper khác nhận giao từ trước"}`.
  - Bước 3: đơn 2 vẫn thuộc shipper.
  - Căn cứ YC-511, LN-503.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-511, YC-511, US-504, PT-501.

### TC-522 – Nhận đơn đã hủy

- **Summary:** `[TC-522] Từ chối khi shipper nhận đơn 4 đã hủy`
- **AC phủ:** US-504-AC4.
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 4 cancelled, chưa có shipper.
- **Dữ liệu:** token của `shipper@gmail.com`, đơn 4.
- **Bước:**
  1. Lệnh 1 với `shipper@gmail.com`.
  2. Lệnh 2 với `Put` `/shipper/orders/4/claim` `{}`.
  3. Đăng nhập WebClient bằng `customer@gmail.com`, mở `http://localhost:5174/orders/4`.
- **Kết quả mong đợi:**
  - Bước 2 bị từ chối. YC chưa nêu mã lỗi.
  - Bước 3: đơn 4 vẫn "Đã hủy".
  - Căn cứ YC-512, ô cancelled × E5 ở KB-512 (căn cứ Phỏng đoán – NV-510).
- **Hậu điều kiện:** chạy lại `seed_qa.sql`.
- **Liên kết:** KB-512, YC-512, US-504, PT-501.

### TC-523 – Nhận đơn không tồn tại

- **Summary:** `[TC-523] Trả 404 khi shipper nhận đơn 9999 không tồn tại`
- **AC phủ:** US-504-AC4.
- **Tiền điều kiện:** tiền điều kiện chung. Không có đơn 9999.
- **Dữ liệu:** token của `shipper@gmail.com`, đơn 9999.
- **Bước:**
  1. Lệnh 1 với `shipper@gmail.com`.
  2. Lệnh 2 với `Put` `/shipper/orders/9999/claim` `{}`.
- **Kết quả mong đợi:**
  - Bước 2 in `404` và thông báo "Đơn hàng không tồn tại".
  - Căn cứ YC-512, PT-501 lớp X2 (căn cứ Phỏng đoán – NV-511).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-512, YC-512, US-504, PT-501.

### TC-524 – Shipper hoàn tất đơn 2

- **Summary:** `[TC-524] Shipper hoàn tất đơn 2 đang giao và các bên thấy Hoàn thành`
- **AC phủ:** US-505-AC1.
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 2 shipped, do `shipper@gmail.com` nhận.
- **Dữ liệu:** `shipper@gmail.com`, `dang@gmail.com`, `customer@gmail.com`, đơn 2.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `shipper@gmail.com`, mở `http://localhost:5173/admin/shipper`, chọn tab "Đang đi giao".
  2. Bấm "Đã giao thành công" ở đơn 2.
  3. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/orders`.
  4. Đăng nhập WebClient bằng `customer@gmail.com`, mở `http://localhost:5174/orders`.
- **Kết quả mong đợi:**
  - Bước 2: hệ thống báo "Tuyệt vời! Đã cập nhật giao hàng thành công." và đơn 2 rời tab "Đang đi giao".
  - Bước 3: đơn #2 hiện "Hoàn thành".
  - Bước 4: đơn #2 hiện "Hoàn thành".
  - Thanh toán của đơn 2 sang completed (LN-504).
  - Căn cứ YC-513, LN-504, ô shipped × E6 ở KB-513, PT-508 lớp L3.
- **Hậu điều kiện:** chạy lại `seed_qa.sql`.
- **Liên kết:** KB-513, YC-513, US-505, PT-508.

### TC-525 – Hoàn tất đơn đã bị hủy

- **Summary:** `[TC-525] Từ chối khi shipper hoàn tất đơn 2 đã bị admin hủy từ trang chưa tải lại`
- **AC phủ:** US-505-AC2.
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 2 shipped, do `shipper@gmail.com` nhận. Dùng hai trình duyệt hoặc một cửa sổ thường và một cửa sổ ẩn danh.
- **Dữ liệu:** `shipper@gmail.com`, `dang@gmail.com`, đơn 2.
- **Bước:**
  1. Trình duyệt A: đăng nhập WebAdmin bằng `shipper@gmail.com`, mở tab "Đang đi giao" ở `http://localhost:5173/admin/shipper`. Không tải lại trang này.
  2. Trình duyệt B: đăng nhập WebAdmin bằng `dang@gmail.com`, mở "Chi tiết" đơn #2 ở `http://localhost:5173/admin/orders`, bấm "Hủy đơn".
  3. Trình duyệt A: bấm "Đã giao thành công" ở đơn 2.
  4. Trình duyệt B: tải lại `http://localhost:5173/admin/orders`, xem đơn #2.
- **Kết quả mong đợi:**
  - Bước 3 bị từ chối.
  - Bước 4: đơn #2 vẫn "Đã hủy".
  - Căn cứ YC-514, ô cancelled × E6 ở KB-514 (căn cứ Phỏng đoán – NV-512).
- **Hậu điều kiện:** chạy lại `seed_qa.sql`.
- **Liên kết:** KB-514, YC-514, US-505, PT-508.

### TC-526 – Hoàn tất đơn đang chờ xử lý

- **Summary:** `[TC-526] Từ chối khi shipper gọi API hoàn tất đơn đang chờ xử lý`
- **AC phủ:** US-505-AC3.
- **Tiền điều kiện:** tiền điều kiện chung, sau đó dựng một đơn pending đã gắn shipper. Seed không có sẵn đơn như vậy. Đưa đơn 3 (đã gắn shipper) về pending bằng API quản trị:
  - Lệnh 1 với `dang@gmail.com`.
  - Lệnh 2 với `Put` `/admin/orders/3/status` `{"status":"pending"}`.

  Bước dựng này dựa trên hành vi hiện tại của mã (P-C5-2 dòng 10). Nếu TC-515 cho thấy API đã chặn bước này, ca chuyển sang "Bị chặn".
- **Dữ liệu:** token của `shipper@gmail.com`, đơn 3 ở trạng thái pending và vẫn gắn shipper.
- **Bước:**
  1. Lệnh 1 với `shipper@gmail.com`.
  2. Lệnh 2 với `Put` `/shipper/orders/3/complete` `{}`.
  3. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin/orders`, xem đơn #3.
- **Kết quả mong đợi:**
  - Bước 2 bị từ chối.
  - Bước 3: đơn #3 vẫn "Chờ xử lý", không sang "Hoàn thành".
  - Căn cứ YC-514, ô pending × E6 ở KB-514, PT-508 lớp L2 (căn cứ Phỏng đoán – NV-513).
- **Hậu điều kiện:** chạy lại `seed_qa.sql`.
- **Liên kết:** KB-514, YC-514, US-505, PT-508.

### TC-527 – CSKH bị chặn khỏi cổng shipper

- **Summary:** `[TC-527] Chặn CSKH khỏi cổng shipper ở menu và API`
- **AC phủ:** US-504-AC5, US-505-AC4 (phần CSKH).
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `cskh@gmail.com`.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `cskh@gmail.com`, xem menu bên trái.
  2. Lệnh 1 với `cskh@gmail.com`.
  3. Lệnh 2 với `Get` `/shipper/orders/pending`, bỏ phần `-ContentType` và `-Body`.
  4. Lệnh 2 với `Put` `/shipper/orders/1/claim` `{}`.
- **Kết quả mong đợi:**
  - Bước 1: menu không có "Shipper Portal".
  - Bước 3 và bước 4 đều in `403` và `{"message":"Forbidden"}`. Đơn 1 vẫn pending.
  - Căn cứ YC-515, luật R1 của KB-515, PT-505 lớp X3.
  - Phần gõ thẳng `/admin/shipper` chỉ ghi quan sát (NV-507).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-515, YC-515, US-504, US-505, PT-505.

### TC-528 – Shipper hoàn tất đơn của người khác

- **Summary:** `[TC-528] Từ chối 403 khi shipper2 hoàn tất đơn 2 của shipper`
- **AC phủ:** US-505-AC4.
- **Tiền điều kiện:** tiền điều kiện chung. Đơn 2 shipped, do `shipper@gmail.com` nhận.
- **Dữ liệu:** token của `shipper2@gmail.com`, đơn 2.
- **Bước:**
  1. Lệnh 1 với `shipper2@gmail.com`.
  2. Lệnh 2 với `Put` `/shipper/orders/2/complete` `{}`.
  3. Đăng nhập WebAdmin bằng `dang@gmail.com`, xem đơn #2 ở `http://localhost:5173/admin/orders`.
- **Kết quả mong đợi:**
  - Bước 2 in `403` và `{"message":"Bạn không có quyền xử lý đơn hàng này"}`.
  - Bước 3: đơn #2 vẫn "Đang giao".
  - Căn cứ YC-515, LN-504, luật R3 của KB-515.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-515, YC-515, US-505, PT-505.

### TC-529 – Dashboard sau seed

- **Summary:** `[TC-529] Dashboard hiện đủ ô và ô chờ xử lý bằng 2 sau seed`
- **AC phủ:** US-506-AC1, US-506-AC2.
- **Tiền điều kiện:** tiền điều kiện chung. Có đúng hai đơn pending là đơn 1 và đơn 5.
- **Dữ liệu:** `dang@gmail.com`.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `dang@gmail.com`.
  2. Mở `http://localhost:5173/admin`, chờ hết "Đang tải dữ liệu...".
- **Kết quả mong đợi:**
  - Có các ô "Doanh thu", "Đơn hàng", "Đơn hàng chờ xử lý", "Đơn hàng thành công" và biểu đồ doanh thu 7 ngày.
  - "Đơn hàng chờ xử lý" ghi 2.
  - "Doanh thu" ghi 330,000₫, là tổng của đơn 3 completed.
  - "Đơn hàng thành công" ghi 1.
  - Căn cứ YC-516, PT-506 giá trị đại diện 2, PT-507 biên 1 đơn completed.
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-516, YC-516, US-506, PT-506, PT-507.

### TC-530 – Dashboard sau khi khách hủy đơn 1

- **Summary:** `[TC-530] Dashboard giữ doanh thu 330,000₫ và chờ xử lý 1 sau khi khách hủy đơn 1`
- **AC phủ:** US-506-AC3.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `customer@gmail.com`, `dang@gmail.com`, đơn 1.
- **Bước:**
  1. Lệnh 1 với `customer@gmail.com`.
  2. Lệnh 2 với `Put` `/orders/1/status` `{"status":"cancelled"}`.
  3. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin`.
- **Kết quả mong đợi:**
  - Bước 2 trả "Đơn hàng đã được hủy".
  - Bước 3: "Doanh thu" vẫn 330,000₫, không cộng đơn 1 đã hủy.
  - "Đơn hàng chờ xử lý" ghi 1, là điểm trên biên 0 của PT-506.
  - Căn cứ YC-516.
- **Hậu điều kiện:** chạy lại `seed_qa.sql`.
- **Liên kết:** KB-516, YC-516, US-506, PT-506, PT-507.

Ghi chú: ca này gọi API để hủy đơn nên Tự động hoá được = Không, khác KB-516 dự kiến. Bước hủy có thể làm trên giao diện như TC-506. Chọn API để ca ngắn và không lặp TC-506.

### TC-531 – Ba vai nhân viên xem dashboard

- **Summary:** `[TC-531] CSKH, thủ kho, shipper xem dashboard cùng số liệu với admin`
- **AC phủ:** US-506-AC4.
- **Tiền điều kiện:** tiền điều kiện chung.
- **Dữ liệu:** `dang@gmail.com`, `cskh@gmail.com`, `thukho@gmail.com`, `shipper@gmail.com`.
- **Bước:**
  1. Đăng nhập WebAdmin bằng `dang@gmail.com`, mở `http://localhost:5173/admin`, ghi bốn ô số liệu.
  2. Lần lượt đăng xuất và đăng nhập bằng `cskh@gmail.com`, `thukho@gmail.com`, `shipper@gmail.com`, mỗi lần mở `http://localhost:5173/admin`.
- **Kết quả mong đợi:**
  - Cả ba vai vào được `/admin` và thấy cùng giá trị ở "Doanh thu", "Đơn hàng", "Đơn hàng chờ xử lý", "Đơn hàng thành công" như admin ở bước 1.
  - Căn cứ YC-517. Việc vai không phải admin có nên thấy doanh thu hay không chờ nhóm chốt (NV-517).
- **Hậu điều kiện:** không cần dọn.
- **Liên kết:** KB-517, YC-517, US-506.

## 3. Bảng phủ

### 3.1 AC → TC

| AC | TC |
|---|---|
| US-501-AC1 | TC-501 |
| US-501-AC2 | TC-502, TC-503 |
| US-501-AC3 | TC-505 |
| US-501-AC4 | TC-504 |
| US-502-AC1 | TC-506 |
| US-502-AC2 | TC-507, TC-509 |
| US-502-AC3 | TC-508 |
| US-502-AC4 | TC-504 |
| US-503-AC1 | TC-510, TC-511 |
| US-503-AC2 | TC-512, TC-513, TC-514 |
| US-503-AC3 | TC-512 |
| US-503-AC4 | TC-515, TC-516 |
| US-503-AC5 | TC-517, TC-518 |
| US-504-AC1 | TC-519 |
| US-504-AC2 | TC-520 |
| US-504-AC3 | TC-521 |
| US-504-AC4 | TC-522, TC-523 |
| US-504-AC5 | TC-527 |
| US-505-AC1 | TC-524 |
| US-505-AC2 | TC-525 |
| US-505-AC3 | TC-526 |
| US-505-AC4 | TC-527, TC-528 |
| US-506-AC1 | TC-529 |
| US-506-AC2 | TC-529 |
| US-506-AC3 | TC-530 |
| US-506-AC4 | TC-531, TC-518 |

26 trên 26 AC có ít nhất một TC. Ca riêng cho vai bị chặn:

| AC | Vai bị chặn | TC |
|---|---|---|
| US-501-AC4 | Khách chưa đăng nhập | TC-504 |
| US-502-AC3 | Customer không phải chủ đơn | TC-508 |
| US-502-AC4 | Khách chưa đăng nhập | TC-504 |
| US-503-AC5 | Shipper | TC-517 |
| US-503-AC5 | Customer | TC-518 |
| US-504-AC5 | CSKH | TC-527 |
| US-505-AC4 | Shipper khác | TC-528 |
| US-506-AC4 | Customer | TC-518 |

### 3.2 Luật và chuyển trạng thái → TC

| Bảng | Luật hoặc chuyển | TC |
|---|---|---|
| KB-503 | R1 chưa đăng nhập | TC-504 |
| KB-503 | R2 không phải chủ đơn | TC-505 |
| KB-503 | R3 là chủ đơn | TC-502, TC-503 (KB-502) |
| KB-505 | R4 không phải chủ đơn | TC-508 |
| KB-505 | R5 sai trạng thái | TC-509 |
| KB-505 | R6 hợp lệ | TC-506 (KB-504), TC-530 |
| KB-505 | R1, R2, R3 | Không có ca, ghi làm khám phá ở B5 |
| KB-509 | R1 admin, cskh, thukho | TC-510 (admin), TC-531 (cskh, thukho vào WebAdmin) |
| KB-509 | R2 shipper | TC-517 |
| KB-509 | R3 customer | TC-518 |
| KB-515 | R1 vai khác | TC-527 |
| KB-515 | R2 shipper là người nhận | TC-524 (KB-513) |
| KB-515 | R3 shipper không phải người nhận | TC-528 |
| KB-515 | R4 admin | Không có ca, chờ NV-514 |
| Chuyển | pending –E1→ cancelled | TC-506 |
| Chuyển | pending –E2→ shipped | TC-512 |
| Chuyển | shipped –E3→ completed | TC-512 |
| Chuyển | pending –E4→ cancelled | TC-513 |
| Chuyển | shipped –E4→ cancelled | TC-514 |
| Chuyển | pending –E5→ shipped | TC-520 |
| Chuyển | shipped –E6→ completed | TC-524 |
| Không hợp lệ | shipped, completed, cancelled × E1 | TC-507, TC-509 |
| Không hợp lệ | E5 khi đã có shipper | TC-521 |
| Không hợp lệ | completed × E7 | TC-515 |
| Không hợp lệ | pending × E3 | TC-516 |
| Không hợp lệ | cancelled × E5 | TC-522 |
| Không hợp lệ | cancelled × E6 | TC-525 |
| Không hợp lệ | pending × E6 | TC-526 |
| Không hợp lệ | shipped × E6 khi không phải người nhận | TC-528 |

7 trên 7 chuyển hợp lệ làm được trên web có TC. 9 trên 9 nhóm ô không hợp lệ quan trọng của B5 mục 3.4 có TC.

### 3.3 PT → TC (mục "Ca tương ứng" sẽ điền vào PT khi J-PUSH)

| PT | Lớp hoặc giá trị | TC | Không có ca |
|---|---|---|---|
| PT-501 | V1 đơn của mình | TC-502, TC-503, TC-509 | |
| PT-501 | V2 nhân viên, shipper | TC-515, TC-521, TC-522 | |
| PT-501 | X1 đơn của người khác | TC-505, TC-508 | |
| PT-501 | X2 không có đơn (9999) | TC-523 | |
| PT-501 | X3 số 0 hoặc âm; X4 không phải số; biên 0, 6 | | Để khám phá |
| PT-502 | V1 `cancelled` | TC-508, TC-509, TC-530 | |
| PT-502 | X1 đến X5 | | Để khám phá (B4 đã bỏ ca R2 của KB-505) |
| PT-503 | V1 bước hợp lệ | TC-512, TC-513, TC-514 | |
| PT-503 | X5 bước lùi hoặc bỏ bước | TC-515, TC-516 | |
| PT-503 | X1 `paid`, X2 `abc`, X3 hoa thường, X4 rỗng | | Để khám phá |
| PT-504 | V1, V2 | TC-510 | |
| PT-504 | V3, V4 | TC-511 | |
| PT-504 | X1 không khớp, X2 email | | Để khám phá |
| PT-505 | V1 token đúng, vai được phép | phần lớn các ca | |
| PT-505 | X3 vai không được phép | TC-517, TC-518, TC-527 | |
| PT-505 | X1 thiếu header, X2 token sai | | Để khám phá (B4 đã bỏ ca 401) |
| PT-506 | Giá trị 2 | TC-529 | |
| PT-506 | Giá trị 1 (trên biên 0) | TC-530 | |
| PT-506 | Giá trị 0 (tại biên) | | Để khám phá |
| PT-507 | 1 đơn completed (330,000₫) | TC-529, TC-530 | |
| PT-507 | 0 và 2 đơn completed | | Để khám phá |
| PT-508 | L1, L3, L6 | TC-519 | |
| PT-508 | L2 | TC-526 | |
| PT-508 | L3 khi hoàn tất | TC-524 | |
| PT-508 | L4 shipper khác, L5 shipped chưa có shipper | | Để khám phá |

Quy tắc B6 số 1 đòi mỗi lớp không hợp lệ của PT có một ca riêng. Ngày 19/12/2026, Đăng chốt giữ 31 ca theo giới hạn của B4. 14 lớp và giá trị ở cột cuối ghi "Để khám phá"; khi J-PUSH, mục "Ca tương ứng" của PT ghi rõ như vậy.

## 4. Phân bố Loại ca


| Loại ca | Số ca |
|---|---|
| Luồng chính | 6 |
| Luồng thay thế | 3 |
| Ngoại lệ | 1 |
| Biên | 1 |
| Lớp tương đương không hợp lệ | 1 |
| Bảng quyết định | 8 |
| Chuyển trạng thái | 11 |

## 5. Tự kiểm

| Tiêu chí ("Xong khi" của B6 và QUY TẮC CHUNG) | Kết quả |
|---|---|
| Mỗi giá trị PT, mỗi luật và chuyển của KB có ít nhất 1 ca | Luật và chuyển: đạt (trừ R1 đến R3 của KB-505 và R4 của KB-515, đã ghi lý do). PT: 14 lớp và giá trị ghi "Để khám phá" theo quyết định giữ 31 ca |
| Có ca luồng chính, thay thế, ngoại lệ, phân quyền | Đạt |
| Phân quyền đủ vai được phép, không được phép, chưa đăng nhập | Đạt: TC-504, 508, 517, 518, 527, 528 |
| Mã TC theo dải C5, Summary bắt đầu bằng [TC-xxx] | Đạt, TC-501 đến TC-531 |
| Loại ca, Ưu tiên, Tự động hoá được đúng D6 | Đạt |
| Description đủ AC phủ, tiền điều kiện, dữ liệu, bước, kết quả mong đợi, hậu điều kiện | Đạt |
| URL đầy đủ, nhãn nút và ô nhập đúng giao diện | Đạt, đối chiếu `Login.jsx`, `OrderHistory.jsx`, `OrderDetail.jsx`, `Orders.jsx`, `ShipperPortal.jsx`, `Sidebar.jsx`, `Dashboard.jsx` |
| Kết quả mong đợi lấy từ YC và LN, ca Phỏng đoán có ghi NV | Đạt: TC-508, 515, 516, 522, 523, 525, 526 |
| Ca gọi API có lệnh Invoke-RestMethod, Tự động hoá được = Không | Đạt |
| Mọi AC có ít nhất 1 TC, AC phân quyền có ca riêng cho vai bị chặn | Đạt, 26/26 |
| Liên kết TC tới KB, YC, PT, Story | Đã ghi ở từng ca, chờ J-PUSH |
| Không có nội dung Mobile App, không ghi kết quả chạy | Đạt |
| TC của cụm có trên Jira | Chưa, chờ rà soát và J-PUSH |

Toàn nhóm cần ít nhất 60 TC. C5 đóng góp 31. Các cụm khác chưa có kịch bản trên Jira.

## 6. Nguồn đã đọc

- Snapshot Jira `HoSo_N07/jira/snapshot/latest/` lúc 21:25 ngày 19/12/2026: Story, Yêu cầu, Luật nghiệp vụ, Nghi vấn, Kịch bản, Phân tích đầu vào.
- `HoSo_N07/nhap/C5/B4_kich_ban.md`, `HoSo_N07/nhap/C5/B5_phan_tich.md` (đều DA_DAY_JIRA).
- Sổ tay mục B6, D3, D5, D6.
- `MobileApp/backend/supabase/seed_qa.sql:29-40, 155-181`.
- `MobileApp/backend/server.js:29-45`.
- `MobileApp/backend/src/routes/auth.js:12, 49-50`.
- `WebClient/src/pages/`:
  - `Login.jsx:66-108`
  - `OrderHistory.jsx:43-62, 110-148`
  - `OrderDetail.jsx:133-264`
  - `Profile.jsx:411-414`
- `WebAdmin/src/pages/`:
  - `Login.jsx:60-98`
  - `Orders.jsx:36-112, 154-213`
  - `ShipperPortal.jsx:58-72, 101-267`
  - `Dashboard.jsx:71-145`
- `WebAdmin/src/components/Sidebar.jsx:25-43`.
- Chưa đọc slide `Bai4,5_Moi_truong_kiem_thu_Test_case_TLU_Master.pdf`. Khuôn ca lấy theo sổ tay mục B6.

## 7. Câu hỏi cần chốt

1. **Lớp PT chưa có ca.** Đã chốt ngày 19/12/2026: giữ 31 ca, 14 lớp và giá trị ghi "Để khám phá".
2. **Mã lỗi khi API từ chối.** TC-515, 516, 522, 525, 526 chỉ ghi "bị từ chối" vì YC chưa nêu mã lỗi. Có cần chốt mã cụ thể (400 hay 409) trước B10 không?
3. **Bước dựng của TC-526.** Bước dựng cần đúng hành vi mà TC-515 coi là sai. Nếu sau này API chặn bước đó, ca phải dựng dữ liệu bằng SQL. Có nhờ người giữ seed thêm một đơn pending đã gắn shipper không?
4. **Slide khuôn ca.** Slide Bài 4,5 chưa đọc được trong lần này. Người rà soát đối chiếu giúp khuôn Description với slide.

## 8. Đã đẩy lên Jira

Ngày 19/12/2026, J-PUSH đã tạo 31 Ca kiểm thử dưới Epic OMNI-64, kèm 131 liên kết relates to tới KB, YC, Story và PT. Mục "Ca tương ứng" của PT-501 đến PT-508 (OMNI-324 đến OMNI-331) đã được điền theo bảng 3.3. Các lớp chưa có ca ghi "để khám phá". Mỗi TC trên Jira ghi đủ tiền điều kiện chung và hai lệnh PowerShell đã thay giá trị. Đọc lại trên Jira: 31 TC có đúng Parent, Assignee, Loại ca, Ưu tiên kiểm thử, Tự động hoá được; kiểm mẫu TC-508 có đủ 6 liên kết. Từng thao tác ghi ở `HoSo_N07/jira/nhat_ky.md`, ánh xạ ở `HoSo_N07/jira/id_map.json`.

| Mã | Key |
|---|---|
| TC-501 | OMNI-368 |
| TC-502 | OMNI-369 |
| TC-503 | OMNI-370 |
| TC-504 | OMNI-371 |
| TC-505 | OMNI-372 |
| TC-506 | OMNI-373 |
| TC-507 | OMNI-376 |
| TC-508 | OMNI-378 |
| TC-509 | OMNI-382 |
| TC-510 | OMNI-383 |
| TC-511 | OMNI-384 |
| TC-512 | OMNI-385 |
| TC-513 | OMNI-386 |
| TC-514 | OMNI-387 |
| TC-515 | OMNI-388 |
| TC-516 | OMNI-389 |
| TC-517 | OMNI-397 |
| TC-518 | OMNI-398 |
| TC-519 | OMNI-399 |
| TC-520 | OMNI-400 |
| TC-521 | OMNI-401 |
| TC-522 | OMNI-402 |
| TC-523 | OMNI-403 |
| TC-524 | OMNI-422 |
| TC-525 | OMNI-423 |
| TC-526 | OMNI-424 |
| TC-527 | OMNI-425 |
| TC-528 | OMNI-428 |
| TC-529 | OMNI-432 |
| TC-530 | OMNI-434 |
| TC-531 | OMNI-436 |

## Lịch sử sửa

- 19/12/2026: Loại ca của TC-511, TC-531 đổi sang "Luồng thay thế", TC-519 sang "Luồng chính", vì D6 và Jira không có giá trị "Lớp tương đương".
- 19/12/2026: Đăng chốt câu hỏi số 1, giữ 31 ca. Mục 3.3 đổi "Chưa có ca" thành "Để khám phá".
- 19/12/2026: J-PUSH tạo TC-501 đến TC-531, 131 liên kết, sửa 8 PT. Trạng thái về DA_DAY_JIRA.
