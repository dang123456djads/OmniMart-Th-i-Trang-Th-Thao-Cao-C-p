# GIAO VIỆC JIRA – HÀ DOÃN QUÂN (Tester – Nghiệp vụ / Quản trị)

> **Dành cho AI:** Bạn hỗ trợ Quân làm phần việc của Quân trên Jira, môn INT1401 Kiểm thử phần mềm, hệ thống OmniMart. Quân **tự đăng nhập** Jira bằng tài khoản của mình; bạn không nhập mật khẩu hộ. Chỉ thao tác dưới tài khoản Quân, chỉ trên issue ghi trong file này. Không xóa issue, không đổi cấu hình project/workflow, không sửa issue của người khác ngoài việc comment, link và retest được giao. Mọi nội dung lỗi lấy từ quan sát thật (chạy lại TC), không bịa.

## 0. Bối cảnh

- Site: https://nhom6dacntt.atlassian.net · Project **OMNI** (team-managed, Scrum) · Board “OMNI board”.
- Nhóm 5 người: Đăng (Admin/PO), Nguyên (Tester khách hàng), **Quân** (Tester nghiệp vụ/quản trị), Trường (Dev/Auto khách hàng), Phan (Dev/Auto quản trị + bảo mật). Giảng viên là thành viên project và chấm theo **lịch sử Jira của từng người**.
- Module Quân phụ trách: **CHK (Checkout), VIP, VOU (Voucher), ORD (Đơn hàng), SHP (Shipper), ADM (Admin)**.
- Sprint đang chạy: “OMNI Sprint 1 – Round 1 & sửa lỗi build-1.1” (17–24/12/2026). Release: `build-1.0` (đã release), `build-1.1` (đang sửa).
- Ứng dụng chạy local: WebClient http://localhost:5174 · WebAdmin http://localhost:5173 · API http://localhost:3000. Tài khoản test trong `testdata/seed_qa.sql` (customer@, vip@, admin@, shipper@...).

**Workflow Bug (15 trạng thái):** NEW → ASSIGNED → OPEN → FIXED → PENDING RETEST → RETEST → VERIFIED → CLOSED; nhánh: REOPENED, NEED MORE INFO, DEFERRED, DUPLICATE, REJECTED, NOT A BUG, WON'T FIX.
- Người log bug để ở **NEW**; Đăng (PO) đặt Priority và chuyển ASSIGNED.
- “Retest không đạt” / “Mở lại” tự gắn label `reopened`. Người đã bấm OPEN→FIXED **không được** bấm “Retest đạt”.

**Mẫu bug (B2):** Summary `[Module] <hiện tượng> – <TC>`; Description gồm *Môi trường/Build* (build-1.0, Chrome/Postman, localhost), *Tiền điều kiện*, *Các bước*, *Dữ liệu*, *Kết quả mong đợi*, *Kết quả thực tế*, *TC liên kết*, *Đính kèm*. Trường **Severity** bắt buộc. **Labels:** 1 nhãn module (`checkout`, `voucher`, `vip`, `order`, `shipper`, `admin`) + 1 nhãn loại (`functional`, `validation`, `security`, `data`...). **Parent:** Epic tương ứng (“Checkout & Voucher & VIP”, “Orders & Shipper”, “Admin Portal”). **Sprint:** Sprint 1.

**Trước khi log bug nào cũng chạy bộ lọc F3 “Tìm trùng”** để chắc chắn chưa có ai log.

---

## 1. Log 6 bug mới (để ở NEW)

### 1.1 A12 – Đánh giá được đơn chưa hoàn thành; rating ngoài biên lộ lỗi CSDL
- TC: **TC_ORD_015, TC_ORD_016** · Severity **Major** · Labels `order`, `validation` · Epic Orders & Shipper
- Bước 1: token customer@, `POST /reviews {product_id, order_id: 1, rating: 5}` với đơn #1 đang *pending*. Mong đợi 400 từ chối (theo Q8 chỉ đánh giá đơn completed). Thực tế: được chấp nhận.
- Bước 2: `POST /reviews` với `rating: 0` và `rating: 6`. Mong đợi 400 thông báo thân thiện. Thực tế: rating=6 trả lỗi CHECK constraint Postgres thô.
- Đính kèm 2–3 response JSON.

