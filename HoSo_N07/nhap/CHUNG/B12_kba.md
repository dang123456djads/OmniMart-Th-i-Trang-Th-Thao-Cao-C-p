---
buoc: B12
cum: CHUNG
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Hà Doãn Quân (tự duyệt, bỏ qua rà soát theo quyết định nhóm)
---

# B12c – Tổng hợp kết quả kiểm thử tự động Selenium (Page Object) & Bản nháp đẩy Jira

## 1. Môi trường & Công cụ thực thi
- **Ngôn ngữ & thư viện:** `Python 3.11.9` · `selenium 4.55.0` · `pytest 8.4.2`
- **Trình duyệt:** `Google Chrome 159.0.8154.112` (chế độ headless `--headless=new`, `1366×900`, `implicitly_wait(0)`)
- **Hệ điều hành:** `Windows 11` · **Commit kiểm thử:** `2e34ba6`
- **CSDL:** Supabase riêng `omnimart-test-quan`, vừa reset `seed_qa.sql` ngày `20/12/2026`
- **Kết quả kiểm tra POM (B12d):** **Đạt** – 10/10 quy tắc Page Object Model (P1–P10), `0` vi phạm ở `tests/`, `pages/`, `utils/` ([B12d_kiem_tra_pom.md](B12d_kiem_tra_pom.md)).
- **Lệnh chạy lặp 5 lần:**
  ```powershell
  Set-Location HoSo_N07\kichban_tu_dong\selenium
  $env:HEADLESS="1"
  1..5 | ForEach-Object { .\.venv\Scripts\python -m pytest -m core -q --junitxml="bao_cao/ket_qua_$_.xml" }
  .\.venv\Scripts\python tools/tong_hop.py
  ```

## 2. Bảng tổng hợp từ `tools/tong_hop.py` (5 lần chạy `ket_qua_1.xml` .. `ket_qua_5.xml`)

| KBA | Số lần chạy | Số lần đạt | Thời gian TB (giây) | Ổn định | Ghi chú lỗi |
|---|---:|---:|---:|---|---|
| KBA-01 | 5 | 5 | 21.08 | Ổn định | Không |
| KBA-02 | 5 | 5 | 13.43 | Ổn định | Không |
| KBA-03 | 5 | 5 | 35.41 | Ổn định | Không |
| KBA-04 | 5 | 5 | 51.69 | Ổn định | Không |
| KBA-05 | 5 | 5 | 13.84 | Ổn định | Không |

> **Ghi chú phạm vi mở rộng:** Ngoài 5 KBA cốt lõi (14 ca quan trọng lặp 5 lần đạt 70/70 lượt), dự án Selenium tại `HoSo_N07/kichban_tu_dong/selenium/` còn bao phủ toàn bộ **103/103 TC** (`Tự động hoá được = Có` trên Jira `OMNI`, gồm 14 ca core + 89 ca mở rộng C1→C7). Lượt chạy quét toàn bộ 103 ca ghi nhận **94/103 ca đạt**, **9 ca không đạt** do lỗi sản phẩm thật (`TC-107`, `TC-207`, `TC-208`, `TC-416`, `TC-417`, `TC-418`, `TC-607`, `TC-608`, `TC-613`).

---

## 3. Danh sách 5 work item `Kịch bản tự động` đẩy lên Jira `OMNI`

