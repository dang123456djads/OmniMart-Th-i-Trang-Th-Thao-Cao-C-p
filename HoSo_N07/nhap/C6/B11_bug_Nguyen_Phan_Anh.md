---
buoc: B11
cum: C6
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# B11 – Báo cáo lỗi – Cụm C6 (Nguyễn Phan Anh)

- **Nguồn đối chiếu:** Jira `OMNI` (10 ca Không đạt từ `B10_phieu_L1_Nguyen_Phan_Anh.md`, `OMNI-771`–`800`), `HoSo_N07/jira/jira_config.md`, `HoSo_N07/nhap/CHUNG/B7_hop_trang.md` mục 6.
- **Mức tin cậy YC:** Mọi YC bị vi phạm của C6 (`YC-601`, `YC-602`, `YC-605`, `YC-607`) đều có mức tin cậy `Có tài liệu` / `Suy ra từ hành vi` (không có YC `Phỏng đoán`).
- **Priority:** Để trống theo quy định B11 mục 4 (chờ Test Lead Lê Quang Trường duyệt `NEW → CONFIRMED` và đặt `Priority`).

---

## 1. Danh sách Bug cụm C6 (4 Bug – gộp 6 ca Không đạt)

### [BUG-601] API POST /user/upgrade-vip – ghi đè hạn VIP về hiện tại + 30 ngày thay vì cộng dồn – khi tài khoản VIP còn hạn gia hạn tiếp
- **Work type:** Bug · **Assignee:** Phan Anh Nguyễn · **Priority:** *(trống)*
- **Trường:** `Severity` = `Trung bình` *(gây mất số ngày VIP còn lại khi khách đang là VIP gia hạn tiếp, ảnh hưởng quyền lợi khách hàng nhưng không làm sập luồng nâng cấp mới)* · `Tần suất tái hiện` = `Luôn tái hiện` · `Environment` = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** `functional`, `c6`
- **Liên kết (`relates to`):** `TC-602` (`OMNI-566`), `YC-601` (`OMNI-198`), `L1-TC-602` (`OMNI-794`)
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-601.png`
- **Description:**
  - **Tiền điều kiện:** Tài khoản `vip@gmail.com` / `123456` đang ở trạng thái VIP còn hạn (`vip_expire_at = 2027-01-18T19:43:32.799+00:00`).
  - **Bước tái hiện:**
    1. Lấy JWT token của `vip@gmail.com` và gọi `GET /user/profile` ghi lại `vip_expire_at` cũ.
    2. Gọi `POST /user/upgrade-vip` với body `{"plan":"Gói 1 tháng"}`.
    3. Kiểm tra lại `vip_expire_at` trong `GET /user/profile`.
  - **Kết quả thực tế:** API trả `HTTP 200` nhưng `vip_expire_at` bị ghi đè thành `2027-01-18T20:14:14.442+00:00` (hiện tại + 30 ngày), làm mất toàn bộ ~30 ngày VIP còn lại.
  - **Kết quả mong đợi và căn cứ:** Thời hạn VIP được cộng dồn thêm 30 ngày từ hạn cũ (`~17/02/2027`) (`YC-601` – `Có tài liệu`, `LN-601`, `NV-601`).
  - **Ghi chú:** Quan sát tại `L1-TC-602` (`OMNI-794`, 20/12/2026 03:14).

### [BUG-602] API POST /user/upgrade-vip – không chặn vai shipper (HTTP 200) và lộ trường password hash trong phản hồi – khi nâng cấp VIP
- **Work type:** Bug · **Assignee:** Phan Anh Nguyễn · **Priority:** *(trống)*
- **Trường:** `Severity` = `Nghiêm trọng` *(lỗ hổng bảo mật trả trực tiếp trường `password` hash bcrypt của người dùng trong JSON phản hồi API và không chặn vai nhân viên `shipper` nâng cấp VIP)* · `Tần suất tái hiện` = `Luôn tái hiện` · `Environment` = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** `functional`, `c6`
- **Liên kết (`relates to`):** `TC-603` (`OMNI-567`), `YC-602` (`OMNI-199`), `L1-TC-603` (`OMNI-795`)
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-602.png`
- **Description:**
  - **Tiền điều kiện:** Tài khoản `shipper@gmail.com` / `123456` và `customer@gmail.com` / `123456`.
  - **Bước tái hiện:**
    1. Lấy JWT token `shipper@gmail.com`, gọi `POST http://localhost:3000/user/upgrade-vip`.
    2. Lấy JWT token `customer@gmail.com`, gọi `POST http://localhost:3000/user/upgrade-vip` và kiểm tra các khoá trong `response.user`.
  - **Kết quả thực tế:** (1) Vai `shipper` được nâng cấp VIP thành công (`HTTP 200`) thay vì bị từ chối `HTTP 403`; (2) Đối tượng `response.user` chứa trực tiếp trường `password` (chuỗi hash bcrypt).
  - **Kết quả mong đợi và căn cứ:** Vai `shipper` bị từ chối `HTTP 403`; phản hồi của `customer` không được chứa trường `password` (`YC-602` – `Suy ra từ hành vi`).
  - **Ghi chú:** Quan sát tại `L1-TC-603` (`OMNI-795`, 20/12/2026 03:14).