### 1.2 A13 – Gia hạn VIP đặt lại 30 ngày thay vì cộng dồn
- TC: **TC_CHK_022** · Severity **Major** · Labels `vip`, `functional` · Epic Checkout & Voucher & VIP
- Tiền điều kiện: vip@ còn ~30 ngày hạn. Bước: `POST /user/upgrade-vip` bằng token vip@, đọc `vip_expire_at` trước/sau.
- Mong đợi (Q6): hạn mới = hạn cũ + 30 ngày (~60 ngày). Thực tế: bị đặt lại còn 30 ngày từ hôm nay.
- Ghi chú: PO sẽ đặt Priority **Low** dù Severity Major (ví dụ Severity ≠ Priority).

### 1.3 A14 – Xóa sản phẩm làm mất dòng hàng của đơn cũ
- TC: **TC_ADM_015** · Severity **Critical** · Labels `admin`, `data` · Epic Admin Portal
- Bước: admin tạo sản phẩm tạm “[QA-TMP]” + 1 biến thể → customer@ đặt 1 đơn chứa SP đó → admin `DELETE /admin/products/<id>` → `GET /orders/<id đơn>`.
- Mong đợi: chặn xóa (400) hoặc xóa mềm, đơn vẫn giữ dòng hàng và `total_price` không đổi. Thực tế: dòng hàng của đơn biến mất.
- **Log bug này sớm** – Phan sẽ log trùng sau đó để tạo ca DUPLICATE.

### 1.4 A15 – Danh sách user trả `total = 0` → phân trang sai
- TC: **TC_ADM_005** · Severity **Medium** · Labels `admin`, `functional` · Epic Admin Portal
- Bước: `GET /admin/users?page=1&limit=5` (DB có ≥ 10 user). Mong đợi: 5 dòng, `total ≥ 10`. Thực tế: `total = 0`.

### 1.5 A29 – Ô tìm user nhận ký tự đặc biệt làm đổi điều kiện lọc / lỗi 500
- TC: **TC_ADM_006** · Severity **Major** · Labels `admin`, `security` · Epic Admin Portal
- Bước: token admin@, `GET /admin/users?search=a,role.eq.admin` và `GET /admin/users?search=)`.
- Mong đợi: 200, chỉ khớp chuỗi đúng nghĩa đen, không 500, không thao túng bộ lọc. Thực tế: chuỗi bị hiểu thành điều kiện lọc PostgREST / trả 500.

### 1.6 Voucher TODAY hết hạn (ca REJECTED)
- TC: **TC_VOU_014, TC_VOU_017** · Severity **Medium** · Labels `voucher`, `functional`
- Thực tế: ở lần chạy 2026-12-17 hai TC không chạy được vì không còn voucher `TODAY` hợp lệ (seed tạo voucher hết hạn 23:59:59 ngày chạy seed).
- Log đúng như quan sát. PO sẽ chuyển **REJECTED** với lý do “dữ liệu seed cũ, chạy lại `seed_qa.sql` trước mỗi vòng”.

➡ **Gửi lại cho Đăng 6 mã OMNI vừa tạo** (Đăng thay cột Bug ID “Cần log Jira” trong Excel).

## 2. Comment xác nhận tái hiện bug cũ (12 bug)

| Bug | TC liên kết |
|---|---|
| OMNI-13, 14 | TC_CHK_016…019, TC_CART_008, TC_DB_002/003, TC_SEC_007 |
| OMNI-23, 24 | TC_VOU_015/019/024–026, TC_ADM_004, TC_DB_008 |
| OMNI-19 | TC_ORD_010…012 |
| OMNI-20, 21, 22 | TC_SHP_006…011, TC_DB_005 |
| OMNI-30, 31, 32 | TC_ADM_003/009/010/012/017/020, TC_SEC_014 |

Chạy lại TC, comment `[Quân – xác nhận] Tái hiện trên build-1.0, <TC>, <thực tế>` + ảnh/response. Không tái hiện được thì ghi đúng như vậy.

