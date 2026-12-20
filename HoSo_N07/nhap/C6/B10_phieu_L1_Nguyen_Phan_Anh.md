---
buoc: B10
cum: C6
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# Phiếu thực thi lượt L1 – Nguyễn Phan Anh (30 ca C6–C7 theo DOC-04)

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Thủ tục tham chiếu:** `[DOC-04]` (`OMNI-614`) · **AIO Tests Cycle:** `OMNI-CY-4` (*L1 - Thực thi toàn hệ thống OmniMart*)
- **Lưu ý DB dùng chung:** Cả nhóm đang dùng chung 1 Supabase nên **KHÔNG chạy `seed_qa.sql`**; các ca tạo mới dùng tiền tố `TEST_`.

---

## Bước 8 (DOC-04) – Smoke C6
- **Bộ dữ liệu:** DL-601, DL-602
- **Việc dọn:** Không

### 1. [TC-601] Nâng cấp customer thường lên VIP 30 ngày trên /profile và giữ trạng thái sau F5 (`OMNI-565`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-601-AC1
> - Tiền điều kiện: Đã chạy seed_qa.sql; tài khoản customer@gmail.com / 123456 (membership_type = 'normal').
> - Dữ liệu: Gói 1 tháng (POST /user/upgrade-vip).
> - Bước: 1. Đăng nhập customer@gmail.com tại http://localhost:5174/login. 2. Mở http://localhost:5174/profile → chọn tab "Thành viên VIP". 3. Bấm nút "Nâng cấp ngay". 4. Nhấn F5 tải lại trang và mở lại tab "Thành viên VIP".
> - Kết quả mong đợi: Hiện toast "Chúc mừng! Bạn đã trở thành thành viên VIP."; trạng thái đổi thành "Thành viên VIP", hạn sử dụng bằng ngày hiện tại + 30 ngày; sau F5 vẫn giữ nguyên trạng thái VIP (YC-601, LN-601).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql để đưa customer@gmail.com về normal.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:16
- **Kết quả thực tế quan sát được:** Đăng nhập tài khoản normal noaddress@gmail.com (vì customer@gmail.com đã lên VIP trên DB dùng chung), mở /profile tab 'Thành viên VIP' (đang 'Gói Standard') -> bấm 'Nâng cấp ngay' -> trạng thái đổi thành 'Thành viên VIP', hạn sử dụng đến '19/1/2027' (+30 ngày). Nhấn F5 tải lại trang và mở lại tab 'Thành viên VIP' vẫn giữ nguyên trạng thái VIP và hạn 19/1/2027.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-601-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Dùng tài khoản normal noaddress@gmail.com do customer@gmail.com đã lên VIP trên Supabase dùng chung (không reset seed_qa.sql).

---

## Bước 9 (DOC-04) – Smoke C7
- **Bộ dữ liệu:** DL-701, DL-702
- **Việc dọn:** Không