### [BUG-603] WebClient VIP – vẫn mở đặc quyền trên /profile, /special-offers, /product và lệch giá 100.000₫ trên /checkout – khi VIP đã hết hạn
- **Work type:** Bug · **Assignee:** Phan Anh Nguyễn · **Priority:** *(trống)*
- **Trường:** `Severity` = `Cao` *(tài khoản VIP hết hạn vẫn truy cập được khu ưu đãi VIP và nhìn thấy giá giảm 500.000₫ trên `/checkout`, nhưng đơn hàng thực tế bị server tính 600.000₫ gây lệch tiền thanh toán)* · `Tần suất tái hiện` = `Luôn tái hiện` · `Environment` = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** `functional`, `c6`
- **Liên kết (`relates to`):** `TC-607` (`OMNI-571`), `TC-608` (`OMNI-572`), `YC-605` (`OMNI-202`), `YC-607` (`OMNI-204`), `L1-TC-607` (`OMNI-776`), `L1-TC-608` (`OMNI-779`)
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-603.png`, `HoSo_N07/bang_chung/BUG-603_checkout.png`
- **Description:**
  - **Tiền điều kiện:** Tài khoản `vipexpired@gmail.com` / `123456` có `vip_expire_at = 18/12/2026` (đã quá hạn so với `20/12/2026`).
  - **Bước tái hiện:**
    1. Đăng nhập `vipexpired@gmail.com` trên WebClient (`http://localhost:5174/login`).
    2. Mở `/profile` tab VIP, `/special-offers`, và `/product/26` (`[QA] Biên VIP 500.000`, gốc `600.000₫`).
    3. Thêm `/product/26` vào giỏ → mở `/checkout`, ghi nhận tổng tiền → bấm Đặt hàng COD và kiểm tra tổng tiền trên `/orders`.
  - **Kết quả thực tế:** `/profile` vẫn hiển thị `"Thành viên VIP"`, `/special-offers` vẫn mở khoá, `/product/26` vẫn hiện `"GIÁ VIP CỦA BẠN: 500.000₫"`; `/checkout` hiển thị giảm VIP `-100.000₫` (tổng `500.000₫`), trong khi đơn `#20` trên `/orders` lưu `600.000₫` (lệch `100.000₫`).
  - **Kết quả mong đợi và căn cứ:** Tài khoản VIP hết hạn phải mất toàn bộ đặc quyền VIP trên giao diện và hiển thị thống nhất giá gốc `600.000₫` giữa `/checkout` và `/orders` (`YC-605`, `YC-607` – `Có tài liệu`, `LN-602`).
  - **Ghi chú:** Gộp 2 ca cùng nguyên nhân `L1-TC-607` (`OMNI-776`) và `L1-TC-608` (`OMNI-779`); liên quan tới `BUG-303` (`OMNI-764`) ở cụm C3.

