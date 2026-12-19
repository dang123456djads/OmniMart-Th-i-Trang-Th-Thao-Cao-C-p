---
buoc: B11
cum: C3
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Hà Doãn Quân (tự duyệt, bỏ qua rà soát theo quyết định nhóm)
---

# B11 – Báo cáo lỗi cụm C3 (Hà Doãn Quân – chạy chéo RR-03)

- **Nguồn:** Lần chạy L1 `Không đạt` cụm C3 trên Jira (`OMNI-735`, `OMNI-737`, `OMNI-738`, `OMNI-749`, `OMNI-750`, `OMNI-753`).
- **Đối chiếu Bug trùng trên Jira `OMNI`:** Đã có `BUG-301` (`OMNI-719`, rò rỉ giỏ hàng `localStorage`) và `BUG-302` (`OMNI-720`, địa chỉ khoảng trắng/SĐT sai). Không trùng với 6 ca Không đạt dưới đây (`BUG-3xx` mới đánh tiếp từ `BUG-303`..`BUG-306`).
- **Tóm tắt:** Tạo **4 Bug** (`BUG-303`, `BUG-304`, `BUG-305`, `BUG-306`); đưa **1 ca** (`TC-323` vi phạm `YC-312` có `Mức tin cậy = Phỏng đoán`) vào mục **Cần xác nhận trước khi báo lỗi** theo đúng quy tắc B11 mục 1.

---

## 1. Danh sách 4 Bug cần tạo trên Jira `OMNI`

### [BUG-303] WebClient /checkout & API đặt hàng – vẫn áp dụng giá VIP 500.000₫ thay vì giá gốc 600.000₫ – khi tài khoản VIP đã hết hạn
- **Work type:** `Bug`
- **Assignee:** `Hà Doãn Quân`
- **Severity:** `Cao` — Gây thất thoát doanh thu trực tiếp do tài khoản VIP đã hết hạn vẫn được hưởng chiết khấu VIP ở cả giao diện thanh toán lẫn đơn lưu server.
- **Tần suất tái hiện:** `Luôn tái hiện` (2/2 lần).
- **Priority:** *(để trống – Test Lead đặt sau khi CONFIRMED)*
- **Labels:** `functional`, `c3`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Liên kết (`relates to`):** `TC-317` (`OMNI-490`), `YC-308` (`OMNI-165`), Lần chạy `OMNI-735`
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-303.png` (sao từ `TC-317-L1.png`)
- **Description:**
  - **Tiền điều kiện:** Đã nạp `seed_qa.sql` (`DL-301`, `DL-302`, `DL-303`). Đăng nhập `vipexpired@gmail.com` / `123456` (có `membership_type='vip'` nhưng `vip_expire_at` đã quá hạn 1 ngày).
  - **Bước tái hiện:**
    1. Thêm 1× `[QA] Biên VIP 500.000` (giá gốc `600,000₫`, giá VIP `500,000₫`) vào giỏ hàng tại `http://localhost:5174`.
    2. Mở `/cart` → bấm `"Thanh toán ngay"` để vào `/checkout`, quan sát tổng thanh toán.
    3. Bấm `"Xác nhận Đặt hàng"` (COD) và kiểm tra tổng tiền đơn vừa tạo trên `/orders`.
  - **Kết quả thực tế:** Cả `/checkout` lẫn đơn lưu trên server đều tính `500,000₫` (áp giảm giá VIP `-100,000₫`) dù gói VIP đã hết hạn.
  - **Kết quả mong đợi & căn cứ:** Khi VIP đã hết hạn, cả `/checkout` và đơn lưu server phải tính giá gốc `600,000₫`, không áp giảm VIP (`YC-308` – `Có tài liệu`, `NV-304`).
  - **Ghi chú:** Nghi ngờ `WebClient/src/pages/Checkout.jsx` và `MobileApp/backend/src/routes/checkout.js` chỉ kiểm tra `membership_type === 'vip'` mà không so sánh `vip_expire_at` với thời điểm hiện tại.

---

