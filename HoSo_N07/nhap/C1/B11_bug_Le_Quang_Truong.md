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

> **Quyết định của Test Lead Lê Quang Trường (20/12/2026, trong khung chat):**
> - `BUG-101` (`OMNI-768`): chuyển `NEW → CONFIRMED`, Priority `Medium`.
> - `YC-119`, `YC-121`: nâng Mức tin cậy từ `Phỏng đoán` lên `Đã kiểm chứng`. Mở 2 Bug tách riêng: `BUG-102` (`TC-130`), `BUG-103` (`TC-131`). Xem mục 1b.
> - **Đợt 2 đã đẩy Jira ngày 20/12/2026 02:24:**
>   - `OMNI-768` → `CONFIRMED`, Priority `Medium`.
>   - Mức tin cậy `YC-119` (`OMNI-272`), `YC-121` (`OMNI-274`) → `Đã kiểm chứng` (lần đầu Jira từ chối giá trị gửi theo tên, gửi lại bằng id `10052` thì được).
>   - `BUG-102` → `OMNI-769`, `BUG-103` → `OMNI-770` (trạng thái `NEW`, Severity `Cao`, Luôn tái hiện, nhãn `functional`, `c1`). Jira tự gán Priority mặc định `Medium`.
>   - 6 liên kết `Relates`: `11741`–`11743` (`OMNI-769` ↔ `OMNI-534`, `OMNI-272`, `OMNI-633`), `11744`–`11746` (`OMNI-770` ↔ `OMNI-535`, `OMNI-274`, `OMNI-634`).
>   - Đính kèm `BUG-102.png` (attachment `10220`), `BUG-103.png` (attachment `10221`).
>   - Chưa sửa: Description của `YC-119`, `YC-121` trên Jira vẫn còn câu "YC Phỏng đoán – không dùng làm căn cứ…" (ngoài phạm vi đợt này).

- **Nguồn đối chiếu:**
  - `HoSo_N07/nhap/C1/B10_phieu_L1_Le_Quang_Truong.md`, `B10_lan_chay_Le_Quang_Truong.md`.
  - `HoSo_N07/nhap/C1/B2b_yeu_cau.md`, `HoSo_N07/jira/jira_config.md`.
  - Jira trực tiếp ngày 20/12/2026: `OMNI-268`, `OMNI-272`, `OMNI-274` và tìm Bug có nhãn `c1` hoặc liên kết tới 3 YC này.
- **Ca Không đạt của C1 ở lượt L1:** 3 ca.

  | Ca | Lần chạy | YC bị vi phạm | Mức tin cậy (Jira, 20/12/2026) | Xử lý |
  |---|---|---|---|---|
  | `TC-122` (`OMNI-526`) | `OMNI-629` | `YC-116` (`OMNI-268`) | Có tài liệu | Tạo `BUG-101` |
  | `TC-130` (`OMNI-534`) | `OMNI-633` | `YC-119` (`OMNI-272`) | **Phỏng đoán** → nâng `Đã kiểm chứng` (Test Lead chốt 20/12) | Tạo `BUG-102`, xem mục 1b |
  | `TC-131` (`OMNI-535`) | `OMNI-634` | `YC-121` (`OMNI-274`) | **Phỏng đoán** → nâng `Đã kiểm chứng` (Test Lead chốt 20/12) | Tạo `BUG-103`, xem mục 1b |

- **Kiểm tra trùng:** Jira chưa có Bug nào có nhãn `c1` hoặc liên kết tới `YC-116`, `YC-119`, `YC-121`. Không có Bug trùng.
- **Gộp lỗi:** không gộp. `TC-130` và `TC-131` có chung gốc (middleware tin token cũ), nhưng vi phạm 2 YC khác nhau, hành vi khác nhau. Test Lead chọn tách 2 Bug để kiểm lại riêng.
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

## 1b. Bug bổ sung sau khi Test Lead chốt YC-119, YC-121 (2 Bug, đã đẩy: `OMNI-769`, `OMNI-770`)

### [BUG-102] API hồ sơ (WebClient /profile) – tài khoản đã bị admin khoá vẫn lưu được hồ sơ – khi dùng phiên đăng nhập đang mở

- **Work type:** Bug
- **Summary:** `[BUG-102] API hồ sơ (WebClient /profile) – tài khoản đã bị admin khoá vẫn lưu được hồ sơ – khi dùng phiên đăng nhập đang mở`
- **Assignee:** Lê Quang Trường
- **Priority:** *(để trống, Test Lead đặt sau khi CONFIRMED)*
- **Trường:**
  - `Severity` = `Cao`. *Lý do: khoá tài khoản không ngăn được người bị khoá tiếp tục thao tác, trong tối đa 7 ngày (thời hạn token), nên chức năng khoá mất tác dụng với phiên đang mở.*
  - `Tần suất tái hiện` = `Luôn tái hiện` (3/3 lần: `test_c1_130`, `test_c1_130_r2`, `test_c1_130_r3`, ngày 19/12/2026, ghi trong Lần chạy `OMNI-633`).
  - `Environment` = `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`.
