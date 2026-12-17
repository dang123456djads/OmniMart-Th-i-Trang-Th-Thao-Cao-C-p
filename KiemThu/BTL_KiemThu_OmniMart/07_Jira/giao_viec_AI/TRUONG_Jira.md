# GIAO VIỆC JIRA – LÊ QUANG TRƯỜNG (Dev / Automation – phía Khách hàng)

> **Dành cho AI:** Bạn hỗ trợ Trường làm phần việc của Trường trên Jira và trong mã nguồn, môn INT1401 Kiểm thử phần mềm, hệ thống OmniMart. Trường **tự đăng nhập** Jira bằng tài khoản của mình; bạn không nhập mật khẩu hộ. Chỉ thao tác dưới tài khoản Trường, chỉ trên issue ghi trong file này. Không xóa issue, không đổi cấu hình project/workflow. Comment kỹ thuật phải đúng với thay đổi mã thật.

## 0. Bối cảnh

- Site: https://nhom6dacntt.atlassian.net · Project **OMNI** (team-managed, Scrum) · Board “OMNI board”.
- Nhóm 5 người: Đăng (Admin/PO), Nguyên (Tester khách hàng), Quân (Tester nghiệp vụ/quản trị), **Trường** (Dev/Auto khách hàng), Phan (Dev/Auto quản trị + bảo mật). Giảng viên chấm theo **lịch sử Jira của từng người**.
- Vai Trường: **nhận và sửa bug phía khách hàng**, viết automation UI (Selenium POM) và unit test Jest, chạy smoke.
- Sprint đang chạy: “OMNI Sprint 1 – Round 1 & sửa lỗi build-1.1” (17–24/12/2026). Release `build-1.1` dùng làm **Fix version** cho bug sửa.
- Repo: `OmniMart_BTL-main/` (backend MobileApp/backend, WebClient, WebAdmin); automation ở `KiemThu/BTL_KiemThu_OmniMart/autotest/`.

**Workflow Bug:** NEW → ASSIGNED → OPEN → FIXED → PENDING RETEST → RETEST → VERIFIED → CLOSED; nhánh REOPENED, NEED MORE INFO, DEFERRED, DUPLICATE, REJECTED, NOT A BUG, WON'T FIX.
- **Luật Restrict:** người bấm OPEN→FIXED không được bấm “Retest đạt” – Trường **không tự retest** bug mình sửa.

---

## 1. Nhận bug được giao (đang ASSIGNED cho Trường)

OMNI-10, 11, 12, 13, 14, 17, 18, 25, 26, 27, 28, 29, 33, 34.

- Bấm **ASSIGNED → OPEN** cho từng bug (xác nhận đã nhận).
- Mỗi bug 1 comment kỹ thuật ngắn: nguyên nhân dự đoán (file/hàm) + ước lượng; bug không sửa trong build-1.1 ghi “chưa sửa trong build-1.1, chờ PO quyết”.
- **OMNI-10** (A1 – checkout tin `discount_amount`/`shipping_fee` từ client): **không sửa**; comment đánh giá phạm vi lớn (nhiều file). PO sẽ chuyển DEFERRED.

## 2. Sửa 2 bug trong build-1.1

### 2.1 OMNI-28 (A9) – Giỏ ghi “Miễn phí”, Checkout cộng 30.000đ
- Nhánh `fix/OMNI-28`. Sửa `WebClient` `Cart.jsx` tính phí ship theo **cùng ngưỡng 500.000đ** như Checkout.
- Commit message chứa `OMNI-28`. Comment: file sửa, cách sửa, link commit.
- **OPEN → FIXED**, Fix version đã là `build-1.1`.

### 2.2 A26 – Giỏ hàng nhận số lượng sai kiểu (bug Nguyên log mới, Đăng sẽ giao cho Trường)
- Nhánh `fix/OMNI-<số>`. Trong backend `cart.js` (`POST /cart`): ép kiểu + kiểm `Number.isInteger(q) && q > 0`, trả 400 nếu sai; bọc try/catch.
- Sửa thật, không cố ý để sót. Nếu Nguyên retest còn lỗi thật (vd. `"abc"` vẫn lọt) thì bug sẽ bị REOPENED: đọc comment của Nguyên, sửa tiếp, comment lại, bấm FIXED lần 2.
- Đặt Fix version `build-1.1`, **ASSIGNED → OPEN → FIXED**.

