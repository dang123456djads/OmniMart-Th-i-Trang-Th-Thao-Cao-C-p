---
buoc: B11
cum: C4
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Hà Doãn Quân (tự duyệt, bỏ qua rà soát theo quyết định nhóm)
---

# B11 – Báo cáo lỗi cụm C4 (Hà Doãn Quân)

- **Nguồn:** Lần chạy L1 `Không đạt` cụm C4 trên Jira (`OMNI-726`, `OMNI-727`, `OMNI-728`, `OMNI-755`, `OMNI-756`, `OMNI-757`).
- **Đối chiếu Bug trùng trên Jira `OMNI`:** Chưa có Bug nào thuộc cụm C4 (`BUG-4xx` bắt đầu từ `BUG-401`).
- **Tóm tắt:** Tạo **1 Bug** (`BUG-401`, gộp `TC-416`, `TC-417`, `TC-418` cùng nguyên nhân `H-10`); đưa **3 ca** (`TC-412`, `TC-413`, `TC-414` vi phạm `YC-405` có `Mức tin cậy = Phỏng đoán`) vào mục **Cần xác nhận trước khi báo lỗi** theo đúng quy tắc B11 mục 1.

---

## 1. Danh sách Bug cần tạo trên Jira `OMNI`

### [BUG-401] WebAdmin & API tạo voucher – trả HTTP 500 Server error thay vì 400 có thông báo – khi % giảm 0/150 hoặc mã trùng VALID10
- **Work type:** `Bug`
- **Assignee:** `Hà Doãn Quân`
- **Severity:** `Cao` — Lỗi kiểm tra dữ liệu phía server làm API trả HTTP 500 chung chung `Server error`, quản trị viên không nhận được thông báo nghiệp vụ để sửa dữ liệu khi tạo khuyến mãi.
- **Tần suất tái hiện:** `Luôn tái hiện` (2/2 lần thử lặp cho cả 3 ca `TC-416`, `TC-417`, `TC-418`).
- **Priority:** *(để trống – Test Lead Lê Quang Trường đặt sau khi CONFIRMED)*
- **Labels:** `validation`, `c4`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Liên kết (`relates to`):**
  - `TC-416` (`OMNI-469`), `TC-417` (`OMNI-470`), `TC-418` (`OMNI-471`)
  - `YC-407` (`OMNI-97`)
  - `Lần chạy`: `OMNI-726`, `OMNI-727`, `OMNI-728`
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-401.png` (sao từ `TC-416-L1.png`), `HoSo_N07/bang_chung/TC-417-L1.png`, `HoSo_N07/bang_chung/TC-418-L1.png`
- **Description:**
  - **Tiền điều kiện:** Hệ thống chạy trên cổng 3000/5173, CSDL đã nạp `seed_qa.sql` (`DL-304`, `DL-403`, `DL-501`). Đăng nhập WebAdmin bằng tài khoản `dang@gmail.com` / `123456`.
  - **Bước tái hiện:**
    1. Mở `http://localhost:5173/admin/vouchers`, bấm `"Thêm mã mới"`.
    2. Nhập lần lượt một trong 3 bộ dữ liệu không hợp lệ: (a) `TEST_V0`, `% giảm = 0`, hạn `2027-12-31`; (b) `TEST_V150`, `% giảm = 150`, hạn `2027-12-31`; (c) `VALID10` (mã đã tồn tại), `% giảm = 10`, hạn `2027-12-31`.
    3. Bấm lưu và quan sát thông báo UI cùng mã HTTP từ `POST /admin/vouchers`.
  - **Kết quả thực tế:** Cả 3 trường hợp đều trả HTTP `500` với body `{"message":"Server error"}` và trình duyệt bật `alert("Server error")` thay vì thông báo lỗi nghiệp vụ.
  - **Kết quả mong đợi & căn cứ:** Backend phải trả HTTP `400` kèm thông báo rõ ràng (`"Phần trăm giảm phải từ 1 đến 100"` hoặc `"Mã voucher đã tồn tại"`), không trả HTTP `500` `Server error` (`YC-407` – `Có tài liệu`, `LN-403`).
  - **Ghi chú:** Nghi ngờ route `POST /admin/vouchers` ở `MobileApp/backend/src/routes/admin.js:698` che khuất route có validate ở `vouchers.js:46` (`NV-404` / `H-10`).

---

## 2. Cần xác nhận trước khi báo lỗi (YC có `Mức tin cậy = Phỏng đoán`)

Theo quy tắc B11 mục 1, không tạo Bug cho các ca chỉ vi phạm `YC` có `Mức tin cậy = Phỏng đoán`:

- **Các ca liên quan:** `TC-412` (`OMNI-465`, Lần chạy `OMNI-755`), `TC-413` (`OMNI-466`, Lần chạy `OMNI-756`), `TC-414` (`OMNI-467`, Lần chạy `OMNI-757`).
- **Yêu cầu liên quan:** `YC-405` (`OMNI-95` – `Mức tin cậy = Phỏng đoán`).
- **Quan sát thực tế (tái hiện 2/2 lần):**
  - `POST /vouchers/apply` với `{"code":"VALID10","subtotal":-100000}` trả HTTP `200` kèm `discount_amount` âm.
  - `POST /vouchers/apply` với `{"code":"VALID10","subtotal":"abc"}` trả HTTP `200` kèm `discount_amount: null`.
  - `POST /vouchers/apply` với `{"code":12345,"subtotal":300000}` trả HTTP `500` `{"message":"Server error"}`.
- **Câu hỏi cần xác nhận & đề xuất NV mới (`NV-406`):** Nhóm/PO có yêu cầu `POST /vouchers/apply` bắt buộc kiểm tra kiểu dữ liệu (`code` là chuỗi, `subtotal` là số dương) và trả HTTP `400` khi đầu vào bất hợp lệ không? Nếu xác nhận và nâng `YC-405` lên `Có tài liệu`, sẽ lập Bug gộp cho 3 ca này.