- **Labels:** `functional`, `c1`
- **Liên kết (`relates to`):** `TC-130` (`OMNI-534`), `YC-119` (`OMNI-272`), `L1-TC-130` (`OMNI-633`).
- **Liên kết `blocks`:** không có.
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-102.png`, bản sao của `TC-130-L1.png`.
- **Description:**
  - **Tiền điều kiện:**
    - Hệ thống chạy bình thường: backend `:3000`, WebAdmin `http://localhost:5173`, WebClient `http://localhost:5174`.
    - Tài khoản admin seed `dang@gmail.com` / `123456`.
    - Một tài khoản thử `test_c1_130@gmail.com` / `123456` tạo bằng Lệnh 0 của DOC-04 (đăng ký qua API), đang hoạt động.
    - Cửa sổ B (ẩn danh) đã đăng nhập WebClient bằng `test_c1_130@gmail.com` và mở `http://localhost:5174/profile`.
  - **Bước tái hiện:**
    1. Cửa sổ A: đăng nhập WebAdmin bằng `dang@gmail.com`, mở `/admin/users`, tìm `test_c1_130`, bấm "Khóa tài khoản". Dòng chuyển "Đã khóa".
    2. Cửa sổ B, không tải lại trang: sửa "Họ và tên" thành `Test C1 Sau Khoá`, bấm "Lưu thay đổi".
  - **Kết quả thực tế:** Toast "Cập nhật hồ sơ thành công!". `PUT /user/profile` trả `200`, tên mới được lưu.
  - **Kết quả mong đợi và căn cứ:** Bước 2 bị từ chối, hồ sơ không bị sửa. Căn cứ: `YC-119` (Mức tin cậy `Đã kiểm chứng`, Test Lead chốt 20/12/2026), CNPM mục 2.1 b (chức năng khoá tài khoản). Hành vi hiện tại: `LN-103`.
  - **Ghi chú:**
    - Khớp `NV-112` (`OMNI-312`); phiên khám phá `P-C1-2 20:05:55`–`20:05:57` cũng thấy như vậy.
    - Nghi ngờ `OmniMart_BTL-main/MobileApp/backend/src/middlewares/auth.js:8-24`: middleware chỉ kiểm chữ ký token, không đọc `is_active` của người dùng.
    - Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

### [BUG-103] WebAdmin Cổng Shipper và API shipper – tài khoản đã bị hạ về Customer vẫn xem được đơn và thông tin người nhận – khi dùng phiên đăng nhập đang mở

- **Work type:** Bug
- **Summary:** `[BUG-103] WebAdmin Cổng Shipper và API shipper – tài khoản đã bị hạ về Customer vẫn xem được đơn và thông tin người nhận – khi dùng phiên đăng nhập đang mở`
- **Assignee:** Lê Quang Trường
- **Priority:** *(để trống, Test Lead đặt sau khi CONFIRMED)*
- **Trường:**
  - `Severity` = `Cao`. *Lý do: người đã bị thu quyền shipper vẫn xem được tên, SĐT, địa chỉ của khách, tức lộ dữ liệu cá nhân, trong tối đa 7 ngày.*
  - `Tần suất tái hiện` = `Luôn tái hiện` (3/3 lần hợp lệ: lần 1, r2, r4 ngày 19/12/2026; lần r3 hỏng tiền điều kiện, không tính; ghi trong Lần chạy `OMNI-634`).
  - `Environment` = `commit 282ffea · Chrome 159.0.8154.108 · Windows 11`.
