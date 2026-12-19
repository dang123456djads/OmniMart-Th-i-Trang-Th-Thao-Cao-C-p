---
buoc: B10
cum: C2
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Hà Doãn Quân (tự duyệt, bỏ qua rà soát theo quyết định nhóm)
---

# B10 – Bản nháp đẩy Jira – Lần chạy L1 (Hà Doãn Quân)

> Chuyển nguyên văn từ `HoSo_N07/nhap/C2/B10_phieu_L1_Ha_Doan_Quan.md` (không sửa nội dung đã ghi).
> Mọi mục dưới đây là sub-task work type **`Lần chạy`** trực thuộc **`Ca kiểm thử`** (`TC-xxx`) tương ứng.

## Thống kê kết quả L1

| Kết quả chạy | Số ca | Tỷ lệ | Ánh xạ AIO Tests |
|---|---|---|---|
| Đạt | 25 | 67.6% | Passed |
| Không đạt | 12 | 32.4% | Failed |
| Bị chặn | 0 | 0.0% | Blocked |
| Không chạy được | 0 | 0.0% | Not Run |
| Bỏ qua | 0 | 0.0% | Not Run |
| **Tổng cộng** | **37** | **100.0%** | |

- **Tổng thời gian chạy:** **5.64 phút**
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Người thực hiện (`Assignee`):** `Hà Doãn Quân` (`712020:dcb8e3e1-c408-4917-882c-6b96931de97f`)

---

## Danh sách 37 sub-task `Lần chạy` cần tạo trên Jira

### [L1][TC-000] Khởi động backend, WebClient, WebAdmin và đăng nhập được customer, dang
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-000` (`OMNI-613`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.16`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-000-L1-Quan.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:21:01
  - **Kết quả thực tế:** GET /home HTTP 200 (Backend OK); POST /auth/login HTTP 200, role=customer; WebClient vào http://localhost:5174/; WebAdmin vào http://localhost:5173/admin.
  - **Ghi chú:** 3 tiến trình cổng 3000/5173/5174 hoạt động ổn định.

### [L1][TC-403] Áp mã voucher hợp lệ không phân biệt hoa thường (`valid10`) tại `/checkout`
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-403` (`OMNI-456`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.17`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-403-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:11:11
  - **Kết quả thực tế:** Nhập valid10 (chữ thường): toast thành công=True, banner VALID10 (Giảm 10%)=True, giảm=30,000₫, phí ship=30,000₫, tổng thanh toán=300,000₫.
  - **Ghi chú:** –

### [L1][TC-401] Khách chưa đăng nhập xem danh sách voucher còn hạn và ẩn mã hết hạn trên `/vouchers`
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-401` (`OMNI-454`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.05`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-401-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:21:11
  - **Kết quả thực tế:** Mở /vouchers khi chưa đăng nhập không bị chuyển hướng; các mã hiển thị=['PCT100', 'CAP50', 'TODAY', 'VALID10', 'MIN300', 'SALE20', 'FREESHIP', 'WELCOME10']; EXPIRED bị ẩn=True.
  - **Ghi chú:** –

### [L1][TC-402] Sao chép mã voucher trên `/vouchers`
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-402` (`OMNI-455`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.05`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-402-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:11:22
  - **Kết quả thực tế:** Bấm Sao chép trên thẻ VALID10: toast chứa VALID10=True, nút đổi sang 'Đã lưu'=True.
  - **Ghi chú:** –

### [L1][TC-415] Admin xem cả mã hết hạn, tạo voucher hợp lệ (`TEST_V15`) và xoá voucher
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-415` (`OMNI-468`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.14`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-415-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:26:29
  - **Kết quả thực tế:** Admin thấy EXPIRED + nhãn Hết hạn=True; tạo TEST_V15 alert='Tạo mã giảm giá thành công!'; xuất hiện trên WebClient /vouchers=True; sau khi xóa và xác nhận không còn trên Admin=True.
  - **Ghi chú:** Đã xóa sạch TEST_V15 ở bước 4.

### [L1][TC-416] Từ chối tạo voucher có phần trăm giảm dưới biên (`0%`) (H-10)
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-416` (`OMNI-469`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.12`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-416-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:21:15
  - **Kết quả thực tế:** Tạo TEST_V0 với 0%: UI hiện alert 'Server error' (không báo quy tắc 1..100); API POST /admin/vouchers trả HTTP 500 body={'message': 'Server error'}.
  - **Ghi chú:** Thử lặp 2/2 lần đều tái hiện (lần 1: 'Server error', lần 2: 'Server error'). Xác nhận giả thuyết H-10 (NV-404).

