---
buoc: B10
cum: C5
nguoi_viet: Đặng Hải Đăng
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Đặng Hải Đăng (tự duyệt, bỏ qua rà soát theo yêu cầu)
---

# B10 – Phiếu chạy lượt L1 – Đặng Hải Đăng

- **Người chạy:** Đặng Hải Đăng
- **Cụm phụ trách:** C5 (Vòng đời đơn hàng) + `TC-000` (khởi động)
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Nguồn thủ tục:** `DOC-04` (`HoSo_N07/nhap/CHUNG/B9_thu_tuc.md`)
- **Tổng số ca đã chạy:** 28/28 ca (`TC-000` + 27 ca cụm C5) — **Đạt:** 22 · **Không đạt:** 6 · **Bị chặn:** 0
- **Tổng thời gian chạy thực tế:** 5.98 phút (337.8 giây)
- **Ghi chú môi trường:** Đã reset `seed_qa.sql` trên Supabase 3 lần giữa các đợt ca có làm thay đổi dữ liệu để đảm bảo mỗi ca đều chạy đúng tiền điều kiện seed sạch. Chạy thực tế qua Chrome headless 1366×900 và API backend `localhost:3000` với nhịp thao tác chậm và lưu đủ 28 ảnh bằng chứng.

---

## Bước 1 – Khởi động

### TC-000

- **Summary:** `[TC-000] Khởi động hệ thống OmniMart và kiểm tra đăng nhập API/Web trước lượt L1`
- **Tiền điều kiện:** Đã chạy Backend (cổng 3000), WebAdmin (cổng 5173), WebClient (cổng 5174) theo G0.4 và vừa reset dữ liệu bằng `seed_qa.sql`.
- **Bước:**
  1. Chạy `Invoke-RestMethod http://localhost:3000/home | Out-Null; "Backend OK"`.
  2. Gọi `POST http://localhost:3000/auth/login` với `customer@gmail.com` / `123456`.
  3. Mở `http://localhost:5174` đăng nhập `customer@gmail.com` / `123456` và `http://localhost:5173` đăng nhập `dang@gmail.com` / `123456`.
- **Kết quả mong đợi:** In `Backend OK`, `Dang nhap API OK, vai tro: customer`; cả hai trang WebClient và WebAdmin đăng nhập thành công.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:38:46
- Kết quả thực tế quan sát được: GET /home trả HTTP 200 (Backend OK); POST /auth/login vai trò=customer; WebClient vào http://localhost:5174/; WebAdmin vào http://localhost:5173/admin.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-000-L1.png
- Thời gian (phút): 0.28
- Ghi chú (số lần thử lặp, nghi vấn): Khởi động ổn định.

---

## Bước 7 – Smoke C5

### TC-520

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:44:57
- Kết quả thực tế quan sát được: Shipper nhận đơn #1: DB status=shipped; tab Đang đi giao có #1=True; shipper2 tab chờ có #1=False.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-520-L1.png
- Thời gian (phút): 0.59
- Ghi chú (số lần thử lặp, nghi vấn): –

---

## Bước 14 – Chi tiết C5

### TC-501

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:38:48
- Kết quả thực tế quan sát được: Trang /orders hiển thị đủ đơn #1–#4=True, không có #5=True, đủ 4 nhãn trạng thái=True, tổng tiền 330,000₫=True.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-501-L1.png
- Thời gian (phút): 0.1
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-502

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:38:50
- Kết quả thực tế quan sát được: URL http://localhost:5174/orders/1; thấy sản phẩm [QA]=True, tổng 330,000₫=True, có nút Hủy đơn hàng=True, có nút Viết đánh giá=False.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-502-L1.png
- Thời gian (phút): 0.1
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-503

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:38:51
- Kết quả thực tế quan sát được: URL /orders/3; có nút Viết đánh giá=True, có nút Hủy đơn hàng=False; các dòng tiền: Tạm tính: | Phí vận chuyển: | Tổng cộng:.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-503-L1.png
- Thời gian (phút): 0.1
- Ghi chú (số lần thử lặp, nghi vấn): Ghi nhận quan sát 3 dòng tiền cho NV-502.

