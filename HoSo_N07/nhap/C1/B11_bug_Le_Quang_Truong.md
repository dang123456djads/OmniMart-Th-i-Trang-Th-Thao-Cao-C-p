---
buoc: B11
cum: C1
nguoi_viet: Lê Quang Trường (Claude soạn theo uỷ quyền)
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B11 – Báo cáo lỗi – Cụm C1 (Lê Quang Trường)

> **Đã đẩy Jira ngày 20/12/2026 02:06:**
> - `BUG-101` → `OMNI-768` (trạng thái `NEW`). Đủ Severity, Tần suất, Environment và 2 nhãn.
> - 3 liên kết `Relates`: `11738` (↔ `OMNI-526`), `11739` (↔ `OMNI-268`), `11740` (↔ `OMNI-629`).
> - Đính kèm `BUG-101.png` (attachment `10219`).
> - Lưu ý: Jira tự gán Priority mặc định `Medium` dù khi tạo không đặt. Test Lead đặt lại khi duyệt.

- **Nguồn đối chiếu:**
  - `HoSo_N07/nhap/C1/B10_phieu_L1_Le_Quang_Truong.md`, `B10_lan_chay_Le_Quang_Truong.md`.
  - `HoSo_N07/nhap/C1/B2b_yeu_cau.md`, `HoSo_N07/jira/jira_config.md`.
  - Jira trực tiếp ngày 20/12/2026: `OMNI-268`, `OMNI-272`, `OMNI-274` và tìm Bug có nhãn `c1` hoặc liên kết tới 3 YC này.
- **Ca Không đạt của C1 ở lượt L1:** 3 ca.

  | Ca | Lần chạy | YC bị vi phạm | Mức tin cậy (Jira, 20/12/2026) | Xử lý |
  |---|---|---|---|---|
  | `TC-122` (`OMNI-526`) | `OMNI-629` | `YC-116` (`OMNI-268`) | Có tài liệu | Tạo `BUG-101` |
  | `TC-130` (`OMNI-534`) | `OMNI-633` | `YC-119` (`OMNI-272`) | **Phỏng đoán** | Không tạo Bug, xem mục 2 |
  | `TC-131` (`OMNI-535`) | `OMNI-634` | `YC-121` (`OMNI-274`) | **Phỏng đoán** | Không tạo Bug, xem mục 2 |

- **Kiểm tra trùng:** Jira chưa có Bug nào có nhãn `c1` hoặc liên kết tới `YC-116`, `YC-119`, `YC-121`. Không có Bug trùng.
- **Gộp lỗi:** 3 ca vi phạm 3 YC khác nhau, nguyên nhân khác nhau, nên không gộp.
- **Priority:** để trống (B11 mục 4). Test Lead đặt sau khi chuyển `CONFIRMED`.
- **Người chạy thực tế các Lần chạy:** Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

---

## 1. Danh sách Bug cần tạo trên Jira (1 Bug)

### [BUG-101] WebClient /profile – tab "Bảo mật" trống, không có form đổi mật khẩu – khi customer đã đăng nhập

- **Work type:** Bug
- **Summary:** `[BUG-101] WebClient /profile – tab "Bảo mật" trống, không có form đổi mật khẩu – khi customer đã đăng nhập`
- **Assignee:** Lê Quang Trường
- **Priority:** *(để trống, chờ Test Lead đặt)*
- **Trường:**
  - `Severity` = `Trung bình`. *Lý do: khách hàng không có cách nào đổi mật khẩu trên web. Tuy vậy, các luồng chính (đăng nhập, mua hàng, sửa hồ sơ) vẫn dùng được.*
  - `Tần suất tái hiện` = `Luôn tái hiện` (3/3 lần thử lặp: 23:03, 23:05, 23:06 ngày 19/12/2026, ghi trong Lần chạy `OMNI-629`).
  - `Environment` = `commit 282ffea · Chrome 159.0.8154.108 · Windows 11` (chép từ Lần chạy `OMNI-629`).