### [L1][TC-417] Từ chối tạo voucher có phần trăm giảm vượt biên (`150%`) (H-10)
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-417` (`OMNI-470`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.13`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-417-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:21:22
  - **Kết quả thực tế:** Tạo TEST_V150 với 150%: UI hiện alert 'Server error'; API POST /admin/vouchers trả HTTP 500 body={'message': 'Server error'}.
  - **Ghi chú:** Thử lặp 2/2 lần đều tái hiện (lần 1: 'Server error', lần 2: 'Server error'). Xác nhận giả thuyết H-10 (NV-404).

### [L1][TC-418] Từ chối tạo voucher có mã trùng lặp (`VALID10`) (H-10)
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-418` (`OMNI-471`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.14`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-418-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:21:30
  - **Kết quả thực tế:** Tạo mã trùng VALID10: UI hiện alert 'Server error' (không báo 'Mã voucher đã tồn tại'); API POST /admin/vouchers trả HTTP 500 body={'message': 'Server error'}.
  - **Ghi chú:** Thử lặp 2/2 lần đều tái hiện (lần 1: 'Server error', lần 2: 'Server error'). Xác nhận giả thuyết H-10 (NV-404).

### [L1][TC-311] Khách thường đặt đơn 499.999₫ (dưới biên) chịu phí ship 30.000₫ trên /checkout và đơn lưu
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-311` (`OMNI-484`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.19`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-311-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:14:08
  - **Kết quả thực tế:** Trên /checkout: phí ship=30,000₫, tổng=529,999₫; đặt COD tạo đơn #6 lưu total_price=529,999₫ trên /orders.
  - **Ghi chú:** –

### [L1][TC-312] Khách thường đặt đơn 500.000₫ (tại biên) được miễn phí ship 0₫
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-312` (`OMNI-485`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.12`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-312-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:11:28
  - **Kết quả thực tế:** Sản phẩm [QA] Biên ship 500.000 trên /checkout: Phí vận chuyển=0₫ (Miễn phí), Tổng thanh toán=500,000₫.
  - **Ghi chú:** –

### [L1][TC-313] Khách thường đặt đơn 500.001₫ (trên biên) được miễn phí ship 0₫
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-313` (`OMNI-486`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.1`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-313-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:11:35
  - **Kết quả thực tế:** Sản phẩm [QA] Biên ship 500.001 trên /checkout: Phí vận chuyển=0₫ (Miễn phí), Tổng thanh toán=500,001₫.
  - **Ghi chú:** –

### [L1][TC-314] Khách VIP đặt đơn có tạm tính sau VIP 499.999₫ (giá gốc 600.000₫) chịu phí ship 30.000₫
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-314` (`OMNI-487`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.12`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-314-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:11:41
  - **Kết quả thực tế:** VIP mua [QA] Biên VIP 499.999 (giá gốc 600,000₫): hiển thị Đặc quyền VIP -100,001₫=True, Phí vận chuyển=30,000₫, Tổng thanh toán=529,999₫.
  - **Ghi chú:** –

### [L1][TC-315] Khách VIP đặt đơn có tạm tính sau VIP 500.000₫ và 500.001₫ được miễn phí ship 0₫
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-315` (`OMNI-488`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.18`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-315-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:11:48
  - **Kết quả thực tế:** TH1 [QA] Biên VIP 500.000: phí ship=0₫, tổng=500,000₫; TH2 [QA] Biên VIP 500.001: phí ship=0₫, tổng=500,001₫.
  - **Ghi chú:** –

### [L1][TC-316] Áp voucher PCT100 (100%) cho đơn 500.000₫ (tổng 0₫) và đơn 499.999₫ (còn 30.000₫ ship)
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-316` (`OMNI-489`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.22`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-316-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:11:59
  - **Kết quả thực tế:** TH1 (500,000₫ + PCT100): giảm=500,000₫, ship=0₫, tổng=0₫; TH2 (499,999₫ + PCT100): giảm=499,999₫, ship=30,000₫, tổng=30,000₫.
  - **Ghi chú:** –