Sau khi FIXED: Đăng chuyển PENDING RETEST, Nguyên retest.

## 3. Thử luật Restrict (chụp ảnh nộp)

Khi A26 ở **PENDING RETEST**: Trường mở bug, thử bấm **“Retest đạt”** → Jira không cho (không hiện nút / báo lỗi) → **chụp màn hình** gửi Đăng. Không làm gì thêm.

## 4. Ca NEED MORE INFO (bug “Lọc danh mục rỗng đôi khi treo” – TC_PROD_004, Nguyên log)

- Sau khi bug được giao: **OPEN → NEED MORE INFO**, comment hỏi: tần suất, thời điểm, chạy riêng hay full suite, console log, ảnh.
- Khi Nguyên trả lời và đưa về OPEN: tái hiện **10 lần** chạy riêng `pytest -k TC_PROD_004` → comment kết quả (đều nhanh) + kết luận nguyên nhân là máy quá tải khi chạy full suite → đề xuất PO chuyển **NOT A BUG** (Đăng bấm).

## 5. Task của Trường (tự chuyển trạng thái)

| Task | Nội dung | Việc |
|---|---|---|
| **OMNI-38** | Dựng môi trường QA, `seed_qa.sql`, smoke | In Progress → comment link report smoke → Done |
| **OMNI-45** | Khung POM + auto UI khách; unit test Jest | In Progress; comment link `full_report_strict.html`, ảnh coverage Jest (WB_01–WB_14); Done cuối Sprint |

## 6. Việc kiểm thử khác

- **Smoke** đầu mỗi build: `pytest -m smoke` (SMK_01–08) → report HTML theo build, comment vào OMNI-38. Smoke fail → log bug Blocker.
- **Tương thích trình duyệt** TC_NFR_02: smoke trên Chrome/Firefox/Edge → 3 report, label `compatibility` nếu có lỗi.
- **Hộp trắng** Jest WB_01–WB_14 (nhánh, MC/DC, coverage) → ảnh coverage.
- Review mã + V(G) `checkout.js`, `vouchers.js` cùng Quân.
- Đính kèm ảnh fail từ `autotest/reports/screens` vào bug tương ứng.
- Daily report (comment OMNI-47 hoặc gửi Đăng).

## 7. Thứ tự

1 → 2.1 (OMNI-28 ưu tiên) → chờ A26 được giao → 2.2 → 3 → 4 → 5, 6.

---

## Phụ lục – Tiêu đề các bug liên quan (đối chiếu Jira 2026-12-17, tất cả đang ASSIGNED)

| Bug | Tiêu đề |
|---|---|
| OMNI-10 | Checkout: server tin discount_amount từ client cho phép tạo đơn 0đ |
| OMNI-11 | Orders API: lỗi IDOR cho phép customer xem danh sách sản phẩm trong đơn hàng người khác |
| OMNI-12 | Checkout API: lỗi IDOR cho phép đặt hàng bằng address_id của người dùng khác |
| OMNI-13 | Checkout API: không validate variant_id và quantity <= 0 |
| OMNI-14 | Checkout & Cart: đặt hàng không trừ tồn kho, không chặn biến thể hết hàng/vượt tồn |
| OMNI-17 | Checkout & Reviews API: không chặn vai trò non-customer trả 403 |
| OMNI-18 | Auth Middleware: tài khoản bị khóa giữa phiên không bị thu hồi quyền ngay |
| OMNI-25 | POST /vouchers/apply: code kiểu số gây 500, subtotal âm/chuỗi vẫn 200 |
| OMNI-26 | WebClient VIP: VIP quá hạn vẫn hiển thị và tính giá VIP |
| OMNI-27 | WebClient Cart: giỏ localStorage dùng chung, không xóa khi đăng xuất |
| OMNI-28 | WebClient Cart: Giỏ hiển thị phí ship sai so với ngưỡng 500.000đ ở Checkout |
| OMNI-29 | Auth Login & Profile: email phân biệt hoa/thường, lỗi 403 thô, thiếu Đổi mật khẩu |
| OMNI-33 | Chat CSKH: tin nhắn mới không hiện ngay, thiếu API đánh dấu đã đọc |
| OMNI-34 | WebClient UI: tràn ngang 768px/390px, ảnh Unsplash 404, cảnh báo @media |