- **Labels:** `missing`, `c1`
- **Liên kết (`relates to`):**
  - `TC-122` (`OMNI-526`)
  - `YC-116` (`OMNI-268`)
  - `L1-TC-122` (`OMNI-629`)
- **Liên kết `blocks`:** không có. Lỗi này không làm ca nào khác bị chặn.
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-101.png`, là bản sao của `TC-122-L1.png`. Khi đẩy Jira sẽ đổi tên theo số được cấp.
- **Description:**
  - **Tiền điều kiện:**
    - Hệ thống OmniMart chạy bình thường: backend `:3000`, WebClient `http://localhost:5174`.
    - Tài khoản seed `customer@gmail.com` / `123456`, vai `customer`.
  - **Bước tái hiện:**
    1. Đăng nhập WebClient bằng `customer@gmail.com` / `123456`.
    2. Mở `http://localhost:5174/profile`.
    3. Bấm tab "Bảo mật" ở cột trái.
  - **Kết quả thực tế:** Tab "Bảo mật" được tô sáng, nhưng khung nội dung bên phải trống. Không có chữ nào, không có ô nhập mật khẩu nào (0 ô `input[type=password]`), không có nút lưu.
  - **Kết quả mong đợi và căn cứ:** Có form đổi mật khẩu gồm mật khẩu hiện tại và mật khẩu mới.
    - Căn cứ: `YC-116`, Mức tin cậy `Có tài liệu`, theo CNPM mục 2.1 a và 5.1.
    - Luật mật khẩu mới: CHƯA CÓ CĂN CỨ, vì CNPM không ghi.
  - **Ghi chú:**
    - Khớp `NV-110` (`OMNI-310`). Hai phiên khám phá `P-C1-1` cũng thấy khung trống.
    - Nghi ngờ `OmniMart_BTL-main/WebClient/src/pages/Profile.jsx:156-370`: hàm `renderTabContent()` không có `case 'security'`, nên rơi vào `default: return null`. Nút tab nằm ở dòng `423-426`.
    - Phạm vi còn chờ nhóm chốt (câu hỏi 3 của B2c / câu hỏi 7 của B2b). Nếu nhóm loại đổi mật khẩu khỏi phạm vi, Test Lead chuyển Bug sang `NOT A BUG` hoặc `REJECTED`.

---

## 2. Cần xác nhận trước khi báo lỗi (KHÔNG tạo Bug theo quy tắc B11 mục 1)

| Ca Không đạt | Lần chạy Jira | YC bị vi phạm | Mức tin cậy YC | Lý do chưa tạo Bug, câu hỏi cần chốt, đề xuất |
|---|---|---|---|---|
| `TC-130` (`OMNI-534`) | `OMNI-633` | `YC-119` (`OMNI-272`) | **Phỏng đoán** | **Thực tế:** admin khoá `test_c1_130` xong, cửa sổ đang mở của tài khoản đó (không tải lại) vẫn sửa "Họ và tên" được. Toast "Cập nhật hồ sơ thành công!" hiện ra; `PUT /user/profile` trả `200`. Tái hiện 3/3 lần (`test_c1_130`, `_r2`, `_r3`), ảnh `TC-130-L1.png`. Khớp `NV-112`. **Câu hỏi:** nhóm có chốt rằng khoá tài khoản phải chặn cả phiên đang mở không (câu hỏi 4 B2b / câu hỏi 2 B2c)? Nếu chốt, nâng `YC-119` lên `Đã kiểm chứng` rồi mở Bug: Severity đề xuất `Cao`, nhãn `functional`, `c1`. **Đề xuất NV mới:** không cần. `NV-112` đã mô tả đúng vấn đề; chỉ cần bổ sung bằng chứng L1 (`OMNI-633`) vào `NV-112`. |
| `TC-131` (`OMNI-535`) | `OMNI-634` | `YC-121` (`OMNI-274`) | **Phỏng đoán** | **Thực tế:** admin hạ `test_c1_131` từ Shipper về Customer. Cửa sổ đang mở tải lại `/admin/shipper` vẫn vào "Cổng thông tin Shipper", Sidebar vẫn ghi "NHÂN VIÊN GIAO NHẬN". Trang vẫn hiện đơn #12 kèm tên, SĐT, địa chỉ người nhận; `GET /shipper/orders/pending` trả `200`. Tái hiện 3/3 lần hợp lệ (lần 1, r2, r4; r3 hỏng ở tiền điều kiện nên không tính), ảnh `TC-131-L1.png`. Khớp `NV-113`. **Câu hỏi:** nhóm có chốt rằng hạ vai phải có hiệu lực ngay với phiên đang mở không (câu hỏi 4 B2b)? Nếu chốt, nâng `YC-121` lên `Đã kiểm chứng` rồi mở Bug: Severity đề xuất `Cao` vì lộ dữ liệu cá nhân của khách, nhãn `functional`, `c1`. Cân nhắc gộp chung với Bug của `TC-130` nếu nhóm coi cả hai cùng một nguyên nhân: token cũ không bị kiểm tra lại trạng thái, vai (`LN-103`, `LN-104`). **Đề xuất NV mới:** không cần; bổ sung bằng chứng L1 (`OMNI-634`) vào `NV-113`. |