### [BUG-304] API POST /checkout – chấp nhận shipping_fee, discount_amount giả mạo (lưu đơn 0₫) và mã voucher EXPIRED – khi gửi request trực tiếp
- **Work type:** `Bug`
- **Assignee:** `Hà Doãn Quân`
- **Severity:** `Nghiêm trọng` — Lỗ hổng bảo mật nghiệp vụ thanh toán cho phép người dùng gọi API trực tiếp để đặt đơn hàng giá trị `0₫` hoặc áp dụng mã giảm giá đã hết hạn.
- **Tần suất tái hiện:** `Luôn tái hiện` (2/2 ca `TC-318`, `TC-319`).
- **Priority:** *(để trống – Test Lead đặt sau khi CONFIRMED)*
- **Labels:** `functional`, `c3`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Liên kết (`relates to`):** `TC-318` (`OMNI-491`), `TC-319` (`OMNI-492`), `YC-309` (`OMNI-166`), Lần chạy `OMNI-749`, `OMNI-750`
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-304.png` (sao từ `TC-318-L1.png`), `HoSo_N07/bang_chung/TC-319-L1.png`
- **Description:**
  - **Tiền điều kiện:** Backend chạy tại `http://localhost:3000`, đã nạp `seed_qa.sql` (`DL-301`, `DL-304`, `DL-306`). Lấy JWT token của `customer@gmail.com` / `123456`.
  - **Bước tái hiện:**
    1. Gửi `POST /checkout` với sản phẩm `[QA] Biên ship 499.999`, `shipping_fee=0`, `discount_amount=499999`, `voucher_code=null`.
    2. Gửi `POST /checkout` với sản phẩm `[QA] Biên ship 499.999`, `voucher_code="EXPIRED"`, `discount_amount=50000`, `shipping_fee=30000`.
    3. Kiểm tra mã HTTP trả về và chi tiết đơn tạo ra bằng `GET /orders/:id`.
  - **Kết quả thực tế:** Cả hai request đều trả HTTP `200` (`Order created successfully`); trường hợp 1 lưu đơn với `total_price = 0`, trường hợp 2 chấp nhận mã `EXPIRED` và tạo đơn thành công mà không trả HTTP `400`.
  - **Kết quả mong đợi & căn cứ:** Backend phải kiểm tra lại hiệu lực voucher và tự tính `shipping_fee`, `discount_amount`, `total_price` phía server (hoặc từ chối bằng HTTP `400`), không chấp nhận số tiền giả mạo từ client (`YC-309` – `Có tài liệu`, `H-01`, `H-02`, `NV-306`).
  - **Ghi chú:** Nghi ngờ `MobileApp/backend/src/routes/checkout.js` tin tưởng trực tiếp các trường `shipping_fee`, `discount_amount` từ `req.body`.

---

### [BUG-305] WebClient /orders/:id – không hiển thị địa chỉ nhận hàng thật và nhãn Chuyển khoản – khi xem chi tiết đơn thanh toán bank
- **Work type:** `Bug`
- **Assignee:** `Hà Doãn Quân`
- **Severity:** `Trung bình` — Đơn hàng vẫn lưu đúng `payment_method="bank"` trên backend nhưng giao diện chi tiết đơn hiển thị sai phương thức thanh toán và địa chỉ nhận hàng cho khách.
- **Tần suất tái hiện:** `Luôn tái hiện` (2/2 lần).
- **Priority:** *(để trống – Test Lead đặt sau khi CONFIRMED)*
- **Labels:** `ui`, `c3`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Liên kết (`relates to`):** `TC-321` (`OMNI-494`), `YC-310` (`OMNI-167`), Lần chạy `OMNI-737`
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-305.png` (sao từ `TC-321-L1.png`)
- **Description:**
  - **Tiền điều kiện:** Đã nạp `seed_qa.sql` (`DL-301`, `DL-303`). Đăng nhập `customer@gmail.com` / `123456` (địa chỉ mặc định `12 Nguyễn Trãi, Thanh Xuân, Hà Nội`).
  - **Bước tái hiện:**
    1. Thêm `[QA] Biên ship 500.000` vào giỏ hàng → vào `http://localhost:5174/checkout`.
    2. Chọn phương thức `"Chuyển khoản Ngân hàng"` (thấy đủ thông tin Techcombank, STK `1903567890102`) và bấm `"Xác nhận Đặt hàng"`.
    3. Mở trang chi tiết đơn vừa tạo `/orders/:id` và đối chiếu với `GET /orders/:id`.
  - **Kết quả thực tế:** API `GET /orders/7` lưu đúng `payment_method="bank"`, `status="pending"`, nhưng trang `/orders/7` không hiển thị địa chỉ thật `"Nguyễn Trãi"` và không hiển thị nhãn phương thức chuyển khoản ngân hàng.
  - **Kết quả mong đợi & căn cứ:** Trang `/orders/:id` phải hiển thị đúng phương thức thanh toán chuyển khoản và địa chỉ nhận hàng thật của đơn (`YC-310` – `Có tài liệu`, `NV-307`).
  - **Ghi chú:** Nghi ngờ `WebClient/src/pages/OrderDetail.jsx` đang gắn cứng chuỗi hiển thị địa chỉ/phương thức thanh toán thay vì đọc từ dữ liệu đơn hàng trả về.