### [L1][TC-317] Đối chiếu tổng thanh toán của tài khoản VIP hết hạn giữa /checkout và đơn lưu server
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-317` (`OMNI-490`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.22`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-317-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:14:20
  - **Kết quả thực tế:** vipexpired@gmail.com mua [QA] Biên VIP 500.000 (giá gốc 600,000₫): FE /checkout hiện 500,000₫, đơn #7 lưu server total_price=600,000₫ (vẫn áp giá VIP dù đã hết hạn).
  - **Ghi chú:** Thử lặp 2/2 lần (FE và BE đều không kiểm tra vip_expire_at). Xác nhận NV-304.

### [L1][TC-320] Đặt hàng thành công phương thức COD tạo đơn pending và xoá rỗng giỏ hàng
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-320` (`OMNI-493`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.18`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-320-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:14:33
  - **Kết quả thực tế:** Đặt COD [QA] Biên ship 500.000: toast thành công=True, chuyển hướng http://localhost:5174/orders, giỏ rỗng=True, đơn #8 status=pending, total=500,000₫.
  - **Ghi chú:** –

### [L1][TC-321] Đặt hàng thành công phương thức Chuyển khoản Ngân hàng hiển thị Techcombank và lưu payment_method=bank
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-321` (`OMNI-494`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.26`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-321-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:26:37
  - **Kết quả thực tế:** Checkout hiện Techcombank+STK 1903567890102=True; API GET /orders/7 lưu payment_method=bank, status=pending; trang /orders/7 hiện địa chỉ thật 'Nguyễn Trãi'=False, nhãn chuyển khoản=False.
  - **Ghi chú:** Thử lặp 2/2 lần. Xác nhận NV-307: /orders/:id không hiển thị đúng phương thức thanh toán chuyển khoản / địa chỉ thật của đơn.

### [L1][TC-323] Kiểm tra đặt hàng khi tồn kho biến thể bằng 0 hoặc vượt tồn kho và trừ tồn kho
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-323` (`OMNI-496`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.41`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-323-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:22:11
  - **Kết quả thực tế:** Size S (stock=0) thêm được vào giỏ; Size M (stock=1, SL=2) đặt hàng COD thành công tạo đơn #6 (600,000₫) thay vì bị chặn; kiểm tra GET /products/25 sau đặt thấy stock các biến thể giữ nguyên {XL: 100, L: 100, M: 1, S: 0} (không trừ tồn kho).
  - **Ghi chú:** Thử lặp 2/2 lần đều tái hiện. Xác nhận NV-308 (YC-312).

### [L1][TC-404] Từ chối áp `MIN300` khi tạm tính dưới `min_order` (`200,000₫ < 300,000₫`)
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-404` (`OMNI-457`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.2`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-404-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:12:12
  - **Kết quả thực tế:** Áp MIN300 cho đơn 200,000₫: hiện toast 'Đơn hàng cần tối thiểu...'=True, giảm=0₫, tổng giữ nguyên=230,000₫.
  - **Ghi chú:** –

### [L1][TC-405] Chấp nhận áp `MIN300` khi tạm tính bằng đúng biên `min_order` (`300,000₫`)
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-405` (`OMNI-458`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.13`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-405-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:12:24
  - **Kết quả thực tế:** Áp MIN300 tại biên 300,000₫ (Size L): giảm=30,000₫, phí ship=30,000₫, tổng thanh toán=300,000₫.
  - **Ghi chú:** –

### [L1][TC-406] Kiểm tra trần giảm tối đa `max_discount` (`CAP50` trên giỏ `500,000₫`)
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-406` (`OMNI-459`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.12`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-406-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:12:32
  - **Kết quả thực tế:** Áp CAP50 (20%, trần 50,000₫) cho đơn 500,000₫: giảm đúng trần=50,000₫, phí ship=0₫, tổng=450,000₫.
  - **Ghi chú:** –

### [L1][TC-407] Áp mã giảm 100% (`PCT100`) chỉ giảm tiền hàng, không trừ phí vận chuyển
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-407` (`OMNI-460`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.13`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-407-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:12:39
  - **Kết quả thực tế:** Áp PCT100 cho đơn 300,000₫ (Size L): giảm=300,000₫, phí ship giữ nguyên=30,000₫, tổng thanh toán=30,000₫.
  - **Ghi chú:** –

### [L1][TC-408] Khách VIP áp `VALID10` tính giảm giá trên tạm tính sau giảm VIP
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-408` (`OMNI-461`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.13`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-408-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:12:47
  - **Kết quả thực tế:** VIP áp VALID10 cho [QA] Biên VIP 500.000: giảm voucher=50,000₫ (10% của 500,000₫ sau VIP), ship=0₫, tổng=450,000₫.
  - **Ghi chú:** –

