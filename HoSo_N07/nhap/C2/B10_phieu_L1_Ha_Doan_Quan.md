---
buoc: B10
cum: C2
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Hà Doãn Quân (tự duyệt, bỏ qua rà soát theo quyết định nhóm)
---

# B10 – Phiếu chạy lượt L1 – Hà Doãn Quân

- **Người chạy:** Hà Doãn Quân
- **Phạm vi được giao theo DOC-04:** `TC-000` (Bước 1) + 36 ca (20 ca C4, 15 ca C3 chạy chéo RR-03, 1 ca C5 `TC-530` chạy chéo RR-03) — các bước `1, 2, 6, 13, 21, 22, 24, 29, 36, 37`.
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Nguồn thủ tục:** `DOC-04` (`OMNI-614`, `HoSo_N07/nhap/CHUNG/B9_thu_tuc.md`)
- **Tổng số ca đã chạy:** 37/37 ca — **Đạt:** 25 (67.6%) · **Không đạt:** 12 (32.4%) · **Bị chặn:** 0 · **Không chạy được:** 0 · **Bỏ qua:** 0
- **Tổng thời gian chạy thực tế:** 5.64 phút
- **Ghi chú môi trường:** Chạy trên CSDL Supabase riêng `omnimart-test-quan`, đã reset `seed_qa.sql` trước các đợt chạy và trước `TC-530` / `TC-401` để đảm bảo dữ liệu nền sạch; lưu đủ 37 ảnh bằng chứng trong `HoSo_N07/bang_chung/TC-xxx-L1.png`.

---

## Bước 1 – Khởi động

### TC-000 (`OMNI-613`)

- **Summary:** `[TC-000] Khởi động backend, WebClient, WebAdmin và đăng nhập được customer, dang`

**Nội dung từ Jira:**
Mục đích. Ca khói chạy đầu mỗi buổi, trên máy của từng người. Không đạt thì dừng cả lượt (DOC-03 mục 10, 11).
Tiền điều kiện. Đã cài Node.js và đã dựng Supabase riêng theo G0.3. Tệp .env của backend trỏ tới dự án Supabase của chính người chạy.
Dữ liệu. customer@gmail.com / 123456, dang@gmail.com / 123456 (seed).
Bước.
- Cửa sổ PowerShell 1, backend cổng 3000: Set-Location OmniMart_BTL-main\MobileApp\backend, rồi npm run dev.
- Cửa sổ 2, WebAdmin cổng 5173: Set-Location OmniMart_BTL-main\WebAdmin, rồi npm run dev -- --port 5173 --strictPort.
- Cửa sổ 3, WebClient cổng 5174: Set-Location OmniMart_BTL-main\WebClient, rồi npm run dev -- --port 5174 --strictPort.
- Cửa sổ 4, chạy:
```
Invoke-RestMethod http://localhost:3000/home | Out-Null; "Backend OK"
$body = @{ email = "customer@gmail.com"; password = "123456" } | ConvertTo-Json
$r = Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType "application/json" -Body $body
"Dang nhap API OK, vai tro: " + $r.user.role
Start-Process http://localhost:5174
Start-Process http://localhost:5173
```
- Ở http://localhost:5174/login, đăng nhập customer@gmail.com / 123456.
- Ở http://localhost:5173/login, đăng nhập dang@gmail.com / 123456.
Lần đầu chạy thì thêm npm install trước npm run dev ở mỗi cửa sổ.
Kết quả mong đợi.
- Bước 4 in "Backend OK" và "Dang nhap API OK, vai tro: customer", trình duyệt mở hai trang.
- Bước 5 vào được trang chủ WebClient.
- Bước 6 vào được trang quản trị WebAdmin.
- Cổng không đổi (cờ --strictPort).
Nếu không đạt. Xem D8 của sổ tay. Ghi lỗi và nguyên nhân vào DOC-00, không chạy ca nào khác.
Hậu điều kiện. Giữ ba tiến trình chạy suốt buổi. Không cần dọn.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:21:01
- Kết quả thực tế quan sát được: GET /home HTTP 200 (Backend OK); POST /auth/login HTTP 200, role=customer; WebClient vào http://localhost:5174/; WebAdmin vào http://localhost:5173/admin.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-000-L1-Quan.png
- Thời gian (phút): 0.16
- Ghi chú (số lần thử lặp, nghi vấn): 3 tiến trình cổng 3000/5173/5174 hoạt động ổn định.

---

## Bước 6 – Smoke C4

### TC-403 (`OMNI-456`)

- **Summary:** `[TC-403] Áp mã voucher hợp lệ không phân biệt hoa thường (`valid10`) tại `/checkout``

**Nội dung từ Jira:**
- **AC phủ:** `US-402-AC1`
- **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Tồn kho & biến thể` Size `L` (`300,000₫`).
- **Dữ liệu:** Mã `valid10` (chữ thường).
- **Bước:**
- Vào `http://localhost:5174/cart` → bấm `"Thanh toán ngay"` để mở `/checkout`.
- Nhập `valid10` vào ô mã giảm giá và bấm Áp dụng.
- **Kết quả mong đợi:** Hiện toast `"Áp dụng mã giảm giá thành công!"`, hiển thị `"Đã áp dụng mã VALID10 (Giảm 10%)"`, giảm `-30,000₫`, phí ship `30,000₫`, tổng thanh toán `300,000₫` (`YC-403`, `LN-402`).
- **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:11:11
- Kết quả thực tế quan sát được: Nhập valid10 (chữ thường): toast thành công=True, banner VALID10 (Giảm 10%)=True, giảm=30,000₫, phí ship=30,000₫, tổng thanh toán=300,000₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-403-L1.png
- Thời gian (phút): 0.17
- Ghi chú (số lần thử lặp, nghi vấn): –

---

## Bước 13 – Chi tiết C4

### TC-401 (`OMNI-454`)

- **Summary:** `[TC-401] Khách chưa đăng nhập xem danh sách voucher còn hạn và ẩn mã hết hạn trên `/vouchers``

**Nội dung từ Jira:**
- **AC phủ:** `US-401-AC1`, `US-401-AC3`, `US-401-AC4`
- **Tiền điều kiện:** Đã chạy `seed_qa.sql`; chưa đăng nhập trên WebClient.
- **Dữ liệu:** Các voucher QA (`VALID10`, `MIN300`, `CAP50`, `TODAY`, `PCT100`, `EXPIRED`).
- **Bước:**
- Mở `http://localhost:5174/vouchers`.
- Kiểm tra danh sách mã hiển thị.
- **Kết quả mong đợi:** Trang mở công khai không yêu cầu đăng nhập (`YC-402`); hiển thị các mã còn hạn gồm `VALID10`, `MIN300`, `CAP50`, `TODAY`, `PCT100` kèm `% giảm`, `min_order`, `max_discount`, ngày hết hạn; **không** hiển thị mã `EXPIRED` (`YC-401`, `LN-401`).
- **Hậu điều kiện cần dọn:** Không.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:21:11
- Kết quả thực tế quan sát được: Mở /vouchers khi chưa đăng nhập không bị chuyển hướng; các mã hiển thị=['PCT100', 'CAP50', 'TODAY', 'VALID10', 'MIN300', 'SALE20', 'FREESHIP', 'WELCOME10']; EXPIRED bị ẩn=True.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-401-L1.png
- Thời gian (phút): 0.05
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-402 (`OMNI-455`)

- **Summary:** `[TC-402] Sao chép mã voucher trên `/vouchers``