### [KBA-01] Đăng nhập WebClient hợp lệ, sai mật khẩu và chặn customer vào WebAdmin
- **Work type:** `Kịch bản tự động`
- **Assignee:** `Hà Doãn Quân`
- **Labels:** `c1`
- **Số lần chạy:** `5`
- **Số lần đạt:** `5`
- **Thời gian chạy giây:** `21.08`
- **Ổn định:** `Ổn định`
- **Liên kết (`relates to`):** `TC-109` (`OMNI-513`), `TC-111` (`OMNI-515`), `TC-136` (`OMNI-540`)
- **Đính kèm:** `bao_cao/ket_qua_1.xml`, `bao_cao/ket_qua_2.xml`, `bao_cao/ket_qua_3.xml`, `bao_cao/ket_qua_4.xml`, `bao_cao/ket_qua_5.xml`
- **Description:**
  - **Ca phủ:** `TC-109`, `TC-111`, `TC-136` (3 ca, cụm C1).
  - **Công cụ & phiên bản:** Python 3.11.9 · selenium 4.55.0 · pytest 8.4.2 · Google Chrome 159.0.8154.112 · Windows 11.
  - **Tệp test & lớp Page Object:** `tests/test_kba01_dang_nhap_phan_quyen.py`; dùng `BasePage`, `LoginPage`, `HomePage`, `AdminLoginPage`.
  - **Lệnh chạy:** `$env:HEADLESS="1"; .\.venv\Scripts\python -m pytest -m kba01 -v`
  - **Tiền điều kiện môi trường:** Backend `:3000`, WebAdmin `:5173`, WebClient `:5174` đang chạy; CSDL Supabase riêng đã nạp `seed_qa.sql`.
  - **Nguồn dữ liệu:** `data/tai_khoan.csv` (`customer@gmail.com` / `123456`).
  - **Điều kiện kiểm tra:** `TC-109` đăng nhập thành công lưu `token` trong `localStorage` và về `/`; `TC-111` từ chối sai mật khẩu và hiển thị thông báo lỗi; `TC-136` chặn vai `customer` tại `/login` WebAdmin.
  - **Kết quả B12d:** Đạt (10/10 quy tắc POM P1–P10, 0 vi phạm).
  - **Nguyên nhân không ổn định:** Không có (5/5 lần đạt ổn định).

---

### [KBA-02] Tìm kiếm sản phẩm [QA] trên trang chủ và lọc danh mục rỗng trên /categories
- **Work type:** `Kịch bản tự động`
- **Assignee:** `Hà Doãn Quân`
- **Labels:** `c2`
- **Số lần chạy:** `5`
- **Số lần đạt:** `5`
- **Thời gian chạy giây:** `13.43`
- **Ổn định:** `Ổn định`
- **Liên kết (`relates to`):** `TC-201` (`OMNI-412`), `TC-203` (`OMNI-426`)
- **Đính kèm:** `bao_cao/ket_qua_1.xml`, `bao_cao/ket_qua_2.xml`, `bao_cao/ket_qua_3.xml`, `bao_cao/ket_qua_4.xml`, `bao_cao/ket_qua_5.xml`
- **Description:**
  - **Ca phủ:** `TC-201`, `TC-203` (2 ca, cụm C2).
  - **Công cụ & phiên bản:** Python 3.11.9 · selenium 4.55.0 · pytest 8.4.2 · Google Chrome 159.0.8154.112 · Windows 11.
  - **Tệp test & lớp Page Object:** `tests/test_kba02_tim_kiem_danh_muc.py`; dùng `BasePage`, `HomePage`, `CategoriesPage`.
  - **Lệnh chạy:** `$env:HEADLESS="1"; .\.venv\Scripts\python -m pytest -m kba02 -v`
  - **Tiền điều kiện môi trường:** Backend `:3000`, WebClient `:5174` đang chạy; CSDL Supabase riêng đã nạp `seed_qa.sql` (8 sản phẩm `[QA]`, danh mục con `[QA] Danh mục rỗng` có 0 sản phẩm).
  - **Nguồn dữ liệu:** Dữ liệu nền `seed_qa.sql` (`[QA]`, `Phụ kiện` → `[QA] Danh mục rỗng`).
  - **Điều kiện kiểm tra:** `TC-201` tìm `[QA]` trả đúng 8 thẻ sản phẩm; `TC-203` chọn `Phụ kiện` → `[QA] Danh mục rỗng` hiển thị `0 sản phẩm` và thông báo trạng thái rỗng.
  - **Kết quả B12d:** Đạt (10/10 quy tắc POM P1–P10, 0 vi phạm).
  - **Nguyên nhân không ổn định:** Không có (5/5 lần đạt ổn định).

