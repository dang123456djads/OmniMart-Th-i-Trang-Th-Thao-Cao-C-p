---
buoc: B11
cum: C2
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# B11 – Báo cáo lỗi – Cụm C2 (Trương Nguyễn Chí Nguyên)

- **Nguồn đối chiếu:** `HoSo_N07/jira/snapshot/latest/` (sau `J-PULL` ngày 20/12/2026), `HoSo_N07/jira/jira_config.md`, `HoSo_N07/nhap/C3/B10_phieu_L1_Truong_Nguyen_Chi_Nguyen.md`.
- **Kiểm tra trùng lặp trên Jira:** Không có Bug trùng trên cụm C2 (hiện trên Jira mới có 4 Bug cụm C5: `BUG-501`–`BUG-504`).
- **Priority:** Để trống theo quy định B11 mục 4 (chờ Test Lead Lê Quang Trường duyệt `NEW → CONFIRMED` và đặt `Priority`).

---

## 1. Danh sách Bug cần tạo trên Jira (2 Bug)

### [BUG-201] WebAdmin sản phẩm – không chặn giá âm (-10000) và Backend trả HTTP 500 thay vì 400 – khi tạo sản phẩm mới

- **Work type:** Bug
- **Summary:** `[BUG-201] WebAdmin sản phẩm – không chặn giá âm (-10000) và Backend trả HTTP 500 thay vì 400 – khi tạo sản phẩm mới`
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Priority:** *(để trống – chờ Test Lead đặt)*
- **Trường:**
  - `Severity` = `Trung bình` *(Lý do: thao tác tạo sản phẩm với giá âm gây lỗi máy chủ HTTP 500 kèm thông báo chung chung thay vì từ chối đầu vào 400, nhưng không làm hỏng dữ liệu sản phẩm hợp lệ hiện có.)*
  - `Tần suất tái hiện` = `Luôn tái hiện`
  - `Environment` = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** `validation`, `c2`
- **Liên kết (`relates to`):** `TC-212` (`OMNI-439`), `YC-208` (`OMNI-76`), `L1-TC-212` (`OMNI-690`)
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-201.png` *(bản sao từ `TC-212-L1.png`)*
- **Description:**
  - **Tiền điều kiện:** Hệ thống OmniMart chạy bình thường; đăng nhập WebAdmin (`http://localhost:5173/login`) bằng tài khoản `dang@gmail.com` / `123456` (`DL-501`); đang ở trang `http://localhost:5173/admin/products`.
  - **Bước tái hiện:**
    1. Bấm nút thêm sản phẩm mới trên `http://localhost:5173/admin/products`.
    2. Nhập tên sản phẩm `TEST_SP_NEG`, nhập giá `-10000`, chọn danh mục hợp lệ.
    3. Bấm nút lưu sản phẩm và quan sát giao diện cùng phản hồi mạng `POST /admin/products`.
  - **Kết quả thực tế:** Giao diện WebAdmin không chặn giá trị âm `-10000` khi gửi biểu mẫu; Backend trả về `HTTP 500 {"message":"Không thể tạo sản phẩm"}` thay vì mã lỗi đầu vào không hợp lệ `HTTP 400`.
  - **Kết quả mong đợi và căn cứ:** Hệ thống từ chối tạo sản phẩm khi giá âm, trả lỗi đầu vào không hợp lệ (`HTTP 400`) kèm thông báo rõ ràng cho người quản trị và không thêm `TEST_SP_NEG` vào danh sách (`YC-208` – mức tin cậy `Có tài liệu`, `LN-203`, `NV-203`).
  - **Ghi chú:** Quan sát tại lượt chạy `L1-TC-212` (`OMNI-690`, 19/12/2026 23:53).

---

### [BUG-202] WebAdmin phân quyền – không chặn giao diện /admin/products và /admin/categories – khi vai cskh hoặc shipper gõ thẳng URL

- **Work type:** Bug
- **Summary:** `[BUG-202] WebAdmin phân quyền – không chặn giao diện /admin/products và /admin/categories – khi vai cskh hoặc shipper gõ thẳng URL`
- **Assignee:** Trương Nguyễn Chí Nguyên
- **Priority:** *(để trống – chờ Test Lead đặt)*
- **Trường:**
  - `Severity` = `Cao` *(Lý do: vi phạm phân quyền giao diện trên trang quản trị, cho phép nhân viên không thuộc vai Admin/Thủ kho mở trực tiếp màn hình quản lý sản phẩm và danh mục kèm nút thao tác thêm mới dù API phía sau trả 403.)*
  - `Tần suất tái hiện` = `Luôn tái hiện`
  - `Environment` = `commit 5ee555a · Chrome 159.0.8154.108 · Windows 11`
