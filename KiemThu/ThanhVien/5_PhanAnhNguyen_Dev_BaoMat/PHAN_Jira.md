# GIAO VIỆC JIRA – NGUYỄN PHAN ANH (Dev / Automation – Quản trị + Bảo mật)

> **Dành cho AI:** Bạn hỗ trợ Phan làm phần việc của Phan trên Jira và trong mã nguồn, môn INT1401 Kiểm thử phần mềm, hệ thống OmniMart. Phan **tự đăng nhập** Jira bằng tài khoản của mình; bạn không nhập mật khẩu hộ. Chỉ thao tác dưới tài khoản Phan, chỉ trên issue ghi trong file này. Không xóa issue, không đổi cấu hình project/workflow. Nội dung lỗi và comment kỹ thuật phải đúng với quan sát/thay đổi thật.

## 0. Bối cảnh

- Site: https://nhom6dacntt.atlassian.net · Project **OMNI** (team-managed, Scrum) · Board “OMNI board”.
- Nhóm 5 người: Đăng (Admin/PO), Nguyên (Tester khách hàng), Quân (Tester nghiệp vụ/quản trị), Trường (Dev/Auto khách hàng), **Phan** (Dev/Auto quản trị + bảo mật). Giảng viên chấm theo **lịch sử Jira của từng người**.
- Vai Phan: **sửa bug phía quản trị**, **tester bảo mật/RBAC/DB** (log + retest bug SEC), automation API (pytest, Newman 58 TC_RBAC).
- Sprint: “OMNI Sprint 1 – Round 1 & sửa lỗi build-1.1” (17–24/12/2026). Fix version `build-1.1`.
- Repo: `OmniMart_BTL-main/` (backend `MobileApp/backend`); automation `KiemThu/BTL_KiemThu_OmniMart/autotest/`.

**Workflow Bug:** NEW → ASSIGNED → OPEN → FIXED → PENDING RETEST → RETEST → VERIFIED → CLOSED; nhánh REOPENED, NEED MORE INFO, DEFERRED, DUPLICATE, REJECTED, NOT A BUG, WON'T FIX.
- **Luật Restrict:** người bấm OPEN→FIXED không được bấm “Retest đạt” – Phan **không retest** bug mình sửa.

**Mẫu bug (B2):** Summary `[Module] <hiện tượng> – <TC>`; Description: Môi trường/Build, Tiền điều kiện, Các bước, Dữ liệu, Mong đợi, Thực tế, TC liên kết, Đính kèm. **Severity** bắt buộc. Labels module + loại (`security`, `data`...). Parent Epic “Security & RBAC”. Sprint 1. **Chạy F3 “Tìm trùng” trước khi log.**

---

## 1. Nhận bug được giao (đang ASSIGNED cho Phan)

OMNI-15, 16, 19, 20, 21, 22, 23, 24, 30, 31, 32.

- Bấm **ASSIGNED → OPEN** từng bug, comment kỹ thuật ngắn (nguyên nhân dự đoán, file/hàm, ước lượng). Bug không sửa trong build-1.1 ghi “chưa sửa trong build-1.1, chờ PO quyết”.

## 2. Sửa 2 bug trong build-1.1

### 2.1 OMNI-22 (A17) – Shipper trả 442 thay vì 404
- Nhánh `fix/OMNI-22`, sửa 1 dòng trong backend `shipper.js` (mã HTTP khi không tìm thấy đơn → 404). Commit chứa `OMNI-22`.
- Comment: file, dòng, cách sửa, link commit. **OPEN → FIXED** (Fix version đã là `build-1.1`).

### 2.2 A15 – `total = 0` khi phân trang user (bug Quân log, Đăng giao cho Phan)
- Nhánh `fix/OMNI-<số>`: trong route `GET /admin/users` thêm `{ count: 'exact' }` vào `select` của Supabase và trả `total = count`.
- Đặt Fix version `build-1.1`, **ASSIGNED → OPEN → FIXED**, comment cách sửa.

Quân sẽ retest cả hai.

## 3. Log 2 bug mới (để ở NEW)

### 3.1 A18 – Mật khẩu reset cố định, lưu dạng rõ
- TC: **TC_SEC_013** · Severity **Major** · Labels `admin`, `security`
- Bước: admin xử lý yêu cầu reset mật khẩu cho customer@ → chạy SQL D6 đọc bảng `password_reset_requests`, cột `new_password_plain`.
- Mong đợi: không lưu mật khẩu plaintext; mật khẩu mới ngẫu nhiên an toàn. Thực tế: mật khẩu reset cố định `123456`, lưu dạng rõ (đính kèm kết quả truy vấn, che dữ liệu cá nhân).