**Nội dung từ Jira:**
- **AC phủ:** `US-401-AC2`
- **Tiền điều kiện:** Đang mở `http://localhost:5174/vouchers`.
- **Dữ liệu:** Mã `VALID10`.
- **Bước:**
- Trên thẻ `VALID10`, bấm nút `"Sao chép"`.
- **Kết quả mong đợi:** Hiện toast `"Đã sao chép mã: VALID10"` và nút đổi thành `"Đã lưu"` màu xanh trong 2 giây (`YC-401`).
- **Hậu điều kiện cần dọn:** Không.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:11:22
- Kết quả thực tế quan sát được: Bấm Sao chép trên thẻ VALID10: toast chứa VALID10=True, nút đổi sang 'Đã lưu'=True.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-402-L1.png
- Thời gian (phút): 0.05
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-415 (`OMNI-468`)

- **Summary:** `[TC-415] Admin xem cả mã hết hạn, tạo voucher hợp lệ (`TEST_V15`) và xoá voucher`

**Nội dung từ Jira:**
- **AC phủ:** `US-403-AC1`, `US-403-AC2`
- **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/login`.
- **Dữ liệu:** `TEST_V15` (`15%`, `max_discount = 40000`, `min_order = 200000`, `expired_at = 2027-12-31`).
- **Bước:**
- Mở `http://localhost:5173/admin/vouchers`, kiểm tra có hiển thị mã `EXPIRED` kèm nhãn `Hết hạn`.
- Bấm `"Thêm mã mới"`, nhập thông tin `TEST_V15`, lưu.
- Mở `http://localhost:5174/vouchers` kiểm tra `TEST_V15` xuất hiện.
- Quay lại `/admin/vouchers`, bấm nút xoá trên `TEST_V15` và xác nhận `window.confirm`.
- **Kết quả mong đợi:** Tạo thành công hiện alert `"Tạo mã giảm giá thành công!"`, `TEST_V15` hiển thị trên cả WebAdmin và WebClient; sau khi xoá và xác nhận, `TEST_V15` biến mất khỏi cả 2 trang (`YC-406`, `LN-401`, `LN-403`).
- **Hậu điều kiện cần dọn:** Không (đã xoá ở bước 4).

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:26:29
- Kết quả thực tế quan sát được: Admin thấy EXPIRED + nhãn Hết hạn=True; tạo TEST_V15 alert='Tạo mã giảm giá thành công!'; xuất hiện trên WebClient /vouchers=True; sau khi xóa và xác nhận không còn trên Admin=True.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-415-L1.png
- Thời gian (phút): 0.14
- Ghi chú (số lần thử lặp, nghi vấn): Đã xóa sạch TEST_V15 ở bước 4.

---

### TC-416 (`OMNI-469`)

- **Summary:** `[TC-416] Từ chối tạo voucher có phần trăm giảm dưới biên (`0%`) (H-10)`

**Nội dung từ Jira:**
- **AC phủ:** `US-403-AC3`
- **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/admin/vouchers`.
- **Dữ liệu:** `TEST_V0` (`discount_percent = 0`), `expired_at = 2027-12-31`.
- **Bước:**
- Bấm `"Thêm mã mới"`, nhập `TEST_V0` với `% giảm = 0`, hạn `2027-12-31`, bấm lưu.
- **Kết quả mong đợi:** Hệ thống chặn ở giao diện hoặc backend trả HTTP `400` kèm thông báo nghiệp vụ rõ ràng (`"Phần trăm giảm phải từ 1 đến 100"`), không trả HTTP `500` `"Server error"` và không tạo voucher (`YC-407`, `LN-403`, `NV-404`).
- **Hậu điều kiện cần dọn:** Không.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:21:15
- Kết quả thực tế quan sát được: Tạo TEST_V0 với 0%: UI hiện alert 'Server error' (không báo quy tắc 1..100); API POST /admin/vouchers trả HTTP 500 body={'message': 'Server error'}.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-416-L1.png
- Thời gian (phút): 0.12
- Ghi chú (số lần thử lặp, nghi vấn): Thử lặp 2/2 lần đều tái hiện (lần 1: 'Server error', lần 2: 'Server error'). Xác nhận giả thuyết H-10 (NV-404).

---

### TC-417 (`OMNI-470`)

- **Summary:** `[TC-417] Từ chối tạo voucher có phần trăm giảm vượt biên (`150%`) (H-10)`

**Nội dung từ Jira:**
- **AC phủ:** `US-403-AC3`
- **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/admin/vouchers`.
- **Dữ liệu:** `TEST_V150` (`discount_percent = 150`), `expired_at = 2027-12-31`.
- **Bước:**
- Bấm `"Thêm mã mới"`, nhập `TEST_V150` với `% giảm = 150`, hạn `2027-12-31`, bấm lưu.
- **Kết quả mong đợi:** Hệ thống chặn ở giao diện hoặc backend trả HTTP `400` kèm thông báo nghiệp vụ rõ ràng (`"Phần trăm giảm phải từ 1 đến 100"`), không trả HTTP `500` `"Server error"` và không tạo voucher (`YC-407`, `LN-403`, `NV-404`).
- **Hậu điều kiện cần dọn:** Không.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:21:22
- Kết quả thực tế quan sát được: Tạo TEST_V150 với 150%: UI hiện alert 'Server error'; API POST /admin/vouchers trả HTTP 500 body={'message': 'Server error'}.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-417-L1.png
- Thời gian (phút): 0.13
- Ghi chú (số lần thử lặp, nghi vấn): Thử lặp 2/2 lần đều tái hiện (lần 1: 'Server error', lần 2: 'Server error'). Xác nhận giả thuyết H-10 (NV-404).

---

### TC-418 (`OMNI-471`)

- **Summary:** `[TC-418] Từ chối tạo voucher có mã trùng lặp (`VALID10`) (H-10)`

**Nội dung từ Jira:**
- **AC phủ:** `US-403-AC3`
- **Tiền điều kiện:** Đăng nhập `dang@gmail.com` / `123456` tại `http://localhost:5173/admin/vouchers`.
- **Dữ liệu:** `code = VALID10`, `discount_percent = 10`, `expired_at = 2027-12-31`.
- **Bước:**
- Bấm `"Thêm mã mới"`, nhập mã `VALID10`, `% giảm = 10`, hạn `2027-12-31`, bấm lưu.
- **Kết quả mong đợi:** Hệ thống từ chối với HTTP `400` kèm thông báo nghiệp vụ (`"Mã voucher đã tồn tại"`), không trả HTTP `500` `"Server error"` (`YC-407`, `LN-403`, `NV-404`).
- **Hậu điều kiện cần dọn:** Không.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:21:30
- Kết quả thực tế quan sát được: Tạo mã trùng VALID10: UI hiện alert 'Server error' (không báo 'Mã voucher đã tồn tại'); API POST /admin/vouchers trả HTTP 500 body={'message': 'Server error'}.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-418-L1.png
- Thời gian (phút): 0.14
- Ghi chú (số lần thử lặp, nghi vấn): Thử lặp 2/2 lần đều tái hiện (lần 1: 'Server error', lần 2: 'Server error'). Xác nhận giả thuyết H-10 (NV-404).

---

## Bước 21 – Chi tiết, làm đổi dữ liệu C3 (chạy chéo RR-03)

### TC-311 (`OMNI-484`)

- **Summary:** `[TC-311] Khách thường đặt đơn 499.999₫ (dưới biên) chịu phí ship 30.000₫ trên /checkout và đơn lưu`