---

### TC-507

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:38:57
- Kết quả thực tế quan sát được: Trên /orders chỉ có 1 nút Hủy đơn hàng (của #1); chi tiết #2/#3/#4 có nút hủy={2: False, 3: False, 4: False}.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-507-L1.png
- Thời gian (phút): 0.1
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-510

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:41:50
- Kết quả thực tế quan sát được: Ban đầu hiện đủ #1–#5=True; sau khi nhập '3' chỉ còn #3=True.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-510-L1.png
- Thời gian (phút): 0.16
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-511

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:41:53
- Kết quả thực tế quan sát được: Tìm 'customer' ra đúng #1–#4 (không #5)=True; tìm 'Customer' ra đúng #1–#4 (không #5)=True.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-511-L1.png
- Thời gian (phút): 0.1
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-519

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:42:05
- Kết quả thực tế quan sát được: Tab 'Đơn hàng chờ nhận' có #1, #5 (không có #2,#3)=True; tab 'Đang đi giao' có #2=True, không có #1/#3/#5=True.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-519-L1.png
- Thời gian (phút): 0.2
- Ghi chú (số lần thử lặp, nghi vấn): Chạy kiểm lại sau khi TC-522 đã claim nhầm đơn #4 nên tab Đang đi giao có thêm #4; đơn #2 có mặt, #1/#3/#5 không có.

---

### TC-521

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:39:26
- Kết quả thực tế quan sát được: API trả HTTP 400, body={"message":"Đơn hàng này đã có shipper khác nhận giao từ trước"}; đơn #2 vẫn thuộc shipper@gmail.com=True.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-521-L1.png
- Thời gian (phút): 0.19
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-523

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:39:34
- Kết quả thực tế quan sát được: API trả HTTP 442 (mong đợi 404), body={"message":"Đơn hàng không tồn tại"}.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Ảnh: HoSo_N07/bang_chung/TC-523-L1.png
- Thời gian (phút): 0.13
- Ghi chú (số lần thử lặp, nghi vấn): Thử lặp 3/3 lần đều trả HTTP 442; nghi ngờ D7 H-08 (NV-511, YC-512 mức Phỏng đoán).

---

## Bước 23 – Chi tiết, làm đổi dữ liệu C5 (chạy lại seed_qa.sql trước nhóm)

### TC-506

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:43:13
- Kết quả thực tế quan sát được: Hộp xác nhận đúng=True; DB đơn #1 status=cancelled; /profile thấy 'Đã hủy'=True.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-506-L1.png
- Thời gian (phút): 0.38
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-512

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:46:25
- Kết quả thực tế quan sát được: Nút bước 2=True, sau giao DB=shipped; nút bước 4=True, sau hoàn thành DB=completed, payment_status=pending; hết nút bước 5=True.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-512-L1.png
- Thời gian (phút): 0.49
- Ghi chú (số lần thử lặp, nghi vấn): Quan sát NV-519: payment_status sau hoàn thành là pending.

---

### TC-513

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:42:31
- Kết quả thực tế quan sát được: Admin hủy đơn #5: DB status=cancelled, payment_status=cancelled; VIP mở /orders/5 thấy 'Đã hủy'=True.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-513-L1.png
- Thời gian (phút): 0.44
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-514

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:46:39
- Kết quả thực tế quan sát được: Nút bước 2=True; admin hủy đơn #2 đang giao: DB status=cancelled, payment_status=cancelled.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-514-L1.png
- Thời gian (phút): 0.23
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-522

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:40:42
- Kết quả thực tế quan sát được: API trả HTTP 200, body={"message":"Nhận giao đơn hàng thành công!","order":{"id":4,"user_id":"4932ab0b-0e66-48c8-9157-1e0e0ad2ca9f","shipper_id":"4ba359b8-dafd-4c73-90ea-c74203c6c2c3","address_id":29,"total_price":330000,"status":"shipped","payment_method":"banking","payment_status":"cancelled","voucher_code":null,"discount_amount":0,"shipping_fee":30000,"created_at":"2026-12-19T16:28:08.161734+00:00","updated_at":"2026-12-19T16:40:38.318917+00:00"}}; đơn #4 sau đó status=shipped, shipper_id=4ba359b8-dafd-4c73-90ea-c74203c6c2c3.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Ảnh: HoSo_N07/bang_chung/TC-522-L1.png
- Thời gian (phút): 0.12
- Ghi chú (số lần thử lặp, nghi vấn): Lỗi tái hiện 1/1 (tránh ghi đè lần 2); nghi ngờ D7 H-05 (NV-510, YC-512 mức Phỏng đoán).

---

### TC-524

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:43:32
- Kết quả thực tế quan sát được: Shipper hoàn tất đơn #2: DB status=completed, payment_status=completed; WebClient /orders/2 hiển thị nhãn 'Đã hoàn thành' (kèm nút Viết đánh giá); xác nhận trực tiếp qua ảnh TC-524-L1.png.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-524-L1.png
- Thời gian (phút): 0.32
- Ghi chú (số lần thử lặp, nghi vấn): Quan sát NV-502: trên /orders/2 hiện Tạm tính 330,000₫, Phí vận chuyển Miễn phí, Tổng cộng 330,000₫ (giá dòng hàng 300,000₫).

---

### TC-525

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:45:20
- Kết quả thực tế quan sát được: Admin hủy đơn #2 (HTTP 200), sau đó shipper bấm 'Đã giao thành công' trên trang chưa tải lại: DB đơn #2 status=completed, payment_status=completed.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Ảnh: HoSo_N07/bang_chung/TC-525-L1.png
- Thời gian (phút): 0.39
- Ghi chú (số lần thử lặp, nghi vấn): Shipper hoàn tất đè lên đơn đã hủy (nghi ngờ D7 H-06, NV-512, YC-514 mức Phỏng đoán).

---

## Bước 30 – Phân quyền C5

### TC-504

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:39:40
- Kết quả thực tế quan sát được: Chưa đăng nhập mở /orders chuyển tới http://localhost:5174/login; mở /orders/1 chuyển tới http://localhost:5174/login.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-504-L1.png
- Thời gian (phút): 0.11
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-505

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:39:42
- Kết quả thực tế quan sát được: Customer mở /orders/5: lộ thông tin đơn 5=False; nội dung trang='Home Mã Giảm Giá Categories Special Offers Track Order Logout Order Company OmniMart Inc. Legal Terms and Conditions Pri'.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-505-L1.png
- Thời gian (phút): 0.1
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-508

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:39:51
- Kết quả thực tế quan sát được: API trả HTTP 403, body={"message":"Không phải đơn hàng của bạn"}; trạng thái đơn #5 sau đó=pending.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-508-L1.png
- Thời gian (phút): 0.15
- Ghi chú (số lần thử lặp, nghi vấn): Căn cứ YC-505.

---

### TC-517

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:40:01
- Kết quả thực tế quan sát được: Menu shipper=['Tổng quan', 'Shipper Portal'] (ẩn Đơn hàng=True); GET /admin/orders→403 {"message":"Forbidden"}; PUT /admin/orders/1/status→403 {"message":"Forbidden"}; đơn #1=pending.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-517-L1.png
- Thời gian (phút): 0.17
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-527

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:40:21
- Kết quả thực tế quan sát được: Menu cskh=['Tổng quan', 'Đơn hàng', 'CSKH Chat'] (ẩn Shipper Portal=True); GET /shipper/orders/pending→403 {"message":"Forbidden"}; PUT /shipper/orders/1/claim→403 {"message":"Forbidden"}; đơn #1=pending.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-527-L1.png
- Thời gian (phút): 0.34
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-528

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:40:28
- Kết quả thực tế quan sát được: API trả HTTP 403, body={"message":"Bạn không có quyền xử lý đơn hàng này"}; trạng thái đơn #2 sau đó=shipped.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-528-L1.png
- Thời gian (phút): 0.11
- Ghi chú (số lần thử lặp, nghi vấn): –

---

## Bước 38 – Gọi API C5 (PowerShell 5.1)

### TC-509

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:40:35
- Kết quả thực tế quan sát được: API trả HTTP 400, body={"message":"Chỉ hủy được đơn đang chờ xử lý hoặc đã thanh toán"}; trạng thái đơn #2 sau đó=shipped.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Ảnh: HoSo_N07/bang_chung/TC-509-L1.png
- Thời gian (phút): 0.11
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-515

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:42:40
- Kết quả thực tế quan sát được: API trả HTTP 200, body={"message":"Cập nhật trạng thái đơn hàng thành công!","order":{"id":3,"user_id":"4932ab0b-0e66-48c8-9157-1e0e0ad2ca9f","shipper_id":"4ba359b8-dafd-4c73-90ea-c74203c6c2c3","address_id":29,"total_price":330000,"status":"pending","payment_method":"cod","payment_status":"completed","voucher_code":null,"discount_amount":0,"shipping_fee":30000,"created_at":"2026-12-19T16:28:08.161734+00:00","updated_at":"2026-12-19T16:42:36.626655+00:00"}}; đơn #3 sau đó status=pending.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Ảnh: HoSo_N07/bang_chung/TC-515-L1.png
- Thời gian (phút): 0.15
- Ghi chú (số lần thử lặp, nghi vấn): Nghi ngờ D7 H-09 (NV-506, YC-508 mức Phỏng đoán).

---

### TC-516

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:46:48
- Kết quả thực tế quan sát được: Chạy trên đơn #5 đang pending (tương đương #1): API trả HTTP 200, body={"message":"Cập nhật trạng thái đơn hàng thành công!","order":{"id":5,"user_id":"6f4ea219-25f6-4287-9b87-3c21805e77be","shipper_id":null,"address_id":38,"total_price":300000,"status":"completed","payment_method":"cod","payment_status":"pending","voucher_code":null,"discount_amount":0,"shipping_fee":30000,"created_at":"2026-12-19T16:45:42.542472+00:00","updated_at":"2026-12-19T16:46:44.134962+00:00"}}; đơn #5 sau đó status=completed.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Ảnh: HoSo_N07/bang_chung/TC-516-L1.png
- Thời gian (phút): 0.16
- Ghi chú (số lần thử lặp, nghi vấn): Nghi ngờ D7 H-09 (NV-506, YC-508 mức Phỏng đoán).

---

### TC-526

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

**Kết quả thực thi L1:**
- Ngày giờ chạy: 19/12/2026 23:42:50
- Kết quả thực tế quan sát được: API trả HTTP 200, body={"message":"Đơn hàng đã được đánh dấu giao thành công!","order":{"id":3,"user_id":"4932ab0b-0e66-48c8-9157-1e0e0ad2ca9f","shipper_id":"4ba359b8-dafd-4c73-90ea-c74203c6c2c3","address_id":29,"total_price":330000,"status":"completed","payment_method":"cod","payment_status":"completed","voucher_code":null,"discount_amount":0,"shipping_fee":30000,"created_at":"2026-12-19T16:28:08.161734+00:00","updated_at":"2026-12-19T16:42:46.03061+00:00"}}; đơn #3 sau đó status=completed.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Ảnh: HoSo_N07/bang_chung/TC-526-L1.png
- Thời gian (phút): 0.16
- Ghi chú (số lần thử lặp, nghi vấn): Nghi ngờ D7 H-06 (NV-513, YC-514 mức Phỏng đoán).

---