---

### [KBA-03] Kiểm thử giá trị biên phí vận chuyển 500.000₫ trên /checkout (499.999 / 500.000 / 500.001)
- **Work type:** `Kịch bản tự động`
- **Assignee:** `Hà Doãn Quân`
- **Labels:** `c3`
- **Số lần chạy:** `5`
- **Số lần đạt:** `5`
- **Thời gian chạy giây:** `35.41`
- **Ổn định:** `Ổn định`
- **Liên kết (`relates to`):** `TC-311` (`OMNI-484`), `TC-312` (`OMNI-485`), `TC-313` (`OMNI-486`)
- **Đính kèm:** `bao_cao/ket_qua_1.xml`, `bao_cao/ket_qua_2.xml`, `bao_cao/ket_qua_3.xml`, `bao_cao/ket_qua_4.xml`, `bao_cao/ket_qua_5.xml`
- **Description:**
  - **Ca phủ:** `TC-311`, `TC-312`, `TC-313` (3 ca, cụm C3 – tham số hoá data-driven).
  - **Công cụ & phiên bản:** Python 3.11.9 · selenium 4.55.0 · pytest 8.4.2 · Google Chrome 159.0.8154.112 · Windows 11.
  - **Tệp test & lớp Page Object:** `tests/test_kba03_bien_phi_ship.py`; dùng `BasePage`, `LoginPage`, `HomePage`, `ProductDetailPage`, `CartPage`, `CheckoutPage`, `utils/money.py`, `utils/data_loader.py`.
  - **Lệnh chạy:** `$env:HEADLESS="1"; .\.venv\Scripts\python -m pytest -m kba03 -v`
  - **Tiền điều kiện môi trường:** Backend `:3000`, WebClient `:5174` đang chạy; CSDL Supabase riêng đã nạp `seed_qa.sql`.
  - **Nguồn dữ liệu:** `data/tai_khoan.csv` (`customer`), `data/bien_phi_ship.csv` (3 dòng biên 499.999 / 500.000 / 500.001).
  - **Điều kiện kiểm tra:** `TC-311` (499.999₫) chịu phí ship 30.000₫, tổng 529.999₫; `TC-312` (500.000₫) miễn phí ship 0₫, tổng 500.000₫; `TC-313` (500.001₫) miễn phí ship 0₫, tổng 500.001₫.
  - **Kết quả B12d:** Đạt (10/10 quy tắc POM P1–P10, 0 vi phạm).
  - **Nguyên nhân không ổn định:** Không có (5/5 lần đạt ổn định).

---