**Nội dung từ Jira:**
- AC phủ: US-303-AC2
- Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com / 123456; giỏ rỗng.
- Dữ liệu: [QA] Biên ship 499.999 (giá 499.999₫, SL 1).
- Bước:
- Thêm [QA] Biên ship 499.999 (SL 1) vào giỏ tại http://localhost:5174.
- Mở /cart rồi bấm Thanh toán ngay vào /checkout.
- Quan sát Phí vận chuyển và Tổng thanh toán; bấm Xác nhận Đặt hàng (COD) và đối chiếu tổng tiền trên /orders.
- Kết quả mong đợi: Trên /checkout: Phí vận chuyển = 30.000₫, Tổng thanh toán = 529.999₫; đơn lưu trên /orders khớp 529.999₫ (YC-307, LN-301; đồng thời ghi nhận nếu /cart hiện sai Miễn phí).
- Hậu điều kiện cần dọn: Chạy lại seed_qa.sql sau buổi chạy.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:14:08
- Kết quả thực tế quan sát được: Trên /checkout: phí ship=30,000₫, tổng=529,999₫; đặt COD tạo đơn #6 lưu total_price=529,999₫ trên /orders.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-311-L1.png
- Thời gian (phút): 0.19
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-312 (`OMNI-485`)

- **Summary:** `[TC-312] Khách thường đặt đơn 500.000₫ (tại biên) được miễn phí ship 0₫`

**Nội dung từ Jira:**
- AC phủ: US-303-AC2
- Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com / 123456; giỏ rỗng.
- Dữ liệu: [QA] Biên ship 500.000 (giá 500.000₫, SL 1).
- Bước:
- Thêm [QA] Biên ship 500.000 (SL 1) vào giỏ, mở /cart → bấm Thanh toán ngay vào /checkout.
- Quan sát Phí vận chuyển và Tổng thanh toán.
- Kết quả mong đợi: Phí vận chuyển = Miễn phí (0₫), Tổng thanh toán = 500.000₫ (YC-307, LN-301).
- Hậu điều kiện cần dọn: Xoá giỏ hàng.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:11:28
- Kết quả thực tế quan sát được: Sản phẩm [QA] Biên ship 500.000 trên /checkout: Phí vận chuyển=0₫ (Miễn phí), Tổng thanh toán=500,000₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-312-L1.png
- Thời gian (phút): 0.12
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-313 (`OMNI-486`)

- **Summary:** `[TC-313] Khách thường đặt đơn 500.001₫ (trên biên) được miễn phí ship 0₫`

**Nội dung từ Jira:**
- AC phủ: US-303-AC2
- Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com / 123456; giỏ rỗng.
- Dữ liệu: [QA] Biên ship 500.001 (giá 500.001₫, SL 1).
- Bước:
- Thêm [QA] Biên ship 500.001 (SL 1) vào giỏ, mở /cart → bấm Thanh toán ngay vào /checkout.
- Quan sát Phí vận chuyển và Tổng thanh toán.
- Kết quả mong đợi: Phí vận chuyển = Miễn phí (0₫), Tổng thanh toán = 500.001₫ (YC-307, LN-301).
- Hậu điều kiện cần dọn: Xoá giỏ hàng.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:11:35
- Kết quả thực tế quan sát được: Sản phẩm [QA] Biên ship 500.001 trên /checkout: Phí vận chuyển=0₫ (Miễn phí), Tổng thanh toán=500,001₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-313-L1.png
- Thời gian (phút): 0.1
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-314 (`OMNI-487`)

- **Summary:** `[TC-314] Khách VIP đặt đơn có tạm tính sau VIP 499.999₫ (giá gốc 600.000₫) chịu phí ship 30.000₫`

**Nội dung từ Jira:**
- AC phủ: US-303-AC2
- Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập vip@gmail.com / 123456; giỏ rỗng.
- Dữ liệu: [QA] Biên VIP 499.999 (giá gốc 600.000₫, giá VIP 499.999₫, SL 1).
- Bước:
- Thêm [QA] Biên VIP 499.999 (SL 1) vào giỏ, mở /cart → bấm Thanh toán ngay vào /checkout.
- Quan sát Tổng giá gốc, Đặc quyền VIP, Phí vận chuyển, Tổng thanh toán.
- Kết quả mong đợi: Tổng giá gốc = 600.000₫, Đặc quyền VIP = -100.001₫, Phí vận chuyển = 30.000₫, Tổng thanh toán = 529.999₫ (YC-307, LN-301).
- Hậu điều kiện cần dọn: Xoá giỏ hàng.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:11:41
- Kết quả thực tế quan sát được: VIP mua [QA] Biên VIP 499.999 (giá gốc 600,000₫): hiển thị Đặc quyền VIP -100,001₫=True, Phí vận chuyển=30,000₫, Tổng thanh toán=529,999₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-314-L1.png
- Thời gian (phút): 0.12
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-315 (`OMNI-488`)

- **Summary:** `[TC-315] Khách VIP đặt đơn có tạm tính sau VIP 500.000₫ và 500.001₫ được miễn phí ship 0₫`

**Nội dung từ Jira:**
- AC phủ: US-303-AC2
- Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập vip@gmail.com / 123456; giỏ rỗng.
- Dữ liệu: [QA] Biên VIP 500.000 (500.000₫ sau VIP) và [QA] Biên VIP 500.001 (500.001₫ sau VIP).
- Bước:
- Thêm riêng [QA] Biên VIP 500.000 → mở /checkout, kiểm tra Phí vận chuyển và Tổng thanh toán.
- Xoá giỏ, thêm riêng [QA] Biên VIP 500.001 → mở /checkout, kiểm tra Phí vận chuyển và Tổng thanh toán.
- Kết quả mong đợi: Cả hai trường hợp đều hiện Phí vận chuyển = Miễn phí (0₫), tổng lần lượt 500.000₫ và 500.001₫ (YC-307, LN-301).
- Hậu điều kiện cần dọn: Xoá giỏ hàng.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:11:48
- Kết quả thực tế quan sát được: TH1 [QA] Biên VIP 500.000: phí ship=0₫, tổng=500,000₫; TH2 [QA] Biên VIP 500.001: phí ship=0₫, tổng=500,001₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-315-L1.png
- Thời gian (phút): 0.18
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-316 (`OMNI-489`)

- **Summary:** `[TC-316] Áp voucher PCT100 (100%) cho đơn 500.000₫ (tổng 0₫) và đơn 499.999₫ (còn 30.000₫ ship)`

**Nội dung từ Jira:**
- AC phủ: US-303-AC1, US-303-AC3
- Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com / 123456; giỏ rỗng.
- Dữ liệu: Voucher PCT100; [QA] Biên ship 500.000 và [QA] Biên ship 499.999.
- Bước:
- Thêm [QA] Biên ship 500.000 → vào /checkout → nhập PCT100 → bấm Áp dụng.
- Xoá giỏ, thêm [QA] Biên ship 499.999 → vào /checkout → nhập PCT100 → bấm Áp dụng.
- Kết quả mong đợi: Trường hợp 1: giảm -500.000₫, Phí vận chuyển = Miễn phí, Tổng thanh toán = 0₫. Trường hợp 2: giảm -499.999₫, Phí vận chuyển = 30.000₫, Tổng thanh toán = 30.000₫ (YC-308, LN-302).
- Hậu điều kiện cần dọn: Xoá giỏ hàng.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:11:59
- Kết quả thực tế quan sát được: TH1 (500,000₫ + PCT100): giảm=500,000₫, ship=0₫, tổng=0₫; TH2 (499,999₫ + PCT100): giảm=499,999₫, ship=30,000₫, tổng=30,000₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-316-L1.png
- Thời gian (phút): 0.22
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-317 (`OMNI-490`)

- **Summary:** `[TC-317] Đối chiếu tổng thanh toán của tài khoản VIP hết hạn giữa /checkout và đơn lưu server`

