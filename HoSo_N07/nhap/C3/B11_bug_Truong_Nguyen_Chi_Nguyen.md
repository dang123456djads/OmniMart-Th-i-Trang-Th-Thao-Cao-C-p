---
buoc: B11
cum: C3
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# B11 – Báo cáo lỗi – Cụm C3 (Trương Nguyễn Chí Nguyên)

- **Nguồn đối chiếu:** `HoSo_N07/jira/snapshot/latest/` (sau `J-PULL` ngày 20/12/2026), `HoSo_N07/jira/jira_config.md`, `HoSo_N07/nhap/C3/B10_phieu_L1_Truong_Nguyen_Chi_Nguyen.md`.
- **Kiểm tra trùng lặp trên Jira:** Không có Bug trùng trên cụm C3 (hiện trên Jira mới có 4 Bug cụm C5: `BUG-501`–`BUG-504`).
- **Priority:** Để trống theo quy định B11 mục 4 (chờ Test Lead Lê Quang Trường duyệt `NEW → CONFIRMED` và đặt `Priority`).

---

## 1. Danh sách Bug cần tạo trên Jira (2 Bug)

### [BUG-301] WebClient giỏ hàng – rò rỉ sản phẩm trong localStorage sang tài khoản khác – khi đăng xuất và đăng nhập tài khoản mới

- **Work type:** Bug
- **Summary:** `[BUG-301] WebClient giỏ hàng – rò rỉ sản phẩm trong localStorage sang tài khoản khác – khi đăng xuất và đăng nhập tài khoản mới`
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Priority:** *(để trống – chờ Test Lead đặt)*
- **Trường:**
  - `Severity` = `Cao` *(Lý do: rò rỉ dữ liệu giỏ hàng giữa hai tài khoản khách hàng khác nhau trên cùng trình duyệt, có thể dẫn tới đặt nhầm sản phẩm của người dùng trước.)*
  - `Tần suất tái hiện` = `Luôn tái hiện`
  - `Environment` = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** `functional`, `c3`
- **Liên kết (`relates to`):** `TC-304` (`OMNI-477`), `YC-302` (`OMNI-159`), `L1-TC-304` (`OMNI-702`)
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-301.png` *(bản sao từ `TC-304-L1.png`)*
- **Description:**
  - **Tiền điều kiện:** Hệ thống OmniMart chạy bình thường; có 2 tài khoản `customer@gmail.com` / `123456` và `noaddress@gmail.com` / `123456` (`DL-301`); đang đăng nhập `customer@gmail.com` trên `http://localhost:5174` và có 1 sản phẩm `[QA] Tồn kho & biến thể` size `L` (`300.000₫`, SL `1`) trong giỏ hàng.
  - **Bước tái hiện:**
    1. Bấm nút `Logout` trên thanh điều hướng WebClient (`http://localhost:5174`).
    2. Đăng nhập bằng tài khoản `noaddress@gmail.com` / `123456` tại `http://localhost:5174/login`.
    3. Mở trang giỏ hàng `http://localhost:5174/cart`.
  - **Kết quả thực tế:** Giỏ hàng của `noaddress@gmail.com` vẫn hiển thị nguyên sản phẩm `[QA] Tồn kho & biến thể` (`300.000₫`, SL `1`, badge `1`) của `customer@gmail.com` vì khoá `omnimart_cart` trong `localStorage` không được xoá khi đăng xuất và không tách theo `user_id`.
  - **Kết quả mong đợi và căn cứ:** Giỏ hàng của `noaddress@gmail.com` phải trống, không hiển thị sản phẩm cũ của tài khoản `customer@gmail.com` (`YC-302` – mức tin cậy `Suy ra từ hành vi`, `NV-301`).
  - **Ghi chú:** Đã quan sát lặp lại ổn định cả ở phiên khám phá `P-C3-1` và lượt chạy `L1-TC-304` (`OMNI-702`, 19/12/2026 23:59).

---

### [BUG-302] WebClient /checkout – chấp nhận lưu địa chỉ toàn khoảng trắng và số điện thoại không phải số – khi thêm địa chỉ giao hàng mới

- **Work type:** Bug
- **Summary:** `[BUG-302] WebClient /checkout – chấp nhận lưu địa chỉ toàn khoảng trắng và số điện thoại không phải số – khi thêm địa chỉ giao hàng mới`
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Priority:** *(để trống – chờ Test Lead đặt)*
- **Trường:**
  - `Severity` = `Trung bình` *(Lý do: cho phép lưu bản ghi địa chỉ giao hàng không hợp lệ gồm toàn khoảng trắng hoặc SĐT bằng chữ vào CSDL, gây lỗi dữ liệu giao nhận nhưng không chặn luồng người dùng nhập đúng.)*
  - `Tần suất tái hiện` = `Luôn tái hiện`
  - `Environment` = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** `validation`, `c3`
- **Liên kết (`relates to`):** `TC-309` (`OMNI-482`), `YC-305` (`OMNI-162`), `L1-TC-309` (`OMNI-705`)
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-302.png` *(bản sao từ `TC-309-L1.png`)*
- **Description:**
  - **Tiền điều kiện:** Hệ thống OmniMart chạy bình thường; đăng nhập `noaddress@gmail.com` / `123456` (`DL-301`, `DL-305`) trên `http://localhost:5174`; giỏ hàng có ít nhất 1 sản phẩm; mở trang `http://localhost:5174/checkout`.
  - **Bước tái hiện:**
    1. Trên `http://localhost:5174/checkout`, bấm `"Thêm địa chỉ mới"`, nhập `"   "` (toàn khoảng trắng) vào cả 3 ô Họ tên, Số điện thoại, Địa chỉ cụ thể, rồi bấm `"Lưu địa chỉ"`.
    2. Bấm `"Thêm địa chỉ mới"`, nhập Họ tên `TEST_InvalidPhone`, Số điện thoại `abc`, Địa chỉ cụ thể `TEST_Addr`, rồi bấm `"Lưu địa chỉ"`.
  - **Kết quả thực tế:** Cả hai lần gửi dữ liệu không hợp lệ đều được hệ thống chấp nhận với toast `"Thêm địa chỉ giao hàng thành công!"` và lưu thành thẻ địa chỉ giao hàng hợp lệ trong danh sách.
  - **Kết quả mong đợi và căn cứ:** Hệ thống từ chối cả hai trường hợp đầu vào không hợp lệ, không lưu địa chỉ toàn khoảng trắng hoặc số điện thoại `"abc"` (`YC-305` – mức tin cậy `Suy ra từ hành vi`, `NV-303`).
  - **Ghi chú:** Đã quan sát lặp lại ổn định cả ở phiên khám phá `P-C3-1` và lượt chạy `L1-TC-309` (`OMNI-705`, 20/12/2026 00:00).

---

## Tự kiểm cuối bản nháp
- [x] Mọi ca `Không đạt` cụm C3 (`TC-304`, `TC-309`) đều đã lập Bug tương ứng (`BUG-301`, `BUG-302`).
- [x] Không có Bug trùng trên Jira.
- [x] Đủ `Severity` (+ 1 câu lý do), `Tần suất tái hiện`, `Environment`, 2 `Labels` (loại lỗi + cụm), để trống `Priority`.
- [x] Đủ liên kết `relates to` (`TC`, `YC`, `Lần chạy`) và ảnh đính kèm `BUG-301.png`, `BUG-302.png`.
- [x] Không đề xuất sửa lỗi, không lập kế hoạch kiểm lại.
