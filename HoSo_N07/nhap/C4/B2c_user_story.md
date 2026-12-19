---
buoc: B2c
cum: C4
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Đặng Hải Đăng
---

# B2c – User Story – Cụm C4 (Voucher)

## 1. Bảng quyết định theo backlog (cau_hinh_nhom.md mục 9.2)

| Mã backlog | Quyết định | Lý do |
|---|---|---|
| US-401 | Giữ | Đủ căn cứ từ `YC-401`, `YC-402` và quan sát `P-C4-1`. |
| US-402 | Giữ | Đủ căn cứ từ `YC-402`, `YC-403`, `YC-404`, `YC-405` và quan sát `P-C4-1`. |
| US-403 | Giữ | Đủ căn cứ từ `YC-406`, `YC-407`, `YC-408` và quan sát `P-C4-2`. |

---

## 2. Danh sách User Story (Work type: Story)

### [US-401] Là khách chưa đăng nhập, tôi muốn xem danh sách voucher khả dụng
- **Work type:** Story · **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân · **Ưu tiên kiểm thử:** Cao · **Labels:** `c4`
- **Description:**
  - **Câu chuyện:** Là khách chưa đăng nhập (hoặc `customer`/`VIP`), tôi muốn xem danh sách các mã giảm giá đang còn hiệu lực và sao chép mã trên web, để sử dụng khi đặt hàng.
  - **Tiêu chí chấp nhận:**
    - `US-401-AC1` (Luồng chính): Cho trước hệ thống có các voucher còn hạn (`VALID10`, `MIN300`, `CAP50`, `TODAY`, `PCT100`…) và 1 mã hết hạn (`EXPIRED`) – Khi mở `http://localhost:5174/vouchers` – Thì hiển thị đầy đủ các voucher còn hạn kèm `% giảm`, đơn tối thiểu, giảm tối đa, ngày hết hạn và **ẩn** mã `EXPIRED` (`YC-401` / `LN-401`).
    - `US-401-AC2` (Luồng chính): Cho trước khách đang xem danh sách voucher tại `/vouchers` – Khi bấm nút `"Sao chép"` trên thẻ `VALID10` – Thì hiện toast `"Đã sao chép mã: VALID10"` và nút đổi sang trạng thái `"Đã lưu"` (`YC-401`).
    - `US-401-AC3` (Biên/lỗi): Cho trước có voucher `TODAY` hết hạn cuối ngày hôm nay và `EXPIRED` đã hết hạn hôm qua – Khi tải `/vouchers` – Thì `TODAY` vẫn hiển thị trong danh sách khả dụng còn `EXPIRED` bị loại bỏ (`YC-401` / `LN-401`).
    - `US-401-AC4` (Phân quyền): Cho trước khách chưa đăng nhập (không có JWT token) – Khi truy cập `/vouchers` (`GET /vouchers/list`) – Thì vẫn xem và sao chép được danh sách voucher công khai mà không bị yêu cầu đăng nhập (`YC-402`).
  - **Trang/endpoint:** `/vouchers` · `GET /vouchers/list`
  - **Ngoài phạm vi:** Mobile App.
  - **Nghi vấn liên quan:** Không.
  - **Nguồn:** `README.md` mục Tính năng nổi bật; `BaoCao_OmniMart_CNPM.docx` mục 2.1a; `WebClient/src/pages/Vouchers.jsx:12-36,80-139`; `vouchers.js:9-25`; Quan sát `P-C4-1` dòng 1.

