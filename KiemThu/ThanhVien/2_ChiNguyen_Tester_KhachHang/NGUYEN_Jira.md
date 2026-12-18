# GIAO VIỆC JIRA – CHÍ NGUYÊN (Tester – phía Khách hàng)

> **Dành cho AI:** Bạn hỗ trợ Nguyên làm phần việc của Nguyên trên Jira, môn INT1401 Kiểm thử phần mềm, hệ thống OmniMart. Nguyên **tự đăng nhập** Jira bằng tài khoản của mình; bạn không nhập mật khẩu hộ. Chỉ thao tác dưới tài khoản Nguyên, chỉ trên issue ghi trong file này. Không xóa issue, không đổi cấu hình project/workflow, không sửa issue của người khác ngoài việc comment và retest được giao. Mọi nội dung lỗi lấy từ quan sát thật (chạy lại TC), không bịa.

## 0. Bối cảnh

- Site: https://nhom6dacntt.atlassian.net · Project **OMNI** (team-managed, Scrum) · Board “OMNI board”.
- Nhóm 5 người: Đăng (Admin/PO), **Nguyên** (Tester khách hàng), Quân (Tester nghiệp vụ/quản trị), Trường (Dev/Auto khách hàng), Phan (Dev/Auto quản trị + bảo mật). Giảng viên là thành viên project và chấm theo **lịch sử Jira của từng người**.
- Module Nguyên phụ trách: **AUTH, PROD, CART, CHAT, UI**.
- Sprint đang chạy: “OMNI Sprint 1 – Round 1 & sửa lỗi build-1.1” (17–24/12/2026). Release: `build-1.0` (đã release), `build-1.1` (đang sửa).
- Ứng dụng chạy local: WebClient http://localhost:5174 · WebAdmin http://localhost:5173 · API http://localhost:3000. Tài khoản test trong `testdata/seed_qa.sql` (customer@, vip@, admin@...).

**Workflow Bug (15 trạng thái):** NEW → ASSIGNED → OPEN → FIXED → PENDING RETEST → RETEST → VERIFIED → CLOSED; nhánh: REOPENED, NEED MORE INFO, DEFERRED, DUPLICATE, REJECTED, NOT A BUG, WON'T FIX.
- Người log bug để ở **NEW**; Đăng (PO) đặt Priority và chuyển ASSIGNED.
- Transition “Retest không đạt” / “Mở lại” tự gắn label `reopened`. Người đã bấm OPEN→FIXED **không được** bấm “Retest đạt”.

**Mẫu bug (B2):** Summary `[Module] <hiện tượng> – <TC>`; Description gồm *Môi trường/Build* (build-1.0, Chrome, localhost), *Tiền điều kiện*, *Các bước*, *Dữ liệu*, *Kết quả mong đợi*, *Kết quả thực tế*, *TC liên kết*, *Đính kèm* (ảnh/response). Trường **Severity** bắt buộc. **Labels:** 1 nhãn module (`auth`, `catalog`, `cart`, `chat`, `ui`) + 1 nhãn loại (`functional`, `validation`, `ui`, `data`...). **Parent:** Epic “Auth & Catalog & Cart”. **Sprint:** Sprint 1.

**Trước khi log bug nào cũng chạy bộ lọc F3 “Tìm trùng”** (Filters → F3) với từ khóa chính để chắc chắn chưa có ai log.

---

## 1. Log 3 bug mới (để ở NEW)

### 1.1 A26 – Giỏ hàng nhận số lượng sai kiểu
- TC: **TC_CART_009** · Severity **Major** · Labels `cart`, `validation`
- Tiền điều kiện: đăng nhập customer@ (token).
- Bước: gọi `POST /cart` (API :3000) với `quantity: "abc"`, `quantity: "2"` (chuỗi, thêm 2 lần cùng sản phẩm), `quantity: 1.5`.
- Mong đợi: HTTP 400 “số lượng phải là số nguyên dương”, không cộng chuỗi.
- Thực tế (đã quan sát ở lần chạy 2026-12-17): không trả 400; với `"2"` thêm 2 lần, số lượng bị nối chuỗi (2 + "2" = "22") → giỏ lưu số lượng sai. Chạy lại và ghi đúng response thực tế.
- Đính kèm: response JSON từng trường hợp.

### 1.2 Navbar trộn tiếng Anh – tiếng Việt
- TC: **TC_UI_018** (thủ công) · Severity **Minor** · Label `ui` (vừa là module vừa là loại nên chỉ gắn 1 lần)
- Bước: duyệt Navbar, Footer, tiêu đề các trang chính trên WebClient :5174 và WebAdmin :5173.
- Mong đợi: nhãn điều hướng, nút, tiêu đề, thông báo thống nhất tiếng Việt.
- Thực tế: trên cùng thanh menu có nhãn tiếng Anh lẫn tiếng Việt (chụp ảnh, khoanh vùng nhãn tiếng Anh).
- Ghi chú: bug này PO dự kiến chuyển **WON'T FIX** (giữ nhãn thương hiệu). Nguyên chỉ cần log đúng.

### 1.3 Lọc danh mục rỗng đôi khi treo (ca NEED MORE INFO)
- TC: **TC_PROD_004** · Severity **Medium** · Labels `catalog`, `functional`
- Bước: mở `/categories` → chọn “[QA] Danh mục rỗng”.
- Mong đợi: hiển thị 0 sản phẩm, không lỗi/treo.
- Thực tế: ở lần chạy full suite tự động có lúc **timeout**, chạy riêng lại thì pass. Ghi rõ “không tái hiện ổn định”.
- Đây là ca có chủ đích: Trường sẽ hỏi thêm thông tin (NEED MORE INFO).

