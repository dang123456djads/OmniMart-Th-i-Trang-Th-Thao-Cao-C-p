---
buoc: B10
cum: C6
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# Bản nháp đẩy Jira B10b – 30 Lần chạy lượt L1 (Nguyễn Phan Anh – C6 & C7)

- **Nguồn:** `HoSo_N07/nhap/C6/B10_phieu_L1_Nguyen_Phan_Anh.md` (30 ca theo `[DOC-04]` / `OMNI-614`)
- **Environment:** `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Assignee:** Phan Anh Nguyễn (`712020:baa94501-6da2-4ec1-ab11-20e6481a5056`)

---

## 1. [L1][TC-601] Nâng cấp customer thường lên VIP 30 ngày trên /profile và giữ trạng thái sau F5

- **Work type:** Lần chạy
- **Summary:** [L1][TC-601] Nâng cấp customer thường lên VIP 30 ngày trên /profile và giữ trạng thái sau F5
- **Parent:** OMNI-565 (`TC-601`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-601-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:16
  - **Kết quả thực tế quan sát được:** Đăng nhập tài khoản normal noaddress@gmail.com (vì customer@gmail.com đã lên VIP trên DB dùng chung), mở /profile tab 'Thành viên VIP' (đang 'Gói Standard') -> bấm 'Nâng cấp ngay' -> trạng thái đổi thành 'Thành viên VIP', hạn sử dụng đến '19/1/2027' (+30 ngày). Nhấn F5 tải lại trang và mở lại tab 'Thành viên VIP' vẫn giữ nguyên trạng thái VIP và hạn 19/1/2027.
  - **Ghi chú:** Dùng tài khoản normal noaddress@gmail.com do customer@gmail.com đã lên VIP trên Supabase dùng chung (không reset seed_qa.sql).

## 2. [L1][TC-701] Customer gửi đánh giá 4 sao từ đơn completed (#3) và xem hiển thị công khai trên /product/28

- **Work type:** Lần chạy
- **Summary:** [L1][TC-701] Customer gửi đánh giá 4 sao từ đơn completed (#3) và xem hiển thị công khai trên /product/28
- **Parent:** OMNI-580 (`TC-701`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Bị chặn` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-701-L1.png, HoSo_N07/bang_chung/TC-701-L1_public.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:26
  - **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com mở /orders/3 và /orders: cả 2 đơn đã hoàn thành (#3 và #1) đều đã hiển thị nút 'Đã đánh giá' cho sản phẩm [QA] Tồn kho & biến thể (/product/28) do dữ liệu trên Supabase dùng chung đã có đánh giá trước đó nên không mở được luồng gửi đánh giá mới. Kiểm tra phần công khai: đăng xuất và mở /product/28 hiển thị đầy đủ điểm 4.8 (4 đánh giá) và danh sách nhận xét công khai.
  - **Ghi chú:** Bị chặn phần gửi đánh giá mới trên UI do không chạy lại seed_qa.sql trên Supabase dùng chung (đơn #3 đã có đánh giá sẵn).

## 3. [L1][TC-604] VIP còn hạn mở khoá /special-offers và thấy nổi bật Giá VIP của bạn trên /product/26

- **Work type:** Lần chạy
- **Summary:** [L1][TC-604] VIP còn hạn mở khoá /special-offers và thấy nổi bật Giá VIP của bạn trên /product/26
- **Parent:** OMNI-568 (`TC-604`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-604-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:17
  - **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com mở /special-offers -> mở khoá tiêu đề 'Thế Giới Ưu Đãi VIP' và hiển thị 3 sản phẩm ưu đãi VIP. Mở /product/26 ([QA] Biên VIP 500.000) -> giá 600.000₫ gạch ngang, giá 500.000₫ hiển thị nổi bật kèm nhãn 'GIÁ VIP CỦA BẠN'.
  - **Ghi chú:** Không.

## 4. [L1][TC-605] VIP còn hạn xem sản phẩm không có vip_price (/product/29) ẩn badge VIP

- **Work type:** Lần chạy
- **Summary:** [L1][TC-605] VIP còn hạn xem sản phẩm không có vip_price (/product/29) ẩn badge VIP
- **Parent:** OMNI-569 (`TC-605`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:17
  - **Kết quả thực tế quan sát được:** Đang đăng nhập vip@gmail.com, mở /product/29 ([QA] Không có giá VIP) -> chỉ hiển thị duy nhất giá gốc 200.000₫ không gạch ngang, không có nhãn 'GIÁ VIP CỦA BẠN' hay 'Giá VIP'.
  - **Ghi chú:** Không.

## 5. [L1][TC-606] Khách chưa đăng nhập và customer thường bị khoá /special-offers và chuyển đúng trang CTA

- **Work type:** Lần chạy
- **Summary:** [L1][TC-606] Khách chưa đăng nhập và customer thường bị khoá /special-offers và chuyển đúng trang CTA
- **Parent:** OMNI-570 (`TC-606`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-606-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:15
  - **Kết quả thực tế quan sát được:** (1) Chưa đăng nhập mở /special-offers -> hiện màn khoá 'Khu Vực Ưu Đãi Độc Quyền VIP', bấm 'Đăng Nhập Để Trở Thành VIP' chuyển về /login. (2) Đăng nhập noaddress@gmail.com (đang normal) mở /special-offers -> hiện màn khoá, bấm 'Nâng Cấp VIP Ngay (99K/Tháng)' chuyển về /profile.
  - **Ghi chú:** Chạy trước TC-601 khi noaddress@gmail.com còn trạng thái normal.

## 6. [L1][TC-607] Tài khoản VIP hết hạn mất đặc quyền trên /profile, /special-offers và /product/26

- **Work type:** Lần chạy
- **Summary:** [L1][TC-607] Tài khoản VIP hết hạn mất đặc quyền trên /profile, /special-offers và /product/26
- **Parent:** OMNI-571 (`TC-607`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-607-L1.png, HoSo_N07/bang_chung/TC-607-L1_offers.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:18
  - **Kết quả thực tế quan sát được:** Đăng nhập vipexpired@gmail.com (vip_expire_at = 18/12/2026 đã quá hạn so với 20/12/2026): (a) /profile tab VIP vẫn hiển thị 'Thành viên VIP' (Hạn sử dụng đến: 18/12/2026), không mất quyền; (b) /special-offers vẫn mở khoá 'Thế Giới Ưu Đãi VIP'; (c) /product/26 vẫn hiện giá VIP 500.000₫ kèm nhãn 'GIÁ VIP CỦA BẠN'.
  - **Ghi chú:** Frontend chỉ kiểm tra membership_type === 'vip' mà không kiểm tra vip_expire_at > now. Cần mở Bug ở B11.

## 7. [L1][TC-702] Giao diện modal đánh giá chặn nhận xét rỗng và toàn khoảng trắng

- **Work type:** Lần chạy
- **Summary:** [L1][TC-702] Giao diện modal đánh giá chặn nhận xét rỗng và toàn khoảng trắng
- **Parent:** OMNI-581 (`TC-702`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Bị chặn` · Thời gian chạy phút = `1` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-702-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:26
  - **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com kiểm tra /orders/3 và /orders: toàn bộ đơn đã hoàn thành (#3, #1) đều đã hiển thị 'Đã đánh giá', không còn nút 'Viết đánh giá' để mở modal kiểm tra chặn nhận xét rỗng/khoảng trắng trên UI.
  - **Ghi chú:** Bị chặn do dùng chung Supabase không reset seed_qa.sql (toàn bộ đơn completed của customer đã được đánh giá trước đó).

## 8. [L1][TC-706] Giao diện /orders/:id ẩn nút Viết đánh giá ở đơn pending, shipped và cancelled

- **Work type:** Lần chạy
- **Summary:** [L1][TC-706] Giao diện /orders/:id ẩn nút Viết đánh giá ở đơn pending, shipped và cancelled
- **Parent:** OMNI-585 (`TC-706`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:26
  - **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com lần lượt mở các đơn chưa hoàn thành (/orders/17 Chờ xử lý, /orders/2 Đã hủy, /orders/4 Đã hủy) -> không trang nào hiển thị nút 'Viết đánh giá'.
  - **Ghi chú:** Không.

## 9. [L1][TC-608] Tài khoản VIP hết hạn đặt hàng trên /checkout tính giá gốc nhất quán FE và server

- **Work type:** Lần chạy
- **Summary:** [L1][TC-608] Tài khoản VIP hết hạn đặt hàng trên /checkout tính giá gốc nhất quán FE và server
- **Parent:** OMNI-572 (`TC-608`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-608-L1.png, HoSo_N07/bang_chung/TC-608-L1_orders.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:19
  - **Kết quả thực tế quan sát được:** Đăng nhập vipexpired@gmail.com, thêm /product/26 (600.000₫) vào giỏ -> /checkout áp nhầm 'Đặc quyền VIP' -100.000₫, Ship Miễn phí, Tổng thanh toán = 500.000₫. Bấm Đặt hàng COD -> trên /orders Đơn hàng #20 được server lưu Tổng cộng = 600.000₫ (lệch 100.000₫ giữa FE và BE).
  - **Ghi chú:** Lệch 100.000₫ giữa /checkout (FE không kiểm hạn VIP) và /orders (BE tính giá gốc 600.000₫). Cần mở Bug ở B11.

## 10. [L1][TC-609] VIP đặt sản phẩm biên dưới 499.999₫ trên /checkout tính phí ship 30.000₫ khớp server

- **Work type:** Lần chạy
- **Summary:** [L1][TC-609] VIP đặt sản phẩm biên dưới 499.999₫ trên /checkout tính phí ship 30.000₫ khớp server
- **Parent:** OMNI-573 (`TC-609`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:20
  - **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com thêm [QA] Biên VIP 499.999 (/product/25) -> /checkout hiển thị Giá gốc 600.000₫, Đặc quyền VIP -100.001₫, Phí ship 30.000₫, Tổng 529.999₫. Đặt COD -> /orders Đơn #21 lưu khớp 529.999₫.
  - **Ghi chú:** Không.

## 11. [L1][TC-610] VIP đặt sản phẩm tại biên 500.000₫ trên /checkout miễn phí ship khớp server

- **Work type:** Lần chạy
- **Summary:** [L1][TC-610] VIP đặt sản phẩm tại biên 500.000₫ trên /checkout miễn phí ship khớp server
- **Parent:** OMNI-574 (`TC-610`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:21
  - **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com thêm [QA] Biên VIP 500.000 (/product/26) -> /checkout hiển thị Đặc quyền VIP -100.000₫, Phí ship Miễn phí, Tổng 500.000₫. Đặt COD -> /orders Đơn #22 lưu khớp 500.000₫.
  - **Ghi chú:** Không.

## 12. [L1][TC-611] VIP đặt sản phẩm trên biên 500.001₫ trên /checkout miễn phí ship khớp server

- **Work type:** Lần chạy
- **Summary:** [L1][TC-611] VIP đặt sản phẩm trên biên 500.001₫ trên /checkout miễn phí ship khớp server
- **Parent:** OMNI-575 (`TC-611`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:22
  - **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com thêm [QA] Biên VIP 500.001 (/product/27) -> /checkout hiển thị Đặc quyền VIP -99.999₫, Phí ship Miễn phí, Tổng 500.001₫. Đặt COD -> /orders Đơn #23 lưu khớp 500.001₫.
  - **Ghi chú:** Không.

## 13. [L1][TC-612] VIP áp voucher VALID10 trên [QA] Biên VIP 500.000 tính giảm trên sau VIP khớp server

- **Work type:** Lần chạy
- **Summary:** [L1][TC-612] VIP áp voucher VALID10 trên [QA] Biên VIP 500.000 tính giảm trên sau VIP khớp server
- **Parent:** OMNI-576 (`TC-612`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-612-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:22
  - **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com thêm [QA] Biên VIP 500.000 (/product/26) -> trên /checkout áp mã VALID10 -> giảm VIP -100.000₫, giảm voucher -50.000₫, Phí ship Miễn phí, Tổng 450.000₫. Đặt COD -> /orders Đơn #24 lưu khớp 450.000₫.
  - **Ghi chú:** Không.

## 14. [L1][TC-613] VIP mua sản phẩm không có vip_price đối chiếu tổng /checkout với đơn lưu server

- **Work type:** Lần chạy
- **Summary:** [L1][TC-613] VIP mua sản phẩm không có vip_price đối chiếu tổng /checkout với đơn lưu server
- **Parent:** OMNI-577 (`TC-613`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-613-L1.png, HoSo_N07/bang_chung/TC-613-L1_orders.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:23
  - **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com thêm /product/29 ([QA] Không có giá VIP, 200.000₫, vip_price = null) -> /checkout tự áp giảm 10% VIP -20.000₫, Ship 30.000₫, Tổng = 210.000₫. Đặt COD -> /orders Đơn #25 server lưu Tổng = 230.000₫ (không giảm VIP cho SP vip_price = null, lệch 20.000₫ giữa FE và BE).
  - **Ghi chú:** Lệch 20.000₫ giữa /checkout (210.000₫) và /orders (230.000₫). Cần mở Bug ở B11.

## 15. [L1][TC-614] VIP mua biến thể XL giá 350.000₫ đối chiếu tổng /checkout với đơn lưu server

- **Work type:** Lần chạy
- **Summary:** [L1][TC-614] VIP mua biến thể XL giá 350.000₫ đối chiếu tổng /checkout với đơn lưu server
- **Parent:** OMNI-578 (`TC-614`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-614-L1.png, HoSo_N07/bang_chung/TC-614-L1_orders.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:24
  - **Kết quả thực tế quan sát được:** Đăng nhập vip@gmail.com mở /product/28 chọn Size XL (350.000₫) thêm vào giỏ -> /checkout lấy sai vip_price gốc 270.000₫ (giảm VIP -80.000₫), Ship 30.000₫, Tổng = 300.000₫. Đặt COD -> /orders Đơn #26 server lưu Tổng = 345.000₫ (350k × 0.9 + 30k = 345k, lệch 45.000₫ giữa FE và BE).
  - **Ghi chú:** Lệch 45.000₫ giữa /checkout (300.000₫) và /orders (345.000₫). Cần mở Bug ở B11.

## 16. [L1][TC-615] Kiểm tra bảo toàn giá server (giả mạo item.price), customer thường không giảm VIP và chặn chưa đăng nhập

- **Work type:** Lần chạy
- **Summary:** [L1][TC-615] Kiểm tra bảo toàn giá server (giả mạo item.price), customer thường không giảm VIP và chặn chưa đăng nhập
- **Parent:** OMNI-579 (`TC-615`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:14
  - **Kết quả thực tế quan sát được:** (1) Gọi POST /checkout không token -> trả HTTP 401 {"message":"Unauthorized"}. (2) Dùng token tài khoản normal noaddress@gmail.com gửi POST /checkout giả mạo price = 100000 cho sản phẩm id=26 (600.000₫) -> tạo đơn #19 (HTTP 200), GET /orders/19 xác nhận server bỏ qua giá giả mạo 100.000₫, không giảm VIP và lưu total_price = 600000.
  - **Ghi chú:** Dùng tài khoản normal noaddress@gmail.com (address_id=40) vì customer@gmail.com đã lên VIP trên DB dùng chung.

## 17. [L1][TC-709] Customer gửi tin nhắn hỗ trợ gồm thẻ script qua FloatingChat, hiển thị an toàn và giữ sau F5

- **Work type:** Lần chạy
- **Summary:** [L1][TC-709] Customer gửi tin nhắn hỗ trợ gồm thẻ script qua FloatingChat, hiển thị an toàn và giữ sau F5
- **Parent:** OMNI-588 (`TC-709`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-709-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:27
  - **Kết quả thực tế quan sát được:** Đăng nhập customer@gmail.com mở FloatingChat, gửi 'TEST_Xin chào CSKH <script>alert(1)</script>' -> không thực thi alert XSS, tin nhắn hiển thị nguyên văn dạng text kèm giờ gửi 03:27. Nhấn F5 tải lại trang và mở lại FloatingChat -> tin nhắn vẫn giữ nguyên.
  - **Ghi chú:** Không.

## 18. [L1][TC-711] FloatingChat tự nhận phản hồi qua polling khi mở và hiển thị badge số tin chưa đọc khi đóng (NV-704)

- **Work type:** Lần chạy
- **Summary:** [L1][TC-711] FloatingChat tự nhận phản hồi qua polling khi mở và hiển thị badge số tin chưa đọc khi đóng (NV-704)
- **Parent:** OMNI-590 (`TC-711`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `3` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-711-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:30
  - **Kết quả thực tế quan sát được:** (a) Khi mở FloatingChat, CSKH gửi 'TEST_Tin 1' từ /admin/chat -> tin tự hiện trên FloatingChat sau ~4s qua polling không cần F5. (b) Đóng FloatingChat, CSKH gửi liên tiếp 2 tin 'TEST_Tin 2' và 'TEST_Tin 3' -> sau 6s nút chat nổi chỉ hiển thị badge số '1' thay vì '2' (sai đếm số tin chưa đọc theo NV-704). (c) Bấm mở FloatingChat -> hiển thị đủ 2 tin mới và mất badge.
  - **Ghi chú:** Xác nhận lỗi đếm badge tin chưa đọc (hiển thị 1 thay vì 2) khớp NV-704. Cần mở Bug ở B11.

## 19. [L1][TC-713] CSKH/Admin xem phiên chat trên /admin/chat, tìm kiếm không phân biệt hoa thường và chọn phiên xoá badge

- **Work type:** Lần chạy
- **Summary:** [L1][TC-713] CSKH/Admin xem phiên chat trên /admin/chat, tìm kiếm không phân biệt hoa thường và chọn phiên xoá badge
- **Parent:** OMNI-592 (`TC-713`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-713-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:29
  - **Kết quả thực tế quan sát được:** Sau khi vip@gmail.com gửi 'TEST_VIP_Msg' sau customer@gmail.com, đăng nhập cskh@gmail.com mở /admin/chat -> phiên 'Khách VIP Demo' (03:28, badge 1) đứng trên 'Customer Demo' (03:27, badge 1). Tìm 'Customer' và 'customer' đều lọc đúng 'Customer Demo'; tìm 'KhongTonTai' hiện 'Không tìm thấy cuộc trò chuyện nào'. Xoá tìm kiếm, bấm chọn 'Customer Demo' -> tải đầy đủ lịch sử và xoá badge chưa đọc.
  - **Ghi chú:** Không.

## 20. [L1][TC-714] CSKH/Admin gửi phản hồi cho khách trên /admin/chat, chặn gửi rỗng và đồng bộ sang FloatingChat

- **Work type:** Lần chạy
- **Summary:** [L1][TC-714] CSKH/Admin gửi phản hồi cho khách trên /admin/chat, chặn gửi rỗng và đồng bộ sang FloatingChat
- **Parent:** OMNI-593 (`TC-714`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-714-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:29
  - **Kết quả thực tế quan sát được:** Trong phiên 'Customer Demo' trên /admin/chat: nhập '   ' thì nút gửi bị vô hiệu hoá (disabled = true). Nhập 'TEST_Chào bạn, đơn #1 đang chờ xử lý' và bấm gửi -> tin hiện ngay lúc 03:29, cập nhật preview phiên bên trái và đồng bộ sang FloatingChat của customer@gmail.com.
  - **Ghi chú:** Không.

## 21. [L1][TC-708] Phân quyền API POST /reviews: chặn chưa đăng nhập (401), IDOR đơn #5 và vai shipper (NV-703)

- **Work type:** Lần chạy
- **Summary:** [L1][TC-708] Phân quyền API POST /reviews: chặn chưa đăng nhập (401), IDOR đơn #5 và vai shipper (NV-703)
- **Parent:** OMNI-587 (`TC-708`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-708-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:14
  - **Kết quả thực tế quan sát được:** (1) POST /reviews không token -> HTTP 401 {"message":"Unauthorized"} (đạt). (2) Dùng token customer@gmail.com gọi POST /reviews cho order_id=5 (đơn của vip@gmail.com, product_id=26) -> Backend trả HTTP 200 Review submitted (id: 18) thay vì chặn 403 (lỗi IDOR). (3) Dùng token shipper@gmail.com gọi POST /reviews cho order_id=3 (product_id=26) -> Backend trả HTTP 200 Review submitted (id: 19) thay vì chặn 403.
  - **Ghi chú:** Xác nhận lỗi phân quyền & IDOR trên POST /reviews theo NV-703. Cần mở Bug ở B11.

## 22. [L1][TC-712] Phân quyền chat phía khách: chưa đăng nhập (401), customer đọc tin người khác (403) và gửi kèm receiver_id (403)

- **Work type:** Lần chạy
- **Summary:** [L1][TC-712] Phân quyền chat phía khách: chưa đăng nhập (401), customer đọc tin người khác (403) và gửi kèm receiver_id (403)
- **Parent:** OMNI-591 (`TC-712`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-712-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:25
  - **Kết quả thực tế quan sát được:** (1) Chưa đăng nhập mở FloatingChat trên WebClient -> hiện thông báo yêu cầu đăng nhập và nút 'Đăng nhập ngay' dẫn tới /login; gọi GET /chat/support/messages/<vip_id> và POST /chat/support/send không token đều trả HTTP 401. (2) Token customer gọi GET /chat/support/messages/<vip_id> -> HTTP 403 Forbidden. (3) Token customer gọi POST /chat/support/send kèm receiver_id=<vip_id> -> HTTP 403 'Bạn không có quyền gửi phản hồi hỗ trợ'.
  - **Ghi chú:** Không.

## 23. [L1][TC-715] Phân quyền /admin/chat: ẩn Sidebar và chặn 403 cho shipper/thukho, 401 khi chưa đăng nhập

- **Work type:** Lần chạy
- **Summary:** [L1][TC-715] Phân quyền /admin/chat: ẩn Sidebar và chặn 403 cho shipper/thukho, 401 khi chưa đăng nhập
- **Parent:** OMNI-594 (`TC-715`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-715-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:31
  - **Kết quả thực tế quan sát được:** (1) Đăng nhập shipper@gmail.com tại WebAdmin -> Sidebar chỉ hiển thị 'Tổng quan' và 'Shipper Portal', không có mục 'CSKH Chat'. (2) Gọi GET /chat/support/sessions: không token -> HTTP 401 Unauthorized; token shipper -> HTTP 403 Forbidden; token thukho -> HTTP 403 Forbidden.
  - **Ghi chú:** Không.

## 24. [L1][TC-602] Gọi POST /user/upgrade-vip khi đang là VIP kiểm tra cộng dồn thời hạn (H-11)

- **Work type:** Lần chạy
- **Summary:** [L1][TC-602] Gọi POST /user/upgrade-vip khi đang là VIP kiểm tra cộng dồn thời hạn (H-11)
- **Parent:** OMNI-566 (`TC-602`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-602-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:14
  - **Kết quả thực tế quan sát được:** Gọi GET /user/profile của vip@gmail.com trước nâng cấp: vip_expire_at = 2027-01-18T19:43:32.799+00:00. Gọi POST /user/upgrade-vip {'plan':'Gói 1 tháng'} -> HTTP 200, kiểm tra lại vip_expire_at = 2027-01-18T20:14:14.442+00:00 (bị ghi đè thành hiện tại + 30 ngày thay vì cộng dồn từ hạn cũ thành ~17/02/2027, làm mất ~30 ngày còn lại).
  - **Ghi chú:** Xác nhận lỗi giả thuyết H-11 / NV-601 (không cộng dồn ngày VIP). Cần mở Bug ở B11.

## 25. [L1][TC-603] Kiểm tra phân quyền và ẩn trường password của API POST /user/upgrade-vip

- **Work type:** Lần chạy
- **Summary:** [L1][TC-603] Kiểm tra phân quyền và ẩn trường password của API POST /user/upgrade-vip
- **Parent:** OMNI-567 (`TC-603`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-603-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:14
  - **Kết quả thực tế quan sát được:** (1) Không token gọi POST /user/upgrade-vip -> HTTP 401 Unauthorized (đạt). (2) Token shipper@gmail.com gọi POST /user/upgrade-vip -> Backend trả HTTP 200 'Nâng cấp VIP thành công!' thay vì từ chối 403. (3) Token customer gọi POST /user/upgrade-vip -> HTTP 200 nhưng response.user chứa trực tiếp trường 'password' (bcrypt hash) không được ẩn.
  - **Ghi chú:** Vi phạm cả 2 yêu cầu bảo mật/phân quyền của YC-602 (không chặn vai shipper 403 + lộ hash password trong JSON response). Cần mở Bug ở B11.

## 26. [L1][TC-703] API POST /reviews từ chối thiếu trường và nhận xét toàn khoảng trắng (NV-701)

- **Work type:** Lần chạy
- **Summary:** [L1][TC-703] API POST /reviews từ chối thiếu trường và nhận xét toàn khoảng trắng (NV-701)
- **Parent:** OMNI-582 (`TC-703`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-703-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:14
  - **Kết quả thực tế quan sát được:** (1) Gọi POST /reviews thiếu comment -> trả HTTP 400 {'message':'Missing fields'} (đạt). (2) Gọi POST /reviews với comment toàn khoảng trắng '   ' (product_id=29, order_id=3, rating=5) -> Backend chấp nhận trả HTTP 200 'Review submitted' (review id=15, comment='   ') thay vì từ chối 400.
  - **Ghi chú:** Xác nhận thiếu trim() khoảng trắng ở POST /reviews theo NV-701. Cần mở Bug ở B11.

## 27. [L1][TC-704] API POST /reviews từ chối số sao ngoài biên rating = 0 và rating = 6

- **Work type:** Lần chạy
- **Summary:** [L1][TC-704] API POST /reviews từ chối số sao ngoài biên rating = 0 và rating = 6
- **Parent:** OMNI-583 (`TC-704`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:13
  - **Kết quả thực tế quan sát được:** Gọi POST /reviews với rating = 0 -> HTTP 400 {'message':'Missing fields'}; gọi với rating = 6 -> HTTP 400 vi phạm check constraint reviews_rating_check. Cả 2 giá trị ngoài biên đều bị từ chối 400.
  - **Ghi chú:** Không.

## 28. [L1][TC-705] API POST /reviews từ chối đánh giá trùng (user, product, order) và order_id không tồn tại

- **Work type:** Lần chạy
- **Summary:** [L1][TC-705] API POST /reviews từ chối đánh giá trùng (user, product, order) và order_id không tồn tại
- **Parent:** OMNI-584 (`TC-705`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:14
  - **Kết quả thực tế quan sát được:** (1) Gọi POST /reviews trùng (customer, product_id=28, order_id=3) -> HTTP 400 vi phạm unique constraint reviews_user_id_product_id_order_id_key. (2) Gọi POST /reviews với order_id=9999 không tồn tại -> HTTP 400 vi phạm foreign key constraint reviews_order_id_fkey.
  - **Ghi chú:** Không.

## 29. [L1][TC-707] API POST /reviews từ chối đánh giá sản phẩm thuộc đơn pending (H-14 / NV-702)

- **Work type:** Lần chạy
- **Summary:** [L1][TC-707] API POST /reviews từ chối đánh giá sản phẩm thuộc đơn pending (H-14 / NV-702)
- **Parent:** OMNI-586 (`TC-707`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Không đạt` · Thời gian chạy phút = `2` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** HoSo_N07/bang_chung/TC-707-L1.png
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:13
  - **Kết quả thực tế quan sát được:** Dùng token customer@gmail.com gọi POST /reviews với {'product_id':28,'order_id':1,'rating':5,'comment':'TEST_H14'} -> Backend KHÔNG kiểm tra trạng thái hoàn thành đơn, chấp nhận trả HTTP 200 'Review submitted' (review id=12) thay vì từ chối 400.
  - **Ghi chú:** Xác nhận lỗi giả thuyết H-14 / NV-702 (cho phép đánh giá đơn không hợp lệ trạng thái). Cần mở Bug ở B11.

## 30. [L1][TC-710] Chặn gửi tin nhắn rỗng và toàn khoảng trắng trên FloatingChat và API POST /chat/support/send

- **Work type:** Lần chạy
- **Summary:** [L1][TC-710] Chặn gửi tin nhắn rỗng và toàn khoảng trắng trên FloatingChat và API POST /chat/support/send
- **Parent:** OMNI-589 (`TC-710`)
- **Assignee:** Phan Anh Nguyễn
- **Trường:** Kết quả chạy = `Đạt` · Thời gian chạy phút = `1` · Environment = `commit 650a134 · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** *(trống)*
- **Đính kèm:** Không
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 03:27
  - **Kết quả thực tế quan sát được:** (1) Trên FloatingChat WebClient, khi để trống '' và nhập toàn khoảng trắng '   ', nút gửi đều bị vô hiệu hoá (disabled = true). (2) Gọi API POST /chat/support/send với {'receiver_id':null,'message':'   '} -> trả HTTP 400 {'message':'Tin nhắn không được để trống'}.
  - **Ghi chú:** Không.

---

## Thống kê đối chiếu (chuẩn bị đồng bộ AIO Tests Cycle L1)

| Kết quả chạy (Jira) | Ánh xạ AIO Tests | Số ca |
|---|---|---|
| Đạt | Passed | 18 |
| Không đạt | Failed | 10 |
| Bị chặn | Blocked | 2 |
| Không chạy được / Bỏ qua | Not Run | 0 |
| **Tổng cộng** | | **30** |

- **Tổng số tệp ảnh đính kèm:** 26 tệp trong `HoSo_N07/bang_chung/`
- **Các ca Không đạt (cần lập Bug ở B11):** `TC-602`, `TC-603`, `TC-607`, `TC-608`, `TC-613`, `TC-614`, `TC-703`, `TC-707`, `TC-708`, `TC-711`
