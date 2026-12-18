# ĐỐI CHIẾU TEST CASE ↔ SCRIPT TỰ ĐỘNG (Bài 4 – Vấn đề 5)

- **Ngày:** 2026-12-16 · **Build:** build-1.0
- **Nguồn đối chiếu:** `pytest --collect-only` (292 node) ↔ cột *Note* của `04_MasterTestSuite.xlsx` (280 TC: 200 core + 8 smoke + 58 RBAC + 14 hộp trắng)
- **Bảng chi tiết từng TC:** sheet `Auto_Traceability` trong `04_MasterTestSuite.xlsx`

## 1. Kết quả phân loại sau đối chiếu

| Phân loại | Số TC | Công cụ |
|---|---|---|
| AUTO-UI | 91 | Selenium + pytest (POM) |
| AUTO-API | 165 | pytest + requests (gồm 58 ca ma trận RBAC từ `rbac.csv`) |
| AUTO-UNIT | 14 | Jest + Supertest (hộp trắng `POST /vouchers/apply`) |
| MANUAL (script chỉ hỗ trợ / skip có lý do) | 10 | Đánh giá bằng mắt người, script chỉ kiểm phần đo được |
| **Tổng** | **280** | |

Kiểm thử thăm dò (3 charter) và checklist khả dụng nằm ngoài 280 TC trên và **luôn thực hiện thủ công**.

## 2. Tiêu chí chọn tự động hóa (áp dụng khi đối chiếu)

- **Tự động hóa:** ca chạy lặp (smoke, hồi quy Round 2–3), kết quả xác định được bằng assert, nhiều bộ dữ liệu (EP/BVA, bảng quyết định, RBAC → `parametrize`), ca API/DB khó làm tay chính xác (giả mạo request, race condition 2 shipper, kiểm tra CSDL).
- **Giữ thủ công:** ca mà kết luận Pass/Fail cần mắt người (căn lề, phông chữ, cảm nhận khả dụng, vị trí toast). Script chỉ kiểm phần đo được (ví dụ: có ký hiệu `đ`, toast có tự ẩn), còn kết luận cuối do tester.

### 8 ca giữ MANUAL

| TC | Nội dung |
|---|---|
| TC_NFR_03 | Đo khả năng sử dụng (Usability): người dùng mới hoàn thành UC01 <= 5 phút |
| TC_UI_003 | Kiểm tra căn lề, phông chữ và hiển thị giá tiền VNĐ nhất quán trên thẻ sản phẩm |
| TC_UI_006 | Kiểm tra hiển thị trạng thái loading Skeleton khi tải danh sách sản phẩm |
| TC_UI_012 | Kiểm tra căn chỉnh bảng và thanh cuộn ngang ở Quản lý đơn hàng WebAdmin |
| TC_UI_014 | Kiểm tra thông báo Toast tự động ẩn sau 3 giây và không che nút quan trọng |
| TC_UI_015 | Kiểm tra biểu đồ doanh thu 7 ngày (Recharts) hiển thị tooltip khi hover |
| TC_UI_016 | Kiểm tra sidebar WebAdmin highlight đúng mục đang chọn (active state) |
| TC_UI_018 | Kiểm tra tính nhất quán tiếng Việt/tiếng Anh trên Navbar và tiêu đề trang |

## 3. Sai lệch đã phát hiện và cách xử lý

| Sai lệch | Số TC | Xử lý |
|---|---|---|
| Excel ghi MANUAL nhưng đã có script UI chạy được | 55 | Đổi nhãn → AUTO-UI |
| Excel ghi MANUAL nhưng đã có script API chạy được | 37 | Đổi nhãn → AUTO-API |
| Excel ghi AUTO-API nhưng script thực tế chạy qua giao diện (Selenium) | 7 | Đổi nhãn → AUTO-UI |
| Tên tham số test không trùng mã TC (`TC_CHK_BVA_01..03`, id tự sinh cho bảng quyết định) | 9 | Sửa `data/voucher_data.json` và `ids=` để node id = `TC_CHK_001..009` |
| `test_TC_CHK_004_009_checkout_decision_table` chỉ assert `tổng > 0` (không kiểm Expected Result) | 6 | Sửa assert `tổng == expected_total`; đồng thời `apply_voucher` chờ banner *“Đã áp dụng mã”* (trước đó script đọc tổng tiền trước khi API voucher trả về). Chạy lại 2026-12-16: **9/9 PASS, lặp lại 2 lần ổn định** (`reports/report_chk_rerun.html`) |