### [KBA-04] Xem danh sách voucher công khai và áp dụng mã hợp lệ / dưới biên / hết hạn trên /checkout
- **Work type:** `Kịch bản tự động`
- **Assignee:** `Hà Doãn Quân`
- **Labels:** `c4`
- **Số lần chạy:** `5`
- **Số lần đạt:** `5`
- **Thời gian chạy giây:** `51.69`
- **Ổn định:** `Ổn định`
- **Liên kết (`relates to`):** `TC-401` (`OMNI-454`), `TC-403` (`OMNI-456`), `TC-404` (`OMNI-457`), `TC-409` (`OMNI-462`)
- **Đính kèm:** `bao_cao/ket_qua_1.xml`, `bao_cao/ket_qua_2.xml`, `bao_cao/ket_qua_3.xml`, `bao_cao/ket_qua_4.xml`, `bao_cao/ket_qua_5.xml`
- **Description:**
  - **Ca phủ:** `TC-401`, `TC-403`, `TC-404`, `TC-409` (4 ca, cụm C4 – tham số hoá data-driven).
  - **Công cụ & phiên bản:** Python 3.11.9 · selenium 4.55.0 · pytest 8.4.2 · Google Chrome 159.0.8154.112 · Windows 11.
  - **Tệp test & lớp Page Object:** `tests/test_kba04_ap_dung_voucher.py`; dùng `BasePage`, `LoginPage`, `HomePage`, `VouchersPage`, `ProductDetailPage`, `CartPage`, `CheckoutPage`, `Toast`, `utils/money.py`, `utils/data_loader.py`.
  - **Lệnh chạy:** `$env:HEADLESS="1"; .\.venv\Scripts\python -m pytest -m kba04 -v`
  - **Tiền điều kiện môi trường:** Backend `:3000`, WebClient `:5174` đang chạy; CSDL Supabase riêng đã nạp `seed_qa.sql` trong ngày (để mã `TODAY` còn hạn).
  - **Nguồn dữ liệu:** `data/tai_khoan.csv` (`customer`), `data/voucher.csv` (3 dòng: `valid10`, `MIN300`, `EXPIRED`).
  - **Điều kiện kiểm tra:** `TC-401` `/vouchers` hiện `VALID10`, `TODAY` và ẩn `EXPIRED`; `TC-403` áp `valid10` giảm 30.000₫; `TC-404` từ chối `MIN300` với toast tối thiểu; `TC-409` từ chối `EXPIRED` với toast hết hạn.
  - **Kết quả B12d:** Đạt (10/10 quy tắc POM P1–P10, 0 vi phạm).
  - **Nguyên nhân không ổn định:** Không có (5/5 lần đạt ổn định; đã xử lý triệt để race condition React StrictMode trong `ProductDetailPage._ensure_size_active()`).

---

### [KBA-05] Kiểm tra phân quyền Sidebar Shipper và hai tab đơn hàng trên Shipper Portal
- **Work type:** `Kịch bản tự động`
- **Assignee:** `Hà Doãn Quân`
- **Labels:** `c5`
- **Số lần chạy:** `5`
- **Số lần đạt:** `5`
- **Thời gian chạy giây:** `13.84`
- **Ổn định:** `Ổn định`
- **Liên kết (`relates to`):** `TC-134` (`OMNI-538`), `TC-519` (`OMNI-399`)
- **Đính kèm:** `bao_cao/ket_qua_1.xml`, `bao_cao/ket_qua_2.xml`, `bao_cao/ket_qua_3.xml`, `bao_cao/ket_qua_4.xml`, `bao_cao/ket_qua_5.xml`
- **Description:**
  - **Ca phủ:** `TC-134`, `TC-519` (2 ca, cụm C1/C5).
  - **Công cụ & phiên bản:** Python 3.11.9 · selenium 4.55.0 · pytest 8.4.2 · Google Chrome 159.0.8154.112 · Windows 11.
  - **Tệp test & lớp Page Object:** `tests/test_kba05_webadmin_shipper.py`; dùng `BasePage`, `AdminLoginPage`, `Sidebar`, `ShipperPortalPage`.
  - **Lệnh chạy:** `$env:HEADLESS="1"; .\.venv\Scripts\python -m pytest -m kba05 -v`
  - **Tiền điều kiện môi trường:** Backend `:3000`, WebAdmin `:5173` đang chạy; CSDL Supabase riêng đã nạp `seed_qa.sql`.
  - **Nguồn dữ liệu:** `data/tai_khoan.csv` (`shipper@gmail.com` / `123456`).
  - **Điều kiện kiểm tra:** `TC-134` sidebar `shipper` chỉ hiển thị `Tổng quan` và `Shipper Portal`; `TC-519` vào `/admin/shipper` hiển thị đủ 2 tab `Đơn hàng chờ nhận` và `Đang đi giao`.
  - **Kết quả B12d:** Đạt (10/10 quy tắc POM P1–P10, 0 vi phạm).
  - **Nguyên nhân không ổn định:** Không có (5/5 lần đạt ổn định).

---

## 4. Cần kiểm tay trước khi báo lỗi
- Không có ca nào thất bại trong 5 KBA cốt lõi (70/70 lượt chạy đạt).
