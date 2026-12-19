---
buoc: B6
cum: C4
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Hà Doãn Quân (tự rà theo quyết định nhóm)
---

# B6 – Ca kiểm thử hộp đen – Cụm C4 (Voucher)

> Đã đối chiếu với `DOC-03` (B3, `DA_DAY_JIRA`, duyệt ngày 19/12/2026). Khớp 20/20 ca dự kiến của `B4_kich_ban.md`.

## 1. Danh sách ca kiểm thử (Work type: Ca kiểm thử — 20 TC)

### [TC-401] Khách chưa đăng nhập xem danh sách voucher còn hạn và ẩn mã hết hạn trên `/vouchers`
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Chuyển trạng thái` · **Ưu tiên kiểm thử:** `Trung bình` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-401, YC-401, YC-402, PT-402, US-401`
- **Description:**
  - **AC phủ:** `US-401-AC1`, `US-401-AC3`, `US-401-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; chưa đăng nhập trên WebClient.
  - **Dữ liệu:** Các voucher QA (`VALID10`, `MIN300`, `CAP50`, `TODAY`, `PCT100`, `EXPIRED`).
  - **Bước:**
    1. Mở `http://localhost:5174/vouchers`.
    2. Kiểm tra danh sách mã hiển thị.
  - **Kết quả mong đợi:** Trang mở công khai không yêu cầu đăng nhập (`YC-402`); hiển thị các mã còn hạn gồm `VALID10`, `MIN300`, `CAP50`, `TODAY`, `PCT100` kèm `% giảm`, `min_order`, `max_discount`, ngày hết hạn; **không** hiển thị mã `EXPIRED` (`YC-401`, `LN-401`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-402] Sao chép mã voucher trên `/vouchers`
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Luồng chính` · **Ưu tiên kiểm thử:** `Trung bình` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-401, YC-401, US-401`
- **Description:**
  - **AC phủ:** `US-401-AC2`
  - **Tiền điều kiện:** Đang mở `http://localhost:5174/vouchers`.
  - **Dữ liệu:** Mã `VALID10`.
  - **Bước:**
    1. Trên thẻ `VALID10`, bấm nút `"Sao chép"`.
  - **Kết quả mong đợi:** Hiện toast `"Đã sao chép mã: VALID10"` và nút đổi thành `"Đã lưu"` màu xanh trong 2 giây (`YC-401`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-403] Áp mã voucher hợp lệ không phân biệt hoa thường (`valid10`) tại `/checkout`
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Luồng chính` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-402, YC-403, PT-401, PT-402, US-402`
- **Description:**
  - **AC phủ:** `US-402-AC1`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Tồn kho & biến thể` Size `L` (`300,000₫`).
  - **Dữ liệu:** Mã `valid10` (chữ thường).
  - **Bước:**
    1. Vào `http://localhost:5174/cart` → bấm `"Thanh toán ngay"` để mở `/checkout`.
    2. Nhập `valid10` vào ô mã giảm giá và bấm Áp dụng.
  - **Kết quả mong đợi:** Hiện toast `"Áp dụng mã giảm giá thành công!"`, hiển thị `"Đã áp dụng mã VALID10 (Giảm 10%)"`, giảm `-30,000₫`, phí ship `30,000₫`, tổng thanh toán `300,000₫` (`YC-403`, `LN-402`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### [TC-404] Từ chối áp `MIN300` khi tạm tính dưới `min_order` (`200,000₫ < 300,000₫`)
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Biên` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-402, YC-404, PT-401, US-402`
- **Description:**
  - **AC phủ:** `US-402-AC3`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Không có giá VIP` (`200,000₫`).
  - **Dữ liệu:** Mã `MIN300` (`min_order = 300,000₫`), `subtotal = 200,000₫`.
  - **Bước:**
    1. Vào `/cart` → `"Thanh toán ngay"` mở `/checkout`.
    2. Nhập `MIN300` và bấm Áp dụng.
  - **Kết quả mong đợi:** API trả HTTP `400`, hiện toast `"Đơn hàng cần tối thiểu 300,000₫ để dùng voucher này"`, tổng thanh toán giữ nguyên `230,000₫` (`YC-404`, `LN-402`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### [TC-405] Chấp nhận áp `MIN300` khi tạm tính bằng đúng biên `min_order` (`300,000₫`)
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Biên` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-402, YC-403, YC-404, PT-401, US-402`
- **Description:**
  - **AC phủ:** `US-402-AC1`
  - **Tiền điều kiện:** Đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Tồn kho & biến thể` Size `L` (`300,000₫`).
  - **Dữ liệu:** Mã `MIN300`, `subtotal = 300,000₫`.
  - **Bước:**
    1. Vào `/cart` → `"Thanh toán ngay"` mở `/checkout`.
    2. Nhập `MIN300` và bấm Áp dụng.
  - **Kết quả mong đợi:** Áp dụng thành công, giảm `-30,000₫`, phí ship `30,000₫`, tổng thanh toán `300,000₫` (`YC-403`, `YC-404`, `LN-402`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### [TC-406] Kiểm tra trần giảm tối đa `max_discount` (`CAP50` trên giỏ `500,000₫`)
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Bảng quyết định` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-402, YC-403, PT-401, US-402`
- **Description:**
  - **AC phủ:** `US-402-AC2`
  - **Tiền điều kiện:** Đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Biên ship 500.000` (`500,000₫`).
  - **Dữ liệu:** Mã `CAP50` (20%, `max_discount = 50,000₫`), `subtotal = 500,000₫`.
  - **Bước:**
    1. Vào `/cart` → `"Thanh toán ngay"` mở `/checkout`.
    2. Nhập `CAP50` và bấm Áp dụng.
  - **Kết quả mong đợi:** Giảm giá bị chặn đúng trần `-50,000₫` (thay vì 20% = `100,000₫`), phí ship `Miễn phí`, tổng thanh toán `450,000₫` (`YC-403`, `LN-402`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### [TC-407] Áp mã giảm 100% (`PCT100`) chỉ giảm tiền hàng, không trừ phí vận chuyển
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Biên` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-402, YC-403, PT-401, US-402`
- **Description:**
  - **AC phủ:** `US-402-AC2`
  - **Tiền điều kiện:** Đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Tồn kho & biến thể` Size `L` (`300,000₫`).
  - **Dữ liệu:** Mã `PCT100` (100%).
  - **Bước:**
    1. Vào `/cart` → `"Thanh toán ngay"` mở `/checkout`.
    2. Nhập `PCT100` và bấm Áp dụng.
  - **Kết quả mong đợi:** Giảm `-300,000₫` tiền hàng, phí ship giữ `30,000₫`, tổng thanh toán `30,000₫` (`YC-403`, `LN-402`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### [TC-408] Khách VIP áp `VALID10` tính giảm giá trên tạm tính sau giảm VIP
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Luồng thay thế` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-402, YC-403, PT-401, US-402`
- **Description:**
  - **AC phủ:** `US-402-AC1`
  - **Tiền điều kiện:** Đăng nhập `vip@gmail.com` / `123456`; giỏ có 1× `[QA] Biên VIP 500.000` (giá gốc `600,000₫`, giá VIP `500,000₫`).
  - **Dữ liệu:** Mã `VALID10` (10%).
  - **Bước:**
    1. Vào `/cart` → `"Thanh toán ngay"` mở `/checkout`.
    2. Nhập `VALID10` và bấm Áp dụng.
  - **Kết quả mong đợi:** Đặc quyền VIP `-100,000₫`; mã `VALID10` giảm `-50,000₫` (10% của `500,000₫`, không phải `60,000₫`); phí ship `Miễn phí`; tổng thanh toán `450,000₫` (`YC-403`, `LN-402`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### [TC-409] Từ chối mã voucher đã hết hạn (`EXPIRED`) tại `/checkout`
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Bảng quyết định` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-403, YC-404, PT-402, US-402`
- **Description:**
  - **AC phủ:** `US-402-AC3`
  - **Tiền điều kiện:** Đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Không có giá VIP` (`200,000₫`).
  - **Dữ liệu:** Mã `EXPIRED`.
  - **Bước:**
    1. Mở `/checkout` từ `/cart`.
    2. Nhập `EXPIRED` vào ô mã giảm giá và bấm Áp dụng.
  - **Kết quả mong đợi:** API trả HTTP `400`, hiện toast `"Voucher đã hết hạn"`, tổng thanh toán giữ nguyên `230,000₫` (`YC-404`, `LN-402`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### [TC-410] Từ chối mã voucher không tồn tại (`KHONGTONTAI`) tại `/checkout`
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Bảng quyết định` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-403, YC-404, PT-402, US-402`
- **Description:**
  - **AC phủ:** `US-402-AC3`
  - **Tiền điều kiện:** Đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Không có giá VIP` (`200,000₫`).
  - **Dữ liệu:** Mã `KHONGTONTAI`.
  - **Bước:**
    1. Mở `/checkout` từ `/cart`.
    2. Nhập `KHONGTONTAI` vào ô mã giảm giá và bấm Áp dụng.
  - **Kết quả mong đợi:** API trả HTTP `404`, hiện toast `"Voucher không tồn tại"`, tổng thanh toán giữ nguyên `230,000₫` (`YC-404`, `LN-402`).
  - **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

### [TC-411] Chặn gọi API `POST /vouchers/apply` khi chưa đăng nhập
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Ngoại lệ` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Không`
- **Liên kết:** `relates to KB-403, YC-402, US-402`
- **Description:**
  - **AC phủ:** `US-402-AC5`
  - **Tiền điều kiện:** Backend chạy tại `http://localhost:3000`.
  - **Dữ liệu:** `{"code":"VALID10","subtotal":300000}`, không có token.
  - **Bước:**
    1. Chạy lệnh PowerShell:
       `try { Invoke-RestMethod -Method Post -Uri "http://localhost:3000/vouchers/apply" -ContentType "application/json" -Body '{"code":"VALID10","subtotal":300000}' } catch { $_.Exception.Response.StatusCode.value__ }`
  - **Kết quả mong đợi:** Backend trả HTTP `401` (`YC-402`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-412] Kiểm tra `POST /vouchers/apply` với `subtotal` âm (`-100000`) (H-16)
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Lớp tương đương không hợp lệ` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Không`
- **Liên kết:** `relates to KB-403, YC-405, PT-401, US-402`
- **Description:**
  - **AC phủ:** `US-402-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; có token `customer@gmail.com`.
  - **Dữ liệu:** `{"code":"VALID10","subtotal":-100000}`.
  - **Bước:**
    1. Dùng token `customer@gmail.com` chạy `Invoke-RestMethod -Method Post -Uri "http://localhost:3000/vouchers/apply"` với body `'{"code":"VALID10","subtotal":-100000}'`.
  - **Kết quả mong đợi:** Request bị từ chối với HTTP `400`, không trả `discount_amount` âm (`YC-405`, `LN-402`) (căn cứ Phỏng đoán – `NV-402`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-413] Kiểm tra `POST /vouchers/apply` với `subtotal` dạng chuỗi (`"abc"`) (H-16)
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Lớp tương đương không hợp lệ` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Không`
- **Liên kết:** `relates to KB-403, YC-405, PT-401, US-402`
- **Description:**
  - **AC phủ:** `US-402-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; có token `customer@gmail.com`.
  - **Dữ liệu:** `{"code":"VALID10","subtotal":"abc"}`.
  - **Bước:**
    1. Dùng token `customer@gmail.com` chạy `Invoke-RestMethod -Method Post -Uri "http://localhost:3000/vouchers/apply"` với body `'{"code":"VALID10","subtotal":"abc"}'`.
  - **Kết quả mong đợi:** Request bị từ chối với HTTP `400`, không trả `discount_amount: null` (`YC-405`, `LN-402`) (căn cứ Phỏng đoán – `NV-402`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-414] Kiểm tra `POST /vouchers/apply` với `code` kiểu số (`12345`) (H-16)
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Lớp tương đương không hợp lệ` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Không`
- **Liên kết:** `relates to KB-403, YC-405, PT-402, US-402`
- **Description:**
  - **AC phủ:** `US-402-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; có token `customer@gmail.com`.
  - **Dữ liệu:** `{"code":12345,"subtotal":300000}`.
  - **Bước:**
    1. Dùng token `customer@gmail.com` chạy `Invoke-RestMethod -Method Post -Uri "http://localhost:3000/vouchers/apply"` với body `'{"code":12345,"subtotal":300000}'`.
  - **Kết quả mong đợi:** Hệ thống từ chối đầu vào sai kiểu bằng HTTP `400` thay vì lỗi sập handler HTTP `500` (`YC-405`, `LN-402`) (căn cứ Phỏng đoán – `NV-402`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-415] Admin xem cả mã hết hạn, tạo voucher hợp lệ (`TEST_V15`) và xoá voucher
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Luồng chính` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-404, YC-406, PT-403, US-403`
- **Description:**
  - **AC phủ:** `US-403-AC1`, `US-403-AC2`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/login`.
  - **Dữ liệu:** `TEST_V15` (`15%`, `max_discount = 40000`, `min_order = 200000`, `expired_at = 2027-12-31`).
  - **Bước:**
    1. Mở `http://localhost:5173/admin/vouchers`, kiểm tra có hiển thị mã `EXPIRED` kèm nhãn `Hết hạn`.
    2. Bấm `"Thêm mã mới"`, nhập thông tin `TEST_V15`, lưu.
    3. Mở `http://localhost:5174/vouchers` kiểm tra `TEST_V15` xuất hiện.
    4. Quay lại `/admin/vouchers`, bấm nút xoá trên `TEST_V15` và xác nhận `window.confirm`.
  - **Kết quả mong đợi:** Tạo thành công hiện alert `"Tạo mã giảm giá thành công!"`, `TEST_V15` hiển thị trên cả WebAdmin và WebClient; sau khi xoá và xác nhận, `TEST_V15` biến mất khỏi cả 2 trang (`YC-406`, `LN-401`, `LN-403`).
  - **Hậu điều kiện cần dọn:** Không (đã xoá ở bước 4).

### [TC-416] Từ chối tạo voucher có phần trăm giảm dưới biên (`0%`) (H-10)
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Biên` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-404, YC-407, PT-403, US-403`
- **Description:**
  - **AC phủ:** `US-403-AC3`
  - **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/admin/vouchers`.
  - **Dữ liệu:** `TEST_V0` (`discount_percent = 0`), `expired_at = 2027-12-31`.
  - **Bước:**
    1. Bấm `"Thêm mã mới"`, nhập `TEST_V0` với `% giảm = 0`, hạn `2027-12-31`, bấm lưu.
  - **Kết quả mong đợi:** Hệ thống chặn ở giao diện hoặc backend trả HTTP `400` kèm thông báo nghiệp vụ rõ ràng (`"Phần trăm giảm phải từ 1 đến 100"`), không trả HTTP `500` `"Server error"` và không tạo voucher (`YC-407`, `LN-403`, `NV-404`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-417] Từ chối tạo voucher có phần trăm giảm vượt biên (`150%`) (H-10)
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Biên` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-404, YC-407, PT-403, US-403`
- **Description:**
  - **AC phủ:** `US-403-AC3`
  - **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/admin/vouchers`.
  - **Dữ liệu:** `TEST_V150` (`discount_percent = 150`), `expired_at = 2027-12-31`.
  - **Bước:**
    1. Bấm `"Thêm mã mới"`, nhập `TEST_V150` với `% giảm = 150`, hạn `2027-12-31`, bấm lưu.
  - **Kết quả mong đợi:** Hệ thống chặn ở giao diện hoặc backend trả HTTP `400` kèm thông báo nghiệp vụ rõ ràng (`"Phần trăm giảm phải từ 1 đến 100"`), không trả HTTP `500` `"Server error"` và không tạo voucher (`YC-407`, `LN-403`, `NV-404`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-418] Từ chối tạo voucher có mã trùng lặp (`VALID10`) (H-10)
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Lớp tương đương không hợp lệ` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-404, YC-407, PT-403, US-403`
- **Description:**
  - **AC phủ:** `US-403-AC3`
  - **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/admin/vouchers`.
  - **Dữ liệu:** `code = VALID10`, `discount_percent = 10`, `expired_at = 2027-12-31`.
  - **Bước:**
    1. Bấm `"Thêm mã mới"`, nhập mã `VALID10`, `% giảm = 10`, hạn `2027-12-31`, bấm lưu.
  - **Kết quả mong đợi:** Hệ thống từ chối với HTTP `400` kèm thông báo nghiệp vụ (`"Mã voucher đã tồn tại"`), không trả HTTP `500` `"Server error"` (`YC-407`, `LN-403`, `NV-404`).
  - **Hậu điều kiện cần dọn:** Không.

### [TC-419] Chặn vai `thukho` truy cập quản trị voucher trên WebAdmin và API
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Bảng quyết định` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Có`
- **Liên kết:** `relates to KB-405, YC-408, US-403`
- **Description:**
  - **AC phủ:** `US-403-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`.
  - **Dữ liệu:** Tài khoản `thukho@gmail.com` / `123456`.
  - **Bước:**
    1. Đăng nhập `thukho@gmail.com` tại `http://localhost:5173/login`, kiểm tra Sidebar không có `"Mã giảm giá"`.
    2. Gõ thẳng URL `http://localhost:5173/admin/vouchers` và quan sát console/network.
  - **Kết quả mong đợi:** Sidebar ẩn `"Mã giảm giá"`; API `GET /admin/vouchers` trả HTTP `403`; ghi nhận hành vi UI khi gõ thẳng URL (`YC-408`, `NV-405`).
  - **Hậu điều kiện cần dọn:** Đăng xuất WebAdmin.

### [TC-420] Chặn các vai `cskh`, `shipper`, `customer` gọi API `/admin/vouchers`
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Loại ca:** `Bảng quyết định` · **Ưu tiên kiểm thử:** `Cao` · **Tự động hoá được:** `Không`
- **Liên kết:** `relates to KB-405, YC-408, US-403`
- **Description:**
  - **AC phủ:** `US-403-AC4`
  - **Tiền điều kiện:** Đã chạy `seed_qa.sql`.
  - **Dữ liệu:** Tài khoản `cskh@gmail.com`, `shipper@gmail.com`, `customer@gmail.com` (mật khẩu `123456`).
  - **Bước:**
    1. Dùng PowerShell lần lượt đăng nhập lấy token của `cskh@gmail.com`, `shipper@gmail.com`, `customer@gmail.com` và gọi `GET http://localhost:3000/admin/vouchers`.
  - **Kết quả mong đợi:** Cả 3 tài khoản đều bị backend từ chối với HTTP `403` (`YC-408`).
  - **Hậu điều kiện cần dọn:** Không.

---

## 2. Bảng phủ PT / Luật / Chuyển → TC và AC → TC

### Phủ AC → TC (13/13 AC cụm C4 — 100%)
| US | AC | TC phủ |
|---|---|---|
| US-401 | AC1 · AC2 · AC3 · AC4 | TC-401 · TC-402 · TC-401 · TC-401 |
| US-402 | AC1 · AC2 · AC3 · AC4 · AC5 | TC-403, TC-405, TC-408 · TC-406, TC-407 · TC-404, TC-409, TC-410 · TC-412, TC-413, TC-414 · TC-411 |
| US-403 | AC1 · AC2 · AC3 · AC4 | TC-415 · TC-415 · TC-416, TC-417, TC-418 · TC-419, TC-420 |

### Tự kiểm
- **Tổng số TC cụm C4:** **20 TC** (`TC-401`..`TC-420`, trong đó `15` ca `Tự động hoá được = Có`, `5` ca API `= Không`), khớp 100% với `20` ca dự kiến ở `B4_kich_ban.md`.
- Mọi giá trị chọn đúng D6; mọi AC (13/13), mọi PT (`PT-401`..`PT-403`), mọi lớp không hợp lệ (mỗi lớp 1 ca riêng) và mọi luật của Bảng quyết định/Chuyển trạng thái đều được phủ 100%.