### 3.2 Ca DUPLICATE – A14 từ TC_DB_007 (**chỉ làm sau khi Quân đã log A14**)
- TC: **TC_DB_007** · Severity **Critical** · Labels `admin`, `data`
- Nội dung: tạo SP tạm “[QA-TMP]” giá 150.000đ, customer@ đặt đơn SL=2, admin xóa SP, đọc lại `order_items` → dòng hàng mất (mong đợi còn 1 dòng, quantity=2, price=150.000đ).
- Log bình thường (cố ý **không** chạy F3 lần này). Đăng sẽ chuyển DUPLICATE và link `duplicates` tới bug của Quân. Sau đó Phan comment: “Chưa chạy F3 trước khi log – rút kinh nghiệm”.

➡ **Gửi lại cho Đăng 2 mã OMNI vừa tạo.**

## 4. Comment xác nhận + retest bug bảo mật

- **OMNI-10, 11, 12, 15, 16, 17** (TC_SEC_003…012): chạy lại TC, comment `[Phan – xác nhận] Tái hiện trên build-1.0, <TC>, <thực tế>` + ảnh Postman/response.
- OMNI-10 (A1, Critical) PO sẽ chuyển **DEFERRED** sang build-1.2 – chỉ cần comment xác nhận và đánh giá rủi ro.
- Nếu sau này bug SEC nào do **Trường** sửa và Đăng đưa sang PENDING RETEST → Phan retest (filter F1). **Không** retest OMNI-15/16 hay bug Phan tự sửa.

## 5. Task của Phan (tự chuyển trạng thái)

| Task | Nội dung | Việc |
|---|---|---|
| **OMNI-44** | RBAC Newman 58 case, TC SEC, đối chiếu DB | In Progress; comment link Newman report, kết quả TC_DB; Done cuối Sprint |
| **OMNI-46** | Auto API/Admin, chạy full pytest, xuất report | In Progress; comment link `full_report_strict.html` / junit; Done cuối Sprint |

## 6. AIO Tests – folder “Security & RBAC” (hỗ trợ Quân folder “Admin Portal”)

- Cycle **OMNI Cycle build-1.0**: chạy, ghi Passed/Failed + Actual. Failed → **Add Defect** link mã OMNI có sẵn.
- Cycle **build-1.1**: chạy lại sau khi các bug FIXED (hồi quy tự động Round 2).

## 7. Việc kiểm thử khác

- API + RBAC data-driven (Newman 58 TC_RBAC), bảo mật thủ công (IDOR, sửa request) – ảnh Postman.
- Đối chiếu UI–DB TC_DB_001–010 (TC_DB_006 chạy SQL thủ công).
- Hiệu năng cơ bản TC_NFR_01: thời gian phản hồi API chính → comment vào OMNI-44.
- Kiểm thử thăm dò 60 phút Admin/RBAC, charter mẫu B4.
- Hồi quy Round 2/3 bằng tự động.
- Daily report (comment OMNI-47 hoặc gửi Đăng).
- **Chụp ảnh nộp:** 1 bug do Phan log (đủ trường) · ca DUPLICATE · AIO folder Security & RBAC hai cycle.

## 8. Thứ tự

1 → 2.1 (OMNI-22 ưu tiên) → 3.1 → chờ A15 được giao → 2.2 → chờ Quân log A14 → 3.2 → 4 → 5, 6, 7.

---

## Phụ lục – Tiêu đề các bug liên quan (đối chiếu Jira 2026-12-17, tất cả đang ASSIGNED)

| Bug | Tiêu đề |
|---|---|
| OMNI-10 | Checkout: server tin discount_amount từ client cho phép tạo đơn 0đ |
| OMNI-11 | Orders API: lỗi IDOR cho phép customer xem danh sách sản phẩm trong đơn hàng người khác |
| OMNI-12 | Checkout API: lỗi IDOR cho phép đặt hàng bằng address_id của người dùng khác |
| OMNI-15 | Upload API: POST /init-storage không yêu cầu Admin, customer vẫn gọi được POST /upload |
| OMNI-16 | Dashboard API: CSKH, Shipper, Thủ kho truy cập được doanh thu GET /admin/dashboard |
| OMNI-17 | Checkout & Reviews API: không chặn vai trò non-customer trả 403 |
| OMNI-19 | Admin Orders: không chặn chuyển trạng thái ngược |
| OMNI-20 | Shipper API: claim đơn đã cancelled, race condition 2 shipper |
| OMNI-21 | Shipper API: complete đơn pending/cancelled, không cập nhật doanh thu |
| OMNI-22 | Shipper API: order ID không tồn tại trả 442 thay vì 404 |
| OMNI-23 | Admin Vouchers: không validate discount_percent 1..100, không uppercase mã |
| OMNI-24 | Voucher & Dashboard: tính hết hạn/doanh thu theo UTC lệch giờ VN |
| OMNI-30 | Admin Dashboard & Users: doanh thu hôm nay cộng đơn pending/cancelled, Admin tự khóa mình |
| OMNI-31 | Admin Products & Password Requests: giá/tồn âm trả 500, xử lý lại yêu cầu reset đã processed |
| OMNI-32 | Admin Categories: thiếu API sửa/xóa danh mục (404) |