### [L1][TC-409] Từ chối mã voucher đã hết hạn (`EXPIRED`) tại `/checkout`
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-409` (`OMNI-462`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.22`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-409-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:12:55
  - **Kết quả thực tế:** Áp EXPIRED: toast 'Voucher đã hết hạn'=True, giảm=0₫, tổng giữ nguyên=230,000₫.
  - **Ghi chú:** –

### [L1][TC-410] Từ chối mã voucher không tồn tại (`KHONGTONTAI`) tại `/checkout`
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-410` (`OMNI-463`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.21`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-410-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:13:07
  - **Kết quả thực tế:** Áp KHONGTONTAI: toast 'Voucher không tồn tại'=True, giảm=0₫, tổng giữ nguyên=230,000₫.
  - **Ghi chú:** –

### [L1][TC-530] Dashboard giữ doanh thu 330,000₫ và chờ xử lý 1 sau khi khách hủy đơn 1
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-530` (`OMNI-434`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.13`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-530-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:21:44
  - **Kết quả thực tế:** PUT /orders/1/status={cancelled} HTTP 200 {'message': 'Đơn hàng đã được hủy', 'status': 'cancelled'}; Dashboard /admin hiển thị Doanh thu 330,000₫=True, đơn chờ xử lý=0 (API /admin/dashboard={'totalUsers': 10, 'totalSellers': 0, 'totalProducts': 29, 'totalOrders': 5, 'todayRevenue': 1620000, 'totalRevenue': 330000, 'platformRevenue': 330000, 'pendingOrders': 0, 'completedOrders': 1, 'chartData': [{'name': 'Thứ 2', 'revenue': 0}, {'name': 'Thứ 3', 'revenue': 0}, {'name': 'Thứ 4', 'revenue': 0}, {'name': 'Thứ 5', 'revenue': 0}, {'name': 'Thứ 6', 'revenue': 0}, {'name': 'Thứ 7', 'revenue': 0}, {'name': 'Chủ Nhật', 'revenue': 330000}]}).
  - **Ghi chú:** Chạy trên CSDL sạch 5 đơn seed trước các ca tạo đơn C3.

### [L1][TC-419] Chặn vai `thukho` truy cập quản trị voucher trên WebAdmin và API
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-419` (`OMNI-472`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.1`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-419-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:21:38
  - **Kết quả thực tế:** Sidebar thukho=['Tổng quan', 'Danh mục', 'Sản phẩm', 'Đơn hàng'] (ẩn Mã giảm giá=True); API GET /admin/vouchers HTTP 403 ({'message': 'Forbidden'}); gõ thẳng /admin/vouchers hiện 0 mã (bảng rỗng, không đá trang).
  - **Ghi chú:** Ghi nhận cho NV-405: UI không chuyển hướng nhưng không lộ dữ liệu vì API trả 403.

### [L1][TC-420] Chặn các vai `cskh`, `shipper`, `customer` gọi API `/admin/vouchers`
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-420` (`OMNI-473`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.23`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-420-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:13:21
  - **Kết quả thực tế:** GET /admin/vouchers (cskh@gmail.com) => HTTP 403 {'message': 'Forbidden'}; GET /admin/vouchers (shipper@gmail.com) => HTTP 403 {'message': 'Forbidden'}; GET /admin/vouchers (customer@gmail.com) => HTTP 403 {'message': 'Forbidden'}
  - **Ghi chú:** –

### [L1][TC-318] Từ chối giả mạo shipping_fee=0 và discount_amount=499999 khi gọi API POST /checkout
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-318` (`OMNI-491`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.16`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-318-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:15:15
  - **Kết quả thực tế:** POST /checkout giả mạo trả HTTP 200 {'message': 'Order created successfully', 'order_id': 10}; đơn lưu total_price=None (chấp nhận số tiền giả mạo 0₫ thay vì 529,999₫ hoặc từ chối 400).
  - **Ghi chú:** Xác nhận lỗ hổng H-01 (NV-306): backend tin tưởng shipping_fee & discount_amount từ client.

### [L1][TC-319] Từ chối mã voucher hết hạn EXPIRED khi gọi API POST /checkout
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-319` (`OMNI-492`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.16`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-319-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:15:25
  - **Kết quả thực tế:** POST /checkout với voucher_code='EXPIRED' trả HTTP 200 {'message': 'Order created successfully', 'order_id': 11}; đơn lưu total_price=None (không từ chối HTTP 400).
  - **Ghi chú:** Xác nhận lỗ hổng H-02 (NV-306): backend không kiểm tra lại hiệu lực voucher khi checkout.