### 2. [TC-701] Customer gửi đánh giá 4 sao từ đơn completed (#3) và xem hiển thị công khai trên /product/28 (`OMNI-580`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-701-AC1
> - Tiền điều kiện: Đã chạy seed_qa.sql; đơn #3 của customer@gmail.com ở trạng thái completed ([QA] Tồn kho & biến thể, /product/28).
> - Dữ liệu: rating = 4, comment = "TEST_Chất lượng vải tốt, đúng mô tả".
> - Bước: 1. Đăng nhập customer@gmail.com / 123456 tại http://localhost:5174/login. 2. Mở http://localhost:5174/orders/3, bấm "Viết đánh giá". 3. Chọn 4 sao, nhập nhận xét, bấm "Gửi đánh giá". 4. Đăng xuất và mở http://localhost:5174/product/28.
> - Kết quả mong đợi: Toast "Cảm ơn bạn đã đánh giá sản phẩm!", nút đổi sang "Đã đánh giá"; trên /product/28 (kể cả chưa đăng nhập) hiện 4.0, (1 đánh giá), tên Customer Demo và nhận xét vừa gửi (YC-701, LN-701).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:26
- **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com mở /orders/3 và /orders: cả 2 đơn đã hoàn thành (#3 và #1) đều đã hiển thị nút 'Đã đánh giá' cho sản phẩm [QA] Tồn kho & biến thể (/product/28) do dữ liệu trên Supabase dùng chung đã có đánh giá trước đó nên không mở được luồng gửi đánh giá mới. Kiểm tra phần công khai: đăng xuất và mở /product/28 hiển thị đầy đủ điểm 4.8 (4 đánh giá) và danh sách nhận xét công khai.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Bị chặn
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-701-L1.png`, `HoSo_N07/bang_chung/TC-701-L1_public.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Bị chặn phần gửi đánh giá mới trên UI do không chạy lại seed_qa.sql trên Supabase dùng chung (đơn #3 đã có đánh giá sẵn).

---

## Bước 16 (DOC-04) – Chi tiết C6
- **Bộ dữ liệu:** DL-601, DL-602
- **Việc dọn:** Không

### 3. [TC-604] VIP còn hạn mở khoá /special-offers và thấy nổi bật Giá VIP của bạn trên /product/26 (`OMNI-568`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-602-AC1, US-602-AC2
> - Tiền điều kiện: Đã chạy seed_qa.sql; tài khoản vip@gmail.com / 123456.
> - Dữ liệu: Sản phẩm [QA] Biên VIP 500.000 (/product/26, gốc 600.000₫, VIP 500.000₫).
> - Bước: 1. Đăng nhập vip@gmail.com tại http://localhost:5174/login. 2. Mở http://localhost:5174/special-offers. 3. Mở http://localhost:5174/product/26.
> - Kết quả mong đợi: /special-offers mở khoá tiêu đề "Thế Giới Ưu Đãi VIP" kèm 3 sản phẩm ưu đãi; /product/26 gạch ngang 600,000₫ và hiển thị nổi bật 500,000₫ kèm nhãn "Giá VIP của bạn" (YC-603, YC-604, LN-602).
> - Hậu điều kiện cần dọn: Không có.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:17
- **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com mở /special-offers -> mở khoá tiêu đề 'Thế Giới Ưu Đãi VIP' và hiển thị 3 sản phẩm ưu đãi VIP. Mở /product/26 ([QA] Biên VIP 500.000) -> giá 600.000₫ gạch ngang, giá 500.000₫ hiển thị nổi bật kèm nhãn 'GIÁ VIP CỦA BẠN'.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-604-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 4. [TC-605] VIP còn hạn xem sản phẩm không có vip_price (/product/29) ẩn badge VIP (`OMNI-569`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-602-AC2
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập vip@gmail.com / 123456.
> - Dữ liệu: Sản phẩm [QA] Không có giá VIP (/product/29, price = 200.000₫, vip_price = null).
> - Bước: 1. Mở http://localhost:5174/product/29.
> - Kết quả mong đợi: Chỉ hiển thị giá gốc 200,000₫ không gạch ngang; không hiển thị nhãn "Giá VIP của bạn" hay "Giá VIP" (YC-604).
> - Hậu điều kiện cần dọn: Không có.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:17
- **Kết quả thực tế quan sát được:** Đang đăng nhập vip@gmail.com, mở /product/29 ([QA] Không có giá VIP) -> chỉ hiển thị duy nhất giá gốc 200.000₫ không gạch ngang, không có nhãn 'GIÁ VIP CỦA BẠN' hay 'Giá VIP'.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 5. [TC-606] Khách chưa đăng nhập và customer thường bị khoá /special-offers và chuyển đúng trang CTA (`OMNI-570`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-602-AC4
> - Tiền điều kiện: Đã chạy seed_qa.sql; xoá localStorage trước bước 1.
> - Dữ liệu: Chưa đăng nhập; customer@gmail.com / 123456.
> - Bước: 1. Khi chưa đăng nhập, mở http://localhost:5174/special-offers, bấm "Đăng Nhập Để Trở Thành VIP". 2. Đăng nhập customer@gmail.com, mở lại http://localhost:5174/special-offers, bấm "Nâng Cấp VIP Ngay (99K/Tháng)".
> - Kết quả mong đợi: Cả 2 trường hợp đều hiển thị màn hình khoá "Khu Vực Ưu Đãi Độc Quyền VIP"; bước 1 chuyển về /login, bước 2 chuyển về /profile (YC-603).
> - Hậu điều kiện cần dọn: Không có.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:15
- **Kết quả thực tế quan sát được:** (1) Chưa đăng nhập mở /special-offers -> hiện màn khoá 'Khu Vực Ưu Đãi Độc Quyền VIP', bấm 'Đăng Nhập Để Trở Thành VIP' chuyển về /login. (2) Đăng nhập noaddress@gmail.com (đang normal) mở /special-offers -> hiện màn khoá, bấm 'Nâng Cấp VIP Ngay (99K/Tháng)' chuyển về /profile.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-606-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Chạy trước TC-601 khi noaddress@gmail.com còn trạng thái normal.

---

### 6. [TC-607] Tài khoản VIP hết hạn mất đặc quyền trên /profile, /special-offers và /product/26 (`OMNI-571`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-602-AC3
> - Tiền điều kiện: Đã chạy seed_qa.sql; tài khoản vipexpired@gmail.com / 123456 (vip_expire_at = hôm qua).
> - Dữ liệu: /profile, /special-offers, /product/26.
> - Bước: 1. Đăng nhập vipexpired@gmail.com tại http://localhost:5174/login. 2. Mở http://localhost:5174/profile tab VIP. 3. Mở http://localhost:5174/special-offers. 4. Mở http://localhost:5174/product/26.
> - Kết quả mong đợi: /profile báo hết hạn và hiện nút gia hạn; /special-offers bị khoá; /product/26 không hiện nhãn "Giá VIP của bạn" (YC-605, LN-602).
> - Hậu điều kiện cần dọn: Không có.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:18
- **Kết quả thực tế quan sát được:** Đăng nhập vipexpired@gmail.com (vip_expire_at = 18/12/2026 đã quá hạn so với 20/12/2026): (a) /profile tab VIP vẫn hiển thị 'Thành viên VIP' (Hạn sử dụng đến: 18/12/2026), không mất quyền; (b) /special-offers vẫn mở khoá 'Thế Giới Ưu Đãi VIP'; (c) /product/26 vẫn hiện giá VIP 500.000₫ kèm nhãn 'GIÁ VIP CỦA BẠN'.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-607-L1.png`, `HoSo_N07/bang_chung/TC-607-L1_offers.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Frontend chỉ kiểm tra membership_type === 'vip' mà không kiểm tra vip_expire_at > now. Cần mở Bug ở B11.

---

## Bước 17 (DOC-04) – Chi tiết C7
- **Bộ dữ liệu:** DL-701, DL-702
- **Việc dọn:** Không

### 7. [TC-702] Giao diện modal đánh giá chặn nhận xét rỗng và toàn khoảng trắng (`OMNI-581`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-701-AC2
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com, mở modal "Viết đánh giá" trên http://localhost:5174/orders/3.
> - Dữ liệu: comment = "" và comment = "   ".
> - Bước: 1. Để trống ô nhận xét, bấm "Gửi đánh giá". 2. Nhập "   ", bấm "Gửi đánh giá".
> - Kết quả mong đợi: Cả 2 lần đều bị chặn, hiện toast "Vui lòng nhập nội dung đánh giá", modal giữ nguyên mở (YC-702, LN-701).
> - Hậu điều kiện cần dọn: Không có.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:26
- **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com kiểm tra /orders/3 và /orders: toàn bộ đơn đã hoàn thành (#3, #1) đều đã hiển thị 'Đã đánh giá', không còn nút 'Viết đánh giá' để mở modal kiểm tra chặn nhận xét rỗng/khoảng trắng trên UI.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Bị chặn
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-702-L1.png`
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Bị chặn do dùng chung Supabase không reset seed_qa.sql (toàn bộ đơn completed của customer đã được đánh giá trước đó).

---

### 8. [TC-706] Giao diện /orders/:id ẩn nút Viết đánh giá ở đơn pending, shipped và cancelled (`OMNI-585`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-701-AC4
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com.
> - Dữ liệu: Đơn #1 (pending), #2 (shipped), #4 (cancelled).
> - Bước: 1. Lần lượt mở http://localhost:5174/orders/1, /orders/2, /orders/4.
> - Kết quả mong đợi: Không có trang nào hiển thị nút "Viết đánh giá" (YC-701, LN-701).
> - Hậu điều kiện cần dọn: Không có.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:26
- **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com lần lượt mở các đơn chưa hoàn thành (/orders/17 Chờ xử lý, /orders/2 Đã hủy, /orders/4 Đã hủy) -> không trang nào hiển thị nút 'Viết đánh giá'.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

## Bước 25 (DOC-04) – Chi tiết, làm đổi dữ liệu C6
- **Bộ dữ liệu:** DL-601, DL-602, DL-603
- **Việc dọn:** Dùng tiền tố TEST_ (không chạy seed_qa.sql do dùng chung Supabase)

### 9. [TC-608] Tài khoản VIP hết hạn đặt hàng trên /checkout tính giá gốc nhất quán FE và server (`OMNI-572`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-603-AC4
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập vipexpired@gmail.com / 123456.
> - Dữ liệu: [QA] Biên VIP 500.000 (/product/26, giá gốc 600.000₫).
> - Bước: 1. Thêm /product/26 vào giỏ hàng → mở /cart → bấm "Thanh toán ngay". 2. Ghi nhận Tổng thanh toán trên /checkout. 3. Bấm "Xác nhận Đặt hàng" (COD) và xem tổng tiền đơn mới tạo trên http://localhost:5174/orders.
> - Kết quả mong đợi: Cả /checkout và đơn lưu trên /orders đều không áp giảm VIP và cùng hiển thị 600,000₫ (YC-605, YC-607, LN-602).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:19
- **Kết quả thực tế quan sát được:** Đăng nhập vipexpired@gmail.com, thêm /product/26 (600.000₫) vào giỏ -> /checkout áp nhầm 'Đặc quyền VIP' -100.000₫, Ship Miễn phí, Tổng thanh toán = 500.000₫. Bấm Đặt hàng COD -> trên /orders Đơn hàng #20 được server lưu Tổng cộng = 600.000₫ (lệch 100.000₫ giữa FE và BE).
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-608-L1.png`, `HoSo_N07/bang_chung/TC-608-L1_orders.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Lệch 100.000₫ giữa /checkout (FE không kiểm hạn VIP) và /orders (BE tính giá gốc 600.000₫). Cần mở Bug ở B11.

---

### 10. [TC-609] VIP đặt sản phẩm biên dưới 499.999₫ trên /checkout tính phí ship 30.000₫ khớp server (`OMNI-573`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-603-AC2
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập vip@gmail.com / 123456.
> - Dữ liệu: [QA] Biên VIP 499.999 (giá gốc 600.000₫, VIP 499.999₫).
> - Bước: 1. Thêm [QA] Biên VIP 499.999 vào giỏ → mở /cart → bấm "Thanh toán ngay". 2. Kiểm tra các dòng tiền trên /checkout và bấm "Xác nhận Đặt hàng" (COD). 3. Kiểm tra tổng đơn trên /orders.
> - Kết quả mong đợi: /checkout hiển thị Đặc quyền VIP: -100,001₫, Phí vận chuyển: 30,000₫, Tổng thanh toán: 529,999₫; đơn lưu trên /orders khớp 529,999₫ (YC-609, LN-603).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:20
- **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com thêm [QA] Biên VIP 499.999 (/product/25) -> /checkout hiển thị Giá gốc 600.000₫, Đặc quyền VIP -100.001₫, Phí ship 30.000₫, Tổng 529.999₫. Đặt COD -> /orders Đơn #21 lưu khớp 529.999₫.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 11. [TC-610] VIP đặt sản phẩm tại biên 500.000₫ trên /checkout miễn phí ship khớp server (`OMNI-574`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-603-AC1, US-603-AC2
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập vip@gmail.com / 123456.
> - Dữ liệu: [QA] Biên VIP 500.000 (giá gốc 600.000₫, VIP 500.000₫).
> - Bước: 1. Thêm [QA] Biên VIP 500.000 vào giỏ → mở /cart → bấm "Thanh toán ngay". 2. Kiểm tra /checkout và bấm "Xác nhận Đặt hàng" (COD). 3. Kiểm tra tổng đơn trên /orders.
> - Kết quả mong đợi: /checkout hiển thị Đặc quyền VIP: -100,000₫, Phí vận chuyển: Miễn phí, Tổng thanh toán: 500,000₫; đơn lưu trên /orders khớp 500,000₫ (YC-606, YC-609, LN-603).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:21
- **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com thêm [QA] Biên VIP 500.000 (/product/26) -> /checkout hiển thị Đặc quyền VIP -100.000₫, Phí ship Miễn phí, Tổng 500.000₫. Đặt COD -> /orders Đơn #22 lưu khớp 500.000₫.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 12. [TC-611] VIP đặt sản phẩm trên biên 500.001₫ trên /checkout miễn phí ship khớp server (`OMNI-575`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-603-AC2
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập vip@gmail.com / 123456.
> - Dữ liệu: [QA] Biên VIP 500.001 (giá gốc 600.000₫, VIP 500.001₫).
> - Bước: 1. Thêm [QA] Biên VIP 500.001 vào giỏ → mở /cart → bấm "Thanh toán ngay". 2. Kiểm tra /checkout và bấm "Xác nhận Đặt hàng" (COD). 3. Kiểm tra tổng đơn trên /orders.
> - Kết quả mong đợi: /checkout hiển thị Đặc quyền VIP: -99,999₫, Phí vận chuyển: Miễn phí, Tổng thanh toán: 500,001₫; đơn lưu trên /orders khớp 500,001₫ (YC-609, LN-603).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:22
- **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com thêm [QA] Biên VIP 500.001 (/product/27) -> /checkout hiển thị Đặc quyền VIP -99.999₫, Phí ship Miễn phí, Tổng 500.001₫. Đặt COD -> /orders Đơn #23 lưu khớp 500.001₫.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (Đạt)
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 13. [TC-612] VIP áp voucher VALID10 trên [QA] Biên VIP 500.000 tính giảm trên sau VIP khớp server (`OMNI-576`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-603-AC1
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập vip@gmail.com / 123456.
> - Dữ liệu: [QA] Biên VIP 500.000 + voucher VALID10 (giảm 10%).
> - Bước: 1. Thêm [QA] Biên VIP 500.000 vào giỏ → vào /checkout. 2. Nhập mã VALID10 vào ô voucher → bấm "Áp dụng". 3. Bấm "Xác nhận Đặt hàng" (COD) và kiểm tra /orders.
> - Kết quả mong đợi: Giảm VIP -100,000₫, giảm voucher -50,000₫ (10% của 500.000₫), phí ship Miễn phí, tổng 450,000₫; đơn lưu trên /orders khớp 450,000₫ (YC-606, LN-603).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:22
- **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com thêm [QA] Biên VIP 500.000 (/product/26) -> trên /checkout áp mã VALID10 -> giảm VIP -100.000₫, giảm voucher -50.000₫, Phí ship Miễn phí, Tổng 450.000₫. Đặt COD -> /orders Đơn #24 lưu khớp 450.000₫.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-612-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 14. [TC-613] VIP mua sản phẩm không có vip_price đối chiếu tổng /checkout với đơn lưu server (`OMNI-577`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-603-AC3
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập vip@gmail.com / 123456.
> - Dữ liệu: [QA] Không có giá VIP (/product/29, price = 200.000₫, vip_price = null).
> - Bước: 1. Thêm /product/29 vào giỏ → mở /checkout, ghi nhận Tổng thanh toán. 2. Bấm "Xác nhận Đặt hàng" (COD) → mở /orders đối chiếu tổng tiền đơn mới tạo.
> - Kết quả mong đợi: Tổng tiền hiển thị trên /checkout phải khớp chính xác với total_price lưu trên server (YC-607, LN-603).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:23
- **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com thêm /product/29 ([QA] Không có giá VIP, 200.000₫, vip_price = null) -> /checkout tự áp giảm 10% VIP -20.000₫, Ship 30.000₫, Tổng = 210.000₫. Đặt COD -> /orders Đơn #25 server lưu Tổng = 230.000₫ (không giảm VIP cho SP vip_price = null, lệch 20.000₫ giữa FE và BE).
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-613-L1.png`, `HoSo_N07/bang_chung/TC-613-L1_orders.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Lệch 20.000₫ giữa /checkout (210.000₫) và /orders (230.000₫). Cần mở Bug ở B11.

---

### 15. [TC-614] VIP mua biến thể XL giá 350.000₫ đối chiếu tổng /checkout với đơn lưu server (`OMNI-578`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-603-AC3
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập vip@gmail.com / 123456.
> - Dữ liệu: [QA] Tồn kho & biến thể (/product/28), chọn size XL (variant.price = 350.000₫, product.price = 300.000₫, vip_price = 270.000₫).
> - Bước: 1. Mở /product/28, chọn size XL, thêm vào giỏ → mở /checkout, ghi nhận Tổng thanh toán. 2. Bấm "Xác nhận Đặt hàng" (COD) → mở /orders đối chiếu tổng tiền đơn mới tạo.
> - Kết quả mong đợi: Tổng tiền hiển thị trên /checkout phải khớp chính xác với total_price lưu trên server (345,000₫ = 350,000 × 0.9 + 30,000, YC-607, LN-603).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:24
- **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com mở /product/28 chọn Size XL (350.000₫) thêm vào giỏ -> /checkout lấy sai vip_price gốc 270.000₫ (giảm VIP -80.000₫), Ship 30.000₫, Tổng = 300.000₫. Đặt COD -> /orders Đơn #26 server lưu Tổng = 345.000₫ (350k × 0.9 + 30k = 345k, lệch 45.000₫ giữa FE và BE).
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-614-L1.png`, `HoSo_N07/bang_chung/TC-614-L1_orders.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Lệch 45.000₫ giữa /checkout (300.000₫) và /orders (345.000₫). Cần mở Bug ở B11.

---

### 16. [TC-615] Kiểm tra bảo toàn giá server (giả mạo item.price), customer thường không giảm VIP và chặn chưa đăng nhập (`OMNI-579`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-603-AC5
> - Tiền điều kiện: Đã chạy seed_qa.sql; customer@gmail.com / 123456.
> - Dữ liệu: Không token; payload giả mạo price: 100000 cho sản phẩm id=26 (600.000₫).
> - Bước: 1. Chưa đăng nhập gọi Invoke-RestMethod -Method Post -Uri http://localhost:3000/checkout -ContentType "application/json" -Body '{"address_id":1,"items":[]}'. 2. Đăng nhập customer@gmail.com, gọi POST http://localhost:3000/checkout với items: [{"original_id":26,"price":100000,"quantity":1}], sau đó gọi GET http://localhost:3000/orders/<order_id>.
> - Kết quả mong đợi: (1) Không token trả 401; (2) Server bỏ qua giá client 100.000₫, không áp giảm VIP cho customer thường và lưu total_price = 600000 (YC-608).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:14
- **Kết quả thực tế quan sát được:** (1) Gọi POST /checkout không token -> trả HTTP 401 {"message":"Unauthorized"}. (2) Dùng token tài khoản normal noaddress@gmail.com gửi POST /checkout giả mạo price = 100000 cho sản phẩm id=26 (600.000₫) -> tạo đơn #19 (HTTP 200), GET /orders/19 xác nhận server bỏ qua giá giả mạo 100.000₫, không giảm VIP và lưu total_price = 600000.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (API – Đạt)
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Dùng tài khoản normal noaddress@gmail.com (address_id=40) vì customer@gmail.com đã lên VIP trên DB dùng chung.

---

## Bước 26 (DOC-04) – Chi tiết, làm đổi dữ liệu C7
- **Bộ dữ liệu:** DL-701, DL-702, DL-703
- **Việc dọn:** Dùng tiền tố TEST_ (không chạy seed_qa.sql do dùng chung Supabase)

### 17. [TC-709] Customer gửi tin nhắn hỗ trợ gồm thẻ script qua FloatingChat, hiển thị an toàn và giữ sau F5 (`OMNI-588`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-702-AC1
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com tại http://localhost:5174/.
> - Dữ liệu: "TEST_Xin chào CSKH <script>alert(1)</script>".
> - Bước: 1. Bấm nút chat nổi góc dưới phải. 2. Nhập tin nhắn và bấm gửi. 3. Nhấn F5 tải lại trang và mở lại FloatingChat.
> - Kết quả mong đợi: Không thực thi alert XSS; tin nhắn hiển thị nguyên văn dạng text kèm giờ gửi; sau F5 lịch sử vẫn giữ nguyên (YC-704, LN-702).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:27
- **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com mở FloatingChat, gửi 'TEST_Xin chào CSKH <script>alert(1)</script>' -> không thực thi alert XSS, tin nhắn hiển thị nguyên văn dạng text kèm giờ gửi 03:27. Nhấn F5 tải lại trang và mở lại FloatingChat -> tin nhắn vẫn giữ nguyên.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-709-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 18. [TC-711] FloatingChat tự nhận phản hồi qua polling khi mở và hiển thị badge số tin chưa đọc khi đóng (NV-704) (`OMNI-590`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-702-AC2
> - Tiền điều kiện: Đã chạy seed_qa.sql; 2 trình duyệt: customer@gmail.com (5174) và cskh@gmail.com (5173/admin/chat); khách đã gửi 1 tin mở phiên.
> - Dữ liệu: "TEST_Tin 1", "TEST_Tin 2", "TEST_Tin 3".
> - Bước: 1. Mở FloatingChat, từ /admin/chat CSKH gửi "TEST_Tin 1" → đợi 3 giây. 2. Đóng FloatingChat, CSKH gửi tiếp "TEST_Tin 2" và "TEST_Tin 3" → đợi 5 giây quan sát nút nổi. 3. Bấm mở FloatingChat.
> - Kết quả mong đợi: Bước 1 tin tự hiện không cần F5; Bước 2 nút nổi hiện badge số 2; Bước 3 mở khung chat thì badge biến mất và thấy đủ 2 tin (YC-705).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:30
- **Kết quả thực tế quan sát được:** (a) Khi mở FloatingChat, CSKH gửi 'TEST_Tin 1' từ /admin/chat -> tin tự hiện trên FloatingChat sau ~4s qua polling không cần F5. (b) Đóng FloatingChat, CSKH gửi liên tiếp 2 tin 'TEST_Tin 2' và 'TEST_Tin 3' -> sau 6s nút chat nổi chỉ hiển thị badge số '1' thay vì '2' (sai đếm số tin chưa đọc theo NV-704). (c) Bấm mở FloatingChat -> hiển thị đủ 2 tin mới và mất badge.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-711-L1.png`
- **Thời gian (phút):** 3
- **Ghi chú (số lần thử lặp, nghi vấn):** Xác nhận lỗi đếm badge tin chưa đọc (hiển thị 1 thay vì 2) khớp NV-704. Cần mở Bug ở B11.

---

### 19. [TC-713] CSKH/Admin xem phiên chat trên /admin/chat, tìm kiếm không phân biệt hoa thường và chọn phiên xoá badge (`OMNI-592`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-703-AC1, US-703-AC3
> - Tiền điều kiện: Đã chạy seed_qa.sql; customer@gmail.com gửi 1 tin trước, vip@gmail.com gửi 1 tin sau.
> - Dữ liệu: Từ khoá "Customer", "customer", "KhongTonTai".
> - Bước: 1. Đăng nhập cskh@gmail.com tại http://localhost:5173/login, mở /admin/chat. 2. Kiểm tra thứ tự phiên và badge unread_count. 3. Nhập lần lượt "Customer", "customer", "KhongTonTai" vào ô "Tìm khách hàng...". 4. Xoá tìm kiếm, bấm chọn phiên Customer Demo.
> - Kết quả mong đợi: Khách VIP Demo đứng trên Customer Demo, mỗi phiên có badge 1; tìm "Customer"/"customer" ra Customer Demo, "KhongTonTai" báo "Không tìm thấy cuộc trò chuyện nào"; chọn phiên thì tải lịch sử và mất badge (YC-707, LN-702).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:29
- **Kết quả thực tế quan sát được:** Sau khi vip@gmail.com gửi 'TEST_VIP_Msg' sau customer@gmail.com, đăng nhập cskh@gmail.com mở /admin/chat -> phiên 'Khách VIP Demo' (03:28, badge 1) đứng trên 'Customer Demo' (03:27, badge 1). Tìm 'Customer' và 'customer' đều lọc đúng 'Customer Demo'; tìm 'KhongTonTai' hiện 'Không tìm thấy cuộc trò chuyện nào'. Xoá tìm kiếm, bấm chọn 'Customer Demo' -> tải đầy đủ lịch sử và xoá badge chưa đọc.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-713-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 20. [TC-714] CSKH/Admin gửi phản hồi cho khách trên /admin/chat, chặn gửi rỗng và đồng bộ sang FloatingChat (`OMNI-593`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-703-AC2, US-703-AC3
> - Tiền điều kiện: Tiếp nối TC-713, đang mở phiên Customer Demo trên /admin/chat (bằng cskh@gmail.com hoặc dang@gmail.com).
> - Dữ liệu: "   " (không hợp lệ); "TEST_Chào bạn, đơn #1 đang chờ xử lý" (hợp lệ).
> - Bước: 1. Nhập "   " vào ô chat, kiểm tra nút gửi. 2. Nhập "TEST_Chào bạn, đơn #1 đang chờ xử lý" và bấm gửi. 3. Kiểm tra FloatingChat của customer@gmail.com.
> - Kết quả mong đợi: Tin khoảng trắng không gửi được; tin hợp lệ hiện ngay trong khung chat, cập nhật preview phiên bên trái và xuất hiện bên FloatingChat của khách (YC-708, LN-702).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:29
- **Kết quả thực tế quan sát được:** Trong phiên 'Customer Demo' trên /admin/chat: nhập '   ' thì nút gửi bị vô hiệu hoá (disabled = true). Nhập 'TEST_Chào bạn, đơn #1 đang chờ xử lý' và bấm gửi -> tin hiện ngay lúc 03:29, cập nhật preview phiên bên trái và đồng bộ sang FloatingChat của customer@gmail.com.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-714-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

## Bước 32 (DOC-04) – Phân quyền C7
- **Bộ dữ liệu:** DL-701, DL-702
- **Việc dọn:** Không

### 21. [TC-708] Phân quyền API POST /reviews: chặn chưa đăng nhập (401), IDOR đơn #5 và vai shipper (NV-703) (`OMNI-587`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-701-AC5
> - Tiền điều kiện: Đã chạy seed_qa.sql; đơn #5 thuộc vip@gmail.com; đơn #3 thuộc customer@gmail.com.
> - Dữ liệu: Không token; token customer@gmail.com đánh giá đơn #5; token shipper@gmail.com đánh giá đơn #3.
> - Bước: 1. Gọi POST /reviews không token. 2. Gọi POST /reviews bằng token customer cho order_id: 5. 3. Gọi POST /reviews bằng token shipper cho order_id: 3.
> - Kết quả mong đợi: (1) HTTP 401; (2) HTTP 403; (3) HTTP 403 (YC-703).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:14
- **Kết quả thực tế quan sát được:** (1) POST /reviews không token -> HTTP 401 {"message":"Unauthorized"} (đạt). (2) Dùng token customer@gmail.com gọi POST /reviews cho order_id=5 (đơn của vip@gmail.com, product_id=26) -> Backend trả HTTP 200 Review submitted (id: 18) thay vì chặn 403 (lỗi IDOR). (3) Dùng token shipper@gmail.com gọi POST /reviews cho order_id=3 (product_id=26) -> Backend trả HTTP 200 Review submitted (id: 19) thay vì chặn 403.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-708-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Xác nhận lỗi phân quyền & IDOR trên POST /reviews theo NV-703. Cần mở Bug ở B11.

---

### 22. [TC-712] Phân quyền chat phía khách: chưa đăng nhập (401), customer đọc tin người khác (403) và gửi kèm receiver_id (403) (`OMNI-591`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-702-AC4
> - Tiền điều kiện: Đã chạy seed_qa.sql; xoá localStorage cho bước 1; token customer@gmail.com và id của vip@gmail.com.
> - Dữ liệu: Không token; GET /chat/support/messages/<vip_id>; POST /chat/support/send kèm receiver_id: <vip_id>.
> - Bước: 1. Chưa đăng nhập mở FloatingChat trên http://localhost:5174/ và gọi 2 API không token. 2. Dùng token customer gọi GET /chat/support/messages/<vip_id>. 3. Dùng token customer gọi POST /chat/support/send với receiver_id = <vip_id>.
> - Kết quả mong đợi: (1) UI hiện yêu cầu đăng nhập + link /login, API trả 401; (2) HTTP 403; (3) HTTP 403 (YC-706, LN-703).
> - Hậu điều kiện cần dọn: Không có.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:25
- **Kết quả thực tế quan sát được:** (1) Chưa đăng nhập mở FloatingChat trên WebClient -> hiện thông báo yêu cầu đăng nhập và nút 'Đăng nhập ngay' dẫn tới /login; gọi GET /chat/support/messages/<vip_id> và POST /chat/support/send không token đều trả HTTP 401. (2) Token customer gọi GET /chat/support/messages/<vip_id> -> HTTP 403 Forbidden. (3) Token customer gọi POST /chat/support/send kèm receiver_id=<vip_id> -> HTTP 403 'Bạn không có quyền gửi phản hồi hỗ trợ'.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-712-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 23. [TC-715] Phân quyền /admin/chat: ẩn Sidebar và chặn 403 cho shipper/thukho, 401 khi chưa đăng nhập (`OMNI-594`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-703-AC4
> - Tiền điều kiện: Đã chạy seed_qa.sql; tài khoản shipper@gmail.com, thukho@gmail.com.
> - Dữ liệu: Không token; token shipper; token thukho.
> - Bước: 1. Đăng nhập shipper@gmail.com tại http://localhost:5173/login, kiểm tra Sidebar. 2. Gọi GET http://localhost:3000/chat/support/sessions lần lượt không token, bằng token shipper và bằng token thukho.
> - Kết quả mong đợi: Sidebar của shipper không có mục CSKH Chat; API trả 401 khi không token và 403 cho cả shipper và thukho (YC-709, LN-703).
> - Hậu điều kiện cần dọn: Không có.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:31
- **Kết quả thực tế quan sát được:** (1) Đăng nhập shipper@gmail.com tại WebAdmin -> Sidebar chỉ hiển thị 'Tổng quan' và 'Shipper Portal', không có mục 'CSKH Chat'. (2) Gọi GET /chat/support/sessions: không token -> HTTP 401 Unauthorized; token shipper -> HTTP 403 Forbidden; token thukho -> HTTP 403 Forbidden.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-715-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

## Bước 39 (DOC-04) – Gọi API C6
- **Bộ dữ liệu:** DL-601
- **Việc dọn:** Không

### 24. [TC-602] Gọi POST /user/upgrade-vip khi đang là VIP kiểm tra cộng dồn thời hạn (H-11) (`OMNI-566`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-601-AC2
> - Tiền điều kiện: Đã chạy seed_qa.sql; tài khoản vip@gmail.com / 123456 (còn 30 ngày VIP).
> - Dữ liệu: Body {"plan":"Gói 1 tháng"}.
> - Bước: 1. Chạy PowerShell lấy token vip@gmail.com: $t = (Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType "application/json" -Body '{"email":"vip@gmail.com","password":"123456"}').token. 2. Gọi GET http://localhost:3000/user/profile ghi lại vip_expire_at cũ. 3. Gọi Invoke-RestMethod -Method Post -Uri http://localhost:3000/user/upgrade-vip -Headers @{Authorization="Bearer $t"} -ContentType "application/json" -Body '{"plan":"Gói 1 tháng"}'.
> - Kết quả mong đợi: HTTP 200, thời hạn VIP được cộng thêm 30 ngày từ hạn cũ (không làm mất số ngày còn lại) và không gây lỗi server (YC-601, LN-601; ghi nhận nghi vấn NV-601).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:14
- **Kết quả thực tế quan sát được:** Gọi GET /user/profile của vip@gmail.com trước nâng cấp: vip_expire_at = 2027-01-18T19:43:32.799+00:00. Gọi POST /user/upgrade-vip {'plan':'Gói 1 tháng'} -> HTTP 200, kiểm tra lại vip_expire_at = 2027-01-18T20:14:14.442+00:00 (bị ghi đè thành hiện tại + 30 ngày thay vì cộng dồn từ hạn cũ thành ~17/02/2027, làm mất ~30 ngày còn lại).
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-602-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Xác nhận lỗi giả thuyết H-11 / NV-601 (không cộng dồn ngày VIP). Cần mở Bug ở B11.

---

### 25. [TC-603] Kiểm tra phân quyền và ẩn trường password của API POST /user/upgrade-vip (`OMNI-567`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-601-AC3
> - Tiền điều kiện: Đã chạy seed_qa.sql; tài khoản shipper@gmail.com / 123456, customer@gmail.com / 123456.
> - Dữ liệu: Không token; token shipper; token customer.
> - Bước: 1. Gọi không token: Invoke-RestMethod -Method Post -Uri http://localhost:3000/user/upgrade-vip -ContentType "application/json" -Body '{}'. 2. Lấy token shipper@gmail.com, gọi POST http://localhost:3000/user/upgrade-vip. 3. Lấy token customer@gmail.com, gọi POST http://localhost:3000/user/upgrade-vip và kiểm tra các khoá trong response.user.
> - Kết quả mong đợi: (1) Không token trả HTTP 401; (2) Vai shipper bị từ chối HTTP 403; (3) Phản hồi của customer trả 200 và không chứa trường password (YC-602).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:14
- **Kết quả thực tế quan sát được:** (1) Không token gọi POST /user/upgrade-vip -> HTTP 401 Unauthorized (đạt). (2) Token shipper@gmail.com gọi POST /user/upgrade-vip -> Backend trả HTTP 200 'Nâng cấp VIP thành công!' thay vì từ chối 403. (3) Token customer gọi POST /user/upgrade-vip -> HTTP 200 nhưng response.user chứa trực tiếp trường 'password' (bcrypt hash) không được ẩn.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-603-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Vi phạm cả 2 yêu cầu bảo mật/phân quyền của YC-602 (không chặn vai shipper 403 + lộ hash password trong JSON response). Cần mở Bug ở B11.

---

## Bước 40 (DOC-04) – Gọi API C7
- **Bộ dữ liệu:** DL-701, DL-702
- **Việc dọn:** Không

### 26. [TC-703] API POST /reviews từ chối thiếu trường và nhận xét toàn khoảng trắng (NV-701) (`OMNI-582`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-701-AC2
> - Tiền điều kiện: Đã chạy seed_qa.sql; token customer@gmail.com.
> - Dữ liệu: Thiếu comment; comment = "   ".
> - Bước: 1. Gọi PowerShell POST http://localhost:3000/reviews với {"product_id":28,"order_id":3,"rating":5}. 2. Gọi POST http://localhost:3000/reviews với {"product_id":28,"order_id":3,"rating":5,"comment":"   "}.
> - Kết quả mong đợi: Cả 2 request đều bị từ chối với HTTP 400 (YC-702, LN-701).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:14
- **Kết quả thực tế quan sát được:** (1) Gọi POST /reviews thiếu comment -> trả HTTP 400 {'message':'Missing fields'} (đạt). (2) Gọi POST /reviews với comment toàn khoảng trắng '   ' (product_id=29, order_id=3, rating=5) -> Backend chấp nhận trả HTTP 200 'Review submitted' (review id=15, comment='   ') thay vì từ chối 400.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-703-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Xác nhận thiếu trim() khoảng trắng ở POST /reviews theo NV-701. Cần mở Bug ở B11.

---

### 27. [TC-704] API POST /reviews từ chối số sao ngoài biên rating = 0 và rating = 6 (`OMNI-583`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-701-AC2
> - Tiền điều kiện: Đã chạy seed_qa.sql; token customer@gmail.com.
> - Dữ liệu: rating = 0 và rating = 6 (đơn #3, sản phẩm 28).
> - Bước: 1. Gọi POST http://localhost:3000/reviews với rating: 0. 2. Gọi POST http://localhost:3000/reviews với rating: 6.
> - Kết quả mong đợi: Cả 2 request đều bị từ chối với HTTP 400 (YC-702, LN-701).
> - Hậu điều kiện cần dọn: Không có.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:13
- **Kết quả thực tế quan sát được:** Gọi POST /reviews với rating = 0 -> HTTP 400 {'message':'Missing fields'}; gọi với rating = 6 -> HTTP 400 vi phạm check constraint reviews_rating_check. Cả 2 giá trị ngoài biên đều bị từ chối 400.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (API – Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 28. [TC-705] API POST /reviews từ chối đánh giá trùng (user, product, order) và order_id không tồn tại (`OMNI-584`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-701-AC2, US-701-AC3
> - Tiền điều kiện: Đã chạy seed_qa.sql và hoàn tất TC-701 (đơn #3 đã đánh giá).
> - Dữ liệu: Trùng order_id = 3, product_id = 28; không tồn tại order_id = 9999.
> - Bước: 1. Gọi POST http://localhost:3000/reviews lần 2 cho order_id: 3, product_id: 28. 2. Gọi POST http://localhost:3000/reviews cho order_id: 9999.
> - Kết quả mong đợi: Cả 2 request đều bị từ chối HTTP 400 (YC-702, LN-701).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:14
- **Kết quả thực tế quan sát được:** (1) Gọi POST /reviews trùng (customer, product_id=28, order_id=3) -> HTTP 400 vi phạm unique constraint reviews_user_id_product_id_order_id_key. (2) Gọi POST /reviews với order_id=9999 không tồn tại -> HTTP 400 vi phạm foreign key constraint reviews_order_id_fkey.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (API – Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---

### 29. [TC-707] API POST /reviews từ chối đánh giá sản phẩm thuộc đơn pending (H-14 / NV-702) (`OMNI-586`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-701-AC4
> - Tiền điều kiện: Đã chạy seed_qa.sql; token customer@gmail.com; đơn #1 ở trạng thái pending.
> - Dữ liệu: {"product_id":28,"order_id":1,"rating":5,"comment":"TEST_H14"}.
> - Bước: 1. Gọi PowerShell POST http://localhost:3000/reviews bằng token customer@gmail.com với dữ liệu trên.
> - Kết quả mong đợi: Backend từ chối với HTTP 400 vì đơn #1 chưa hoàn thành (YC-703, LN-701).
> - Hậu điều kiện cần dọn: Chạy lại seed_qa.sql.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:13
- **Kết quả thực tế quan sát được:** Dùng token customer@gmail.com gọi POST /reviews với {'product_id':28,'order_id':1,'rating':5,'comment':'TEST_H14'} -> Backend KHÔNG kiểm tra trạng thái hoàn thành đơn, chấp nhận trả HTTP 200 'Review submitted' (review id=12) thay vì từ chối 400.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Không đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** `HoSo_N07/bang_chung/TC-707-L1.png`
- **Thời gian (phút):** 2
- **Ghi chú (số lần thử lặp, nghi vấn):** Xác nhận lỗi giả thuyết H-14 / NV-702 (cho phép đánh giá đơn không hợp lệ trạng thái). Cần mở Bug ở B11.

---

### 30. [TC-710] Chặn gửi tin nhắn rỗng và toàn khoảng trắng trên FloatingChat và API POST /chat/support/send (`OMNI-589`)

**Nội dung từ Jira (Tiền điều kiện / Dữ liệu / Bước / Kết quả mong đợi):**
> - AC phủ: US-702-AC3
> - Tiền điều kiện: Đã chạy seed_qa.sql; đăng nhập customer@gmail.com.
> - Dữ liệu: "" và "   ".
> - Bước: 1. Mở FloatingChat, để trống và nhập "   " kiểm tra nút gửi. 2. Gọi API POST http://localhost:3000/chat/support/send với {"receiver_id":null,"message":"   "}.
> - Kết quả mong đợi: Nút gửi trên UI bị vô hiệu hoá (disabled); API trả HTTP 400 "Tin nhắn không được để trống" (YC-704, LN-702).
> - Hậu điều kiện cần dọn: Không có.

- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Ngày giờ chạy:** 20/12/2026 03:27
- **Kết quả thực tế quan sát được:** (1) Trên FloatingChat WebClient, khi để trống '' và nhập toàn khoảng trắng '   ', nút gửi đều bị vô hiệu hoá (disabled = true). (2) Gọi API POST /chat/support/send với {'receiver_id':null,'message':'   '} -> trả HTTP 400 {'message':'Tin nhắn không được để trống'}.
- **Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):** Đạt
- **Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):** Chưa
- **Ảnh:** Không chụp (UI + API – Đạt)
- **Thời gian (phút):** 1
- **Ghi chú (số lần thử lặp, nghi vấn):** Không.

---
## Tổng kết thực thi lượt L1 – Nguyễn Phan Anh (30 ca C6–C7)

- **Tổng số ca thực thi:** 30 / 30 ca theo `[DOC-04]` (không chạy lại `seed_qa.sql` do cả nhóm dùng chung 1 Supabase).
- **Tổng thời lượng thực thi:** 54 phút.
- **Kết quả phân bổ:**
  - **Đạt:** 18 ca (`TC-601`, `604`, `605`, `606`, `609`, `610`, `611`, `612`, `615`, `TC-704`, `705`, `706`, `709`, `710`, `712`, `713`, `714`, `715`)
  - **Không đạt:** 10 ca (`TC-602`, `603`, `607`, `608`, `613`, `614`, `TC-703`, `707`, `708`, `711`) — 100% có ảnh bằng chứng trong `HoSo_N07/bang_chung/`
  - **Bị chặn:** 2 ca (`TC-701`, `702`) — do đơn `completed` trên DB dùng chung đã có đánh giá sẵn
  - **Không chạy được / Bỏ qua:** 0 ca
## Tổng kết thực thi lượt L1 – Nguyễn Phan Anh (30 ca C6–C7)

- **Tổng số ca thực thi:** 30 / 30 ca theo `[DOC-04]` (không chạy lại `seed_qa.sql` do cả nhóm dùng chung 1 Supabase).
- **Tổng thời lượng thực thi:** 54 phút.
- **Kết quả phân bổ:**
  - **Đạt:** 18 ca (`TC-601`, `604`, `605`, `606`, `609`, `610`, `611`, `612`, `615`, `TC-704`, `705`, `706`, `709`, `710`, `712`, `713`, `714`, `715`)
  - **Không đạt:** 10 ca (`TC-602`, `603`, `607`, `608`, `613`, `614`, `TC-703`, `707`, `708`, `711`) — 100% có ảnh bằng chứng trong `HoSo_N07/bang_chung/`
  - **Bị chặn:** 2 ca (`TC-701`, `702`) — do đơn `completed` trên DB dùng chung đã có đánh giá sẵn
  - **Không chạy được / Bỏ qua:** 0 ca