---

### [BUG-306] API POST /checkout – thời gian phản hồi trung bình 3.858,8 ms vượt ngưỡng 2.000 ms – khi đặt đơn COD trên môi trường local
- **Work type:** `Bug`
- **Assignee:** `Hà Doãn Quân`
- **Severity:** `Trung bình` — Không làm hỏng luồng đặt hàng nhưng thời gian chờ gần 4 giây vượt ngưỡng phi chức năng `≤ 2.000 ms` mà nhóm thống nhất cho cổng D9.
- **Tần suất tái hiện:** `Luôn tái hiện` (3/3 lần đo độc lập đều vượt `2.000 ms`).
- **Priority:** *(để trống – Test Lead đặt sau khi CONFIRMED)*
- **Labels:** `functional`, `c3`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Liên kết (`relates to`):** `TC-325` (`OMNI-498`), `YC-314` (`OMNI-353`), Lần chạy `OMNI-753`
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-306.png` (sao từ `TC-325-L1.png`)
- **Description:**
  - **Tiền điều kiện:** Backend chạy tại `http://localhost:3000`, kết nối Supabase `omnimart-test-quan`, đã nạp `seed_qa.sql` (`DL-301`, `DL-303`).
  - **Bước tái hiện:**
    1. Lấy JWT token của `customer@gmail.com` / `123456`.
    2. Gọi liên tiếp 3 lần độc lập `POST http://localhost:3000/checkout` với 1 sản phẩm `[QA] Biên ship 500.000` (COD) và đo thời gian phản hồi mỗi lần.
  - **Kết quả thực tế:** Cả 3 lần đều trả HTTP `200` với thời gian lần lượt `3.901,9 ms`, `3.840,3 ms`, `3.834,2 ms` (trung bình `3.858,8 ms`), vượt ngưỡng `≤ 2.000 ms`.
  - **Kết quả mong đợi & căn cứ:** Thời gian phản hồi trung bình của `POST /checkout` phải `≤ 2.000 ms` trên môi trường kiểm thử (`YC-314` – `Suy ra từ hành vi`).
  - **Ghi chú:** Nghi ngờ `MobileApp/backend/src/routes/checkout.js` thực hiện nhiều truy vấn tuần tự tới Supabase cloud thay vì gộp truy vấn.

---

## 2. Cần xác nhận trước khi báo lỗi (YC có `Mức tin cậy = Phỏng đoán`)

Theo quy tắc B11 mục 1, không tạo Bug cho các ca chỉ vi phạm `YC` có `Mức tin cậy = Phỏng đoán`:

- **Ca liên quan:** `TC-323` (`OMNI-496`, Lần chạy `OMNI-738`).
- **Yêu cầu liên quan:** `YC-312` (`OMNI-169` – `Mức tin cậy = Phỏng đoán`).
- **Quan sát thực tế (tái hiện 2/2 lần):** Size `S` (`stock = 0`) vẫn thêm được vào giỏ; Size `M` (`stock = 1`, `SL = 2`) đặt hàng COD thành công tạo đơn `#6` (`600,000₫`); kiểm tra `GET /products/25` sau đặt hàng thấy `stock` các biến thể giữ nguyên `{XL: 100, L: 100, M: 1, S: 0}` (không chặn vượt tồn kho và không trừ tồn kho).
- **Câu hỏi cần xác nhận & đề xuất NV mới (`NV-309`):** Nhóm/PO có yêu cầu khóa đặt hàng khi `stock = 0` / `SL > stock` và tự động trừ cột `stock` trong `product_variants` khi tạo đơn thành công không? Nếu xác nhận và nâng `YC-312` lên `Có tài liệu`, sẽ tạo Bug cho `TC-323`.