---

## 3. Việc cho J-PUSH (chỉ chạy sau khi người dùng đồng ý trong khung chat)

1. Tạo 1 Bug theo mục 1, nhận số thật thay `BUG-101`; ghi khoá vào `id_map.json` và `nhat_ky.md`.
2. Sao `TC-122-L1.png` thành `BUG-101.png` trong `HoSo_N07/bang_chung/`, rồi đính kèm vào Bug.
3. Tạo 3 liên kết `Relates`: Bug ↔ `OMNI-526`, Bug ↔ `OMNI-268`, Bug ↔ `OMNI-629`.
4. Không tạo gì cho `TC-130`, `TC-131`. Không sửa Mức tin cậy YC (cần nhóm chốt trước).
5. Chuyển tệp này sang `DA_DAY_JIRA`.

**Sau khi đẩy (Test Lead làm tay):** chuyển Bug `NEW → CONFIRMED` (hoặc trạng thái phù hợp) và đặt Priority. Trên AIO Tests, Cycle `OMNI-CY-4`, gắn Bug vào `TC-122` bằng Add Defect (B10c).

---

## Tự kiểm cuối bản nháp (Prompt B11 và D5)

| # | Tiêu chí | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Mọi ca Không đạt của C1 (3/3) đều được xử lý | Đạt | `TC-122` → `BUG-101`; `TC-130`, `TC-131` → mục 2 |
| 2 | YC Phỏng đoán không sinh Bug | Đạt | `YC-119`, `YC-121` vẫn `Phỏng đoán` trên Jira |
| 3 | Đã tìm Bug trùng trên Jira | Đạt | Không có |
| 4 | Summary đúng mẫu `[BUG-x??] <Nơi> – <hành vi sai> – <điều kiện>` | Đạt | |
| 5 | Đủ Severity (kèm lý do), Tần suất, Environment, 2 Labels; Priority trống | Đạt | |
| 6 | Description đủ 5 phần; có "nghi ngờ file:dòng" | Đạt | `Profile.jsx:156-370` |
| 7 | Đủ liên kết TC, YC, Lần chạy; có ảnh | Đạt | Ảnh tạo bản sao khi đẩy |
| 8 | Không đề xuất sửa lỗi, không lập kế hoạch kiểm lại | Đạt | |
| 9 | Không token, mật khẩu thật (chỉ mật khẩu seed `123456`) | Đạt | |
| 10 | Ghi rõ người chạy thực tế là Claude theo uỷ quyền | Đạt | |

## Lịch sử

- 20/12/2026 – Claude soạn theo uỷ quyền của Lê Quang Trường. Tự duyệt `DAT` theo yêu cầu bỏ qua rà soát.
- 20/12/2026 02:06 – J-PUSH: tạo `BUG-101` = `OMNI-768`, 3 liên kết, 1 ảnh. Chuyển DA_DAY_JIRA.