### [BUG-604] WebClient /checkout – tính sai tổng tiền VIP (lệch 20.000₫–45.000₫ so với đơn server lưu) – khi mua SP không có vip_price hoặc biến thể giá khác
- **Work type:** Bug · **Assignee:** Phan Anh Nguyễn · **Priority:** *(trống)*
- **Trường:** `Severity` = `Cao` *(gây sai lệch tiền thanh toán trực tiếp giữa màn hình `/checkout` khách xác nhận và tổng tiền đơn hàng thực tế lưu trên máy chủ)* · `Tần suất tái hiện` = `Luôn tái hiện` · `Environment` = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** `functional`, `c6`
- **Liên kết (`relates to`):** `TC-613` (`OMNI-577`), `TC-614` (`OMNI-578`), `YC-607` (`OMNI-204`), `L1-TC-613` (`OMNI-784`), `L1-TC-614` (`OMNI-785`)
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-604.png`, `HoSo_N07/bang_chung/BUG-604_variant.png`
- **Description:**
  - **Tiền điều kiện:** Đăng nhập `vip@gmail.com` / `123456` trên `http://localhost:5174`.
  - **Bước tái hiện:**
    1. Thêm `/product/29` (`[QA] Không có giá VIP`, `200.000₫`, `vip_price = null`) vào giỏ → mở `/checkout` ghi nhận tổng → Đặt hàng COD và đối chiếu `/orders`.
    2. Mở `/product/28` (`[QA] Tồn kho & biến thể`), chọn Size `XL` (`350.000₫`) thêm vào giỏ → mở `/checkout` ghi nhận tổng → Đặt hàng COD và đối chiếu `/orders`.
  - **Kết quả thực tế:** (1) Với `/product/29`: `/checkout` tự giảm 10% (`-20.000₫`) hiện tổng `210.000₫`, nhưng đơn `#25` trên `/orders` lưu `230.000₫` (lệch `20.000₫`). (2) Với `/product/28` Size `XL`: `/checkout` lấy sai `vip_price` gốc `270.000₫` hiện tổng `300.000₫`, nhưng đơn `#26` trên `/orders` lưu `345.000₫` (lệch `45.000₫`).
  - **Kết quả mong đợi và căn cứ:** Tổng tiền hiển thị trên `/checkout` phải khớp chính xác với `total_price` lưu trên server (`YC-607` – `Có tài liệu`, `LN-603`).
  - **Ghi chú:** Gộp 2 ca cùng nguyên nhân `L1-TC-613` (`OMNI-784`) và `L1-TC-614` (`OMNI-785`).

---

## 2. Đối chiếu mục "Đề xuất báo lỗi" từ B7 hộp trắng (`B7_hop_trang.md` mục 6)
- `WB-F02-14` (`YC-309` / C3): Đã được báo lỗi tại `BUG-304` (`OMNI-765`).
- `WB-F03-08`, `WB-F03-09`, `WB-F04-09`, `WB-F04-10`, `WB-F04-11` (`YC-512`, `YC-514` / C5): Đã được báo lỗi tại `BUG-502` (`OMNI-714`), `BUG-503` (`OMNI-715`), `BUG-504` (`OMNI-716`).
- `WB-F01-13..15` (`YC-405` / C4) và `WB-F02-15` (`YC-312` / C3): Thuộc cụm C4 (Hà Doãn Quân) và C3 (Trương Nguyễn Chí Nguyên), đã ghi nhận chuyển cụm tương ứng (không mở trùng sang cụm C6).