Danh sách TC đổi nhãn:

- `TC_AUTH_008` (TC_AUTH): MANUAL → AUTO-UI
- `TC_AUTH_009` (TC_AUTH): AUTO-API → AUTO-UI
- `TC_AUTH_010` (TC_AUTH): AUTO-API → AUTO-UI
- `TC_AUTH_011` (TC_AUTH): AUTO-API → AUTO-UI
- `TC_AUTH_012` (TC_AUTH): MANUAL → AUTO-UI
- `TC_AUTH_013` (TC_AUTH): MANUAL → AUTO-UI
- `TC_AUTH_014` (TC_AUTH): MANUAL → AUTO-UI
- `TC_AUTH_015` (TC_AUTH): AUTO-API → AUTO-UI
- `TC_AUTH_017` (TC_AUTH): MANUAL → AUTO-UI
- `TC_PROD_004` (TC_PROD): MANUAL → AUTO-UI
- `TC_PROD_005` (TC_PROD): MANUAL → AUTO-UI
- `TC_PROD_006` (TC_PROD): AUTO-API → AUTO-UI
- `TC_PROD_007` (TC_PROD): MANUAL → AUTO-UI
- `TC_PROD_008` (TC_PROD): MANUAL → AUTO-UI
- `TC_PROD_009` (TC_PROD): MANUAL → AUTO-UI
- `TC_PROD_010` (TC_PROD): MANUAL → AUTO-UI
- `TC_PROD_011` (TC_PROD): MANUAL → AUTO-UI
- `TC_PROD_012` (TC_PROD): AUTO-API → AUTO-UI
- `TC_PROD_013` (TC_PROD): MANUAL → AUTO-UI
- `TC_PROD_014` (TC_PROD): MANUAL → AUTO-UI
- `TC_CART_002` (TC_CART): MANUAL → AUTO-UI
- `TC_CART_003` (TC_CART): MANUAL → AUTO-UI
- `TC_CART_010` (TC_CART): MANUAL → AUTO-UI
- `TC_CHK_004` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_005` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_006` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_007` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_008` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_009` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_010` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_011` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_012` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_013` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_014` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_015` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_016` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_020` (TC_CHK): MANUAL → AUTO-API
- `TC_CHK_021` (TC_CHK): MANUAL → AUTO-UI
- `TC_CHK_024` (TC_CHK): MANUAL → AUTO-API
- `TC_VOU_004` (TC_VOU): MANUAL → AUTO-API
- `TC_VOU_015` (TC_VOU): MANUAL → AUTO-API
- `TC_VOU_016` (TC_VOU): MANUAL → AUTO-API
- `TC_VOU_017` (TC_VOU): MANUAL → AUTO-API
- `TC_ORD_003` (TC_ORD): MANUAL → AUTO-UI
- `TC_ORD_008` (TC_ORD): MANUAL → AUTO-UI
- `TC_ORD_009` (TC_ORD): MANUAL → AUTO-UI
- `TC_ORD_013` (TC_ORD): MANUAL → AUTO-UI
- `TC_ORD_014` (TC_ORD): MANUAL → AUTO-UI
- `TC_ORD_017` (TC_ORD): MANUAL → AUTO-API
- `TC_ORD_018` (TC_ORD): MANUAL → AUTO-API
- `TC_SHP_002` (TC_SHP): MANUAL → AUTO-UI
- `TC_SHP_003` (TC_SHP): MANUAL → AUTO-API
- `TC_SHP_004` (TC_SHP): MANUAL → AUTO-API
- `TC_SHP_005` (TC_SHP): MANUAL → AUTO-API
- `TC_SHP_011` (TC_SHP): MANUAL → AUTO-API
- `TC_SHP_012` (TC_SHP): MANUAL → AUTO-API
- `TC_ADM_004` (TC_ADM): MANUAL → AUTO-API
- `TC_ADM_005` (TC_ADM): AUTO-API → AUTO-UI
- `TC_ADM_007` (TC_ADM): MANUAL → AUTO-API
- `TC_ADM_008` (TC_ADM): MANUAL → AUTO-API
- `TC_ADM_011` (TC_ADM): MANUAL → AUTO-UI
- `TC_ADM_013` (TC_ADM): MANUAL → AUTO-API
- `TC_ADM_014` (TC_ADM): MANUAL → AUTO-API
- `TC_ADM_015` (TC_ADM): MANUAL → AUTO-API
- `TC_ADM_016` (TC_ADM): MANUAL → AUTO-UI
- `TC_ADM_017` (TC_ADM): MANUAL → AUTO-API
- `TC_ADM_018` (TC_ADM): MANUAL → AUTO-API
- `TC_ADM_019` (TC_ADM): MANUAL → AUTO-API
- `TC_ADM_021` (TC_ADM): MANUAL → AUTO-UI
- `TC_ADM_022` (TC_ADM): MANUAL → AUTO-UI
- `TC_CHAT_001` (TC_CHAT): MANUAL → AUTO-UI
- `TC_CHAT_002` (TC_CHAT): MANUAL → AUTO-UI
- `TC_CHAT_003` (TC_CHAT): MANUAL → AUTO-UI
- `TC_CHAT_004` (TC_CHAT): MANUAL → AUTO-UI
- `TC_CHAT_008` (TC_CHAT): MANUAL → AUTO-API
- `TC_SEC_013` (TC_SEC): MANUAL → AUTO-API
- `TC_SEC_014` (TC_SEC): MANUAL → AUTO-API
- `TC_SEC_015` (TC_SEC): MANUAL → AUTO-UI
- `TC_UI_004` (TC_UI): MANUAL → AUTO-UI
- `TC_UI_005` (TC_UI): MANUAL → AUTO-UI
- `TC_UI_007` (TC_UI): MANUAL → AUTO-UI
- `TC_UI_008` (TC_UI): MANUAL → AUTO-UI
- `TC_UI_009` (TC_UI): MANUAL → AUTO-UI
- `TC_UI_010` (TC_UI): MANUAL → AUTO-UI
- `TC_UI_011` (TC_UI): MANUAL → AUTO-UI
- `TC_UI_013` (TC_UI): MANUAL → AUTO-UI
- `TC_UI_017` (TC_UI): MANUAL → AUTO-UI
- `TC_DB_001` (TC_DB): MANUAL → AUTO-API
- `TC_DB_002` (TC_DB): MANUAL → AUTO-API
- `TC_DB_003` (TC_DB): MANUAL → AUTO-API
- `TC_DB_004` (TC_DB): MANUAL → AUTO-API
- `TC_DB_005` (TC_DB): MANUAL → AUTO-API
- `TC_DB_006` (TC_DB): MANUAL → AUTO-API
- `TC_DB_007` (TC_DB): MANUAL → AUTO-API
- `TC_DB_008` (TC_DB): MANUAL → AUTO-API
- `TC_DB_009` (TC_DB): MANUAL → AUTO-API
- `TC_DB_010` (TC_DB): MANUAL → AUTO-API
- `TC_NFR_01` (TC_NFR): MANUAL → AUTO-API
- `TC_NFR_04` (TC_NFR): MANUAL → AUTO-API

## 4. Rà soát chất lượng script (2026-12-17)

Đối chiếu từng assert với cột *Expected Result* cho thấy nhiều script **chỉ kiểm điều kiện rất lỏng** (`> 0`, `status == 200`, thiếu tham số bắt buộc) nên luôn “Pass” dù hệ thống có lỗi – hiện tượng *Pass giả*. Cách xử lý:

1. **Viết lại script cho đúng Expected Result** (dùng dữ liệu tạm `[QA-TMP]` tạo qua API, không phá dữ liệu seed – helper `utils/qa_helpers.py`):
   TC_ADM_005/006/007/010/013/015, TC_DB_001/002/004/005/007/009/010, TC_SEC_006/013/014, TC_PROD_010/012/014, TC_CART_009, TC_CHK_022, TC_ORD_009/015/016, TC_SHP_007, TC_VOU_014/015/017, TC_UI_018.
2. **Lỗi trong chính script** đã sửa: gọi endpoint không tồn tại (`/admin/users/:id/lock` → 404 của Express), thiếu `variant_id`/`order_id` nên server trả 400 “Missing fields” và test tưởng là đã chặn đúng, coi mảng `[]` là “không có dữ liệu” nên bỏ sót đơn rỗng, đọc trường `shipping_fee` không có trong response.
3. **`xfail` chuyển sang `strict=True`** (56 marker): khi Dev sửa lỗi ở build-1.1, test báo XPASS = FAIL để nhắc cập nhật Jira – đúng tinh thần retest/hồi quy. Các ca RBAC/voucher “lỗi đã biết” trước đây gọi `pytest.xfail()` **trước khi gửi request** (không hề kiểm) – nay gửi request thật rồi mới kết luận.
4. **Ca không tự động hóa được → MANUAL có lý do**: TC_DB_006 (cột `new_password_plain` chỉ xem được bằng SQL D6), TC_VOU_016 (cần đổi giờ máy chủ). Bản pytest của WB_11 (khác nội dung với WB_11 trong Excel) đã bỏ; WB_11 chỉ chạy bằng Jest (mock DB).
5. **Ca phụ thuộc thời gian/seed**: TC_VOU_014/017 tự skip nếu voucher `TODAY` không phải của ngày chạy (phải chạy lại `seed_qa.sql` trong ngày); TC_VOU_015 chỉ tái hiện được sau 07:00 giờ VN.

### Kết quả sau khi sửa (chạy toàn bộ 291 test + chạy lại phần đã sửa)

`reports/full_report_strict.html`, `reports/report_fixed_rerun.html`: các ca đã sửa **67 pass · 28 xfail (lỗi đã biết) · 6 fail · 5 skip có lý do**.

**16 TC trước ghi Pass nay là Fail thật** (Round 1 trong Excel đã cập nhật, ngày 2026-12-17):

| TC | Lỗi | Bug |
|---|---|---|
| TC_ADM_005 | `GET /admin/users` trả `total = 0` (A15) | Cần log Jira |
| TC_ADM_006 | Tìm `a,role.eq.admin` thao túng bộ lọc PostgREST (A29) | Cần log Jira |
| TC_ADM_010 | Khóa user không tồn tại → 500 (A28) | OMNI-30 |
| TC_ADM_015, TC_DB_007 | Xóa sản phẩm xóa luôn `order_items` của đơn cũ (A14) | Cần log Jira |
| TC_CART_009 | `/cart` nhận quantity `'abc'`, `'2'`, `1.5` (A26) | Cần log Jira |
| TC_CHK_022 | Gia hạn VIP đặt lại về hôm nay + 30 ngày (A13) | Cần log Jira |
| TC_DB_002 | Tồn tại đơn 0 `order_items` (A19) | OMNI-13 |
| TC_DB_005 | `shops.balance` không tăng khi shipper giao xong (A30) | OMNI-21 |
| TC_ORD_015, TC_ORD_016 | Đánh giá được đơn pending; rating = 6 không bị chặn (A12) | Cần log Jira |
| TC_PROD_010 | Giá VIP biến thể XL không hiển thị 315.000đ (A8/Q10) | OMNI-26 |
| TC_SEC_006 | Server tin `shipping_fee` âm từ client (A1) | OMNI-10 |
| TC_SEC_013 | Mật khẩu cấp lại cố định `123456` (A18) | Cần log Jira |
| TC_SEC_014 | Quên mật khẩu không giới hạn spam (A25) | OMNI-31 |
| TC_UI_018 | Navbar trộn tiếng Anh (Home, Categories, Special Offers, Track Order) với tiếng Việt (Mã Giảm Giá) | Cần log Jira |

Ngoài ra TC_CHK_004..009 (ngày 16/12) từng Pass nhờ assert `tổng > 0`.

**Bài học (đưa vào TSR):** test tự động chỉ có giá trị khi assert đúng Expected Result. 100% test “xanh” không có nghĩa là hệ thống đúng (nguyên tắc 1 – kiểm thử chỉ chứng minh sự hiện diện của lỗi). Cần review code test như review code sản phẩm.

## 5. Việc còn lại

- Log Jira cho các lỗi mới (A12, A13, A14, A15, A18, A26, A29, Navbar trộn ngôn ngữ) rồi thay “Cần log Jira” bằng mã OMNI thật trong cột Bug ID.
- Chạy lại `testdata/seed_qa.sql` trước mỗi Round (test tạo sản phẩm `[QA-TMP]` và đơn hàng tạm).
- Cập nhật mục *Approach / Tự động hóa* trong `01_TestPlan.docx` và mục 5.1 kế hoạch: con số thực tế là 91 UI + 165 API + 14 unit + 10 manual, không còn là “~40 UI, ~50 API”.
- Rà soát thủ công cột Note *“Nguồn: AI – cần nhóm rà soát”* rồi đổi thành *“AI hỗ trợ – đã rà soát bởi <tên>, <ngày>”*.
