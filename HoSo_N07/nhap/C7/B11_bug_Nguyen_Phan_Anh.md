---
buoc: B11
cum: C7
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# B11 – Báo cáo lỗi – Cụm C7 (Nguyễn Phan Anh)

- **Nguồn đối chiếu:** Jira `OMNI` (`B10_phieu_L1_Nguyen_Phan_Anh.md`, `OMNI-771`–`800`), `HoSo_N07/jira/jira_config.md`.
- **Mức tin cậy YC:** Mọi YC bị vi phạm của C7 (`YC-702`, `YC-703`, `YC-705`) đều có mức tin cậy `Có tài liệu` / `Suy ra từ hành vi` (không có YC `Phỏng đoán`).
- **Priority:** Để trống theo quy định B11 mục 4 (chờ Test Lead Lê Quang Trường duyệt `NEW → CONFIRMED` và đặt `Priority`).

---

## 1. Danh sách Bug cụm C7 (3 Bug – gộp 4 ca Không đạt)

### [BUG-701] API POST /reviews – chấp nhận lưu đánh giá toàn khoảng trắng ("   ") trả HTTP 200 – khi gửi trực tiếp qua API
- **Work type:** Bug · **Assignee:** Phan Anh Nguyễn · **Priority:** *(trống)*
- **Trường:** `Severity` = `Thấp` *(chỉ xảy ra khi gọi trực tiếp API bỏ qua giao diện, gây lưu nhận xét trắng trong CSDL nhưng không làm hỏng trang sản phẩm)* · `Tần suất tái hiện` = `Luôn tái hiện` · `Environment` = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** `validation`, `c7`
- **Liên kết (`relates to`):** `TC-703` (`OMNI-582`), `YC-702` (`OMNI-220`), `L1-TC-703` (`OMNI-796`)
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-701.png`
- **Description:**
  - **Tiền điều kiện:** Token tài khoản `customer@gmail.com` / `123456`.
  - **Bước tái hiện:**
    1. Gửi `POST http://localhost:3000/reviews` với body `{"product_id":29,"order_id":3,"rating":5,"comment":"   "}`.
  - **Kết quả thực tế:** Backend chấp nhận và lưu đánh giá với `comment: "   "`, trả về `HTTP 200 {"message":"Review submitted","review":{"id":15,...}}`.
  - **Kết quả mong đợi và căn cứ:** Backend từ chối nhận xét toàn khoảng trắng với `HTTP 400` (`YC-702` – `Suy ra từ hành vi`, `LN-701`, `NV-701`).
  - **Ghi chú:** Quan sát tại `L1-TC-703` (`OMNI-796`, 20/12/2026 03:14).

### [BUG-702] API POST /reviews – không kiểm tra chủ đơn, vai customer và trạng thái completed (cho phép IDOR và đánh giá đơn chưa hoàn thành)
- **Work type:** Bug · **Assignee:** Phan Anh Nguyễn · **Priority:** *(trống)*
- **Trường:** `Severity` = `Nghiêm trọng` *(lỗ hổng bảo mật IDOR và thiếu kiểm soát phân quyền/trạng thái đơn cho phép người dùng bất kỳ hoặc nhân viên shipper gửi đánh giá giả mạo cho đơn hàng của người khác và đơn chưa hoàn thành)* · `Tần suất tái hiện` = `Luôn tái hiện` · `Environment` = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** `functional`, `c7`
- **Liên kết (`relates to`):** `TC-707` (`OMNI-586`), `TC-708` (`OMNI-587`), `YC-703` (`OMNI-221`), `L1-TC-707` (`OMNI-799`), `L1-TC-708` (`OMNI-791`)
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-702.png`, `HoSo_N07/bang_chung/BUG-702_idor.png`
- **Description:**
  - **Tiền điều kiện:** Token `customer@gmail.com` và `shipper@gmail.com`; đơn `#1` chưa hoàn thành; đơn `#5` thuộc `vip@gmail.com`; đơn `#3` thuộc `customer@gmail.com`.
  - **Bước tái hiện:**
    1. Dùng token `customer@gmail.com` gửi `POST /reviews` cho đơn `#1` (`{"product_id":28,"order_id":1,"rating":5,"comment":"TEST_H14"}`).
    2. Dùng token `customer@gmail.com` gửi `POST /reviews` cho đơn `#5` của `vip@gmail.com` (`{"product_id":26,"order_id":5,"rating":5,"comment":"TEST_IDOR2"}`).
    3. Dùng token `shipper@gmail.com` gửi `POST /reviews` cho đơn `#3` của `customer@gmail.com` (`{"product_id":26,"order_id":3,"rating":5,"comment":"TEST_SHIPPER2"}`).
  - **Kết quả thực tế:** Cả 3 request đều được Backend chấp nhận trả `HTTP 200 Review submitted` (lần lượt tạo review `id=12`, `id=18`, `id=19`).
  - **Kết quả mong đợi và căn cứ:** Bước 1 trả `HTTP 400` (đơn chưa hoàn thành); Bước 2 & 3 trả `HTTP 403` (chỉ chủ đơn thuộc vai `customer` mới được đánh giá) (`YC-703` – `Có tài liệu`, `LN-701`, `NV-702`, `NV-703`).
  - **Ghi chú:** Gộp 2 ca cùng nguyên nhân `L1-TC-707` (`OMNI-799`) và `L1-TC-708` (`OMNI-791`).

### [BUG-703] WebClient FloatingChat – badge số tin nhắn chưa đọc hiển thị sai (1 thay vì 2) – khi đóng hộp chat và nhận liên tiếp nhiều tin CSKH
- **Work type:** Bug · **Assignee:** Phan Anh Nguyễn · **Priority:** *(trống)*
- **Trường:** `Severity` = `Thấp` *(sai số đếm trên badge thông báo tin nhắn mới khi đóng khung chat, nhưng mở hộp chat vẫn xem đủ toàn bộ tin nhắn)* · `Tần suất tái hiện` = `Luôn tái hiện` · `Environment` = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** `ui`, `c7`
- **Liên kết (`relates to`):** `TC-711` (`OMNI-590`), `YC-705` (`OMNI-223`), `L1-TC-711` (`OMNI-788`)
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-703.png`
- **Description:**
  - **Tiền điều kiện:** Mở 2 tab: `customer@gmail.com` trên `http://localhost:5174/` (FloatingChat đang đóng) và `cskh@gmail.com` trên `http://localhost:5173/admin/chat`.
  - **Bước tái hiện:**
    1. Đóng khung FloatingChat phía `customer@gmail.com`.
    2. Từ `/admin/chat`, CSKH gửi liên tiếp 2 tin `"TEST_Tin 2"` và `"TEST_Tin 3"`.
    3. Chờ 6 giây và quan sát số badge trên nút FloatingChat nổi ở góc dưới phải.
  - **Kết quả thực tế:** Nút FloatingChat chỉ hiển thị badge số **`1`** thay vì **`2`** (khi bấm mở khung chat thì vẫn thấy đủ 2 tin mới và badge biến mất).
  - **Kết quả mong đợi và căn cứ:** Nút nổi hiển thị đúng badge số **`2`** tương ứng 2 tin chưa đọc (`YC-705` – `Có tài liệu`, `NV-704`).
  - **Ghi chú:** Quan sát tại `L1-TC-711` (`OMNI-788`, 20/12/2026 03:30).