➡ **Gửi lại cho Đăng 3 mã OMNI vừa tạo** (Đăng thay cột Bug ID “Cần log Jira” trong Excel).

## 2. Comment xác nhận tái hiện bug cũ (7 bug)

Với **OMNI-18, OMNI-29** (TC_AUTH_004/007/017/018), **OMNI-26** (TC_PROD_010, TC_CHK_010), **OMNI-27, OMNI-28** (TC_CART_004, TC_CART_010), **OMNI-33** (TC_CHAT_001/008), **OMNI-34** (TC_UI_001/008/017):
chạy lại TC liên kết trên build-1.0, comment: `[Nguyên – xác nhận] Tái hiện trên build-1.0, <TC>, <kết quả thực tế>` + ảnh/response. Nếu không tái hiện được thì ghi đúng như vậy.

## 3. Bộ lọc F7 bản “cart”

Mở filter F7 “Theo module” của Đăng → đổi label thành `cart` → **Save as** “F7 – Module cart (Nguyên)”.

## 4. Task của Nguyên (tự chuyển trạng thái)

| Task | Nội dung | Việc |
|---|---|---|
| **OMNI-35** | Static Review – review đặc tả, ghi Q1–Q13 (Scribe) | Chuyển In Progress → comment link `02_ReviewLog.xlsx` → Done |
| **OMNI-39** | Thiết kế + thực thi TC AUTH/PROD/CART/CHAT/UI | In Progress ngay; comment tiến độ hằng ngày; Done khi Round 2 xong |

## 5. AIO Tests – folder “Auth & Catalog & Cart”

- Mở AIO Tests → Cycle **OMNI Cycle build-1.0** → chạy từng case trong folder, ghi Passed/Failed + Actual result.
- Case Failed: **Add Defect** → link đúng mã OMNI đã có (không tạo bug trùng).
- Sau khi bug ở mục 6 FIXED: chạy lại cùng folder trong cycle **build-1.1**.

## 6. Retest (chờ Đăng chuyển bug sang PENDING RETEST – dùng filter F1 “Chờ tôi retest”)

| Bug | Người sửa | Retest |
|---|---|---|
| **A26** (bug 1.1) | Trường | Lần 1: thử thêm `quantity: "abc"` – nếu còn lỗi → **Retest không đạt** (→ REOPENED, label `reopened` tự gắn), comment lý do + response. Lần 2 sau khi Trường sửa lại: chạy đủ `"abc"`, `"2"`, `1.5` → **Retest đạt** → VERIFIED. |
| **OMNI-28** (A9 – giỏ ghi “Miễn phí”, checkout cộng 30.000đ) | Trường | Chạy TC_CART_010: tổng tiền ở giỏ và checkout khớp theo ngưỡng 500.000đ → Retest đạt/không đạt |

Mỗi lần retest comment: `build-1.1 · <TC> · <Pass/Fail> · <thực tế>` + ảnh.

## 7. Ca NEED MORE INFO (bug 1.3)

Khi Trường chuyển bug sang **NEED MORE INFO** và hỏi: trả lời bằng comment (tần suất, thời điểm, máy chạy full suite, console log/ảnh report trong `autotest/reports/screens`), rồi bấm transition đưa về **OPEN**.

## 8. Việc khác

- Kiểm thử thăm dò 60 phút: Giỏ hàng/Chat, ghi charter theo mẫu B4; bug tìm được ghi nguồn “Exploratory”.
- Kiểm thử khả dụng TC_NFR_03 + 7 TC_UI thủ công (checklist + ảnh).
- Daily report mỗi ngày thực thi (comment trên task OMNI-47 hoặc gửi Đăng).
- **Chụp ảnh nộp:** 1 bug do Nguyên log (đủ trường) · lịch sử A26 đi REOPENED → CLOSED · AIO cycle build-1.0 và build-1.1 folder của mình.

## 9. Thứ tự

1 (log bug) → 2 (comment) → 3, 4 → 5 (AIO build-1.0) → chờ Trường FIXED + Đăng PENDING RETEST → 6, 7 → AIO build-1.1 → 8.

---

## Phụ lục – Tiêu đề các bug liên quan (đối chiếu Jira 2026-12-17, tất cả đang ASSIGNED)

| Bug | Tiêu đề |
|---|---|
| OMNI-18 | Auth Middleware: tài khoản bị khóa giữa phiên không bị thu hồi quyền ngay |
| OMNI-26 | WebClient VIP: VIP quá hạn vẫn hiển thị và tính giá VIP |
| OMNI-27 | WebClient Cart: giỏ localStorage dùng chung, không xóa khi đăng xuất |
| OMNI-28 | WebClient Cart: Giỏ hiển thị phí ship sai so với ngưỡng 500.000đ ở Checkout |
| OMNI-29 | Auth Login & Profile: email phân biệt hoa/thường, lỗi 403 thô, thiếu Đổi mật khẩu |
| OMNI-33 | Chat CSKH: tin nhắn mới không hiện ngay, thiếu API đánh dấu đã đọc |
| OMNI-34 | WebClient UI: tràn ngang 768px/390px, ảnh Unsplash 404, cảnh báo @media |