- **Labels:** `functional`, `c1`
- **Liên kết (`relates to`):** `TC-131` (`OMNI-535`), `YC-121` (`OMNI-274`), `L1-TC-131` (`OMNI-634`).
- **Liên kết `blocks`:** không có.
- **Đính kèm:** `HoSo_N07/bang_chung/BUG-103.png`, bản sao của `TC-131-L1.png`.
- **Description:**
  - **Tiền điều kiện:**
    - Hệ thống chạy bình thường: backend `:3000`, WebAdmin `http://localhost:5173`.
    - Tài khoản admin seed `dang@gmail.com` / `123456`.
    - Tài khoản thử `test_c1_131@gmail.com` / `123456` tạo bằng Lệnh 0 của DOC-04; admin đã đổi vai sang "Shipper".
    - Cửa sổ B (ẩn danh) đã đăng nhập WebAdmin bằng tài khoản này, mở `http://localhost:5173/admin/shipper` và thấy "Cổng thông tin Shipper".
  - **Bước tái hiện:**
    1. Cửa sổ A: ở `/admin/users`, tìm `test_c1_131`, chọn vai "Customer" (không có hộp xác nhận).
    2. Cửa sổ B: tải lại `http://localhost:5173/admin/shipper`.
  - **Kết quả thực tế:** Vẫn ở "Cổng thông tin Shipper", Sidebar vẫn ghi "NHÂN VIÊN GIAO NHẬN". Thấy danh sách đơn khả dụng kèm tên, SĐT, địa chỉ người nhận và tổng tiền. `GET /shipper/orders/pending` trả `200` kèm danh sách đơn.
  - **Kết quả mong đợi và căn cứ:** Sau khi bị hạ vai, không còn dùng được chức năng shipper: không thấy danh sách đơn và thông tin người nhận; API shipper từ chối. Căn cứ: `YC-121` (Mức tin cậy `Đã kiểm chứng`, Test Lead chốt 20/12/2026). Hành vi hiện tại: `LN-104`.
  - **Ghi chú:**
    - Khớp `NV-113` (`OMNI-313`); phiên khám phá `P-C1-2 20:06:22`–`20:06:23` cũng thấy như vậy.
    - Nghi ngờ `OmniMart_BTL-main/MobileApp/backend/src/routes/auth.js:32-36` (vai được ghi cứng vào token khi đăng nhập, hạn 7 ngày) và `src/middlewares/auth.js:14-17` (kiểm vai theo token, không đọc lại vai hiện tại).
    - Người chạy thực tế: Claude (Selenium + PowerShell), theo uỷ quyền của Lê Quang Trường.

---

## 2. Cần xác nhận trước khi báo lỗi (KHÔNG tạo Bug theo quy tắc B11 mục 1)

> **Đã chốt 20/12/2026:** Test Lead nâng cả 2 YC dưới đây lên `Đã kiểm chứng` và chọn tách 2 Bug (mục 1b). Bảng giữ lại làm lịch sử.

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

**Đợt 2 (đã đẩy 20/12/2026 02:24):**
1. Chuyển `OMNI-768` sang `CONFIRMED`, đặt Priority `Medium`.
2. Sửa Mức tin cậy `YC-119` (`OMNI-272`) và `YC-121` (`OMNI-274`) thành `Đã kiểm chứng`.
3. Tạo `BUG-102`, `BUG-103` theo mục 1b. Không đặt Priority (Jira có thể tự gán mặc định).
4. Sao `TC-130-L1.png` → `BUG-102.png`, `TC-131-L1.png` → `BUG-103.png`; đính kèm.
5. Tạo 6 liên kết `Relates`: mỗi Bug ↔ TC, YC, Lần chạy của nó.
6. Ghi `nhat_ky.md`, `id_map.json`; chuyển tệp này sang `DA_DAY_JIRA`.

**Sau khi đẩy (Test Lead làm tay):** chuyển Bug `NEW → CONFIRMED` (hoặc trạng thái phù hợp) và đặt Priority. Trên AIO Tests, Cycle `OMNI-CY-4`, gắn Bug vào `TC-122` bằng Add Defect (B10c).

---

## Tự kiểm cuối bản nháp (Prompt B11 và D5)

| # | Tiêu chí | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Mọi ca Không đạt của C1 (3/3) đều được xử lý | Đạt | `TC-122` → `BUG-101`; `TC-130` → `BUG-102`, `TC-131` → `BUG-103` (sau khi chốt YC) |
| 2 | YC Phỏng đoán không sinh Bug | Đạt | Chỉ tạo `BUG-102`, `BUG-103` sau khi nâng `YC-119`, `YC-121` lên `Đã kiểm chứng` (bước 2 đợt 2 làm trước bước 3) |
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
- 20/12/2026 – Ghi quyết định của Test Lead: CONFIRMED BUG-101; nâng YC-119, YC-121; soạn BUG-102, BUG-103 (mục 1b). Chuyển lại DAT, chờ đẩy đợt 2.
- 20/12/2026 02:24 – J-PUSH đợt 2: CONFIRMED OMNI-768; nâng YC-119, YC-121; tạo BUG-102 = OMNI-769, BUG-103 = OMNI-770, 6 liên kết, 2 ảnh. Chuyển DA_DAY_JIRA.
- 20/12/2026 02:40 – OMNI-769, OMNI-770 chuyển CONFIRMED; AIO Tests OMNI-CY-4 đã gắn Defect cho TC-122, TC-130, TC-131. Mọi Lần chạy Không đạt đã liên kết Bug trên cả Jira và AIO (điều kiện "Xong khi" của B11).