### [US-402] Là customer, tôi muốn áp voucher khi thanh toán
- **Work type:** Story · **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân · **Ưu tiên kiểm thử:** Cao · **Labels:** `c4`
- **Description:**
  - **Câu chuyện:** Là `customer` (hoặc `VIP`), tôi muốn nhập và áp dụng mã giảm giá tại trang thanh toán trên web, để được trừ đúng số tiền khuyến mãi theo điều kiện của mã.
  - **Tiêu chí chấp nhận:**
    - `US-402-AC1` (Luồng chính): Cho trước `customer@gmail.com` có giỏ hàng `300,000₫` (hoặc `vip@gmail.com` có tạm tính sau VIP `500,000₫`) tại `/checkout` – Khi nhập mã hợp lệ `valid10` (không phân biệt hoa thường) hoặc `MIN300` (đúng biên `300,000₫`) và bấm Áp dụng – Thì hệ thống tính đúng mức giảm `10%` trên tạm tính sau VIP (`-30,000₫` / `-50,000₫`) và giữ nguyên phí vận chuyển (`YC-403` / `LN-402`).
    - `US-402-AC2` (Biên/lỗi): Cho trước giỏ hàng `500,000₫` tại `/checkout` – Khi áp mã `CAP50` (20%, tối đa `50,000₫`) – Thì số tiền giảm bị chặn ở đúng trần `-50,000₫` (thay vì `100,000₫`); khi áp `PCT100` trên giỏ `300,000₫` thì giảm `-300,000₫` tiền hàng và vẫn tính phí ship `30,000₫` (`YC-403` / `LN-402`).
    - `US-402-AC3` (Biên/lỗi): Cho trước giỏ hàng `200,000₫` tại `/checkout` – Khi áp lần lượt `MIN300`, `EXPIRED`, `KHONGTONTAI` – Thì hệ thống từ chối và báo đúng thông báo lỗi (`"Đơn hàng cần tối thiểu 300,000₫ để dùng voucher này"`, `"Voucher đã hết hạn"`, `"Voucher không tồn tại"`) (`YC-404` / `LN-402`).
    - `US-402-AC4` (Biên/lỗi): Cho trước `customer` gọi API `POST /vouchers/apply` – Khi gửi `subtotal` âm (`-100000`), `subtotal` dạng chuỗi (`"abc"`) hoặc `code` dạng số (`12345`) – Thì hệ thống phải từ chối với HTTP `400` thay vì trả giảm giá âm/`null` hoặc lỗi `500` (`YC-405` / `LN-402`) (Phỏng đoán – `NV-402`).
    - `US-402-AC5` (Phân quyền): Cho trước khách chưa đăng nhập (không có JWT token) – Khi gọi `POST /vouchers/apply` – Thì hệ thống chặn yêu cầu và trả HTTP `401` (`YC-402`).
  - **Trang/endpoint:** `/checkout` · `POST /vouchers/apply`
  - **Ngoài phạm vi:** Mobile App.
  - **Nghi vấn liên quan:** `NV-401` (H-02 – không kiểm lại voucher ở `POST /checkout`), `NV-402` (H-16 – thiếu kiểm kiểu dữ liệu ở `/vouchers/apply`), `NV-406` (hard reload `/checkout` đẩy về `/login`).
  - **Nguồn:** `BaoCao_OmniMart_CNPM.docx` mục 1.2, 2.1a; `vouchers.js:130-170`; `Checkout.jsx:88-96`; Quan sát `P-C4-1` dòng 2–7.

