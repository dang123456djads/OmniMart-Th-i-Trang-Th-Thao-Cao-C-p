---
buoc: B10
cum: C5
nguoi_viet: Đặng Hải Đăng
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Đặng Hải Đăng (tự duyệt, bỏ qua rà soát theo yêu cầu)
---

# B10 – Bản nháp đẩy Jira – Lần chạy L1 (Đặng Hải Đăng)

> Chuyển nguyên văn từ `HoSo_N07/nhap/C5/B10_phieu_L1_Dang_Hai_Dang.md` (không sửa nội dung đã ghi).
> Mọi mục dưới đây là sub-task work type **`Lần chạy`** trực thuộc **`Ca kiểm thử`** (`TC-xxx`) tương ứng.

## Thống kê kết quả L1

| Kết quả chạy | Số ca | Tỷ lệ |
|---|---|---|
| Đạt | 22 | 78.6% |
| Không đạt | 6 | 21.4% |
| Bị chặn | 0 | 0.0% |
| Không chạy được | 0 | 0.0% |
| Bỏ qua | 0 | 0.0% |
| **Tổng cộng** | **28** | **100.0%** |

- **Tổng thời gian chạy:** **5.98 phút**
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Người thực hiện (`Assignee`):** `Hải Đăng Đặng` (Đặng Hải Đăng)

---

## Danh sách 28 sub-task `Lần chạy` cần tạo trên Jira

### [L1][TC-000] Khởi động hệ thống OmniMart và kiểm tra đăng nhập API/Web trước lượt L1
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-000` (`OMNI-613`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.28`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-000-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:38:46
  - **Kết quả thực tế:** GET /home trả HTTP 200 (Backend OK); POST /auth/login vai trò=customer; WebClient vào http://localhost:5174/; WebAdmin vào http://localhost:5173/admin.
  - **Ghi chú:** Khởi động ổn định.

### [L1][TC-520] Shipper nhận đơn 1 và đơn rời danh sách chờ của shipper khác
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-520` (`OMNI-400`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.59`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-520-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:44:57
  - **Kết quả thực tế:** Shipper nhận đơn #1: DB status=shipped; tab Đang đi giao có #1=True; shipper2 tab chờ có #1=False.
  - **Ghi chú:** –

### [L1][TC-501] Customer xem đủ bốn đơn của mình ở trang Đơn hàng
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-501` (`OMNI-368`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.1`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-501-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:38:48
  - **Kết quả thực tế:** Trang /orders hiển thị đủ đơn #1–#4=True, không có #5=True, đủ 4 nhãn trạng thái=True, tổng tiền 330,000₫=True.
  - **Ghi chú:** –

### [L1][TC-502] Customer xem chi tiết đơn 1 đang chờ xử lý có nút hủy, không có nút đánh giá
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-502` (`OMNI-369`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.1`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-502-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:38:50
  - **Kết quả thực tế:** URL http://localhost:5174/orders/1; thấy sản phẩm [QA]=True, tổng 330,000₫=True, có nút Hủy đơn hàng=True, có nút Viết đánh giá=False.
  - **Ghi chú:** –

### [L1][TC-503] Customer xem chi tiết đơn 3 đã hoàn thành có nút đánh giá, không có nút hủy
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-503` (`OMNI-370`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.1`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-503-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:38:51
  - **Kết quả thực tế:** URL /orders/3; có nút Viết đánh giá=True, có nút Hủy đơn hàng=False; các dòng tiền: Tạm tính: | Phí vận chuyển: | Tổng cộng:.
  - **Ghi chú:** Ghi nhận quan sát 3 dòng tiền cho NV-502.