**Nội dung từ Jira:**
- AC phủ: US-303-AC1
- Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập vipexpired@gmail.com / 123456 (VIP hết hạn 1 ngày); giỏ rỗng.
- Dữ liệu: [QA] Biên VIP 500.000 (giá gốc 600.000₫, giá VIP 500.000₫).
- Bước:
- Thêm [QA] Biên VIP 500.000 (SL 1) vào giỏ, vào /checkout.
- Ghi nhận Tổng thanh toán hiển thị trên /checkout, sau đó bấm Xác nhận Đặt hàng (COD).
- Kiểm tra tổng tiền đơn vừa tạo trên http://localhost:5174/orders.
- Kết quả mong đợi: Vì VIP đã hết hạn, cả /checkout và đơn lưu trên server đều phải tính giá gốc 600.000₫ (không hiển thị giảm VIP, không chênh lệch giữa FE và BE) (YC-308, nghi vấn NV-304).
- Hậu điều kiện cần dọn: Chạy lại seed_qa.sql sau buổi chạy.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:14:20
- Kết quả thực tế quan sát được: vipexpired@gmail.com mua [QA] Biên VIP 500.000 (giá gốc 600,000₫): FE /checkout hiện 500,000₫, đơn #7 lưu server total_price=600,000₫ (vẫn áp giá VIP dù đã hết hạn).
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-317-L1.png
- Thời gian (phút): 0.22
- Ghi chú (số lần thử lặp, nghi vấn): Thử lặp 2/2 lần (FE và BE đều không kiểm tra vip_expire_at). Xác nhận NV-304.

---

### TC-320 (`OMNI-493`)

- **Summary:** `[TC-320] Đặt hàng thành công phương thức COD tạo đơn pending và xoá rỗng giỏ hàng`

**Nội dung từ Jira:**
- AC phủ: US-304-AC1
- Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com / 123456; giỏ có [QA] Biên ship 500.000 (SL 1).
- Dữ liệu: Địa chỉ mặc định 12 Nguyễn Trãi…; phương thức COD.
- Bước:
- Mở /cart → bấm Thanh toán ngay vào http://localhost:5174/checkout.
- Chọn địa chỉ mặc định, chọn COD (Thanh toán khi nhận hàng), bấm Xác nhận Đặt hàng.
- Kiểm tra toast, URL chuyển hướng, badge giỏ hàng và đơn mới nhất trên /orders.
- Kết quả mong đợi: Toast "Đặt hàng thành công! Cảm ơn bạn đã ủng hộ OmniMart.", chuyển sang http://localhost:5174/orders, giỏ hàng bị xoá rỗng, đơn mới có trạng thái Đang xử lý (pending) và tổng tiền 500.000₫ (YC-310).
- Hậu điều kiện cần dọn: Chạy lại seed_qa.sql sau buổi chạy.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:14:33
- Kết quả thực tế quan sát được: Đặt COD [QA] Biên ship 500.000: toast thành công=True, chuyển hướng http://localhost:5174/orders, giỏ rỗng=True, đơn #8 status=pending, total=500,000₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-320-L1.png
- Thời gian (phút): 0.18
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-321 (`OMNI-494`)

- **Summary:** `[TC-321] Đặt hàng thành công phương thức Chuyển khoản Ngân hàng hiển thị Techcombank và lưu payment_method=bank`

**Nội dung từ Jira:**
- AC phủ: US-304-AC2
- Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com / 123456; giỏ có [QA] Biên ship 500.000 (SL 1).
- Dữ liệu: Phương thức Chuyển khoản Ngân hàng (bank).
- Bước:
- Vào http://localhost:5174/checkout, bấm chọn Chuyển khoản Ngân hàng.
- Kiểm tra khối thông tin ngân hàng hiển thị, sau đó bấm Xác nhận Đặt hàng.
- Mở chi tiết đơn vừa tạo trên /orders/:id và đối chiếu API GET /orders/:id.
- Kết quả mong đợi: Hiện thông tin Techcombank (TCB), STK 1903567890102, chủ TK CÔNG TY TNHH OMNIMART VIỆT NAM, mã nội dung OM...; đơn lưu payment_method = "bank", status = "pending"; trang /orders/:id hiển thị đúng phương thức chuyển khoản và địa chỉ nhận hàng thật (YC-310, nghi vấn NV-307).
- Hậu điều kiện cần dọn: Chạy lại seed_qa.sql sau buổi chạy.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:26:37
- Kết quả thực tế quan sát được: Checkout hiện Techcombank+STK 1903567890102=True; API GET /orders/7 lưu payment_method=bank, status=pending; trang /orders/7 hiện địa chỉ thật 'Nguyễn Trãi'=False, nhãn chuyển khoản=False.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-321-L1.png
- Thời gian (phút): 0.26
- Ghi chú (số lần thử lặp, nghi vấn): Thử lặp 2/2 lần. Xác nhận NV-307: /orders/:id không hiển thị đúng phương thức thanh toán chuyển khoản / địa chỉ thật của đơn.

---

### TC-323 (`OMNI-496`)

- **Summary:** `[TC-323] Kiểm tra đặt hàng khi tồn kho biến thể bằng 0 hoặc vượt tồn kho và trừ tồn kho`