- **Labels:** `functional`, `c2`
- **Liên kết (`relates to`):** `TC-217` (`OMNI-444`), `YC-210` (`OMNI-78`), `L1-TC-217` (`OMNI-707`)
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-202.png` *(bản sao từ `TC-217-L1.png` – CSKH)*, `HoSo_N07/bang_chung/BUG-202_shipper.png` *(bản sao từ `TC-217-L1_shipper.png` – Shipper)*
- **Description:**
  - **Tiền điều kiện:** Hệ thống OmniMart chạy bình thường; có tài khoản `cskh@gmail.com` / `123456` và `shipper@gmail.com` / `123456` (`DL-501`).
  - **Bước tái hiện:**
    1. Đăng nhập WebAdmin tại `http://localhost:5173/login` bằng `cskh@gmail.com` / `123456`.
    2. Gõ trực tiếp URL `http://localhost:5173/admin/products` trên thanh địa chỉ trình duyệt.
    3. Đăng xuất, đăng nhập bằng `shipper@gmail.com` / `123456` và gõ trực tiếp URL `http://localhost:5173/admin/categories`.
  - **Kết quả thực tế:** Dù Sidebar ẩn menu và Backend API `GET /admin/products`, `GET /admin/categories` đã trả `HTTP 403 {"message":"Forbidden"}`, giao diện WebAdmin không chặn hay chuyển hướng mà vẫn hiển thị đầy đủ khung trang quản trị cùng nút `"Thêm sản phẩm"` / `"Thêm danh mục"` với danh sách trống.
  - **Kết quả mong đợi và căn cứ:** Vai `cskh` và `shipper` không được phép truy cập giao diện quản trị sản phẩm và danh mục khi gõ thẳng URL, cần bị chặn hoặc chuyển hướng về trang hợp lệ (`YC-210` – mức tin cậy `Suy ra từ hành vi`, `NV-205`).
  - **Ghi chú:** Đã xác nhận tái hiện đồng nhất trên cả 2 vai `cskh` và `shipper` tại lượt chạy `L1-TC-217` (`OMNI-707`, 19/12/2026 23:55).

---

## 2. Cần xác nhận trước khi báo lỗi (KHÔNG tạo Bug theo quy tắc B11 mục 1)

| Ca Không đạt | Lần chạy Jira | YC bị vi phạm | Mức tin cậy YC | Lý do chưa tạo Bug & Câu hỏi cần nhóm chốt |
|---|---|---|---|---|
| `TC-207` (`OMNI-431`) | `OMNI-697` | `YC-205` (`OMNI-73`) | **Phỏng đoán** | Quy tắc B11 mục 1: không tạo Bug khi YC có mức tin cậy `Phỏng đoán`. Thực tế trên `/product/28`, biến thể Size `S` (`stock = 0`) vẫn cho bấm `"Thêm vào giỏ hàng"` (`TC-207-L1.png`). **Câu hỏi:** Nhóm có xác nhận nâng `YC-205` lên `Đã kiểm chứng` (đã có `NV-202`) để mở Bug cho lỗi bán vượt tồn kho (`H-15`) không? |
| `TC-208` (`OMNI-433`) | `OMNI-698` | `YC-205` (`OMNI-73`) | **Phỏng đoán** | Cùng nguyên nhân với `TC-207`: biến thể Size `M` (`stock = 1`) cho bấm `+` tăng SL lên `3` và cộng dồn thành `4` trong giỏ không cảnh báo (`TC-208-L1.png`). **Đề xuất:** Khi nhóm xác nhận `YC-205` (`NV-202`), gộp cả `TC-207` và `TC-208` vào chung 1 Bug (cùng nguyên nhân không kiểm tra tồn kho biến thể trên trang chi tiết sản phẩm). |

---

## Tự kiểm cuối bản nháp
- [x] Mọi ca `Không đạt` cụm C2 (`TC-207`, `TC-208`, `TC-212`, `TC-217`) đều được xử lý đúng quy tắc B11 (2 ca thuộc YC hợp lệ → 2 Bug; 2 ca thuộc YC `Phỏng đoán` → đưa vào mục "Cần xác nhận trước khi báo lỗi").
- [x] Không có Bug trùng trên Jira.
- [x] Đủ `Severity` (+ 1 câu lý do), `Tần suất tái hiện`, `Environment`, 2 `Labels` (loại lỗi + cụm), để trống `Priority`.
- [x] Đủ liên kết `relates to` (`TC`, `YC`, `Lần chạy`) và ảnh đính kèm `BUG-201.png`, `BUG-202.png`, `BUG-202_shipper.png`.
- [x] Không đề xuất sửa lỗi, không lập kế hoạch kiểm lại.