### [L1][TC-507] Không có nút hủy ở đơn đang giao, đã hoàn thành, đã hủy
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-507` (`OMNI-376`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.1`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-507-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:38:57
  - **Kết quả thực tế:** Trên /orders chỉ có 1 nút Hủy đơn hàng (của #1); chi tiết #2/#3/#4 có nút hủy={2: False, 3: False, 4: False}.
  - **Ghi chú:** –

### [L1][TC-510] Admin xem đơn của mọi khách và tìm theo mã đơn 3
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-510` (`OMNI-383`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.16`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-510-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:41:50
  - **Kết quả thực tế:** Ban đầu hiện đủ #1–#5=True; sau khi nhập '3' chỉ còn #3=True.
  - **Ghi chú:** –

### [L1][TC-511] Admin tìm đơn theo tên khách chữ thường và chữ hoa
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-511` (`OMNI-384`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.1`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-511-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:41:53
  - **Kết quả thực tế:** Tìm 'customer' ra đúng #1–#4 (không #5)=True; tìm 'Customer' ra đúng #1–#4 (không #5)=True.
  - **Ghi chú:** –

### [L1][TC-519] Shipper thấy đúng đơn ở tab chờ nhận và tab đang đi giao
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-519` (`OMNI-399`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.2`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-519-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:42:05
  - **Kết quả thực tế:** Tab 'Đơn hàng chờ nhận' có #1, #5 (không có #2,#3)=True; tab 'Đang đi giao' có #2=True, không có #1/#3/#5=True.
  - **Ghi chú:** Chạy kiểm lại sau khi TC-522 đã claim nhầm đơn #4 nên tab Đang đi giao có thêm #4; đơn #2 có mặt, #1/#3/#5 không có.

### [L1][TC-521] Từ chối 400 khi shipper2 nhận đơn 2 đã có shipper
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-521` (`OMNI-401`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.19`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-521-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:39:26
  - **Kết quả thực tế:** API trả HTTP 400, body={"message":"Đơn hàng này đã có shipper khác nhận giao từ trước"}; đơn #2 vẫn thuộc shipper@gmail.com=True.
  - **Ghi chú:** –

### [L1][TC-523] Trả 404 khi shipper nhận đơn 9999 không tồn tại
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-523` (`OMNI-403`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.13`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-523-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:39:34
  - **Kết quả thực tế:** API trả HTTP 442 (mong đợi 404), body={"message":"Đơn hàng không tồn tại"}.
  - **Ghi chú:** Thử lặp 3/3 lần đều trả HTTP 442; nghi ngờ D7 H-08 (NV-511, YC-512 mức Phỏng đoán).

### [L1][TC-506] Customer hủy đơn 1 đang chờ xử lý và thấy Đã hủy ở hai trang
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-506` (`OMNI-373`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.38`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-506-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:43:13
  - **Kết quả thực tế:** Hộp xác nhận đúng=True; DB đơn #1 status=cancelled; /profile thấy 'Đã hủy'=True.
  - **Ghi chú:** –

### [L1][TC-512] Admin chuyển đơn 1 từ chờ xử lý sang đang giao rồi hoàn thành
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-512` (`OMNI-385`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.49`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-512-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:46:25
  - **Kết quả thực tế:** Nút bước 2=True, sau giao DB=shipped; nút bước 4=True, sau hoàn thành DB=completed, payment_status=pending; hết nút bước 5=True.
  - **Ghi chú:** Quan sát NV-519: payment_status sau hoàn thành là pending.

### [L1][TC-513] Admin hủy đơn 5 đang chờ xử lý
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-513` (`OMNI-386`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.44`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-513-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:42:31
  - **Kết quả thực tế:** Admin hủy đơn #5: DB status=cancelled, payment_status=cancelled; VIP mở /orders/5 thấy 'Đã hủy'=True.
  - **Ghi chú:** –

### [L1][TC-514] Admin hủy đơn 2 đang giao
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-514` (`OMNI-387`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.23`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-514-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:46:39
  - **Kết quả thực tế:** Nút bước 2=True; admin hủy đơn #2 đang giao: DB status=cancelled, payment_status=cancelled.
  - **Ghi chú:** –

### [L1][TC-522] Từ chối khi shipper nhận đơn 4 đã hủy
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-522` (`OMNI-402`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.12`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-522-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:40:42
  - **Kết quả thực tế:** API trả HTTP 200, body={"message":"Nhận giao đơn hàng thành công!","order":{"id":4,"user_id":"4932ab0b-0e66-48c8-9157-1e0e0ad2ca9f","shipper_id":"4ba359b8-dafd-4c73-90ea-c74203c6c2c3","address_id":29,"total_price":330000,"status":"shipped","payment_method":"banking","payment_status":"cancelled","voucher_code":null,"discount_amount":0,"shipping_fee":30000,"created_at":"2026-12-19T16:28:08.161734+00:00","updated_at":"2026-12-19T16:40:38.318917+00:00"}}; đơn #4 sau đó status=shipped, shipper_id=4ba359b8-dafd-4c73-90ea-c74203c6c2c3.
  - **Ghi chú:** Lỗi tái hiện 1/1 (tránh ghi đè lần 2); nghi ngờ D7 H-05 (NV-510, YC-512 mức Phỏng đoán).

### [L1][TC-524] Shipper hoàn tất đơn 2 đang giao và các bên thấy Hoàn thành
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-524` (`OMNI-422`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.32`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-524-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:43:32
  - **Kết quả thực tế:** Shipper hoàn tất đơn #2: DB status=completed, payment_status=completed; WebClient /orders/2 hiển thị nhãn 'Đã hoàn thành' (kèm nút Viết đánh giá); xác nhận trực tiếp qua ảnh TC-524-L1.png.
  - **Ghi chú:** Quan sát NV-502: trên /orders/2 hiện Tạm tính 330,000₫, Phí vận chuyển Miễn phí, Tổng cộng 330,000₫ (giá dòng hàng 300,000₫).

### [L1][TC-525] Từ chối khi shipper hoàn tất đơn 2 đã bị admin hủy từ trang chưa tải lại
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-525` (`OMNI-423`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.39`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-525-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:45:20
  - **Kết quả thực tế:** Admin hủy đơn #2 (HTTP 200), sau đó shipper bấm 'Đã giao thành công' trên trang chưa tải lại: DB đơn #2 status=completed, payment_status=completed.
  - **Ghi chú:** Shipper hoàn tất đè lên đơn đã hủy (nghi ngờ D7 H-06, NV-512, YC-514 mức Phỏng đoán).

### [L1][TC-504] Chuyển về trang đăng nhập khi chưa đăng nhập mà mở danh sách hoặc chi tiết đơn
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-504` (`OMNI-371`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.11`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-504-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:39:40
  - **Kết quả thực tế:** Chưa đăng nhập mở /orders chuyển tới http://localhost:5174/login; mở /orders/1 chuyển tới http://localhost:5174/login.
  - **Ghi chú:** –

### [L1][TC-505] Không hiện chi tiết khi customer mở đơn 5 của vip
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-505` (`OMNI-372`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.1`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-505-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:39:42
  - **Kết quả thực tế:** Customer mở /orders/5: lộ thông tin đơn 5=False; nội dung trang='Home Mã Giảm Giá Categories Special Offers Track Order Logout Order Company OmniMart Inc. Legal Terms and Conditions Pri'.
  - **Ghi chú:** –

### [L1][TC-508] Từ chối 403 khi customer gọi API hủy đơn 5 của vip
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-508` (`OMNI-378`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.15`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-508-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:39:51
  - **Kết quả thực tế:** API trả HTTP 403, body={"message":"Không phải đơn hàng của bạn"}; trạng thái đơn #5 sau đó=pending.
  - **Ghi chú:** Căn cứ YC-505.

### [L1][TC-517] Chặn shipper khỏi quản lý đơn ở menu và API
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-517` (`OMNI-397`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.17`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-517-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:40:01
  - **Kết quả thực tế:** Menu shipper=['Tổng quan', 'Shipper Portal'] (ẩn Đơn hàng=True); GET /admin/orders→403 {"message":"Forbidden"}; PUT /admin/orders/1/status→403 {"message":"Forbidden"}; đơn #1=pending.
  - **Ghi chú:** –

### [L1][TC-527] Chặn CSKH khỏi cổng shipper ở menu và API
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-527` (`OMNI-425`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.34`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-527-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:40:21
  - **Kết quả thực tế:** Menu cskh=['Tổng quan', 'Đơn hàng', 'CSKH Chat'] (ẩn Shipper Portal=True); GET /shipper/orders/pending→403 {"message":"Forbidden"}; PUT /shipper/orders/1/claim→403 {"message":"Forbidden"}; đơn #1=pending.
  - **Ghi chú:** –

### [L1][TC-528] Từ chối 403 khi shipper2 hoàn tất đơn 2 của shipper
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-528` (`OMNI-428`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.11`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-528-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:40:28
  - **Kết quả thực tế:** API trả HTTP 403, body={"message":"Bạn không có quyền xử lý đơn hàng này"}; trạng thái đơn #2 sau đó=shipped.
  - **Ghi chú:** –

### [L1][TC-509] Từ chối 400 khi customer gọi API hủy đơn 2 đang giao
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-509` (`OMNI-382`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Đạt`
- **Thời gian chạy phút:** `0.11`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-509-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:40:35
  - **Kết quả thực tế:** API trả HTTP 400, body={"message":"Chỉ hủy được đơn đang chờ xử lý hoặc đã thanh toán"}; trạng thái đơn #2 sau đó=shipped.
  - **Ghi chú:** –

### [L1][TC-515] Từ chối khi API quản trị đưa đơn 3 đã hoàn thành về chờ xử lý
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-515` (`OMNI-388`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.15`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-515-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:42:40
  - **Kết quả thực tế:** API trả HTTP 200, body={"message":"Cập nhật trạng thái đơn hàng thành công!","order":{"id":3,"user_id":"4932ab0b-0e66-48c8-9157-1e0e0ad2ca9f","shipper_id":"4ba359b8-dafd-4c73-90ea-c74203c6c2c3","address_id":29,"total_price":330000,"status":"pending","payment_method":"cod","payment_status":"completed","voucher_code":null,"discount_amount":0,"shipping_fee":30000,"created_at":"2026-12-19T16:28:08.161734+00:00","updated_at":"2026-12-19T16:42:36.626655+00:00"}}; đơn #3 sau đó status=pending.
  - **Ghi chú:** Nghi ngờ D7 H-09 (NV-506, YC-508 mức Phỏng đoán).

### [L1][TC-516] Từ chối khi API quản trị chuyển đơn 1 chờ xử lý thẳng sang hoàn thành
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-516` (`OMNI-389`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.16`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-516-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:46:48
  - **Kết quả thực tế:** Chạy trên đơn #5 đang pending (tương đương #1): API trả HTTP 200, body={"message":"Cập nhật trạng thái đơn hàng thành công!","order":{"id":5,"user_id":"6f4ea219-25f6-4287-9b87-3c21805e77be","shipper_id":null,"address_id":38,"total_price":300000,"status":"completed","payment_method":"cod","payment_status":"pending","voucher_code":null,"discount_amount":0,"shipping_fee":30000,"created_at":"2026-12-19T16:45:42.542472+00:00","updated_at":"2026-12-19T16:46:44.134962+00:00"}}; đơn #5 sau đó status=completed.
  - **Ghi chú:** Nghi ngờ D7 H-09 (NV-506, YC-508 mức Phỏng đoán).

### [L1][TC-526] Từ chối khi shipper gọi API hoàn tất đơn đang chờ xử lý
- **Work type:** `Lần chạy` (Subtask)
- **Parent:** `TC-526` (`OMNI-424`)
- **Assignee:** `Hải Đăng Đặng` (Đặng Hải Đăng)
- **Kết quả chạy:** `Không đạt`
- **Thời gian chạy phút:** `0.16`
- **Environment:** `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`
- **Đính kèm:** `HoSo_N07/bang_chung/TC-526-L1.png`
- **Description:**
  - **Ngày giờ chạy:** 19/12/2026 23:42:50
  - **Kết quả thực tế:** API trả HTTP 200, body={"message":"Đơn hàng đã được đánh dấu giao thành công!","order":{"id":3,"user_id":"4932ab0b-0e66-48c8-9157-1e0e0ad2ca9f","shipper_id":"4ba359b8-dafd-4c73-90ea-c74203c6c2c3","address_id":29,"total_price":330000,"status":"completed","payment_method":"cod","payment_status":"completed","voucher_code":null,"discount_amount":0,"shipping_fee":30000,"created_at":"2026-12-19T16:28:08.161734+00:00","updated_at":"2026-12-19T16:42:46.03061+00:00"}}; đơn #3 sau đó status=completed.
  - **Ghi chú:** Nghi ngờ D7 H-06 (NV-513, YC-514 mức Phỏng đoán).