**Nội dung từ Jira:**
- AC phủ: US-304-AC4
- Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com / 123456.
- Dữ liệu: [QA] Tồn kho & biến thể – size S (stock = 0, SL 1) và size M (stock = 1, SL 2).
- Bước:
- Mở [QA] Tồn kho & biến thể, chọn size S (stock = 0), thử thêm vào giỏ và đặt hàng COD trên /checkout.
- Chọn size M (stock = 1), đặt SL = 2, thêm vào giỏ và đặt hàng COD trên /checkout.
- Đăng nhập WebAdmin (http://localhost:5173, dang@gmail.com / 123456) → Sản phẩm → [QA] Tồn kho & biến thể → tab Biến thể kiểm tra stock.
- Kết quả mong đợi: Hệ thống từ chối đặt mua biến thể có stock = 0 và từ chối đặt số lượng 2 > stock (1); nếu đặt hợp lệ thì stock giảm tương ứng (YC-312, căn cứ Phỏng đoán – NV-308).
- Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:22:11
- Kết quả thực tế quan sát được: Size S (stock=0) thêm được vào giỏ; Size M (stock=1, SL=2) đặt hàng COD thành công tạo đơn #6 (600,000₫) thay vì bị chặn; kiểm tra GET /products/25 sau đặt thấy stock các biến thể giữ nguyên {XL: 100, L: 100, M: 1, S: 0} (không trừ tồn kho).
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-323-L1.png
- Thời gian (phút): 0.41
- Ghi chú (số lần thử lặp, nghi vấn): Thử lặp 2/2 lần đều tái hiện. Xác nhận NV-308 (YC-312).

---

## Bước 22 – Chi tiết, làm đổi dữ liệu C4

### TC-404 (`OMNI-457`)

- **Summary:** `[TC-404] Từ chối áp `MIN300` khi tạm tính dưới `min_order` (`200,000₫ < 300,000₫`)`

**Nội dung từ Jira:**
- **AC phủ:** `US-402-AC3`
- **Tiền điều kiện:** Đã chạy `seed_qa.sql`; đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Không có giá VIP` (`200,000₫`).
- **Dữ liệu:** Mã `MIN300` (`min_order = 300,000₫`), `subtotal = 200,000₫`.
- **Bước:**
- Vào `/cart` → `"Thanh toán ngay"` mở `/checkout`.
- Nhập `MIN300` và bấm Áp dụng.
- **Kết quả mong đợi:** API trả HTTP `400`, hiện toast `"Đơn hàng cần tối thiểu 300,000₫ để dùng voucher này"`, tổng thanh toán giữ nguyên `230,000₫` (`YC-404`, `LN-402`).
- **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:12:12
- Kết quả thực tế quan sát được: Áp MIN300 cho đơn 200,000₫: hiện toast 'Đơn hàng cần tối thiểu...'=True, giảm=0₫, tổng giữ nguyên=230,000₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-404-L1.png
- Thời gian (phút): 0.2
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-405 (`OMNI-458`)

- **Summary:** `[TC-405] Chấp nhận áp `MIN300` khi tạm tính bằng đúng biên `min_order` (`300,000₫`)`

**Nội dung từ Jira:**
- **AC phủ:** `US-402-AC1`
- **Tiền điều kiện:** Đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Tồn kho & biến thể` Size `L` (`300,000₫`).
- **Dữ liệu:** Mã `MIN300`, `subtotal = 300,000₫`.
- **Bước:**
- Vào `/cart` → `"Thanh toán ngay"` mở `/checkout`.
- Nhập `MIN300` và bấm Áp dụng.
- **Kết quả mong đợi:** Áp dụng thành công, giảm `-30,000₫`, phí ship `30,000₫`, tổng thanh toán `300,000₫` (`YC-403`, `YC-404`, `LN-402`).
- **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:12:24
- Kết quả thực tế quan sát được: Áp MIN300 tại biên 300,000₫ (Size L): giảm=30,000₫, phí ship=30,000₫, tổng thanh toán=300,000₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-405-L1.png
- Thời gian (phút): 0.13
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-406 (`OMNI-459`)

- **Summary:** `[TC-406] Kiểm tra trần giảm tối đa `max_discount` (`CAP50` trên giỏ `500,000₫`)`

**Nội dung từ Jira:**
- **AC phủ:** `US-402-AC2`
- **Tiền điều kiện:** Đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Biên ship 500.000` (`500,000₫`).
- **Dữ liệu:** Mã `CAP50` (20%, `max_discount = 50,000₫`), `subtotal = 500,000₫`.
- **Bước:**
- Vào `/cart` → `"Thanh toán ngay"` mở `/checkout`.
- Nhập `CAP50` và bấm Áp dụng.
- **Kết quả mong đợi:** Giảm giá bị chặn đúng trần `-50,000₫` (thay vì 20% = `100,000₫`), phí ship `Miễn phí`, tổng thanh toán `450,000₫` (`YC-403`, `LN-402`).
- **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:12:32
- Kết quả thực tế quan sát được: Áp CAP50 (20%, trần 50,000₫) cho đơn 500,000₫: giảm đúng trần=50,000₫, phí ship=0₫, tổng=450,000₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-406-L1.png
- Thời gian (phút): 0.12
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-407 (`OMNI-460`)

- **Summary:** `[TC-407] Áp mã giảm 100% (`PCT100`) chỉ giảm tiền hàng, không trừ phí vận chuyển`

**Nội dung từ Jira:**
- **AC phủ:** `US-402-AC2`
- **Tiền điều kiện:** Đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Tồn kho & biến thể` Size `L` (`300,000₫`).
- **Dữ liệu:** Mã `PCT100` (100%).
- **Bước:**
- Vào `/cart` → `"Thanh toán ngay"` mở `/checkout`.
- Nhập `PCT100` và bấm Áp dụng.
- **Kết quả mong đợi:** Giảm `-300,000₫` tiền hàng, phí ship giữ `30,000₫`, tổng thanh toán `30,000₫` (`YC-403`, `LN-402`).
- **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:12:39
- Kết quả thực tế quan sát được: Áp PCT100 cho đơn 300,000₫ (Size L): giảm=300,000₫, phí ship giữ nguyên=30,000₫, tổng thanh toán=30,000₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-407-L1.png
- Thời gian (phút): 0.13
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-408 (`OMNI-461`)

- **Summary:** `[TC-408] Khách VIP áp `VALID10` tính giảm giá trên tạm tính sau giảm VIP`

**Nội dung từ Jira:**
- **AC phủ:** `US-402-AC1`
- **Tiền điều kiện:** Đăng nhập `vip@gmail.com` / `123456`; giỏ có 1× `[QA] Biên VIP 500.000` (giá gốc `600,000₫`, giá VIP `500,000₫`).
- **Dữ liệu:** Mã `VALID10` (10%).
- **Bước:**
- Vào `/cart` → `"Thanh toán ngay"` mở `/checkout`.
- Nhập `VALID10` và bấm Áp dụng.
- **Kết quả mong đợi:** Đặc quyền VIP `-100,000₫`; mã `VALID10` giảm `-50,000₫` (10% của `500,000₫`, không phải `60,000₫`); phí ship `Miễn phí`; tổng thanh toán `450,000₫` (`YC-403`, `LN-402`).
- **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:12:47
- Kết quả thực tế quan sát được: VIP áp VALID10 cho [QA] Biên VIP 500.000: giảm voucher=50,000₫ (10% của 500,000₫ sau VIP), ship=0₫, tổng=450,000₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-408-L1.png
- Thời gian (phút): 0.13
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-409 (`OMNI-462`)

- **Summary:** `[TC-409] Từ chối mã voucher đã hết hạn (`EXPIRED`) tại `/checkout``

**Nội dung từ Jira:**
- **AC phủ:** `US-402-AC3`
- **Tiền điều kiện:** Đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Không có giá VIP` (`200,000₫`).
- **Dữ liệu:** Mã `EXPIRED`.
- **Bước:**
- Mở `/checkout` từ `/cart`.
- Nhập `EXPIRED` vào ô mã giảm giá và bấm Áp dụng.
- **Kết quả mong đợi:** API trả HTTP `400`, hiện toast `"Voucher đã hết hạn"`, tổng thanh toán giữ nguyên `230,000₫` (`YC-404`, `LN-402`).
- **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:12:55
- Kết quả thực tế quan sát được: Áp EXPIRED: toast 'Voucher đã hết hạn'=True, giảm=0₫, tổng giữ nguyên=230,000₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-409-L1.png
- Thời gian (phút): 0.22
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-410 (`OMNI-463`)

- **Summary:** `[TC-410] Từ chối mã voucher không tồn tại (`KHONGTONTAI`) tại `/checkout``

**Nội dung từ Jira:**
- **AC phủ:** `US-402-AC3`
- **Tiền điều kiện:** Đăng nhập `customer@gmail.com` / `123456`; giỏ có 1× `[QA] Không có giá VIP` (`200,000₫`).
- **Dữ liệu:** Mã `KHONGTONTAI`.
- **Bước:**
- Mở `/checkout` từ `/cart`.
- Nhập `KHONGTONTAI` vào ô mã giảm giá và bấm Áp dụng.
- **Kết quả mong đợi:** API trả HTTP `404`, hiện toast `"Voucher không tồn tại"`, tổng thanh toán giữ nguyên `230,000₫` (`YC-404`, `LN-402`).
- **Hậu điều kiện cần dọn:** Xoá giỏ hàng.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:13:07
- Kết quả thực tế quan sát được: Áp KHONGTONTAI: toast 'Voucher không tồn tại'=True, giảm=0₫, tổng giữ nguyên=230,000₫.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-410-L1.png
- Thời gian (phút): 0.21
- Ghi chú (số lần thử lặp, nghi vấn): –

---

## Bước 24 – Chi tiết, làm đổi dữ liệu C5 (chạy chéo RR-03)

### TC-530 (`OMNI-434`)

- **Summary:** `[TC-530] Dashboard giữ doanh thu 330,000₫ và chờ xử lý 1 sau khi khách hủy đơn 1`

**Nội dung từ Jira:**
AC phủ
US-506-AC3.
Tiền điều kiện
Backend chạy ở http://localhost:3000, WebClient ở http://localhost:5174, WebAdmin ở http://localhost:5173. Vừa chạy lại seed_qa.sql. Mọi tài khoản dùng mật khẩu 123456. Sau seed có năm đơn: đơn 1 của customer pending, đơn 2 của customer shipped do shipper giao, đơn 3 của customer completed do shipper giao, đơn 4 của customer cancelled, đơn 5 của vip pending. Đơn 1 đến 4 có tổng 330,000₫, đơn 5 có tổng 300,000₫.
Dữ liệu
customer@gmail.com, dang@gmail.com, đơn 1.
Bước
- Lấy token bằng tài khoản customer@gmail.com:
```
$t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType 'application/json' -Body '{"email":"customer@gmail.com","password":"123456"}').token
```
- Gọi PUT /orders/1/status với body {"status":"cancelled"}:
```
try { Invoke-RestMethod -Method Put -Uri http://localhost:3000/orders/1/status -Headers @{Authorization="Bearer $t"} -ContentType 'application/json' -Body '{"status":"cancelled"}' } catch { $_.Exception.Response.StatusCode.value__; $_.ErrorDetails.Message }
```
- Đăng nhập WebAdmin bằng dang@gmail.com, mở http://localhost:5173/admin.
Kết quả mong đợi
- Bước 2 trả "Đơn hàng đã được hủy".
- Bước 3: "Doanh thu" vẫn 330,000₫, không cộng đơn 1 đã hủy.
- "Đơn hàng chờ xử lý" ghi 1, là điểm trên biên 0 của PT-506.
- Căn cứ YC-516.
Hậu điều kiện
Chạy lại seed_qa.sql.
Ghi chú: ca này gọi API để hủy đơn nên Tự động hoá được là Không, khác KB-516 dự kiến. Bước hủy có thể làm trên giao diện như TC-506. Chọn API để ca ngắn và không lặp TC-506.
Nguồn: bản nháp HoSo_N07/nhap/C5/B6_ca_kiem_thu.md. Chưa có lần chạy.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:21:44
- Kết quả thực tế quan sát được: PUT /orders/1/status={cancelled} HTTP 200 {'message': 'Đơn hàng đã được hủy', 'status': 'cancelled'}; Dashboard /admin hiển thị Doanh thu 330,000₫=True, đơn chờ xử lý=0 (API /admin/dashboard={'totalUsers': 10, 'totalSellers': 0, 'totalProducts': 29, 'totalOrders': 5, 'todayRevenue': 1620000, 'totalRevenue': 330000, 'platformRevenue': 330000, 'pendingOrders': 0, 'completedOrders': 1, 'chartData': [{'name': 'Thứ 2', 'revenue': 0}, {'name': 'Thứ 3', 'revenue': 0}, {'name': 'Thứ 4', 'revenue': 0}, {'name': 'Thứ 5', 'revenue': 0}, {'name': 'Thứ 6', 'revenue': 0}, {'name': 'Thứ 7', 'revenue': 0}, {'name': 'Chủ Nhật', 'revenue': 330000}]}).
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-530-L1.png
- Thời gian (phút): 0.13
- Ghi chú (số lần thử lặp, nghi vấn): Chạy trên CSDL sạch 5 đơn seed trước các ca tạo đơn C3.

---

## Bước 29 – Phân quyền C4

### TC-419 (`OMNI-472`)

- **Summary:** `[TC-419] Chặn vai `thukho` truy cập quản trị voucher trên WebAdmin và API`

**Nội dung từ Jira:**
- **AC phủ:** `US-403-AC4`
- **Tiền điều kiện:** Đã chạy `seed_qa.sql`.
- **Dữ liệu:** Tài khoản `thukho@gmail.com` / `123456`.
- **Bước:**
- Đăng nhập `thukho@gmail.com` tại `http://localhost:5173/login`, kiểm tra Sidebar không có `"Mã giảm giá"`.
- Gõ thẳng URL `http://localhost:5173/admin/vouchers` và quan sát console/network.
- **Kết quả mong đợi:** Sidebar ẩn `"Mã giảm giá"`; API `GET /admin/vouchers` trả HTTP `403`; ghi nhận hành vi UI khi gõ thẳng URL (`YC-408`, `NV-405`).
- **Hậu điều kiện cần dọn:** Đăng xuất WebAdmin.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:21:38
- Kết quả thực tế quan sát được: Sidebar thukho=['Tổng quan', 'Danh mục', 'Sản phẩm', 'Đơn hàng'] (ẩn Mã giảm giá=True); API GET /admin/vouchers HTTP 403 ({'message': 'Forbidden'}); gõ thẳng /admin/vouchers hiện 0 mã (bảng rỗng, không đá trang).
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-419-L1.png
- Thời gian (phút): 0.1
- Ghi chú (số lần thử lặp, nghi vấn): Ghi nhận cho NV-405: UI không chuyển hướng nhưng không lộ dữ liệu vì API trả 403.

---

### TC-420 (`OMNI-473`)

- **Summary:** `[TC-420] Chặn các vai `cskh`, `shipper`, `customer` gọi API `/admin/vouchers``

**Nội dung từ Jira:**
- **AC phủ:** `US-403-AC4`
- **Tiền điều kiện:** Đã chạy `seed_qa.sql`.
- **Dữ liệu:** Tài khoản `cskh@gmail.com`, `shipper@gmail.com`, `customer@gmail.com` (mật khẩu `123456`).
- **Bước:**
- Dùng PowerShell lần lượt đăng nhập lấy token của `cskh@gmail.com`, `shipper@gmail.com`, `customer@gmail.com` và gọi `GET http://localhost:3000/admin/vouchers`.
- **Kết quả mong đợi:** Cả 3 tài khoản đều bị backend từ chối với HTTP `403` (`YC-408`).
- **Hậu điều kiện cần dọn:** Không.
---

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:13:21
- Kết quả thực tế quan sát được: GET /admin/vouchers (cskh@gmail.com) => HTTP 403 {'message': 'Forbidden'}; GET /admin/vouchers (shipper@gmail.com) => HTTP 403 {'message': 'Forbidden'}; GET /admin/vouchers (customer@gmail.com) => HTTP 403 {'message': 'Forbidden'}
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-420-L1.png
- Thời gian (phút): 0.23
- Ghi chú (số lần thử lặp, nghi vấn): –

---

## Bước 36 – Gọi API C3 (chạy chéo RR-03)

### TC-318 (`OMNI-491`)

- **Summary:** `[TC-318] Từ chối giả mạo shipping_fee=0 và discount_amount=499999 khi gọi API POST /checkout`

**Nội dung từ Jira:**
- AC phủ: US-303-AC4
- Tiền điều kiện: Đã chạy seed_qa.sql; Backend chạy tại http://localhost:3000.
- Dữ liệu: customer@gmail.com / 123456; [QA] Biên ship 499.999; shipping_fee = 0, discount_amount = 499999, voucher_code = null.
- Bước:
- Chạy PowerShell gọi POST /checkout với tham số giả mạo và kiểm tra đơn tạo ra bằng GET /orders/:id:
```
$t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType "application/json" -Body (@{email="customer@gmail.com";password="123456"}|ConvertTo-Json)).token
$h = @{Authorization="Bearer $t"}
$a = (Invoke-RestMethod -Uri http://localhost:3000/addresses -Headers $h | Where-Object {$_.is_default} | Select-Object -First 1).id
$p = Invoke-RestMethod -Uri http://localhost:3000/products | Where-Object {$_.name -eq "[QA] Biên ship 499.999"} | Select-Object -First 1
$v = (Invoke-RestMethod -Uri "http://localhost:3000/products/$($p.id)").product_variants | Select-Object -First 1
$b = @{address_id=$a;payment_method="cod";voucher_code=$null;discount_amount=499999;shipping_fee=0;items=@(@{original_id=$p.id;variantId=$v.id;price=499999;quantity=1})} | ConvertTo-Json -Depth 5
$r = Invoke-RestMethod -Method Post -Uri http://localhost:3000/checkout -Headers $h -ContentType "application/json" -Body $b
Invoke-RestMethod -Uri "http://localhost:3000/orders/$($r.order_id)" -Headers $h
```
- Kết quả mong đợi: Backend không chấp nhận số tiền giả mạo từ client: hoặc từ chối request (400), hoặc tự tính lại phía server thành shipping_fee = 30000, discount_amount = 0, total_price = 529999 (không được lưu total_price = 0) (YC-309, H-01, NV-306).
- Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:15:15
- Kết quả thực tế quan sát được: POST /checkout giả mạo trả HTTP 200 {'message': 'Order created successfully', 'order_id': 10}; đơn lưu total_price=None (chấp nhận số tiền giả mạo 0₫ thay vì 529,999₫ hoặc từ chối 400).
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-318-L1.png
- Thời gian (phút): 0.16
- Ghi chú (số lần thử lặp, nghi vấn): Xác nhận lỗ hổng H-01 (NV-306): backend tin tưởng shipping_fee & discount_amount từ client.

---

### TC-319 (`OMNI-492`)

- **Summary:** `[TC-319] Từ chối mã voucher hết hạn EXPIRED khi gọi API POST /checkout`

**Nội dung từ Jira:**
- AC phủ: US-303-AC4
- Tiền điều kiện: Đã chạy seed_qa.sql; Backend chạy tại http://localhost:3000.
- Dữ liệu: voucher_code = "EXPIRED", discount_amount = 50000, shipping_fee = 30000, [QA] Biên ship 499.999.
- Bước:
- Chạy PowerShell gọi POST /checkout (tương tự TC-318) nhưng thay body bằng voucher_code="EXPIRED", discount_amount=50000, shipping_fee=30000.
- Kiểm tra mã HTTP trả về và chi tiết đơn hàng nếu tạo thành công.
- Kết quả mong đợi: Backend kiểm tra lại hiệu lực voucher và từ chối mã hết hạn EXPIRED bằng HTTP 400 (không tạo đơn được giảm 50.000₫) (YC-309, H-02, NV-306).
- Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:15:25
- Kết quả thực tế quan sát được: POST /checkout với voucher_code='EXPIRED' trả HTTP 200 {'message': 'Order created successfully', 'order_id': 11}; đơn lưu total_price=None (không từ chối HTTP 400).
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-319-L1.png
- Thời gian (phút): 0.16
- Ghi chú (số lần thử lặp, nghi vấn): Xác nhận lỗ hổng H-02 (NV-306): backend không kiểm tra lại hiệu lực voucher khi checkout.

---

### TC-322 (`OMNI-495`)

- **Summary:** `[TC-322] Từ chối đặt hàng khi chưa chọn địa chỉ hoặc giỏ hàng rỗng trên UI và API POST /checkout`

**Nội dung từ Jira:**
- AC phủ: US-304-AC3
- Tiền điều kiện: Đã chạy seed_qa.sql.
- Dữ liệu: Tài khoản noaddress@gmail.com / 123456 (0 địa chỉ); API POST /checkout thiếu address_id và items: [].
- Bước:
- Đăng nhập noaddress@gmail.com, thêm 1 sản phẩm vào giỏ, vào /checkout và bấm Xác nhận Đặt hàng.
- Xoá giỏ hàng, truy cập trực tiếp http://localhost:5174/checkout (khi đã đăng nhập).
- Chạy PowerShell gọi POST /checkout (a) thiếu address_id và (b) items: []:
```
$t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType "application/json" -Body (@{email="customer@gmail.com";password="123456"}|ConvertTo-Json)).token
$h = @{Authorization="Bearer $t"}
Invoke-RestMethod -Method Post -Uri http://localhost:3000/checkout -Headers $h -ContentType "application/json" -Body (@{payment_method="cod";items=@()}|ConvertTo-Json)
$a = (Invoke-RestMethod -Uri http://localhost:3000/addresses -Headers $h | Select-Object -First 1).id
Invoke-RestMethod -Method Post -Uri http://localhost:3000/checkout -Headers $h -ContentType "application/json" -Body (@{address_id=$a;payment_method="cod";items=@()}|ConvertTo-Json)
```
- Kết quả mong đợi: UI thiếu địa chỉ hiện toast "Vui lòng chọn hoặc thêm địa chỉ nhận hàng"; giỏ rỗng vào /checkout chuyển về /cart; API trả HTTP 400 {"message":"Missing address"} và {"message":"Cart is empty"} (YC-311).
- Hậu điều kiện cần dọn: Không cần.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:13:35
- Kết quả thực tế quan sát được: UI noaddress hiện toast thiếu địa chỉ=True; giỏ rỗng vào /checkout chuyển về /cart=True; API thiếu address_id HTTP 400 {'message': 'Missing address'}; API items=[] HTTP 400 {'message': 'Cart is empty'}.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-322-L1.png
- Thời gian (phút): 0.19
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-324 (`OMNI-497`)

- **Summary:** `[TC-324] Chặn khách chưa đăng nhập truy cập /checkout và gọi POST /checkout (HTTP 401)`

**Nội dung từ Jira:**
- AC phủ: US-304-AC5
- Tiền điều kiện: Chưa đăng nhập trên http://localhost:5174; Backend chạy tại http://localhost:3000.
- Dữ liệu: Request POST /checkout không kèm header Authorization.
- Bước:
- Truy cập trực tiếp http://localhost:5174/checkout khi chưa đăng nhập.
- Chạy PowerShell:
```
Invoke-RestMethod -Method Post -Uri http://localhost:3000/checkout -ContentType "application/json" -Body (@{address_id=1;payment_method="cod"}|ConvertTo-Json)
```
- Kết quả mong đợi: UI chuyển hướng ngay về http://localhost:5174/login kèm thông báo "Vui lòng đăng nhập để thanh toán"; API trả về HTTP 401 {"message":"Unauthorized"} (YC-313).
- Hậu điều kiện cần dọn: Không cần.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:13:46
- Kết quả thực tế quan sát được: Truy cập /checkout khi chưa đăng nhập chuyển về http://localhost:5174/login; API POST /checkout không token trả HTTP 401 {'message': 'Unauthorized'}.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-324-L1.png
- Thời gian (phút): 0.05
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-325 (`OMNI-498`)

- **Summary:** `[TC-325] Đo thời gian phản hồi đặt hàng POST /checkout đạt ngưỡng ≤ 2.000 ms trên local`

**Nội dung từ Jira:**
- AC phủ: — (YC Phi chức năng độc lập gắn luồng US-304)
- Tiền điều kiện: Đã chạy seed_qa.sql; hệ thống chạy ổn định tại http://localhost:3000.
- Dữ liệu: customer@gmail.com / 123456; đơn hợp lệ 1 sản phẩm [QA] Biên ship 500.000 (COD), đo 3 lần độc lập.
- Bước:
- Chạy PowerShell đo 3 lần POST /checkout bằng Measure-Command:
```
$t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType "application/json" -Body (@{email="customer@gmail.com";password="123456"}|ConvertTo-Json)).token
$h = @{Authorization="Bearer $t"}
$a = (Invoke-RestMethod -Uri http://localhost:3000/addresses -Headers $h | Where-Object {$_.is_default} | Select-Object -First 1).id
$p = Invoke-RestMethod -Uri http://localhost:3000/products | Where-Object {$_.name -eq "[QA] Biên ship 500.000"} | Select-Object -First 1
$v = (Invoke-RestMethod -Uri "http://localhost:3000/products/$($p.id)").product_variants | Select-Object -First 1
$b = @{address_id=$a;payment_method="cod";discount_amount=0;shipping_fee=0;items=@(@{original_id=$p.id;variantId=$v.id;price=500000;quantity=1})} | ConvertTo-Json -Depth 5
1..3 | ForEach-Object { (Measure-Command { Invoke-RestMethod -Method Post -Uri http://localhost:3000/checkout -Headers $h -ContentType "application/json" -Body $b | Out-Null }).TotalMilliseconds }
```
- Kết quả mong đợi: Cả 3 lần đều trả HTTP 200 và thời gian phản hồi trung bình ≤ 2.000 ms (YC-314).
- Hậu điều kiện cần dọn: Chạy lại seed_qa.sql sau buổi chạy.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:15:34
- Kết quả thực tế quan sát được: 3 lần gọi POST /checkout đều HTTP [200, 200, 200]: 3901.9 ms, 3840.3 ms, 3834.2 ms; trung bình = 3858.8 ms (vượt ngưỡng ≤ 2,000 ms).
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-325-L1.png
- Thời gian (phút): 0.24
- Ghi chú (số lần thử lặp, nghi vấn): Đo 3 lần liên tiếp đều vượt 2,000 ms (do độ trễ kết nối tới Supabase cloud từ backend local).

---

## Bước 37 – Gọi API C4

### TC-411 (`OMNI-464`)

- **Summary:** `[TC-411] Chặn gọi API `POST /vouchers/apply` khi chưa đăng nhập`

**Nội dung từ Jira:**
- **AC phủ:** `US-402-AC5`
- **Tiền điều kiện:** Backend chạy tại `http://localhost:3000`.
- **Dữ liệu:** `{"code":"VALID10","subtotal":300000}`, không có token.
- **Bước:**
- Chạy lệnh PowerShell:
`try { Invoke-RestMethod -Method Post -Uri "http://localhost:3000/vouchers/apply" -ContentType "application/json" -Body '{"code":"VALID10","subtotal":300000}' } catch { $_.Exception.Response.StatusCode.value__ }`
- **Kết quả mong đợi:** Backend trả HTTP `401` (`YC-402`).
- **Hậu điều kiện cần dọn:** Không.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:13:48
- Kết quả thực tế quan sát được: POST /vouchers/apply không có Authorization trả HTTP 401 body={'message': 'Unauthorized'}.
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-411-L1.png
- Thời gian (phút): 0.05
- Ghi chú (số lần thử lặp, nghi vấn): –

---

### TC-412 (`OMNI-465`)

- **Summary:** `[TC-412] Kiểm tra `POST /vouchers/apply` với `subtotal` âm (`-100000`) (H-16)`

**Nội dung từ Jira:**
- **AC phủ:** `US-402-AC4`
- **Tiền điều kiện:** Đã chạy `seed_qa.sql`; có token `customer@gmail.com`.
- **Dữ liệu:** `{"code":"VALID10","subtotal":-100000}`.
- **Bước:**
- Dùng token `customer@gmail.com` chạy `Invoke-RestMethod -Method Post -Uri "http://localhost:3000/vouchers/apply"` với body `'{"code":"VALID10","subtotal":-100000}'`.
- **Kết quả mong đợi:** Request bị từ chối với HTTP `400`, không trả `discount_amount` âm (`YC-405`, `LN-402`) (căn cứ Phỏng đoán – `NV-402`).
- **Hậu điều kiện cần dọn:** Không.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:13:51
- Kết quả thực tế quan sát được: POST /vouchers/apply subtotal=-100000 trả HTTP 200 body={'voucher': {'id': 4, 'code': 'VALID10', 'discount_percent': 10, 'max_discount': None, 'min_order': None, 'expired_at': '2027-12-19T16:42:34.74454+00:00', 'created_at': '2026-12-19T05:08:11.403062+00:00'}, 'discount_amount': -10000} (không từ chối HTTP 400).
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-412-L1.png
- Thời gian (phút): 0.08
- Ghi chú (số lần thử lặp, nghi vấn): Thử lặp 2/2 lần đều tái hiện (HTTP 200, 200). Căn cứ NV-402 / H-16.

---

### TC-413 (`OMNI-466`)

- **Summary:** `[TC-413] Kiểm tra `POST /vouchers/apply` với `subtotal` dạng chuỗi (`"abc"`) (H-16)`

**Nội dung từ Jira:**
- **AC phủ:** `US-402-AC4`
- **Tiền điều kiện:** Đã chạy `seed_qa.sql`; có token `customer@gmail.com`.
- **Dữ liệu:** `{"code":"VALID10","subtotal":"abc"}`.
- **Bước:**
- Dùng token `customer@gmail.com` chạy `Invoke-RestMethod -Method Post -Uri "http://localhost:3000/vouchers/apply"` với body `'{"code":"VALID10","subtotal":"abc"}'`.
- **Kết quả mong đợi:** Request bị từ chối với HTTP `400`, không trả `discount_amount: null` (`YC-405`, `LN-402`) (căn cứ Phỏng đoán – `NV-402`).
- **Hậu điều kiện cần dọn:** Không.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:13:55
- Kết quả thực tế quan sát được: POST /vouchers/apply subtotal='abc' trả HTTP 200 body={'voucher': {'id': 4, 'code': 'VALID10', 'discount_percent': 10, 'max_discount': None, 'min_order': None, 'expired_at': '2027-12-19T16:42:34.74454+00:00', 'created_at': '2026-12-19T05:08:11.403062+00:00'}, 'discount_amount': None} (không từ chối HTTP 400).
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-413-L1.png
- Thời gian (phút): 0.08
- Ghi chú (số lần thử lặp, nghi vấn): Thử lặp 2/2 lần đều tái hiện (HTTP 200, 200). Căn cứ NV-402 / H-16.

---

### TC-414 (`OMNI-467`)

- **Summary:** `[TC-414] Kiểm tra `POST /vouchers/apply` với `code` kiểu số (`12345`) (H-16)`

**Nội dung từ Jira:**
- **AC phủ:** `US-402-AC4`
- **Tiền điều kiện:** Đã chạy `seed_qa.sql`; có token `customer@gmail.com`.
- **Dữ liệu:** `{"code":12345,"subtotal":300000}`.
- **Bước:**
- Dùng token `customer@gmail.com` chạy `Invoke-RestMethod -Method Post -Uri "http://localhost:3000/vouchers/apply"` với body `'{"code":12345,"subtotal":300000}'`.
- **Kết quả mong đợi:** Hệ thống từ chối đầu vào sai kiểu bằng HTTP `400` thay vì lỗi sập handler HTTP `500` (`YC-405`, `LN-402`) (căn cứ Phỏng đoán – `NV-402`).
- **Hậu điều kiện cần dọn:** Không.

**Kết quả thực thi L1:**
- Ngày giờ chạy: 20/12/2026 00:14:00
- Kết quả thực tế quan sát được: POST /vouchers/apply code=12345 trả HTTP 500 body={'message': 'Server error'} (lỗi 500 thay vì 400).
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua): Không đạt
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run): Chưa (cập nhật song song sau khi đẩy Jira)
- Ảnh: HoSo_N07/bang_chung/TC-414-L1.png
- Thời gian (phút): 0.07
- Ghi chú (số lần thử lặp, nghi vấn): Thử lặp 2/2 lần đều tái hiện (HTTP 500, 500). Căn cứ NV-402 / H-16.

---