**Linked items:** với bug liên quan nhau (vd. OMNI-13 và OMNI-14 cùng luồng checkout) thêm link `relates to`.

## 3. Bộ lọc F7 bản “order”

Mở filter F7 “Theo module” → đổi label thành `order` → **Save as** “F7 – Module order (Quân)”.

## 4. Task của Quân (tự chuyển trạng thái)

| Task | Nội dung | Việc |
|---|---|---|
| **OMNI-36** | Static Review – review đặc tả | In Progress → comment kết quả review → Done |
| **OMNI-40** | Thiết kế + thực thi TC CHK/VIP/VOU | In Progress; comment tiến độ; Done khi Round 2 xong |
| **OMNI-42** | Thiết kế + thực thi TC ORD/SHP | như trên |
| **OMNI-43** | Thiết kế + thực thi TC ADM | như trên |

## 5. AIO Tests – 3 folder “Checkout & Voucher & VIP”, “Orders & Shipper”, “Admin Portal”

- Cycle **OMNI Cycle build-1.0**: chạy từng case, ghi Passed/Failed + Actual.
- Case Failed: **Add Defect** → link đúng mã OMNI đã có (không tạo trùng).
- Sau khi bug ở mục 6 FIXED: chạy lại các folder trong cycle **build-1.1**.

## 6. Retest (chờ Đăng chuyển sang PENDING RETEST – filter F1 “Chờ tôi retest”)

| Bug | Người sửa | Cách retest |
|---|---|---|
| **OMNI-22** (A17 – shipper trả 442 thay vì 404) | Phan | Chạy TC_SHP_009: mong đợi HTTP 404 → Retest đạt/không đạt |
| **A15** (bug 1.4) | Phan | Chạy TC_ADM_005: `total ≥ 10` → Retest đạt/không đạt |

Comment mỗi lần: `build-1.1 · <TC> · <Pass/Fail> · <thực tế>` + response. Đạt → VERIFIED (Đăng đóng CLOSED).

## 7. Việc khác

- Review mã + đo V(G) cho `checkout.js`, `vouchers.js` (cùng Trường) → ghi `05_PhanTichKyThuat.docx`.
- Kiểm thử thăm dò 60 phút: Checkout/Voucher, charter mẫu B4; bug tìm được ghi nguồn “Exploratory”.
- Daily report mỗi ngày thực thi (comment trên OMNI-47 hoặc gửi Đăng).
- **Chụp ảnh nộp:** 1 bug do Quân log (đủ trường) · lịch sử OMNI-22 đi tới CLOSED · AIO cycle build-1.0 / build-1.1 ba folder.

## 8. Thứ tự

1 (log, **A14 trước**) → 2 → 3, 4 → 5 (AIO build-1.0) → chờ Phan FIXED + Đăng PENDING RETEST → 6 → AIO build-1.1 → 7.

---

## Phụ lục – Tiêu đề các bug liên quan (đối chiếu Jira 2026-12-17, tất cả đang ASSIGNED)

| Bug | Tiêu đề |
|---|---|
| OMNI-13 | Checkout API: không validate variant_id và quantity <= 0 |
| OMNI-14 | Checkout & Cart: đặt hàng không trừ tồn kho, không chặn biến thể hết hàng/vượt tồn |
| OMNI-19 | Admin Orders: không chặn chuyển trạng thái ngược |
| OMNI-20 | Shipper API: claim đơn đã cancelled, race condition 2 shipper |
| OMNI-21 | Shipper API: complete đơn pending/cancelled, không cập nhật doanh thu |
| OMNI-22 | Shipper API: order ID không tồn tại trả 442 thay vì 404 |
| OMNI-23 | Admin Vouchers: không validate discount_percent 1..100, không uppercase mã |
| OMNI-24 | Voucher & Dashboard: tính hết hạn/doanh thu theo UTC lệch giờ VN |
| OMNI-30 | Admin Dashboard & Users: doanh thu hôm nay cộng đơn pending/cancelled, Admin tự khóa mình |
| OMNI-31 | Admin Products & Password Requests: giá/tồn âm trả 500, xử lý lại yêu cầu reset đã processed |
| OMNI-32 | Admin Categories: thiếu API sửa/xóa danh mục (404) |