### [L1][TC-322] Từ chối đặt hàng khi chưa chọn địa chỉ hoặc giỏ hàng rỗng trên UI và API POST /checkout
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-322` (`OMNI-495`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.19`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-322-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:13:35
  - **Kết quả thực tế:** UI noaddress hiện toast thiếu địa chỉ=True; giỏ rỗng vào /checkout chuyển về /cart=True; API thiếu address_id HTTP 400 {'message': 'Missing address'}; API items=[] HTTP 400 {'message': 'Cart is empty'}.
  - **Ghi chú:** –

### [L1][TC-324] Chặn khách chưa đăng nhập truy cập /checkout và gọi POST /checkout (HTTP 401)
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-324` (`OMNI-497`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.05`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-324-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:13:46
  - **Kết quả thực tế:** Truy cập /checkout khi chưa đăng nhập chuyển về http://localhost:5174/login; API POST /checkout không token trả HTTP 401 {'message': 'Unauthorized'}.
  - **Ghi chú:** –

### [L1][TC-325] Đo thời gian phản hồi đặt hàng POST /checkout đạt ngưỡng ≤ 2.000 ms trên local
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-325` (`OMNI-498`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.24`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-325-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:15:34
  - **Kết quả thực tế:** 3 lần gọi POST /checkout đều HTTP [200, 200, 200]: 3901.9 ms, 3840.3 ms, 3834.2 ms; trung bình = 3858.8 ms (vượt ngưỡng ≤ 2,000 ms).
  - **Ghi chú:** Đo 3 lần liên tiếp đều vượt 2,000 ms (do độ trễ kết nối tới Supabase cloud từ backend local).

### [L1][TC-411] Chặn gọi API `POST /vouchers/apply` khi chưa đăng nhập
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-411` (`OMNI-464`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.05`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-411-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:13:48
  - **Kết quả thực tế:** POST /vouchers/apply không có Authorization trả HTTP 401 body={'message': 'Unauthorized'}.
  - **Ghi chú:** –

### [L1][TC-412] Kiểm tra `POST /vouchers/apply` với `subtotal` âm (`-100000`) (H-16)
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-412` (`OMNI-465`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.08`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-412-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:13:51
  - **Kết quả thực tế:** POST /vouchers/apply subtotal=-100000 trả HTTP 200 body={'voucher': {'id': 4, 'code': 'VALID10', 'discount_percent': 10, 'max_discount': None, 'min_order': None, 'expired_at': '2027-12-19T16:42:34.74454+00:00', 'created_at': '2026-12-19T05:08:11.403062+00:00'}, 'discount_amount': -10000} (không từ chối HTTP 400).
  - **Ghi chú:** Thử lặp 2/2 lần đều tái hiện (HTTP 200, 200). Căn cứ NV-402 / H-16.

### [L1][TC-413] Kiểm tra `POST /vouchers/apply` với `subtotal` dạng chuỗi (`"abc"`) (H-16)
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-413` (`OMNI-466`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.08`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-413-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:13:55
  - **Kết quả thực tế:** POST /vouchers/apply subtotal='abc' trả HTTP 200 body={'voucher': {'id': 4, 'code': 'VALID10', 'discount_percent': 10, 'max_discount': None, 'min_order': None, 'expired_at': '2027-12-19T16:42:34.74454+00:00', 'created_at': '2026-12-19T05:08:11.403062+00:00'}, 'discount_amount': None} (không từ chối HTTP 400).
  - **Ghi chú:** Thử lặp 2/2 lần đều tái hiện (HTTP 200, 200). Căn cứ NV-402 / H-16.

### [L1][TC-414] Kiểm tra `POST /vouchers/apply` với `code` kiểu số (`12345`) (H-16)
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-414` (`OMNI-467`)
- **Assignee:** `Hà Doãn Quân`
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.07`
- **Environment:** `commit 2e34ba6 · Chrome 159.0.8154.112 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-414-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 20/12/2026 00:14:00
  - **Kết quả thực tế:** POST /vouchers/apply code=12345 trả HTTP 500 body={'message': 'Server error'} (lỗi 500 thay vì 400).
  - **Ghi chú:** Thử lặp 2/2 lần đều tái hiện (HTTP 500, 500). Căn cứ NV-402 / H-16.