### [US-403] Là admin, tôi muốn tạo và xoá voucher
- **Work type:** Story · **Parent:** `[C4] Voucher` · **Assignee:** Hà Doãn Quân · **Ưu tiên kiểm thử:** Cao · **Labels:** `c4`
- **Description:**
  - **Câu chuyện:** Là `admin`, tôi muốn xem toàn bộ voucher, tạo mã giảm giá mới với các điều kiện hợp lệ và xoá mã không còn dùng trên WebAdmin, để vận hành các chương trình khuyến mãi của cửa hàng.
  - **Tiêu chí chấp nhận:**
    - `US-403-AC1` (Luồng chính): Cho trước `admin` (`dang@gmail.com`) đang ở `http://localhost:5173/admin/vouchers` – Khi xem danh sách và tạo mã hợp lệ `TEST_V15` (`15%`, tối đa `40,000₫`, tối thiểu `200,000₫`, hạn `2027-12-31`) – Thì danh sách hiển thị cả voucher hết hạn (`EXPIRED`) và voucher mới tạo xuất hiện ngay sau alert `"Tạo mã giảm giá thành công!"` (`YC-406` / `LN-401`, `LN-403`).
    - `US-403-AC2` (Luồng chính): Cho trước mã `TEST_V15` đang tồn tại trên `/admin/vouchers` – Khi bấm nút Xoá và xác nhận hộp thoại `window.confirm` – Thì `TEST_V15` bị xoá khỏi danh sách WebAdmin và không còn hiển thị trên WebClient `/vouchers` (`YC-406` / `LN-403`).
    - `US-403-AC3` (Biên/lỗi): Cho trước `admin` mở modal `"Thêm mã mới"` – Khi nhập `% giảm` ngoài khoảng `1–100` (`0` hoặc `150`) hoặc nhập mã trùng `VALID10` – Thì hệ thống phải từ chối tạo voucher và trả thông báo lỗi nghiệp vụ rõ ràng HTTP `400` (`YC-407` / `LN-403`).
    - `US-403-AC4` (Phân quyền): Cho trước người dùng có vai `thukho`, `cskh`, `shipper` hoặc `customer` – Khi truy cập `/admin/vouchers` hoặc gọi `/admin/vouchers*` – Thì `thukho`/`cskh`/`shipper` không thấy mục `"Mã giảm giá"` trên Sidebar và API trả HTTP `403`; `customer` bị chặn khỏi WebAdmin và nhận HTTP `403` từ API (`YC-408`).
  - **Trang/endpoint:** `/admin/vouchers` · `/admin/vouchers*`
  - **Ngoài phạm vi:** Sửa voucher trên WebAdmin (giao diện không có nút Sửa – `NV-403`); Mobile App.
  - **Nghi vấn liên quan:** `NV-403` (thiếu nút Sửa so với CNPM), `NV-404` (H-10 – trả HTTP 500 `"Server error"` thay vì 400), `NV-405` (`thukho` gõ thẳng URL không bị redirect trên UI).
  - **Nguồn:** `BaoCao_OmniMart_CNPM.docx` mục 2.1b; `WebAdmin/src/pages/Vouchers.jsx:27-72`; `admin.js:689-718`; Quan sát `P-C4-2` dòng 1–7.

---

## 3. Kiểm INVEST

| US | Độc lập | Thương lượng được | Có giá trị | Ước lượng được | Nhỏ | Kiểm thử được | Kết luận |
|---|---|---|---|---|---|---|---|
| US-401 | Đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt | Đạt |
| US-402 | Đạt | Đạt | Đạt | Đạt | Đạt (5 AC) | Đạt | Đạt |
| US-403 | Đạt | Đạt | Đạt | Đạt | Đạt (4 AC) | Đạt | Đạt |

---

## 4. Liên kết cần tạo & Bảng phủ YC → US

### Liên kết cần tạo trên Jira
- `US-401` `relates to` `YC-401`, `YC-402`, `P-C4-1`
- `US-402` `relates to` `YC-402`, `YC-403`, `YC-404`, `YC-405`, `P-C4-1`
- `US-403` `relates to` `YC-406`, `YC-407`, `YC-408`, `P-C4-2`

### Bảng phủ YC → US (8/8 YC cụm C4)
| Mã YC | Loại YC | US phủ |
|---|---|---|
| YC-401 | Chức năng | US-401 |
| YC-402 | Bảo mật và phân quyền | US-401, US-402 |
| YC-403 | Luật nghiệp vụ | US-402 |
| YC-404 | Luật nghiệp vụ | US-402 |
| YC-405 | Luật nghiệp vụ | US-402 |
| YC-406 | Chức năng | US-403 |
| YC-407 | Luật nghiệp vụ | US-403 |
| YC-408 | Bảo mật và phân quyền | US-403 |

---

## 5. Thống kê, Tự kiểm & Câu hỏi cần chốt
- **Thống kê:** 3 US (`US-401`..`US-403`), 13 AC (mỗi US 4–5 AC), phủ `8/8` YC của cụm C4 (100%).
- **Tự kiểm:** Mọi Story đều có đủ ≥ 1 AC luồng chính, ≥ 1 AC biên/lỗi, ≥ 1 AC phân quyền; mọi AC đều trích mã `YC-xxx`/`LN-xxx` tồn tại trong `B2b_yeu_cau.md`; không có nội dung Mobile App.
- **Câu hỏi cần chốt:** Đã chốt (`B2b_yeu_cau.md` cụm C4 đã `DAT`; giữ thứ tự đẩy Jira: đẩy `B2b` trước rồi đẩy `B2c` để tạo liên kết `US relates to YC`).
