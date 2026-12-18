# KẾ HOẠCH & QUY TRÌNH KIỂM THỬ – BÀI TẬP LỚN OMNIMART (v2.0)

**Học phần:** INT1401 – Kiểm thử và Đảm bảo chất lượng phần mềm
**Đối tượng kiểm thử (SUT):** Hệ thống TMĐT thời trang thể thao **OmniMart** (single-vendor), thư mục `OmniMart_BTL-main/`
**Cơ sở kiểm thử (test basis):** `BaoCao_OmniMart_CNPM.docx` (2.1 YC chức năng, 2.2 YC phi chức năng, 4.2 CSDL, 4.3 API), `README.md`, giao diện chạy thực tế
**Công cụ:** Excel (template giảng viên) · Jira Cloud Free · Selenium Python + pytest (POM) · Postman/Newman · Jest + Supertest · Supabase SQL Editor · Git
**Nhóm (5 người):** Đăng (Test Lead), Nguyên, Quân, Trường, Phan

> Bản v2 giữ nguyên khung 8 giai đoạn của bản v1 và sửa ba điểm chính:
> (1) mọi giả thuyết lỗi đã được **đối chiếu với mã nguồn thật** (đúng số dòng, có dự đoán kết quả thực tế);
> (2) môi trường QA đã có sẵn: schema, seed và **bộ dữ liệu QA chạy được** (`supabase/seed_qa.sql`);
> (3) phần hộp trắng đã được **chạy thử thật**: 11 test đạt 100% nhánh (18/18) và 3 test vẫn tìm ra lỗi.
> Chi tiết các thay đổi ở cuối tài liệu.

---

## MỤC LỤC

- [I. Tổng quan, nguyên tắc, bản đồ lý thuyết](#i-tổng-quan-nguyên-tắc-bản-đồ-lý-thuyết)
- [II. Phân vai và trách nhiệm](#ii-phân-vai-và-trách-nhiệm)
- [III. Đối tượng, phạm vi, yêu cầu, rủi ro](#iii-đối-tượng-phạm-vi-yêu-cầu-rủi-ro)
- [IV. Quy trình 8 giai đoạn](#iv-quy-trình-8-giai-đoạn)
- [V. Lịch trình 4 tuần](#v-lịch-trình-4-tuần)
- [VI. Sản phẩm nộp & cấu trúc thư mục](#vi-sản-phẩm-nộp--cấu-trúc-thư-mục)
- [VII. Checklist tự chấm](#vii-checklist-tự-chấm)
- [Phụ lục A – Giả thuyết lỗi đã đối chiếu mã nguồn](#phụ-lục-a--giả-thuyết-lỗi-đã-đối-chiếu-mã-nguồn)
- [Phụ lục B – Biểu mẫu](#phụ-lục-b--biểu-mẫu)
- [Phụ lục C – Mã unit test hộp trắng (đã chạy)](#phụ-lục-c--mã-unit-test-hộp-trắng-đã-chạy)
- [Phụ lục D – Truy vấn kiểm tra CSDL](#phụ-lục-d--truy-vấn-kiểm-tra-csdl-tc_db)
- [Phụ lục E – Thay đổi so với v1](#phụ-lục-e--thay-đổi-so-với-v1)

---

## I. TỔNG QUAN, NGUYÊN TẮC, BẢN ĐỒ LÝ THUYẾT

### 1. Mô hình quy trình

Nhóm áp dụng **quy trình kiểm thử 8 bước (Bài 1)** trong **mô hình W (Bài 2)**: mỗi sản phẩm trung gian (đặc tả, thiết kế API, test case) đều được kiểm thử tĩnh trước khi kiểm thử động.

```
Phân tích YC ─▶ Lập kế hoạch ─▶ Phát triển test ─▶ Thực thi ─▶ Báo cáo ─▶ Phân tích KQ ─▶ Test lại lỗi ─▶ Kết thúc
   (GĐ1)          (GĐ2)        (GĐ3, GĐ4, GĐ5)     (GĐ6)     (GĐ6–7)      (GĐ7)          (GĐ7)          (GĐ8)
```

| Nhánh phát triển (V trái) | Kiểm thử TĨNH (W) | Kiểm thử ĐỘNG tương ứng (V phải) | Người làm |
|---|---|---|---|
| Yêu cầu người dùng (báo cáo CNPM 1.3, 2.1) | Review đặc tả, lập câu hỏi | **Acceptance**: use case E2E, UAT nội bộ | Đăng, Nguyên, Quân |
| Yêu cầu hệ thống (2.2, 4.3 API) | Review bảng API, phân quyền | **System**: Selenium UI + thủ công + phi chức năng | Nguyên, Quân, Trường |
| Thiết kế tổng thể (3 tầng) | Review kiến trúc, luồng dữ liệu | **Integration**: Postman/Newman, đối chiếu UI–DB (hộp xám) | Phan |
| Thiết kế chi tiết / mã nguồn | Review mã, đo V(G) | **Component/Unit**: Jest + Supertest (hộp trắng) | Trường, Quân |

### 2. Bảy nguyên tắc kiểm thử áp vào OmniMart

| Nguyên tắc (Bài 1) | Quyết định cụ thể |
|---|---|
| 1. Kiểm thử chỉ ra sự hiện diện của lỗi | TSR không kết luận "hết lỗi", chỉ nêu bằng chứng và rủi ro còn lại. Mục 5.4 minh họa: 100% nhánh nhưng vẫn còn 3 lỗi |
| 2. Không thể kiểm thử vét cạn | Chọn test bằng EP/BVA/bảng quyết định/chuyển trạng thái, ưu tiên theo rủi ro (III.5) |
| 3. Kiểm thử sớm | GĐ1 review đặc tả và mã **trước** khi viết test case; Phụ lục A là kết quả review mã |
| 4. Lỗi tập trung theo cụm | Dồn test cho Checkout, Voucher, Đơn hàng, Phân quyền: review mã cho thấy 70% giả thuyết lỗi nằm ở đây |
| 5. Nghịch lý thuốc trừ sâu | Mỗi vòng hồi quy thêm test mới từ lỗi đã tìm và từ phiên thăm dò |
| 6. Phụ thuộc ngữ cảnh | Web TMĐT có tiền → ưu tiên tính đúng giá, bảo mật API, phân quyền |
| 7. Ngộ nhận "hết lỗi là xong" | Có kiểm thử khả dụng (checklist UI) và kiểm thử chấp nhận theo use case |

### 3. Bản đồ lý thuyết → hoạt động → sản phẩm (chứng minh bám sát chương trình)

| Bài | Nội dung lý thuyết | Hoạt động trong BTL | Sản phẩm |
|---|---|---|---|
| B1 | Error–Defect–Failure, V&V, cấp độ/loại kiểm thử, vòng đời lỗi | Gắn Level/Type cho mỗi TC; phân tích E→D→F cho 3 lỗi tiêu biểu | Cột Level/Type trong TC; mục phân tích lỗi trong TSR |
| B2 | Test Plan IEEE 829, entry/exit, rủi ro, test matrix, mô hình V/W, review 6 bước, hộp đen/trắng/xám, chọn công cụ | GĐ1, GĐ2 | `01_TestPlan.docx`, `02_ReviewLog.xlsx`, bảng chấm điểm công cụ |
| B3 | EP, BVA, bảng quyết định, chuyển trạng thái, use case, kinh nghiệm, hộp trắng (câu lệnh, nhánh, MC/DC, V(G)), smoke/regression | GĐ4, GĐ5 | Bảng phân tích kỹ thuật, TC, unit test, lập luận "đủ mà không dư" |
| B4 | Môi trường 5 thành phần, TC 8 trường, execution record tách riêng, AI có kiểm soát, tự động hóa | GĐ3, GĐ4, GĐ5 | Checklist môi trường, Master Test Suite, repo autotest |
| B6 | Smoke → chi tiết → ghi nhận, bug report, severity/priority, workflow Jira, exit criteria, phép đo, daily report, TSR | GĐ6, GĐ7, GĐ8 | Jira (workflow, JQL, dashboard), daily report, `09_TestSummaryReport.docx` |

---

## II. PHÂN VAI VÀ TRÁCH NHIỆM

### 1. Vai trò

| Thành viên | Vai trò chính | Vai trò phụ (review / Jira) | Module phụ trách |
|---|---|---|---|
| **Đăng** | Test Lead: kế hoạch, điều phối, Jira admin, exit criteria, TSR | **Moderator** buổi review; vai **PO** quyết định Priority và trả lời câu hỏi Q | Use case E2E, duyệt bao phủ |
| **Nguyên** | Test Designer phân hệ Khách hàng | Reviewer, **Scribe** | AUTH, PROD, CART, CHAT, UI |
| **Quân** | Test Designer Nghiệp vụ & Quản trị | Reviewer | CHK, VIP, VOU, ORD, SHP, ADM |
| **Trường** | Automation Architect (UI) + hộp trắng | Vai **Developer** sửa lỗi phân hệ khách hàng | Khung POM, auto UI khách, unit test Jest |
| **Phan** | Automation (API, Admin) + phi chức năng | Vai **Developer** sửa lỗi phân hệ quản trị | Newman, RBAC, đối chiếu UI–DB, hiệu năng cơ bản |

> **Vì sao cần vai Developer?** Bài 6 yêu cầu lỗi đi hết vòng đời `FIXED → PENDING RETEST → RETEST → VERIFIED → CLOSED`. Trường và Phan sửa lỗi trên nhánh `fix/OMNI-<số>` để tạo build mới. **Quy tắc độc lập:** người sửa không được tự retest (luật Restrict ở Jira, GĐ7).

### 2. Ma trận RACI (R thực hiện · A chịu trách nhiệm · C tham vấn · I được báo)

| Sản phẩm | Đăng | Nguyên | Quân | Trường | Phan |
|---|---|---|---|---|---|
| Review log & câu hỏi đặc tả | A | R | R | C | C |
| Test Plan | A/R | C | C | C | C |
| Môi trường + dữ liệu test | A | I | I | R | R |
| TC Khách hàng | A | R | C | C | I |
| TC Nghiệp vụ/Quản trị | A | C | R | I | C |
| Auto UI (POM) | I | C | I | A/R | R |
| API test + kiểm DB + RBAC | I | I | C | C | A/R |
| Unit test hộp trắng | I | I | C | A/R | C |
| Jira workflow, JQL, dashboard | A/R | I | I | I | I |
| Daily report | A | R | R | R | R |
| Test Summary Report | A/R | C | C | C | C |

---

## III. ĐỐI TƯỢNG, PHẠM VI, YÊU CẦU, RỦI RO

### 1. Đối tượng kiểm thử

| Thành phần | Công nghệ | Địa chỉ QA | Phạm vi |
|---|---|---|---|
| Backend API | Node.js/Express 5, Supabase (PostgreSQL) | `http://localhost:3000` | ✅ |
| WebClient (khách hàng) | React 19 + Vite | `http://localhost:5174` (**chạy với `--port 5174`**) | ✅ |
| WebAdmin (admin, cskh, shipper, thukho) | React 19 + Vite | `http://localhost:5173` (**chạy với `--port 5173`**) | ✅ |
| Mobile App | React Native/Expo | Expo Go | ❌ Ngoài phạm vi: không kiểm thử giao diện/luồng trên ứng dụng native |

> Phạm vi giao diện chỉ gồm WebClient và WebAdmin. Kiểm thử API/backend là kiểm thử lớp server hỗ trợ các luồng web; không chạy Mobile App, Expo Go, Android/iOS hoặc Appium. Kiểm tra ở viewport điện thoại vẫn mở WebClient trên trình duyệt.

> Cả hai web đều dùng cổng mặc định của Vite. Nếu không chỉ định `--port`, app nào chạy trước sẽ lấy 5173. Khi đó script Selenium sẽ mở nhầm app, gây **fail oan**.

Vai trò: `customer`, `admin`, `cskh`, `shipper`, `thukho`. `seller` là di sản multi-vendor, không kiểm thử chức năng, nhưng **vẫn kiểm thử phân quyền** vì backend còn cấp quyền cho `seller` ở nhiều route admin.

### 2. Yêu cầu kiểm thử và mã định danh

Mỗi yêu cầu được gán mã `REQ_<MODULE>_<NN>`, và mỗi REQ phải có **ít nhất 1 TC** (Bài 2: truy vết). Những REQ đánh dấu ★ là mới so với v1: tìm thấy khi đọc mã nhưng đặc tả chưa ghi, cần hỏi PO.

| Module | Mã TC | Yêu cầu | Người thiết kế |
|---|---|---|---|
| Xác thực | `TC_AUTH_` | 01 Đăng ký email + mật khẩu · 02 Đăng nhập nhận JWT · 03 Tài khoản bị khóa không đăng nhập được · 04 Quên mật khẩu gửi yêu cầu tới Admin · 05 Đổi mật khẩu (Profile) · ★06 Tài khoản bị khóa / đổi vai trò khi **đang đăng nhập** mất quyền ngay | Nguyên |
| Sản phẩm | `TC_PROD_` | 01 Trang chủ, sản phẩm nổi bật · 02 Lọc danh mục cha/con · 03 Tìm kiếm · 04 Chi tiết, chọn Size × Màu · 05 Hiển thị giá thường / giá VIP · 06 Xem đánh giá | Nguyên |
| Giỏ hàng | `TC_CART_` | 01 Thêm/xóa · 02 Điều chỉnh số lượng · 03 Lưu theo biến thể · ★04 Giỏ hàng gắn với tài khoản (không lộ sang tài khoản khác) | Nguyên |
| Checkout & VIP | `TC_CHK_` | 01 Chọn/thêm địa chỉ · 02 COD/chuyển khoản · 03 Hóa đơn: tạm tính − giảm VIP + ship − voucher = tổng · 04 Giá VIP tính phía server · VIP_01 Nâng cấp VIP 30 ngày · ★05 Tổng hiển thị = tổng lưu DB | Quân |
| Voucher | `TC_VOU_` | 01 Danh sách voucher còn hạn · 02 Áp dụng (%, trần, đơn tối thiểu, hạn) · 03 Admin tạo/sửa/xóa có validation | Quân |
| Đơn hàng | `TC_ORD_` | 01 Lịch sử đơn · 02 Vòng đời pending → shipped → completed · 03 Admin cập nhật/hủy · 04 Đánh giá sau khi nhận hàng · ★05 Khách hủy đơn khi còn chờ xử lý | Quân |
| Giao vận | `TC_SHP_` | 01 Xem đơn chờ · 02 Nhận đơn (mỗi đơn 1 shipper) · 03 Xem thông tin người nhận · 04 Xác nhận giao xong | Quân |
| Quản trị | `TC_ADM_` | 01 Dashboard doanh thu 7 ngày · 02 Quản lý user (tìm, phân trang, khóa, phân quyền) · 03 CRUD sản phẩm + biến thể · 04 Danh mục cây · 05 Xử lý yêu cầu đặt lại mật khẩu | Quân |
| Chat CSKH | `TC_CHAT_` | 01 Khách gửi tin · 02 CSKH xem phiên, trả lời, đánh dấu đã đọc | Nguyên |
| Bảo mật | `TC_SEC_` | 01 JWT bắt buộc · 02 RBAC 5 vai trò · 03 Không xem/sửa dữ liệu người khác (IDOR) · 04 Giá/tổng tiền không bị giả mạo từ client · ★05 Không lộ thông tin nhạy cảm (mật khẩu rõ, liệt kê email) | Phan |
| Phi chức năng | `TC_NFR_` | ★01 Thời gian phản hồi API chính · ★02 Tương thích Chrome/Firefox/Edge · ★03 Khả dụng (checklist) | Phan, Nguyên |
| Giao diện | `TC_UI_` | Checklist `TC_UXUI.xlsx` + `CommonTC.xls` | Nguyên |
| CSDL | `TC_DB_` | Dữ liệu UI ↔ DB nhất quán sau thêm/sửa/xóa/đặt hàng | Phan |

### 3. Ngoài phạm vi (ghi rõ trong Test Plan)

| Hạng mục | Lý do |
|---|---|
| Mobile App (giao diện native và luồng người dùng) | Ngoài phạm vi. Không thực hiện kiểm thử ứng dụng hoặc endpoint chỉ dành cho ứng dụng. Các testcase viewport điện thoại chỉ kiểm tra responsive của WebClient; API/backend được kiểm thử như lớp hỗ trợ các luồng web. |
| Stress/load quy mô lớn | Không có môi trường giống production; chỉ đo phản hồi cơ bản (TC_NFR_01) |
| Route `/seller/*`, chat theo sản phẩm (`messages`) | Di sản multi-vendor, không còn trên Web |
| Thanh toán điện tử thật | Hệ thống chỉ có COD / chuyển khoản thủ công |
| Hộp trắng toàn bộ mã nguồn | Chỉ chọn hàm tiêu biểu (GĐ5.4) để minh họa |

### 4. Giả định nền (dùng làm căn cứ "kết quả mong đợi")

Những chỗ đặc tả im lặng được hỏi PO ở GĐ1 (Q1–Q13). Nếu PO không trả lời, nhóm dùng giả định ghi trong bảng câu hỏi. **Mọi Expected Result phải trích REQ hoặc Q#** để không ai "suy diễn" khi chấm Pass/Fail.

### 5. Phân tích rủi ro sản phẩm → mức ưu tiên (Bài 2)

Điểm = Khả năng (1–3) × Ảnh hưởng (1–3). Cột "Bằng chứng" cho thấy điểm số có căn cứ từ review mã (Phụ lục A), không phải cảm tính.

| Vùng | Khả năng | Ảnh hưởng | Điểm | Bằng chứng | Chiến lược |
|---|---|---|---|---|---|
| Checkout: tổng tiền, VIP, ship, voucher | 3 | 3 | **9** | A1, A2, A8, A9, A19, A20 | Bảng QĐ 8 luật + BVA + giả mạo request + kiểm DB |
| Vòng đời đơn hàng | 3 | 3 | **9** | A3, A4, A21 | Chuyển trạng thái: mọi chuyển hợp lệ + chuyển không hợp lệ ưu tiên, qua UI và API |
| Phân quyền, IDOR | 2 | 3 | **6** | A5, A22, A23, A24 | Ma trận RBAC data-driven (Newman), IDOR |
| Xác thực | 2 | 3 | **6** | A10, A11, A18, A25 | EP/BVA + đoán lỗi |
| Voucher (admin) | 3 | 2 | **6** | A6, A16 | BVA %, BVA thời gian |
| Quản trị sản phẩm/biến thể | 2 | 2 | 4 | A14 | EP/BVA giá, tồn kho; kiểm DB sau xóa |
| Giỏ hàng | 2 | 2 | 4 | A7, A26 | EP/BVA số lượng, đoán lỗi đa tài khoản |
| Dashboard, Chat | 2 | 1 | 2 | A15, A27 | Use case + biên thời gian |
| Giao diện, chính tả | 1 | 1 | 1 | — | Checklist UI |

---

## IV. QUY TRÌNH 8 GIAI ĐOẠN

### GĐ1. Phân tích yêu cầu & kiểm thử tĩnh (Bài 1, Bài 2 – mô hình W)

**Mục tiêu:** tìm lỗi trong đặc tả và mã **trước khi chạy chương trình**, và làm rõ những chỗ đặc tả im lặng để có kết quả mong đợi chính xác.

**Quy trình review 6 bước (Bài 2):**

| Bước | Việc cụ thể | Người |
|---|---|---|
| 1. Planning | Phạm vi review: báo cáo CNPM 2.1, 2.2, 4.2, 4.3 và các file route backend. Tiêu chí vào: mọi người đã chạy được hệ thống trên môi trường QA (GĐ3) | Đăng |
| 2. Kick-off | Chia tài liệu: Nguyên – yêu cầu khách hàng; Quân – yêu cầu admin/shipper + API; Trường – mã WebClient; Phan – mã backend. Thống nhất checklist | Đăng (Moderator) |
| 3. Preparation | **Mỗi người đọc độc lập 2–3 giờ**, ghi nghi vấn vào `02_ReviewLog.xlsx` | Cả nhóm |
| 4. Review meeting | 60 phút, chỉ **ghi nhận và xếp mức**, không tranh luận cách sửa | Đăng điều phối, Nguyên ghi biên bản |
| 5. Rework | Chuyển phát hiện thành (a) câu hỏi PO, (b) giả định ghi vào Test Plan, (c) giả thuyết lỗi cần xác minh bằng test động | Đăng |
| 6. Follow-up | Kiểm tra mọi dòng review log đã có hướng xử lý | Đăng |

**Checklist review đặc tả:** yêu cầu có đo được không? Có mâu thuẫn giữa các mục không? Có mốc/biên cụ thể không? Có trạng thái và điều kiện chuyển không? Có quy định khi dữ liệu sai không? Có nêu vai trò được phép không?

**Checklist review mã:** kiểm tra đầu vào ở server · tin dữ liệu client · kiểm tra quyền sở hữu bản ghi · điều kiện trạng thái trước khi cập nhật · đọc-rồi-ghi không nguyên tử · nhiều lệnh ghi không trong transaction · bỏ qua `error` trả về · mã chết · mã HTTP sai · so sánh thời gian theo UTC.

**Câu hỏi cho PO. Phải có câu trả lời hoặc giả định trước GĐ4:**

| # | Câu hỏi | Giả định tạm |
|---|---|---|
| Q1 | Mật khẩu dài tối thiểu/tối đa? Email phải đúng định dạng? Email có phân biệt hoa/thường? | 6–50 ký tự; email theo RFC cơ bản; **không** phân biệt hoa/thường, tự bỏ khoảng trắng |
| Q2 | Số lượng tối đa mỗi lần đặt? Có kiểm tra/trừ tồn kho khi đặt? | 1 ≤ SL ≤ tồn kho của biến thể; đặt hàng thành công thì trừ tồn |
| Q3 | Phí ship 30.000đ, miễn phí khi tạm tính **sau giảm VIP, trước voucher** ≥ 500.000đ? (Checkout có, đặc tả không ghi; trang Giỏ luôn ghi "Miễn phí") | Như Checkout: < 500.000đ → 30.000đ |
| Q4 | Voucher có giới hạn lượt dùng? Có cộng dồn với VIP? | Không giới hạn; voucher tính trên tạm tính sau VIP |
| Q5 | Voucher hết hạn lúc nào trong ngày hết hạn (múi giờ nào)? | Hết 23:59:59 ngày hết hạn, giờ Việt Nam |
| Q6 | Gia hạn VIP khi còn hạn: cộng dồn hay đặt lại 30 ngày? Nâng VIP có cần thanh toán? | Cộng dồn; phải có bước thanh toán 99.000đ |
| Q7 | Khách được hủy đơn ở trạng thái nào? Admin được chuyển ngược trạng thái? | Khách hủy khi `pending`; Admin chỉ đi theo sơ đồ 4.4 |
| Q8 | Ai được đánh giá? Mấy lần? | Chỉ khách có đơn `completed` chứa sản phẩm; 1 lần/sản phẩm/đơn; rating 1–5 |
| Q9 | Chức năng "Đổi mật khẩu" (2.1a) nằm ở đâu? | Trong Profile; nếu không có là lỗi **thiếu chức năng** |
| Q10 | Biến thể có giá khác giá gốc: giá VIP của biến thể tính thế nào? | Giá biến thể × (vip_price ÷ price) – như server đang làm; UI phải hiển thị khớp |
| Q11 | Shipper, CSKH, Thủ kho có được xem doanh thu ở Dashboard? | Chỉ Admin xem doanh thu; vai khác xem số liệu vận hành |
| Q12 | Ai được đặt hàng, đánh giá, upload ảnh? | Đặt hàng/đánh giá: chỉ `customer`; upload ảnh sản phẩm: `admin`, `thukho` |
| Q13 | Khi Admin khóa tài khoản hoặc đổi vai trò, người đó đang đăng nhập có mất quyền ngay không? | Có, ở request kế tiếp |

**Sản phẩm:** `02_ReviewLog.xlsx` (RV_ID, tài liệu, vị trí, mô tả, loại: mơ hồ/mâu thuẫn/thiếu/lỗi mã, mức độ, người phát hiện, hướng xử lý). **Phụ lục A** là 30 dòng khởi đầu, đã có file và dòng mã cụ thể.
**DoD:** ≥ 15 dòng review log do **chính nhóm** ghi (có thể bắt đầu từ Phụ lục A nhưng phải tự xác minh); Q1–Q13 có câu trả lời hoặc giả định ghi vào Test Plan; có biên bản họp review.

---

### GĐ2. Lập Test Plan (Bài 2 – IEEE 829)

Viết `01_TestPlan.docx` theo **8 mục** đã học. Test Plan là **tài liệu sống**: đổi phạm vi thì tăng phiên bản (v1.0, v1.1…) và ghi lịch sử thay đổi.

| Mục | Nội dung cho OmniMart |
|---|---|
| 1. Test plan identifier | `TP-OMNI-1.0`, ngày, người lập, người duyệt |
| 2. Introduction – Scope | III.1–III.3 |
| 3. Test items – Features | Bảng REQ (III.2) + ngoài phạm vi có lý do |
| 4. Approach | Mô hình W; level × type (I.1); kỹ thuật theo module (GĐ4.1); tiêu chí bao phủ |
| 5. Pass/Fail – Entry/Exit – Suspension | Bên dưới |
| 6. Deliverables | Mục VI |
| 7. Environment – Staffing | GĐ3 + mục II |
| 8. Schedule – Risks | Mục V + rủi ro sản phẩm (III.5) + rủi ro dự án |

**Mục tiêu kiểm thử (đo được):**
- 100% REQ ở III.2 có ≥ 1 TC.
- 100% TC ưu tiên High chạy ≥ 2 vòng (build-1.0 và build-1.1).
- 100% luật bảng quyết định Voucher/Checkout, 100% chuyển hợp lệ của sơ đồ trạng thái đơn hàng, 100% ô ma trận RBAC có test.
- Handler `POST /vouchers/apply` đạt 100% nhánh (đã chứng minh làm được: 18/18, mục 5.4).

**Tiêu chí đầu vào:** (1) đặc tả đã review, Q1–Q13 có câu trả lời/giả định; (2) môi trường QA dựng xong, checklist GĐ3 đạt 100%; (3) smoke 8/8 Pass; (4) TC đã review chéo.

**Tiêu chí đầu ra:**

| Tiêu chí | Ngưỡng |
|---|---|
| Bao phủ yêu cầu | 100% REQ có TC |
| Bao phủ thực thi TC High | 100% |
| Bao phủ thực thi TC Medium | ≥ 90% |
| Pass rate (trên **tổng** TC kế hoạch) | ≥ 90% |
| Lỗi Critical còn mở | 0 |
| Lỗi Major còn mở | Mỗi lỗi phải có quyết định DEFERRED/WON'T FIX kèm lý do |
| Lỗi đã sửa | 100% qua retest + hồi quy module liên quan |
| Bao phủ nhánh hàm tiêu biểu | 100% |
| TSR | Đã duyệt |

> SUT còn nhiều lỗi thật (Phụ lục A), nên **không bắt buộc phải "đạt" exit criteria**. TSR chỉ cần đối chiếu trung thực và đưa khuyến nghị GO / HOLD / GO có điều kiện có căn cứ (Bài 6). Dự kiến khuyến nghị là **HOLD** vì lỗi Critical về tiền và IDOR. Đây là điểm cộng nếu lập luận chặt.

**Tiêu chí tạm dừng / tiếp tục:** tạm dừng nếu smoke fail hoặc ≥ 30% TC của một module bị Blocked; tiếp tục khi build mới qua smoke.

**Rủi ro dự án:**

| Rủi ro | Phương án |
|---|---|
| CSDL QA bị sửa ngoài ý muốn giữa chừng | Chạy `seed_qa.sql` (vừa nạp vừa reset) trước mỗi vòng; dữ liệu tester tạo phải có tiền tố `TEST_` |
| Giao diện đổi làm hỏng script | Chỉ tự động hóa luồng ổn định; locator tập trung trong Page Object |
| Thành viên trễ hạn | Daily report, burndown; Test Lead điều chỉnh phân công |
| Không có Dev thật để sửa lỗi | Trường/Phan đóng vai Dev trên nhánh `fix/` |
| Lộ khóa Supabase | `.env` không commit (đã có trong `.gitignore`); collection Postman không chứa secret |

**Ma trận kiểm thử (test matrix):**

| Hạng mục | Chrome | Firefox | Edge | Ưu tiên | Ghi chú |
|---|---|---|---|---|---|
| Luồng mua hàng E2E | X | X | X | High | Tương thích trình duyệt (TC_NFR_02) |
| Checkout & voucher | X | X | — | High | Edge dùng chung nhân Chromium |
| WebAdmin (đơn hàng, shipper) | X | X | — | High | |
| UI checklist | X | — | — | Low | Rủi ro thấp |
| API | Newman (không phụ thuộc trình duyệt) | | | High | |

**Chọn công cụ có căn cứ (Bài 2 – chấm điểm có trọng số):**

| Tiêu chí (trọng số) | Selenium + Python | Playwright + Python | Cypress (JS) |
|---|---|---|---|
| Phù hợp yêu cầu (30%) | 9 | 9 | 8 |
| Tương thích công nghệ (20%) | 9 | 9 | 8 |
| Năng lực đội (20%) | 9 (đã học trên lớp) | 6 | 5 |
| Chi phí sở hữu (20%) | 10 | 10 | 10 |
| Hỗ trợ & cộng đồng (10%) | 9 | 8 | 8 |
| **Điểm có trọng số** | **9,2** | 8,5 | 7,8 |

**DoD:** Test Plan v1.0 được cả nhóm đọc và Đăng duyệt; lưu trên Git.

---

### GĐ3. Dựng môi trường & dữ liệu kiểm thử (Bài 4 – Vấn đề 1)

#### 3.1 Năm thành phần môi trường

| Thành phần | Cấu hình QA |
|---|---|
| Phần cứng | Laptop thành viên (Windows 11), RAM ≥ 8GB |
| Phần mềm | Node.js 18+, Python 3.10+, Chrome/Firefox/Edge mới nhất (Selenium Manager tự tải driver) |
| Mạng | localhost; Supabase cloud (cần Internet) |
| Công cụ | Jira Cloud Free, Excel, Git, Postman/Newman, pytest, Jest |
| Dữ liệu test | Supabase project riêng cho QA + `seed_qa.sql` |

#### 3.2 Dựng môi trường (≤ 30 phút, đã có sẵn file)

Repo **đã có** schema và dữ liệu, không cần dựng lại từ báo cáo:

| File | Vai trò |
|---|---|
| `MobileApp/backend/supabase/migrations/20261215000000_init_schema.sql` | 17 bảng, ràng buộc, trigger, RLS, bucket ảnh |
| `MobileApp/backend/supabase/seed.sql` | Dữ liệu demo: 6 tài khoản, 16 danh mục, 21 sản phẩm, 30 biến thể, 3 voucher |
| `MobileApp/backend/supabase/seed_qa.sql` | **Bộ dữ liệu QA + reset** (mục 3.3). Chạy lại bao nhiêu lần cũng được |
| `MobileApp/backend/.env.example` | Mẫu `SUPABASE_URL`, `SUPABASE_KEY` (service_role), `JWT_SECRET`, `PORT` |

Các bước:
1. Tạo Supabase project QA (nếu dùng chung project hiện tại thì phải thống nhất: **không ai demo trên đó trong thời gian test**).
2. SQL Editor: chạy lần lượt `init_schema.sql` → `seed.sql` → `seed_qa.sql`. Truy vấn cuối của `seed_qa.sql` in bảng kiểm tra: cột `so_luong` phải bằng cột `mong_doi`.
3. Tạo `MobileApp/backend/.env` từ `.env.example`. Không commit, không dán vào chat/AI.
4. Chạy, **mỗi lệnh trong một cửa sổ terminal riêng** (`--strictPort` báo lỗi ngay nếu cổng đã bị chiếm, thay vì lặng lẽ nhảy sang cổng khác):
   ```powershell
   cd OmniMart_BTL-main\MobileApp\backend; npm install; npm run dev
   ```
   ```powershell
   cd OmniMart_BTL-main\WebAdmin; npm install; npm run dev -- --port 5173 --strictPort
   ```
   ```powershell
   cd OmniMart_BTL-main\WebClient; npm install; npm run dev -- --port 5174 --strictPort
   ```
5. **Đóng băng build:** commit toàn bộ thay đổi đang dở trong repo rồi gắn tag. Mọi execution record và bug phải ghi build:
   ```powershell
   git tag build-1.0
   ```
   Sau mỗi đợt sửa lỗi: `build-1.1`, `build-1.2`…

#### 3.3 Bộ dữ liệu chuẩn (`seed_qa.sql`, đã chạy thử 2 lần liên tiếp)

`seed_qa.sql` vừa **nạp** vừa **reset**. Mỗi lần chạy, nó xóa dữ liệu giao dịch (đơn, giỏ, đánh giá, chat, yêu cầu reset mật khẩu…) và xóa mọi dữ liệu có tiền tố `TEST_`. Sau đó nó khôi phục vai trò, trạng thái khóa, VIP và mật khẩu của tài khoản QA, khôi phục voucher và tồn kho. Ghi bảng dưới vào sheet `Data` của template.

**Tài khoản (mật khẩu đều là `123456`):**

| Email | Vai trò | Đặc điểm dùng cho test |
|---|---|---|
| `dang@gmail.com` | admin | |
| `cskh@gmail.com` | cskh | |
| `shipper@gmail.com`, `shipper2@gmail.com` | shipper | 2 shipper tranh nhận cùng 1 đơn |
| `thukho@gmail.com` | thukho | |
| `customer@gmail.com` | customer thường | 2 địa chỉ (1 mặc định), sở hữu đơn #1–#4 |
| `vip@gmail.com` | customer VIP còn hạn | sở hữu đơn #5 (dùng test IDOR) |
| `vipexpired@gmail.com` | customer VIP **đã hết hạn** | membership_type vẫn là `vip` |
| `locked@gmail.com` | customer **bị khóa** | |
| `noaddress@gmail.com` | customer **0 địa chỉ** | |

**Sản phẩm QA (giá chọn để chạm biên):**

| Sản phẩm | Giá | Giá VIP | Biến thể | Dùng cho |
|---|---|---|---|---|
| `[QA] Biên ship 499.999` / `500.000` / `500.001` | 499.999 / 500.000 / 500.001 | 450.000 | M-Đen, tồn 100 | BVA miễn ship – khách thường |
| `[QA] Biên VIP 499.999` / `500.000` / `500.001` | 600.000 | 499.999 / 500.000 / 500.001 | M-Trắng, tồn 100 | BVA miễn ship – khách VIP; VIP hết hạn |
| `[QA] Tồn kho & biến thể` | 300.000 | 270.000 | S tồn **0** · M tồn **1** · L tồn **100** · XL **giá 350.000** | EP/BVA tồn kho; giá VIP biến thể (Q10) |
| `[QA] Không có giá VIP` | 200.000 | *null* | M-Xám | Lớp "không có vip_price" |

Ngoài ra có danh mục rỗng `[QA] Danh mục rỗng` (con của "Phụ kiện").

**Voucher QA:**

| Mã | % | Trần | Đơn tối thiểu | Hạn | Dùng cho |
|---|---|---|---|---|---|
| `VALID10` | 10 | — | — | +1 năm | Luật "không min, không trần" |
| `MIN300` | 10 | — | 300.000 | +1 năm | BVA đơn tối thiểu |
| `CAP50` | 20 | 50.000 | — | +1 năm | BVA trần giảm |
| `EXPIRED` | 10 | — | — | hôm qua | Luật hết hạn |
| `TODAY` | 10 | — | — | **23:59:59 hôm nay (giờ VN)** | Biên thời gian (Q5) |
| `PCT100` | 100 | — | — | +1 năm | Biên trên %, tổng 0đ |

**Đơn hàng mẫu (id cố định sau reset):** #1 `pending` · #2 `shipped` (shipper@) · #3 `completed` (shipper@) · #4 `cancelled` (của customer@) · #5 `pending` (của vip@). Mỗi đơn có 1 dòng hàng (biến thể L), có bản ghi `payments` tương ứng.

#### 3.4 Checklist môi trường (đánh dấu trước mỗi vòng)
- [ ] Đang ở đúng tag build (`git describe --tags`)
- [ ] Đã chạy `seed_qa.sql`, bảng kiểm tra cuối khớp 100%
- [ ] Backend `:3000` trỏ đúng Supabase QA; WebAdmin `:5173`; WebClient `:5174`
- [ ] Đăng nhập được 5 vai trò
- [ ] Smoke 8/8 Pass

#### 3.5 Smoke test (15–30 phút, chạy đầu mỗi build, tự động hóa ở `test_smoke.py`)

| ID | Luồng | Mong đợi |
|---|---|---|
| SMK_01 | Mở trang chủ WebClient | Có danh sách sản phẩm |
| SMK_02 | `customer@gmail.com` đăng nhập | Vào được, thấy tên người dùng |
| SMK_03 | Chi tiết `[QA] Tồn kho & biến thể`, chọn L-Đỏ, thêm giỏ | Giỏ có 1 sản phẩm |
| SMK_04 | Checkout COD với địa chỉ mặc định | Báo đặt thành công; đơn mới `pending` trong "Đơn hàng" |
| SMK_05 | `dang@gmail.com` đăng nhập WebAdmin | Thấy Dashboard |
| SMK_06 | Admin mở trang Đơn hàng | Thấy đơn vừa đặt |
| SMK_07 | `shipper@` nhận đơn đó rồi xác nhận giao | `shipped` → `completed` |
| SMK_08 | `GET /products` | HTTP 200, mảng không rỗng |

**DoD GĐ3:** checklist 100%, smoke 8/8, tài liệu `03_MoiTruong.md` mô tả cách dựng lại từ đầu trong ≤ 30 phút (đã có sẵn ở trên).

---

### GĐ4. Thiết kế test case (Bài 3, Bài 4 – Vấn đề 2, 4)

#### 4.1 Chọn kỹ thuật theo 5 câu hỏi dẫn đường (Bài 3)

| Module | Có miền/ngưỡng? → EP+BVA | Tổ hợp điều kiện? → Bảng QĐ | Phụ thuộc lịch sử? → Chuyển TT | Có mã, cần đo? → Hộp trắng | Đặc tả sơ sài? → Kinh nghiệm |
|---|---|---|---|---|---|
| AUTH | Email, mật khẩu, tên | Trạng thái TK × đúng/sai mật khẩu | Hoạt động ↔ Khóa | | Hoa/thường, khoảng trắng |
| PROD | Từ khóa tìm kiếm | VIP × có/không vip_price | | | `%`, `,`, ký tự đặc biệt, chuỗi rất dài |
| CART | Số lượng (1…tồn kho) | | | | 2 tài khoản cùng trình duyệt |
| CHK | Mốc miễn ship 500.000 | **VIP × voucher × miễn ship** | VIP: chưa có → còn hạn → hết hạn | Tính giá ở `checkout.js` | Sửa request, bấm Đặt 2 lần |
| VOU | %, min_order, max_discount, hạn | **Điều kiện áp voucher** | | **`/vouchers/apply`** | Mã thường/hoa, khoảng trắng, kiểu sai |
| ORD/SHP | | Vai trò × hành động | **Vòng đời đơn hàng** | | 2 shipper, 2 tab |
| ADM | Giá, tồn kho, % voucher | | TK khóa/mở | | Xóa SP đang trong giỏ/đơn |
| SEC | | **Ma trận RBAC** | | | IDOR, token giả/hết hạn, XSS |

#### 4.2 EP + BVA

**Quy tắc:** gộp các lớp hợp lệ vào 1 test được; **mỗi lớp không hợp lệ 1 test riêng** để tránh che lấp lỗi. Vùng tiền dùng BVA 3 giá trị. Mỗi bảng ghi rõ **cấp kiểm thử** (UI hay API), vì có biên chỉ tồn tại ở client, có biên chỉ tồn tại ở server.

**(a) Số lượng mua** (Q2: 1 ≤ SL ≤ tồn kho). Cấp **API** (`POST /checkout` với `items`, `POST /cart`). Trên WebClient số lượng chỉ tăng/giảm bằng nút, nên UI chỉ kiểm biên 1 → 0 (xóa khỏi giỏ).

| Lớp | Miền | Đại diện | Biên (biến thể M, tồn = 1) |
|---|---|---|---|
| EP1 không hợp lệ | SL < 1 | −1 | 0 · 1 · 2 |
| EP2 hợp lệ | 1 ≤ SL ≤ tồn | 1 | |
| EP3 không hợp lệ | SL > tồn | 5 | (biến thể L tồn 100: 99 · 100 · 101) |
| EP4 sai kiểu | "abc", 1.5, null | "abc" | |
| EP5 hết hàng | biến thể S, tồn 0 | 1 | |

**(b) Đơn tối thiểu `MIN300`.** Cấp API (`/vouchers/apply`, truyền `subtotal` trực tiếp): 299.999 · 300.000 · 300.001.

**(c) Trần giảm `CAP50`** (20%, trần 50.000; biên đầu ra tại tạm tính 250.000). Cấp API: 249.995 → giảm 49.999 · 250.000 → 50.000 · 250.005 → 50.000.

**(d) Miễn phí vận chuyển** (Q3). Cấp **UI bắt buộc**, vì phí ship chỉ tính ở client (`Checkout.jsx:85`) và server tin con số client gửi. Dùng 3 sản phẩm `[QA] Biên ship …` (khách thường) và 3 sản phẩm `[QA] Biên VIP …` (khách VIP): 499.999 → ship 30.000 · 500.000 → 0 · 500.001 → 0.

**(e) % giảm khi Admin tạo voucher** (1–100). Cấp **UI và API riêng**. API gọi thẳng `POST /admin/vouchers` vì route này không có validation (A6): 0 · 1 · 2 · 99 · 100 · 101, cộng "abc" và trống. Mong đợi: 400 kèm thông báo. Dự đoán thực tế: 500 "Server error", do CSDL chặn bằng CHECK chứ backend không chặn.

**(f) Hạn voucher** (Q5: hết 23:59:59 ngày hết hạn, giờ VN). Form Admin chỉ có ô ngày (`type="date"`, `Vouchers.jsx:210`), nên chuỗi `2026-12-20` được lưu là `2026-12-20 00:00 UTC` = **07:00 sáng giờ VN**. BVA theo giờ VN trong ngày hết hạn: **06:59 · 07:00 · 07:01** và **23:59 · 00:00 ngày kế tiếp**. Cách test không cần chờ: tạo voucher `TEST_DATE` hết hạn **hôm nay** qua UI lúc sau 07:00 → áp mã. Mong đợi: hợp lệ. Dự đoán: "Voucher đã hết hạn" (A16). Đối chứng bằng voucher `TODAY` (seed đặt đúng 23:59:59 VN): phải áp được.

**(g) Đăng ký:** email (hợp lệ · thiếu `@` · đã tồn tại · đã tồn tại nhưng khác hoa/thường `Customer@gmail.com` · có khoảng trắng đầu/cuối · trống); mật khẩu theo Q1: 5 · 6 · 7 · 49 · 50 · 51 ký tự; xác nhận mật khẩu khớp/không khớp.

**(h) Tìm kiếm user ở Admin** (EP theo ký tự đặc biệt của bộ lọc PostgREST): `nguyen` · `%` · `,` · `a,role.eq.admin` · `)` · chuỗi 500 ký tự. Mong đợi: không lỗi, chỉ trả user khớp.

#### 4.3 Bảng quyết định

**(a) Áp voucher (`POST /vouchers/apply`).** Điều kiện tách nguyên tử để không chồng lấn (bản v1 gộp C4/C5 nên hai cột trùng nghĩa):

| Điều kiện / Luật | L1 | L2 | L3 | L4 | L5 | L6 | L7 |
|---|---|---|---|---|---|---|---|
| C1 Mã tồn tại | F | T | T | T | T | T | T |
| C2 Còn hạn | — | F | T | T | T | T | T |
| C3 Có min_order | — | — | T | T | F | F | F |
| C4 Tạm tính ≥ min_order | — | — | F | T | — | — | — |
| C5 Có max_discount | — | — | — | F | T | T | F |
| C6 Giảm theo % > max | — | — | — | — | T | F | — |
| **Hành động** | 404 "Voucher không tồn tại" | 400 "Voucher đã hết hạn" | 400 "Đơn hàng cần tối thiểu …" | ⌊T×%⌋ | = max | ⌊T×%⌋ | ⌊T×%⌋ |
| **Dữ liệu** | `KHONGCO`, 500.000 | `EXPIRED`, 100.000 | `MIN300`, 299.999 | `MIN300`, 300.000 → 30.000 | `CAP50`, 1.000.000 → 50.000 | `CAP50`, 200.000 → 40.000 | `VALID10`, 200.000 → 20.000 |

Mẹo Bài 3: ở ô "—", chọn giá trị "khó" để kiểm tra thứ tự ưu tiên lỗi. Ví dụ thêm L2' = mã hết hạn **và** tạm tính dưới min: phải báo "hết hạn" chứ không báo "tối thiểu".

**(b) Tổng tiền khi đặt hàng.** C1 VIP còn hạn · C2 áp `VALID10` · C3 tạm tính sau VIP ≥ 500.000 → 2³ = 8 luật. Công thức mong đợi: `Tổng = Σ(giá sau VIP × SL) + (C3 ? 0 : 30.000) − ⌊tạm tính sau VIP × 10%⌋`. Mỗi luật kiểm **2 nơi**: số trên UI và `orders.total_price` trong DB (Phụ lục D).

| Luật | Tài khoản | Sản phẩm (SL 1) | C1 | C2 | C3 | Tạm tính | Ship | Giảm | **Tổng** |
|---|---|---|---|---|---|---|---|---|---|
| R1 | customer@ | Biên ship 500.000 | F | F | T | 500.000 | 0 | 0 | **500.000** |
| R2 | customer@ | Biên ship 499.999 | F | F | F | 499.999 | 30.000 | 0 | **529.999** |
| R3 | customer@ | Biên ship 500.000 | F | T | T | 500.000 | 0 | 50.000 | **450.000** |
| R4 | customer@ | Biên ship 499.999 | F | T | F | 499.999 | 30.000 | 49.999 | **480.000** |
| R5 | vip@ | Biên VIP 500.000 | T | F | T | 500.000 | 0 | 0 | **500.000** |
| R6 | vip@ | Biên VIP 499.999 | T | F | F | 499.999 | 30.000 | 0 | **529.999** |
| R7 | vip@ | Biên VIP 500.000 | T | T | T | 500.000 | 0 | 50.000 | **450.000** |
| R8 | vip@ | Biên VIP 499.999 | T | T | F | 499.999 | 30.000 | 49.999 | **480.000** |
| R9 (đoán lỗi) | vipexpired@ | Biên VIP 500.000 | F* | F | T | 600.000 | 0 | 0 | **600.000** |

*R9: `membership_type = vip` nhưng đã hết hạn. Dự đoán: UI hiển thị 500.000 (vì UI chỉ xét `membership_type`), còn DB lưu 600.000 (server xét cả hạn). Như vậy UI ≠ DB (A8).

**(c) Ma trận phân quyền (RBAC).** Cột "Mong đợi" lấy từ đặc tả/Q12; cột "Code" là quyền đang cài trong `authMiddleware([...])`. Ô lệch nhau (**in đậm**) là giả thuyết lỗi phân quyền. Mỗi ô là 1 dòng trong file dữ liệu `rbac.csv` để Newman chạy data-driven (`newman run … -d rbac.csv`). Mong đợi: guest → 401, vai không được phép → 403.

| Endpoint | Mong đợi (đặc tả/Q) | Code hiện tại | Lệch |
|---|---|---|---|
| `POST /checkout`, `POST /reviews` | customer | mọi vai đã đăng nhập | **Q12** |
| `GET /admin/dashboard` | admin (Q11) | admin, cskh, thukho, shipper, seller | **shipper/cskh/thukho xem doanh thu** |
| `GET /admin/orders`, `PUT /admin/orders/:id/status` | admin, cskh, thukho | admin, cskh, thukho | |
| `/shipper/*` | shipper (+admin) | shipper, admin | |
| `/admin/users*`, `/admin/password-requests*`, `/admin/vouchers*` | admin | admin | |
| `POST/PUT /admin/products`, biến thể | admin, thukho | admin, thukho, **seller** | **seller** |
| `DELETE /admin/products/:id`, `POST /admin/categories` | admin, thukho | admin, thukho | |
| `GET /chat/support/sessions` | admin, cskh | admin, cskh | |
| `GET /chat/support/messages/:userId` | chủ hội thoại, admin, cskh | như mong đợi | (test IDOR) |
| `POST /upload` | admin, thukho (Q12) | mọi vai đã đăng nhập | **customer upload được vào bucket sản phẩm** |
| `POST /init-storage` | admin | **không cần đăng nhập** | **A24** |

Áp thêm **đổi trạng thái tài khoản giữa phiên** (Q13): lấy token của `customer@`, Admin khóa tài khoản đó, rồi gọi lại API bằng token cũ. Mong đợi: 401/403. Dự đoán: vẫn 200 suốt 7 ngày, vì middleware không đọc lại `is_active`/`role` từ DB (A22).

#### 4.4 Chuyển trạng thái – vòng đời đơn hàng

Trạng thái: `pending`, `shipped`, `completed`, `cancelled` (`paid` có trong CHECK của DB nhưng không sự kiện nào tạo ra → ghi review log).

Sự kiện trong phạm vi WebClient/WebAdmin: **E1** Admin/CSKH/Thủ kho "Xác nhận & giao" · **E2** Shipper nhận đơn · **E3** Shipper giao xong · **E3'** Admin bấm "Giao hàng thành công" · **E4** Khách hủy · **E5** Admin hủy · **E6** Admin đặt về `pending` (chỉ qua API).

```
                 E1 / E2                         E3 / E3'
   [pending] ─────────────────▶ [shipped] ─────────────────────▶ [completed]
       │                            │
       │ E4 / E5                    │ E5
       ▼                            ▼
   [cancelled] ◀────────────────────┘
```

**Bảng trạng thái.** ✔ hợp lệ · ✗ phải bị từ chối. Dòng "Dự đoán code" là kết quả đọc mã, phải xác minh bằng test:

| Từ \ Sự kiện | E1 | E2 | E3 | E3' | E4 | E5 | E6 | E7 |
|---|---|---|---|---|---|---|---|---|
| **pending** mong đợi | ✔ shipped | ✔ shipped | ✗ | ✗ | ✔ cancelled | ✔ cancelled | ✗ |
| pending – dự đoán code | ✔ | ✔ | 403 với shipper; **admin gọi được → completed** | **✔ completed** | ✔ | ✔ | 200 (không đổi) |
| **shipped** mong đợi | ✗ | ✗ | ✔ completed | ✔ completed | ✗ | ✔ cancelled | ✗ |
| shipped – dự đoán code | 200 (giữ nguyên) | 400 ✔ | ✔ | ✔ | 400 ✔ | ✔ | **✔ → pending** |
| **completed** mong đợi | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| completed – dự đoán code | **✔ → shipped** | 400 ✔ | 200 (giữ) | 200 (giữ) | 400 ✔ | **✔ → cancelled** | **✔ → pending** |
| **cancelled** mong đợi | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| cancelled – dự đoán code | **✔ → shipped** | **✔ → shipped (A4)** | **✔ → completed** nếu đã có shipper | **✔** | 400 ✔ | 200 | **✔ → pending** |

- **Bao phủ 0-switch (mọi chuyển hợp lệ):** ST1 pending –E2→ shipped –E3→ completed · ST2 pending –E4→ cancelled · ST3 pending –E1→ shipped –E5→ cancelled · ST4 pending –E5→ cancelled · ST5 pending –E1→ shipped –E3'→ completed.
- **Chuyển không hợp lệ ưu tiên** (dùng đơn mẫu #1–#4, không phải tự tạo): E2 trên đơn #4 `cancelled`; E6 trên đơn #3 `completed`; E4 trên đơn #2 `shipped`; E3 trên đơn #1 bằng token admin; 2 shipper gọi E2 **đồng thời** trên cùng 1 đơn (Newman/`Promise.all`; đọc-rồi-ghi không nguyên tử, A4). Kiểm cả **UI** (nút có ẩn không) và **API** (server có chặn không). Ở UI, nút đúng là ẩn, nhưng server không chặn. Đây là ví dụ đẹp cho "kiểm thử hộp xám tìm được lỗi mà hộp đen qua UI bỏ sót".
- Áp tương tự cho **VIP** (chưa VIP → còn hạn → hết hạn → gia hạn; Q6) và **tài khoản** (hoạt động ↔ khóa; Q13).

#### 4.5 Use case (acceptance – Đăng phụ trách)

| UC | Luồng chính | Luồng thay thế / ngoại lệ |
|---|---|---|
| UC01 Mua hàng trọn vẹn | Tìm → chi tiết → chọn size/màu → giỏ → voucher → COD → shipper nhận → giao xong → khách đánh giá | Voucher hết hạn; khách chưa có địa chỉ (`noaddress@`); biến thể hết hàng (S, tồn 0) |
| UC02 Quên mật khẩu | Khách gửi yêu cầu → Admin xử lý → khách đăng nhập bằng mật khẩu mới | Email không tồn tại; Admin xử lý cùng yêu cầu 2 lần |
| UC03 Hỗ trợ CSKH | Khách chat → CSKH thấy phiên chưa đọc → trả lời → khách nhận | Tin nhắn trống; chứa `<script>` |
| UC04 Quản lý hàng hóa | Thủ kho tạo `TEST_SP` → thêm 3 biến thể → khách thấy → xóa biến thể | Xóa sản phẩm đang có trong đơn (A14) |
| UC05 Nâng cấp VIP | Khách nâng VIP → giá VIP hiển thị → đặt hàng → DB lưu giá VIP | VIP hết hạn nhưng UI còn hiện giá VIP (R9) |

#### 4.6 Kỹ thuật dựa trên kinh nghiệm

- **Đoán lỗi / fault attack** (danh sách có căn cứ ở Phụ lục A): sửa request `/checkout` (`discount_amount` lớn/âm, `shipping_fee` âm, `quantity` âm, `items[].price` với `variant_id` không tồn tại, `address_id` của người khác); bấm "Đặt hàng" 2 lần liên tiếp; 2 tab hủy/nhận cùng đơn; `GET /orders/5` bằng token `customer@`; token giả hoặc ký bằng secret khác; nhập `<script>alert(1)</script>` vào đánh giá, chat, tên; đăng xuất rồi đăng nhập tài khoản khác trên cùng trình duyệt và xem giỏ.
- **Kiểm thử thăm dò:** 3 phiên × 60 phút, mỗi phiên có charter (Phụ lục B4): (1) Checkout & tiền; (2) WebAdmin đơn hàng + Shipper Portal; (3) Bảo mật & phân quyền. Ghi lại mọi test sinh ra trong phiên và lỗi tìm được.
- **Checklist:** `CommonTC.xls` (textbox, combo, grid, phân trang, CRUD) và `TC_UXUI.xlsx` (Common UIUX, Screen Element).

#### 4.7 Phi chức năng (TC_NFR) – ngưỡng lấy từ mục 2.2 báo cáo CNPM

Nếu mục 2.2 không nêu số, nhóm ghi giả định vào Test Plan.

| TC | Cách đo | Ngưỡng (giả định) |
|---|---|---|
| TC_NFR_01 Thời gian phản hồi | `npx autocannon -c 20 -d 30 http://localhost:3000/products` và `/home` | p97.5 ≤ 1.000 ms, 0 lỗi |
| TC_NFR_02 Tương thích | Chạy `pytest -m smoke --browser=firefox` và `--browser=edge` | 8/8 Pass trên mỗi trình duyệt |
| TC_NFR_03 Khả dụng | Checklist UI + 1 phiên cho người ngoài nhóm thử UC01, đo thời gian và số lần bối rối | Hoàn thành UC01 ≤ 5 phút |
| TC_NFR_04 Bảo mật dữ liệu | Đọc bảng `password_reset_requests` sau khi Admin xử lý | Không lưu mật khẩu dạng rõ (dự đoán: lưu `new_password_plain`, A18) |

#### 4.8 Viết test case theo template giảng viên

Dùng **`Template_TestCase.xlsx`**: sheet `Summary`, mỗi chức năng 1 sheet `TC_Fxxx`, sheet `Data`. Bổ sung cột để đủ **8 trường (Bài 4)** và truy vết được:

| Cột template | Trường Bài 4 | Quy ước |
|---|---|---|
| Testcase ID | ID | `TC_<MODULE>_<NNN>`, ví dụ `TC_VOU_007` |
| Test Summary | Tiêu đề | Kiểm cái gì + điều kiện: "Áp MIN300 với tạm tính 299.999đ" |
| *(thêm)* **Req ID** | Yêu cầu liên quan | `REQ_VOU_02` |
| *(thêm)* **Technique** | — | `EP` / `BVA` / `DT-L3` / `ST-ST4` / `UC01` / `EG` / `RBAC` |
| *(thêm)* **Level / Type** | — | `System / Functional`, `Integration / Security`… |
| Description | — | Lớp/luật/chuyển đang kiểm |
| Priority | Độ ưu tiên | High / Medium / Low (theo III.5) |
| Pre-condition | Tiền điều kiện | Tài khoản, trạng thái dữ liệu (đơn #, voucher), build |
| Test Data | Dữ liệu | Giá trị **cụ thể** lấy từ sheet Data |
| Step | Các bước | Đánh số, ai cũng chạy lại được |
| Expected Result | Kết quả mong đợi | Kiểm chứng được, có căn cứ REQ/Q# |
| Test Result Round 1/2/3, Tester, Bug ID, Date, Note | **Execution record** | R1 = build-1.0; R2 = build-1.1 (retest + hồi quy); R3 = hồi quy cuối |

**5 lỗi thường gặp cần tránh (Bài 4):** mơ hồ ("số lượng lớn" → "SL = 101"); kết quả không kiểm chứng được ("chạy đúng" → "hiển thị tổng 480.000đ"); một TC nhiều mục tiêu; trùng lặp; **ghi kết quả thực tế vào phần mô tả TC**. Riêng với các dự đoán ở Phụ lục A: **không** viết dự đoán vào Expected. Expected luôn theo đặc tả/giả định.

**Dùng AI có kiểm soát (Bài 4 – Vấn đề 4):** prompt 4 phần (Vai trò · Ngữ cảnh: dán REQ + Q# · Yêu cầu: áp EP/BVA… · Định dạng: đúng cột template). Không dán `.env`, khóa, dữ liệu thật. Mọi TC do AI sinh phải qua 5 tiêu chí rà soát (đúng đặc tả, rõ ràng, không trùng, đủ biên/ngoại lệ, đúng mẫu) và ghi Note: `Nguồn: AI – đã rà soát bởi <tên>`. **Kế hoạch v2 này cũng được soạn với trợ giúp của AI.** Ghi điều đó trung thực trong báo cáo và nêu phần nhóm đã tự xác minh (chạy lại `seed_qa.sql`, unit test, tái hiện lỗi).

**Review chéo:** Nguyên review TC của Quân và ngược lại; Trường/Phan review khả năng tự động hóa; Đăng duyệt bao phủ.

**Quy mô (tổng ≈ 200 TC, chưa tính các ô RBAC chạy data-driven):**

| Module | Số TC | Module | Số TC |
|---|---|---|---|
| AUTH | 18 | ORD | 18 |
| PROD | 14 | SHP | 12 |
| CART | 10 | ADM | 22 (gồm sửa/xóa voucher) |
| CHK + VIP | 24 | CHAT | 8 |
| VOU | 26 | SEC | 16 (+ ~60 dòng `rbac.csv`) |
| UI | 18 | DB | 10 |
| NFR | 4 | **Tổng** | **200** |

**Lập luận "đủ mà không dư" (Bài 3):** cuối GĐ4, mỗi module viết 3–5 dòng: lớp/biên nào đã phủ, luật nào của bảng quyết định, chuyển nào của sơ đồ trạng thái. Như vậy mỗi TC có lý do tồn tại và không TC nào trùng mục tiêu. Ví dụ VOU: "L1–L7 + L2' = 8 TC; BVA đơn tối thiểu chỉ thêm 1 TC (300.001), vì 299.999 trùng mục tiêu L3 và 300.000 trùng L4; BVA trần 3; BVA hạn 5; BVA % qua API 6 giá trị + 2 sai kiểu = 8; danh sách voucher còn hạn 1 → 8 + 1 + 3 + 5 + 8 + 1 = 26".

**Sản phẩm:** `04_MasterTestSuite.xlsx`, `05_PhanTichKyThuat.docx` (bảng EP/BVA, bảng QĐ, sơ đồ + bảng trạng thái, ma trận RBAC, use case, charter).
**DoD:** bao phủ REQ 100% (sheet Truy vết: REQ × TC); mọi TC đã review chéo; Đăng duyệt.

---

### GĐ5. Tự động hóa (Bài 4 – Vấn đề 5, Bài 3 – hộp trắng)

#### 5.1 Chọn TC để tự động hóa

Tự động hóa khi TC: chạy lặp nhiều lần (smoke, hồi quy), giao diện ổn định, kết quả xác định, nhiều tổ hợp dữ liệu (EP/BVA, bảng QĐ, RBAC). **Không** tự động hóa: thăm dò, đánh giá khả dụng, chức năng chỉ chạy 1 lần. Ghi cột Note: `AUTO-UI` / `AUTO-API` / `MANUAL`.
Mục tiêu: ~40 TC qua UI (Selenium), ~50 TC + ma trận RBAC qua API (Newman), 1 hàm hộp trắng (Jest).

#### 5.2 Selenium Python – Page Object Model (Trường dựng khung, Phan viết phần Admin)

```
autotest/
├── config/settings.py   # BASE_URL client :5174 / admin :5173, trình duyệt, timeout – đọc từ biến môi trường
├── data/                # *.json/*.csv dữ liệu EP/BVA cho parametrize (khớp sheet Data)
├── pages/
│   ├── base_page.py     # wait, click, type, screenshot – chỉ dùng explicit wait
│   ├── client/          # login, home, product, cart, checkout, orders
│   └── admin/           # admin_login, orders, shipper, vouchers, users
├── tests/
│   ├── test_smoke.py
│   ├── client/test_auth.py, test_cart.py, test_checkout.py
│   └── admin/test_orders.py, test_shipper.py, test_vouchers.py
├── conftest.py          # fixture driver theo --browser; chụp màn hình khi fail
├── pytest.ini           # markers: smoke, regression, high, medium
└── reports/             # pytest-html, ảnh lỗi
```

**Quy ước:**
- Tên hàm = mã TC: `def test_TC_CHK_004_R4_khach_thuong_voucher_duoi_bien(...)` → truy vết 1-1 với Excel và Jira.
- Locator chỉ nằm trong Page Object. Giao diện React dùng inline style, ít `id`. Nhóm được phép **thêm `data-testid`** vào JSX trên nhánh `test/testid` (thay đổi không ảnh hưởng nghiệp vụ, ghi vào Test Plan). Nếu không thêm được, dùng XPath theo text và ghi rủi ro bảo trì.
- Dữ liệu EP/BVA chạy bằng `@pytest.mark.parametrize` đọc từ `data/`.
- `pytest_runtest_makereport` tự chụp màn hình `reports/screens/<TC_ID>_<thời gian>.png` khi fail để đính kèm Jira.
- Trước mỗi phiên chạy, fixture `session` nhắc (hoặc tự gọi qua Supabase SQL API nếu có) chạy `seed_qa.sql`.
- Lệnh: `pytest -m smoke --browser=chrome` · `pytest -m regression --html=reports/report.html --self-contained-html`.

#### 5.3 API test – Postman/Newman (Phan) – hộp xám, mức tích hợp

- Collection theo module, request đặt tên `TC_SEC_005 – Customer gọi GET /admin/users → 403`.
- Đầu collection có folder `00_Login` đăng nhập 6 vai trò và lưu token vào biến môi trường.
- **RBAC data-driven:** 1 request tham số hóa `{{method}} {{url}}` với token `{{role}}`, chạy `newman run omnimart.postman_collection.json -e qa.postman_environment.json -d rbac.csv -r cli,htmlextra`.
- Bắt buộc có: ma trận RBAC (4.3c), giả mạo request checkout (A1, A19, A20), chuyển trạng thái không hợp lệ (4.4), IDOR (A5, A23), 2 shipper nhận đồng thời.
- Sau request ghi dữ liệu, kiểm DB bằng truy vấn ở Phụ lục D.
- Collection và environment **không chứa** `SUPABASE_KEY`. Chỉ có `baseUrl` và token đăng nhập.

#### 5.4 Hộp trắng – handler `POST /vouchers/apply` (Trường code, Quân vẽ CFG) – **đã chạy thử**

File: `MobileApp/backend/src/routes/vouchers.js`, dòng 130–170.

| Nút | Dòng | Điều kiện | Điều kiện con (nguyên tử) |
|---|---|---|---|
| D1 | 133 | `!code \|\| subtotal == null` | c1 `!code`, c2 `subtotal == null` |
| D2 | 143 | `error \|\| !voucher` | c3 `error`, c4 `!voucher` |
| D3 | 147 | `new Date(expired_at) < new Date()` | c5 |
| D4 | 151 | `voucher.min_order && subtotal < voucher.min_order` | c6, c7 |
| D5 | 158 | `voucher.max_discount && discount > voucher.max_discount` | c8, c9 |

**Độ phức tạp chu trình (trình bày cả hai mức, đây là điểm hay bị hỏi khi vấn đáp):**
- CFG mức **quyết định** (mỗi `if` 1 nút): V(G) = P + 1 = 5 + 1 = **6**. Kiểm lại bằng E − N + 2 sau khi vẽ.
- CFG mức **điều kiện nguyên tử** (tách `||`/`&&` do ngắn mạch): V(G) = 9 + 1 = **10**.
- Nếu mô hình hóa cạnh ngoại lệ (lời gọi DB ném lỗi → `catch`): thêm 1 đường P7.

**Đường dẫn cơ sở + MC/DC (11 test, đã chạy: 11/11 Pass, phủ 18/18 nhánh = 100% nhánh của handler):**

| Test | Mục đích | Dữ liệu | Kỳ vọng |
|---|---|---|---|
| WB_01 | P1: D1=T qua c1 | thiếu `code` | 400 |
| WB_02 | MC/DC D1: c2 độc lập | thiếu `subtotal` | 400 |
| WB_03 | P2: D2=T qua c3 | DB trả `error` | 404 |
| WB_04 | MC/DC D2: c4 độc lập (error=null, data=null) | mock | 404 |
| WB_05 | P3: D3=T | `EXPIRED` | 400 |
| WB_06 | P4: D4=T | `MIN300`, 299.999 | 400 |
| WB_07 | MC/DC D4: c7=F | `MIN300`, 300.000 | giảm 30.000 |
| WB_08 | P5: D5=T | `CAP50`, 1.000.000 | giảm 50.000 |
| WB_09 | MC/DC D5: c9=F | `CAP50`, 200.000 | giảm 40.000 |
| WB_10 | P6: mọi quyết định F (mã chữ thường) | `valid10`, 200.000 | 200, giảm 20.000 |
| WB_11 | P7: ngoại lệ | DB ném lỗi | 500 |

MC/DC cho D4 với ngắn mạch: (c6=T,c7=T)→T [WB_06], (T,F)→F [WB_07], (F,–)→F [WB_10]. Có 3 test cho 2 điều kiện, đúng n + 1. Với D2, tổ hợp (error≠null, data≠null) **không khả thi** trên Supabase thật (`.single()` lỗi thì không có data), nên phải dùng mock để chứng minh độc lập của c3. Nêu điều này trong báo cáo như ví dụ về "cặp MC/DC không khả thi".

**"100% bao phủ ≠ hết lỗi" (Bài 3 + nguyên tắc 1), có bằng chứng chạy thật.** Thêm 3 test theo đặc tả. Cả 3 **fail** dù handler đã đạt 100% nhánh:

| Test | Dữ liệu | Mong đợi (đặc tả) | Thực tế đã chạy |
|---|---|---|---|
| WB_12 | `code = 123` (số) | 400 | **500** (`toUpperCase` không có trên số) |
| WB_13 | `subtotal = -100000` | 400 | **200**, `discount_amount = -10000` |
| WB_14 | `subtotal = "abc"` | 400 | **200**, `discount_amount = null` |

Ngoài ra, bộ test hộp trắng này **không thể** bắt lỗi A1: checkout không gọi lại logic voucher mà tin `discount_amount` của client. Lỗi nằm ở chỗ khác hàm được đo, nên bao phủ của hàm này không nói gì về nó.

**Cài đặt:** mã đầy đủ ở **Phụ lục C**. Đặt tại `MobileApp/backend/tests/vouchers.apply.test.js`, mock module `../src/config/supabase` để không phụ thuộc DB.
```powershell
cd OmniMart_BTL-main\MobileApp\backend; npm install -D jest supertest
npx jest --coverage --collectCoverageFrom=src/routes/vouchers.js
```
Bảng coverage của Jest tính cho **cả file** (gồm cả route admin voucher, khoảng 30% nhánh). Báo cáo cần nêu rõ chỉ số của **handler apply** (dòng 130–170). Mở `coverage/lcov-report/vouchers.js.html` và chụp vùng dòng 130–170: mọi nhánh đều được tô xanh.

(Tùy chọn, điểm cộng) Chạy backend bằng `npx c8 node server.js`, cho Newman chạy toàn bộ collection, rồi dừng server để c8 xuất báo cáo coverage của **toàn backend khi chạy API test**. Báo cáo này cho thấy nhánh nào của `checkout.js` chưa test nào chạm tới.

**DoD GĐ5:** `pytest -m smoke` và Newman chạy xanh trên build-1.0 (trừ lỗi đã biết, ghi Bug ID); ảnh coverage; README hướng dẫn chạy trong `autotest/`.

---

### GĐ6. Thực thi kiểm thử (Bài 6 – Vấn đề 1)

```
1. Chạy seed_qa.sql + checklist môi trường
2. SMOKE (8 ca, ≤ 30 phút) ── Fail ─▶ trả build, tạo bug Blocker, dừng
          │ Pass
3. TEST CHI TIẾT theo ưu tiên High → Medium → Low
   - Thủ công (Nguyên, Quân): UI, nghiệp vụ phức tạp, thăm dò, tương thích
   - Tự động (Trường, Phan): pytest regression + Newman + RBAC
4. GHI NHẬN: Test Result Round N, Tester, Date, Bug ID; bằng chứng
5. DAILY REPORT 17:30
```

**Trạng thái kết quả:** `Pass` · `Fail` (lập bug) · `Blocked` (ghi Bug ID gây chặn) · `NT` (chưa chạy) · `In progress`.

| Vòng | Build | Nội dung |
|---|---|---|
| Round 1 | build-1.0 | Smoke + toàn bộ TC |
| Round 2 | build-1.1 | Smoke + **retest** các TC Fail đã sửa + **hồi quy** module liên quan |
| Round 3 | build-1.2 (nếu có) | Smoke + hồi quy toàn bộ TC High (tự động) |

**Khi nào chạy hồi quy (Bài 6):** sau khi sửa lỗi Critical/Major; khi thay đổi mã lớn; trước mốc nộp. Chọn TC hồi quy theo module bị ảnh hưởng và vùng có mật độ lỗi cao.

**Tránh "fail oan":** đúng tag build; đã chạy `seed_qa.sql`; đúng cổng 5173/5174; chạy TC High trước; Expected lấy từ TC đã review; luôn có bằng chứng; có nghi vấn thì hỏi ngay.

**Bằng chứng:** `evidence/<TC_ID>_R<vòng>_<yyyymmdd>.png`; với API lưu response JSON và kết quả truy vấn DB.

**DoD:** 100% TC có kết quả Round 1; mỗi TC Fail có Bug ID; đủ daily report các ngày thực thi.

---

### GĐ7. Quản lý lỗi trên Jira (Bài 6 – Vấn đề 2 & thực hành)

#### 7.1 Cấu hình Jira (Đăng – đúng 7 khối của bài thực hành)

1. **Space** team-managed (Scrum), key **`OMNI`**; mời 4 thành viên.
2. **Epic:** `Static Review`, `Test Plan & Env`, `Auth & Catalog & Cart`, `Checkout & Voucher & VIP`, `Orders & Shipper`, `Admin Portal`, `Security & RBAC`, `Automation`, `Reporting`. **Task** dưới Epic để giao việc.
3. **Work type Bug:** trường **Severity** (Dropdown: Critical / Major / Medium / Minor); kéo **Environment** vào Bug; bật **Releases** để dùng Fix versions (`build-1.1`…).
4. **Workflow Bug 15 trạng thái** (không tick *Allow transitions from any status*):
   - To Do: `NEW`, `ASSIGNED`, `REOPENED`, `NEED MORE INFO`, `DEFERRED`
   - In Progress: `OPEN`, `FIXED`, `PENDING RETEST`, `RETEST`, `VERIFIED`
   - Done: `CLOSED`, `DUPLICATE`, `REJECTED`, `NOT A BUG`, `WON'T FIX`
5. **18 transition:** luồng chính NEW→ASSIGNED→OPEN→FIXED→PENDING RETEST→RETEST→VERIFIED→CLOSED; vòng lặp RETEST→REOPENED, CLOSED→REOPENED, REOPENED→ASSIGNED; nhánh rẽ từ OPEN: NEED MORE INFO, DEFERRED, DUPLICATE, REJECTED, NOT A BUG, WON'T FIX; quay lại: NEED MORE INFO→OPEN, DEFERRED→ASSIGNED.
6. **Luật:** *Retest đạt* – Restrict: chặn người đã chuyển OPEN→FIXED; *Retest không đạt* và *Mở lại* – thêm label `reopened`.
7. **Board 8 cột:** To Do · ASSIGNED · In Progress · NEED MORE INFO · FIXED · RETEST · DEFERRED · Done. Không để trạng thái nào ở *Hidden statuses*.

#### 7.2 Viết bug report

| Trường | Quy ước |
|---|---|
| Summary | `[Nơi] + [hành vi sai] + [điều kiện]`, ví dụ `Checkout: đơn được tạo với tổng 0đ khi sửa discount_amount trong request` |
| Severity | Tester đề xuất (bảng dưới) |
| Priority | **Đăng (vai PO)** quyết định khi duyệt |
| Labels | Module (`checkout`, `voucher`, `order`…) + loại (`functional`, `validation`, `ui`, `security`, `missing`, `data`, `compatibility`) |
| Environment | `QA · build-1.0 · Chrome 13x / Windows 11` |
| Description | Tiền điều kiện · Bước tái hiện tối thiểu · **Mong đợi** (REQ/Q#) · **Thực tế** · Tần suất |
| Attachment | Ảnh, video, response JSON, kết quả truy vấn DB |
| Linked work items | `relates to` TC_ID; `duplicates` nếu trùng |

**Quy tắc vàng:** 1 lỗi = 1 report; tìm trùng bằng JQL trước khi tạo; mô tả failure **quan sát được**. Nhận định về nguyên nhân trong code (lấy từ Phụ lục A) ghi ở **comment**, không ghi ở Description. Trong TSR, phân tích chuỗi **Error → Defect → Failure** cho 3 lỗi tiêu biểu. Ví dụ A1: *Error* – lập trình viên giả định client luôn gửi đúng discount; *Defect* – `checkout.js:13–14, 137` dùng `discount_amount` của client; *Failure* – đơn 2.450.000đ được lưu với tổng 0đ.

**Severity cho OmniMart:**

| Severity | Định nghĩa | Ví dụ (từ Phụ lục A) |
|---|---|---|
| Critical | Mất tiền, lộ dữ liệu, chặn luồng mua hàng | A1 đơn 0đ; A5 xem đơn người khác; A19 đơn không có dòng hàng |
| Major | Sai nghiệp vụ, có cách vòng | A3 đơn completed quay về pending; A16 voucher hết hạn lúc 7h sáng |
| Medium | Sai một phần, ít người gặp | A15 tổng user = 0 khi phân trang |
| Minor | Giao diện, chính tả, mã HTTP sai | A17 trả 442 thay vì 404 |

**Lỗi đúng thì chuyển đúng nhánh:** trùng → DUPLICATE + link; lỗi cũ tái hiện → REOPENED; trường hợp khác của cùng chức năng → bug mới + `relates to`; đề xuất ngoài đặc tả → NOT A BUG / kiến nghị.

#### 7.3 Vai Developer và retest

- Trường/Phan nhận bug ở ASSIGNED, sửa trên nhánh `fix/OMNI-<số>`, ghi cách sửa vào comment, chuyển FIXED, đặt Fix versions = build kế tiếp.
- Đăng gộp nhánh, gắn tag build mới, chuyển bug sang PENDING RETEST và giao lại người báo lỗi.
- **Người báo lỗi** retest đúng TC đó + hồi quy module → VERIFIED → Đăng đóng.
- Lỗi không kịp sửa → DEFERRED (ghi bản dự kiến) hoặc WON'T FIX (ghi lý do) → nêu là rủi ro còn lại trong TSR.
- Gợi ý chọn lỗi để sửa thật (nhỏ, dễ retest, đủ để có ≥ 3 bug CLOSED): A17 (đổi 442 → 404), A6 (bỏ route trùng trong `admin.js`), A9 (Cart hiển thị phí ship đúng), A1 (server tự tính lại voucher và phí ship).

#### 7.4 Bộ lọc JQL

```
F1 – Chờ tôi retest:
project = OMNI AND type = Bug AND status = "PENDING RETEST" AND assignee = currentUser()

F2 – Critical/Major chưa xong:
project = OMNI AND type = Bug AND statusCategory != Done AND Severity in (Critical, Major) ORDER BY created ASC

F3 – Tìm trùng trước khi báo (thay từ khóa):
project = OMNI AND type = Bug AND summary ~ "voucher" AND statusCategory != Done

F4 – Lỗi từng bị mở lại:
project = OMNI AND type = Bug AND (status WAS "REOPENED" OR labels = reopened)

F5 – Kết thúc mà không sửa:
project = OMNI AND type = Bug AND status in (DUPLICATE, REJECTED, "NOT A BUG", "WON'T FIX")

F6 – Sửa trong build-1.1:
project = OMNI AND type = Bug AND fixVersion = "build-1.1"

F7 – Theo module checkout:
project = OMNI AND type = Bug AND labels = checkout
```

#### 7.5 Dashboard

Gadget: *Filter Results* (F2) · *Two Dimensional Filter Statistics* (Severity × Status; Labels × Status) · *Pie Chart* theo Labels · *Created vs Resolved*.

**DoD:** ảnh Text view + Diagram workflow, board, 7 bộ lọc, dashboard; ≥ 3 bug đi hết vòng đời đến CLOSED; ≥ 1 DUPLICATE; ≥ 1 REOPENED; ≥ 1 DEFERRED/WON'T FIX có lý do.

---

### GĐ8. Đánh giá, đo lường & báo cáo (Bài 6 – Vấn đề 3–5)

#### 8.1 Phép đo (ghi rõ tử số/mẫu số và nguồn)

| Nhóm | Chỉ số | Công thức | Nguồn |
|---|---|---|---|
| Bao phủ | Bao phủ thực thi | TC đã chạy ÷ TC kế hoạch | Excel Summary |
| | Bao phủ yêu cầu | REQ có TC ÷ tổng REQ | Sheet Truy vết |
| | Bao phủ mã (hàm tiêu biểu) | Nhánh đã chạy ÷ tổng nhánh (18/18) | Jest coverage |
| | Bao phủ RBAC | Ô đã test ÷ tổng ô ma trận | `rbac.csv` |
| Chất lượng | Pass rate (trên đã chạy **và** trên tổng) | Pass ÷ đã chạy; Pass ÷ kế hoạch | Excel |
| | Fail rate | Fail ÷ đã chạy | Excel |
| | % lỗi Critical | Critical ÷ tổng lỗi | Jira |
| | % lỗi đã sửa | CLOSED (đã sửa) ÷ tổng lỗi | Jira |
| Lỗi | Mật độ lỗi theo module | Số lỗi ÷ KLOC module (`wc -l` các file route/page liên quan) | Jira + Git |
| | Tuổi lỗi | Lúc CLOSED − lúc tạo | Jira History |
| | DSI | Σ(trọng số × số lỗi) ÷ tổng lỗi (Critical 4 … Minor 1) | Jira |
| | Tỉ lệ lỗi không hợp lệ | (DUPLICATE + NOT A BUG + REJECTED) ÷ lỗi đã kết thúc | F5 |
| Hiệu quả | **DRE theo giai đoạn** | Lỗi tìm ở review tĩnh ÷ (lỗi tĩnh + lỗi động cùng loại) | Review log + Jira |
| | DRE toàn dự án | Lỗi trước phát hành ÷ (trước + sau) | **Không tính được** (chưa phát hành), giải thích trong báo cáo |
| Nỗ lực & tiến độ | TC chạy/ngày; lỗi/giờ test; lỗi/TC | | Daily report |
| | SV, EV | (thực tế − kế hoạch) ÷ kế hoạch | Kế hoạch tuần |
| | Burndown | TC còn lại theo ngày | Excel |

**DRE theo giai đoạn** thay thế được cho DRE toàn dự án: so số giả thuyết lỗi từ review tĩnh (Phụ lục A) đã được test động **xác nhận** với tổng số lỗi tìm được. Con số này chứng minh giá trị của "kiểm thử sớm" (nguyên tắc 3).

**Đọc số trong ngữ cảnh:** luôn so với ngưỡng trong Test Plan; đọc nhiều chỉ số cùng lúc (pass rate cao nhưng còn Critical thì vẫn HOLD); không dùng chỉ số để xếp hạng thành viên.

#### 8.2 Đối chiếu exit criteria

Bảng *Tiêu chí – Ngưỡng – Thực tế – Đạt/Chưa đạt* (Phụ lục B5) → kết luận số tiêu chí đạt → khuyến nghị.

#### 8.3 Báo cáo

- **Daily report** mỗi ngày thực thi (B3).
- **Test Summary Report** `09_TestSummaryReport.docx` – 8 phần:
  1. Mã báo cáo `TSR-OMNI-1.0`
  2. Tóm tắt: đối tượng, build, **khuyến nghị GO / HOLD / GO có điều kiện**
  3. Sai lệch so với kế hoạch (phạm vi, lịch) và lý do
  4. Mức độ đầy đủ: bao phủ yêu cầu, thực thi, mã, RBAC
  5. Kết quả: số TC theo trạng thái; số lỗi theo severity/module/trạng thái (ảnh dashboard)
  6. Đánh giá chất lượng từng module (vùng dày lỗi, rủi ro còn lại, lỗi DEFERRED)
  7. Tóm tắt hoạt động: công sức từng giai đoạn, SV/EV, burndown
  8. Phê duyệt: Test Lead, "Dev Lead", "PO"
- **Phần mở rộng của báo cáo BTL:** phương pháp thiết kế (bảng GĐ4), kết quả hộp trắng (kèm phần "100% nhánh vẫn còn lỗi"), kết quả tự động hóa, 3 lỗi tiêu biểu phân tích E→D→F và **cấp/loại kiểm thử lẽ ra phát hiện sớm hơn** (ví dụ A1 lẽ ra bị bắt ở review mã/unit test của `checkout.js`), **bài học kinh nghiệm**.
- **Slide** (10–15) + **kịch bản demo 7 phút:** (1) `seed_qa.sql` reset → (2) `pytest -m smoke` chạy tự động → (3) tái hiện trực tiếp 1 lỗi Critical: dùng Postman sửa `discount_amount` → mở SQL Editor cho thấy `total_price = 0` → (4) vòng đời bug đó trên Jira → (5) dashboard → (6) unit test: 11 pass, 3 fail → (7) khuyến nghị HOLD.

#### 8.4 Kết thúc kiểm thử (bước 8 của Bài 1)

Lưu testware (TC, data, script, report) trên Git, tag `test-closure`; ghi bài học cho dự án sau.

**DoD:** TSR duyệt; mọi bug ở nhóm Done hoặc có quyết định DEFERRED; slide + demo đã diễn tập ít nhất 1 lần.

---

## V. LỊCH TRÌNH 4 TUẦN

| Tuần | Giai đoạn | Việc chính | Người | Mốc kiểm tra cuối tuần |
|---|---|---|---|---|
| **1** | GĐ1, GĐ2, GĐ3 | Dựng QA theo 3.2 (½ ngày); chạy thử hệ thống; review tĩnh 6 bước (xác minh Phụ lục A); Q1–Q13; Test Plan v1.0; cấu hình Jira; tag `build-1.0` | Đăng (TP, Jira) · Nguyên/Quân (đặc tả) · Trường/Phan (mã, môi trường) | Review log ≥ 15 dòng; Test Plan v1.0; smoke 8/8 thủ công |
| **2** | GĐ4 (+ bắt đầu GĐ5) | EP/BVA, bảng QĐ, trạng thái, RBAC, use case, charter; viết ~200 TC; review chéo; khung POM; collection Postman + `rbac.csv`; unit test (Phụ lục C) | Nguyên, Quân (thiết kế) · Trường, Phan (tự động) · Đăng (duyệt) | Master Test Suite duyệt; REQ 100%; `pytest -m smoke` chạy được; Jest 18/18 nhánh |
| **3** | GĐ5, GĐ6 R1, GĐ7 | Hoàn thiện script; **Round 1** trên build-1.0; 3 phiên thăm dò; log bug; daily report | Cả nhóm | 100% TC có kết quả R1; bug đã duyệt và giao Dev |
| **4** | GĐ7 sửa lỗi, GĐ6 R2–3, GĐ8 | Dev sửa lỗi → `build-1.1`; retest + hồi quy; chỉ số; exit criteria; TSR; slide; diễn tập demo | Trường/Phan (Dev) · Nguyên/Quân (retest) · Đăng (TSR) | TSR duyệt; dashboard chụp; demo diễn tập |

Họp ngắn đầu tuần (phân task trên Jira); daily report các ngày thực thi; Đăng cập nhật burndown và SV/EV cuối tuần.

---

## VI. SẢN PHẨM NỘP & CẤU TRÚC THƯ MỤC

```
BTL_KiemThu_OmniMart/
├── 01_TestPlan.docx                 # 8 mục, có phiên bản + lịch sử thay đổi
├── 02_ReviewLog.xlsx                # review tĩnh, biên bản họp, Q1–Q13
├── 03_MoiTruong.md                  # 5 thành phần, cách dựng (GĐ3), checklist, smoke
├── 04_MasterTestSuite.xlsx          # Summary, TC_*, Data, Truy vết + TC_UXUI (UI, DB)
├── 05_PhanTichKyThuat.docx          # EP/BVA, bảng QĐ, trạng thái, RBAC, use case, charter, "đủ mà không dư"
├── 06_HopTrang.docx                 # CFG 2 mức, V(G), đường cơ sở, MC/DC, ảnh coverage, "100% ≠ hết lỗi"
├── 07_Jira/                         # ảnh workflow, board, JQL, dashboard; export bug CSV
├── 08_DailyReports/
├── 09_TestSummaryReport.docx        # 8 phần + phân tích E→D→F + bài học
├── 10_Slide.pptx
├── autotest/                        # Selenium POM + pytest
├── api-tests/                       # collection, environment (không secret), rbac.csv
├── unit-tests/                      # bản sao vouchers.apply.test.js + ảnh coverage
├── testdata/                        # bản sao seed_qa.sql + sheet Data
└── evidence/                        # ảnh/video/JSON/kết quả SQL theo TC_ID
```

---

## VII. CHECKLIST TỰ CHẤM

**Kế hoạch (Bài 2)**
- [ ] Test Plan đủ 8 mục, có phiên bản
- [ ] Entry/Exit/Suspension **có con số**
- [ ] Rủi ro sản phẩm (có bằng chứng) + rủi ro dự án, ma trận kiểm thử, ngoài phạm vi có lý do
- [ ] Bảng chấm điểm công cụ

**Kiểm thử tĩnh (Bài 2)**
- [ ] Review log theo 6 bước, có biên bản họp và vai trò
- [ ] Q1–Q13 được dùng làm căn cứ Expected Result

**Thiết kế (Bài 3, 4)**
- [ ] EP + BVA cho ≥ 5 trường; tách lớp không hợp lệ; ghi rõ cấp UI/API
- [ ] ≥ 2 bảng quyết định (voucher 7 luật, checkout 8 luật) có dữ liệu cụ thể
- [ ] Sơ đồ + bảng trạng thái đơn hàng; phủ mọi chuyển hợp lệ + chuyển không hợp lệ ưu tiên
- [ ] Ma trận RBAC "mong đợi vs code"
- [ ] Use case E2E, đoán lỗi, 3 phiên thăm dò có charter, checklist
- [ ] Hộp trắng: CFG, V(G) 2 mức, đường cơ sở, MC/DC, ảnh coverage 100% nhánh, phần "100% ≠ hết lỗi"
- [ ] TC đúng template + Req ID + Technique; truy vết 100%
- [ ] Lập luận "đủ mà không dư"

**Môi trường & tự động hóa (Bài 4)**
- [ ] Môi trường QA riêng, `seed_qa.sql`, checklist, smoke, tag build
- [ ] Execution record tách khỏi mô tả TC (Round 1/2/3)
- [ ] POM: tên test = mã TC, parametrize, ảnh khi fail, báo cáo HTML
- [ ] Newman: RBAC data-driven + IDOR + giả mạo request
- [ ] Ghi rõ phần dùng AI và đã rà soát

**Thực thi & lỗi (Bài 6)**
- [ ] Smoke → chi tiết → ghi nhận; ≥ 2 vòng; có retest và hồi quy
- [ ] Jira 15 trạng thái, 18 transition, luật Restrict, Severity, board 8 cột
- [ ] Bug report đúng chuẩn; severity ≠ priority; có DUPLICATE, REOPENED, DEFERRED thật
- [ ] 7 JQL + dashboard

**Báo cáo (Bài 6)**
- [ ] Đủ chỉ số 8.1, ghi rõ mẫu số; DRE theo giai đoạn
- [ ] Bảng đối chiếu exit criteria
- [ ] TSR 8 phần có khuyến nghị GO/HOLD; daily report
- [ ] Phân tích E→D→F; bài học kinh nghiệm; slide + demo

---

## PHỤ LỤC A – GIẢ THUYẾT LỖI ĐÃ ĐỐI CHIẾU MÃ NGUỒN

Đối chiếu trên mã hiện tại (commit `dd55243` + thay đổi chưa commit trong `orders.js` và 3 trang WebClient) và schema mới. Số dòng tính trong `OmniMart_BTL-main/`. **Đây vẫn là kết quả kiểm thử tĩnh.** Mỗi dòng phải được tái hiện bằng TC trên môi trường QA rồi mới tạo bug Jira. Cột "Dự đoán thực tế" giúp viết bước tái hiện, **không** được chép vào Expected.

| # | Giả thuyết | Vị trí | Dự đoán thực tế khi chạy | TC / Kỹ thuật | Sev. đề xuất |
|---|---|---|---|---|---|
| A1 | Checkout tin `discount_amount`, `shipping_fee` do client gửi, không kiểm lại voucher | `backend/src/routes/checkout.js:13–14, 137` | Gửi `discount_amount = 99999999` → đơn `total_price = 0`; `shipping_fee = -30000` → giảm tổng | TC_SEC_ · Đoán lỗi, API | Critical |
| A2 | Không kiểm tra/trừ tồn kho; `quantity` không được kiểm ở server | `checkout.js:37–42`; `cart.js:45, 60` | SL 101 với biến thể tồn 100 vẫn đặt được; tồn kho không giảm sau đặt | TC_CHK_/TC_CART_ · EP/BVA | Major |
| A3 | Admin/CSKH/Thủ kho đổi trạng thái bất kỳ, không kiểm trạng thái hiện tại | `admin.js:645–688` (danh sách cho phép ở dòng 650) | `PUT /admin/orders/3/status {pending}` → 200, đơn completed quay về pending | ST không hợp lệ qua API | Major |
| A4 | Shipper nhận được đơn đã hủy/hoàn thành nếu chưa có shipper; 2 shipper nhận đồng thời có thể cùng thành công (đọc-rồi-ghi) | `shipper.js:77–117` (kiểm ở 92–94, ghi ở 97–105) | `PUT /shipper/orders/4/claim` → 200, đơn cancelled thành shipped | ST, đoán lỗi đồng thời | Major |
| A5 | `GET /orders/:id` lọc `order` theo chủ, nhưng **không lọc danh sách món hàng** | `orders.js:78–103` | Token customer@ gọi `/orders/5` → `order: null` nhưng `items` vẫn có tên SP, giá, size của đơn vip@ | TC_SEC_ IDOR | Critical |
| A6 | `POST /admin/vouchers` trong `admin.js` được mount trước, nên che route có validation ở `vouchers.js`: không kiểm %, không viết hoa mã | `server.js:41–42`; `admin.js:698–709` | 0% / 101% / "abc" → **500** (CSDL chặn bằng CHECK) thay vì 400; mã tạo qua API bằng chữ thường (`test_low`) sẽ **không bao giờ áp dụng được** vì `/apply` viết hoa khi tìm | BVA % qua API | Major |
| A7 | Giỏ WebClient lưu localStorage khóa chung `omnimart_cart`, đăng xuất không xóa | `WebClient/src/context/CartContext.jsx:13–20`; `AuthContext.jsx:30–33` | customer@ thêm SP → đăng xuất → locked/vip@ đăng nhập thấy giỏ của customer@ | TC_CART_04 · Đoán lỗi | Medium |
| A8 | UI xét VIP chỉ bằng `membership_type` (bỏ qua hạn); giá VIP mặc định 0.9; biến thể giá khác giá gốc tính khác server | `WebClient/src/pages/Checkout.jsx:46, 79` vs `checkout.js:29–31, 103–107` | R9: UI 500.000, DB 600.000; biến thể XL (350.000) của VIP: server 315.000, UI có thể hiển thị 270.000 | Bảng QĐ R9, TC_DB_ | Major |
| A9 | Trang Giỏ luôn ghi "Miễn phí" vận chuyển, Checkout lại tính 30.000đ | `Cart.jsx:98` vs `Checkout.jsx:85` | Giỏ 499.999đ ghi "Miễn phí", sang Checkout +30.000đ | So sánh 2 màn hình, BVA | Minor |
| A10 | Đăng nhập so email phân biệt hoa/thường; đăng ký kiểm trùng bằng email gốc nhưng lưu email đã viết thường; thông báo khác nhau làm lộ email tồn tại | `auth.js:19, 22–30, 77–81, 94, 105–108` | Login `Customer@gmail.com` → "User not found"; đăng ký `Customer@gmail.com` → 400 kèm `details` lỗi CSDL (duplicate key) | EP email | Medium |
| A11 | Không có chức năng đổi mật khẩu dù đặc tả yêu cầu | `Profile.jsx`, backend không có route | Không tìm thấy chức năng | Review đặc tả (Q9) | Major (thiếu chức năng) |
| A12 | Đánh giá không kiểm tra đã mua / đơn đã hoàn thành; lỗi CSDL trả thẳng cho client | `reviews.js:32–58` (dòng 52) | Đánh giá với đơn #1 `pending` → thành công; rating 6 → 400 với thông báo CHECK của Postgres | EP/BVA rating, ST | Major |
| A13 | Nâng VIP miễn phí; gia hạn đặt lại 30 ngày thay vì cộng dồn | `user.js:101–140` | vip@ còn 30 ngày, nâng tiếp → vẫn còn 30 ngày | ST VIP (Q6) | Major |
| A14 | Xóa sản phẩm **xóa luôn `order_items`** của các đơn cũ → mất lịch sử, tổng đơn không còn khớp | `admin.js:384–419` (dòng 398) | Xóa SP có trong đơn #3 → đơn #3 không còn dòng hàng | TC_DB_ | Major |
| A15 | Danh sách user trả `total` luôn 0 (select thiếu `count`) → phân trang sai | `admin.js:144–162` (159) | `total: 0` dù có 10 user | TC_ADM_ | Medium |
| A16 | Hạn voucher từ form Admin (chỉ ngày) lưu 00:00 UTC = 07:00 giờ VN; doanh thu "hôm nay" và biểu đồ 7 ngày tính theo ngày UTC | `WebAdmin/src/pages/Vouchers.jsx:210`; `vouchers.js:147`; `admin.js:29, 45` | Voucher hết hạn "hôm nay" bị từ chối từ 07:00 sáng; đơn đặt lúc 00:00–06:59 VN bị tính vào ngày hôm trước | BVA thời gian (4.2f) | Major |
| A17 | Trả mã HTTP 442 (không chuẩn) khi đơn không tồn tại | `shipper.js:89, 135` | `PUT /shipper/orders/99999/claim` → 442 | Checklist API | Minor |
| A18 | Mật khẩu reset cố định `123456` và lưu dạng rõ `new_password_plain` | `admin.js:446, 472` | Bảng `password_reset_requests` có cột mật khẩu rõ | TC_NFR_04, TC_SEC_05 | Major |
| A19 | ★ Checkout **không nguyên tử**: tạo đơn trước, thêm dòng hàng sau mà không kiểm lỗi, rồi vẫn xóa giỏ | `checkout.js:140–175` (165 không kiểm `error`) | `quantity: -1` hoặc `0` → `order_items` bị CHECK chặn, nhưng **đơn vẫn được tạo, không có dòng hàng**, API trả 200 | Đoán lỗi, TC_DB_ | Critical |
| A20 | ★ `variant_id`/`product_id` không tồn tại → server dùng **giá client gửi** | `checkout.js:115–123` | `items:[{variant_id: 999999, product_id: 999999, price: 1, quantity: 1}]` → đơn tổng 1đ (+ A19) | Đoán lỗi, API | Critical |
| A21 | ★ `PUT /shipper/orders/:id/complete` không kiểm trạng thái; admin hoàn thành được đơn chưa có shipper | `shipper.js:123–169` | Admin complete đơn #1 `pending` / #4 `cancelled` → `completed` | ST không hợp lệ | Major |
| A22 | ★ Middleware chỉ tin JWT 7 ngày: tài khoản bị khóa hoặc bị hạ quyền vẫn dùng token cũ | `middlewares/auth.js:8–20`; `auth.js:32–36` | Khóa customer@ → token cũ vẫn đặt hàng được; hạ admin xuống customer → vẫn vào `/admin/users` | Q13, TC_SEC_ | Critical |
| A23 | ★ `POST /checkout` không kiểm `address_id` thuộc người đặt | `checkout.js:18–20, 144` | customer@ đặt với `address_id` của vip@ → đơn giao tới địa chỉ người khác, Admin/Shipper thấy SĐT, địa chỉ của vip@ | IDOR | Major |
| A24 | ★ `POST /init-storage` không cần đăng nhập; `POST /upload` cho mọi vai | `upload.js:9, 16`; `server.js:49–53` | Guest gọi `/init-storage` → 200; customer upload ảnh vào bucket `products` → 200 | RBAC | Minor / Medium |
| A25 | ★ Quên mật khẩu tạo yêu cầu cả với email không tồn tại, không giới hạn số lần; Admin xử lý lại yêu cầu đã xử lý | `auth.js:129–166`; `admin.js:442–486` | Spam 50 yêu cầu → 50 dòng; xử lý lần 2 → vẫn "thành công" | Đoán lỗi, UC02 | Medium |
| A26 | ★ `POST /cart` không có try/catch, không kiểm kiểu `quantity`, bỏ qua lỗi CSDL | `cart.js:42–73` (dòng 60, 66) | Gửi `quantity: "2"` hai lần → `2 + "2" = "22"` → giỏ lưu SL 22 thay vì 4; `quantity: "abc"` hoặc `-5` → vẫn trả "Added to cart" dù CSDL từ chối, không lưu gì | EP kiểu dữ liệu (API) | Medium |
| A27 | ★ "Doanh thu hôm nay" cộng cả đơn `pending`/`cancelled` | `admin.js:26–29, 34` | Hủy 1 đơn hôm nay → doanh thu hôm nay không giảm | TC_ADM_01 | Medium |
| A28 | ★ Khóa/mở user không kiểm user tồn tại; Admin tự khóa chính mình được | `admin.js:165–182` | id không tồn tại → 500; Admin khóa chính mình → bị đá khỏi hệ thống ở lần đăng nhập sau | EP, đoán lỗi | Minor |
| A29 | ★ Tìm kiếm user ghép chuỗi vào bộ lọc `.or()` của PostgREST | `admin.js:152` | `search = "a,role.eq.admin"` → thay đổi điều kiện lọc; `search = ")"` → 500 | EP ký tự đặc biệt (4.2h) | Medium |

★ = giả thuyết mới so với v1. A14 của v1 có thêm ý "xóa bảng `cart_items` không tồn tại". Ý này **đã được sửa** khi dựng lại CSDL, nên đã bỏ khỏi bảng. Ghi việc này vào mục "Sai lệch so với kế hoạch" của TSR: build-1.0 đã khác mã gốc ban đầu.

---

## PHỤ LỤC B – BIỂU MẪU

### B1. Review log (`02_ReviewLog.xlsx`)

| RV_ID | Tài liệu / File | Vị trí | Mô tả phát hiện | Loại (mơ hồ / mâu thuẫn / thiếu / lỗi mã) | Mức độ | Người phát hiện | Hướng xử lý (Q# / giả định / TC / bug) |
|---|---|---|---|---|---|---|---|

### B2. Bug report (Jira – Description)

```
Môi trường: QA · build-1.0 · Chrome 13x / Windows 11 · tài khoản customer@gmail.com
Test case: TC_SEC_011 (relates to)
Tiền điều kiện: Đã chạy seed_qa.sql; giỏ có 1 × "[QA] Biên ship 500.000"
Bước tái hiện:
  1. Đăng nhập customer@gmail.com, lấy token
  2. POST /checkout {"address_id": <địa chỉ mặc định>, "discount_amount": 99999999,
     "items": [{"product_id": <id>, "variant_id": <id>, "price": 500000, "quantity": 1}]}
  3. Xem đơn vừa tạo trong "Đơn hàng" và trong bảng orders
Mong đợi: Server bỏ qua/kiểm lại discount_amount; tổng = 500.000đ (REQ_SEC_04, REQ_CHK_03)
Thực tế: <ghi đúng quan sát, ví dụ "API 200; total_price = 0">
Tần suất: 3/3 lần
Đính kèm: TC_SEC_011_R1_<ngày>.png, response.json, sql_result.png
```

### B3. Daily report

```
DAILY TEST REPORT · OmniMart · build-1.0 · <ngày> · Tester: <tên>
Kế hoạch: <số TC, phạm vi> · Thực tế: chạy X / Pass X / Fail X / Blocked X · Pass rate X%
Lỗi chặn (blocker): OMNI-xx – <tóm tắt> – chặn N TC
Lỗi mới: OMNI-xx (Severity) ...
Kế hoạch ngày mai: ...
```

### B4. Charter kiểm thử thăm dò

```
Charter: Khám phá <vùng> bằng <cách/tài nguyên> để tìm <loại rủi ro>
Ví dụ:  Khám phá Checkout bằng sửa request và thao tác nhiều tab để tìm lỗi tính sai tổng tiền
Thời lượng: 60 phút · Tester: · Build:
Ghi chép: test đã thử · câu hỏi phát sinh · lỗi tìm được (Jira ID) · vùng cần test thêm
```

### B5. Đối chiếu exit criteria (dùng trong TSR)

| Tiêu chí | Ngưỡng | Thực tế | Kết luận |
|---|---|---|---|
| Bao phủ yêu cầu | 100% | | |
| TC High đã chạy | 100% | | |
| TC Medium đã chạy | ≥ 90% | | |
| Pass rate (trên tổng) | ≥ 90% | | |
| Lỗi Critical còn mở | 0 | | |
| Lỗi Major còn mở có quyết định | 100% | | |
| Lỗi đã sửa qua retest + hồi quy | 100% | | |
| Bao phủ nhánh hàm tiêu biểu | 100% | 100% (18/18) | Đạt |
| TSR được duyệt | Có | | |

---

## PHỤ LỤC C – MÃ UNIT TEST HỘP TRẮNG (ĐÃ CHẠY)

File `OmniMart_BTL-main/MobileApp/backend/tests/vouchers.apply.test.js`. Kết quả khi chạy trên mã hiện tại: **11 passed, 3 failed** (WB_12–14, đúng như dự đoán), handler apply phủ **18/18 nhánh**.

```js
process.env.JWT_SECRET = 'unit-test-secret';
jest.mock('../src/config/supabase', () => ({ from: jest.fn() }));
const supabase = require('../src/config/supabase');
const express = require('express');
const jwt = require('jsonwebtoken');
const request = require('supertest');

const app = express();
app.use(express.json());
app.use('/vouchers', require('../src/routes/vouchers'));
const AUTH = 'Bearer ' + jwt.sign({ id: 'u1', role: 'customer' }, 'unit-test-secret');

const future = new Date(Date.now() + 864e5).toISOString();
const past = new Date(Date.now() - 864e5).toISOString();
const V = {
  VALID10: { code: 'VALID10', discount_percent: 10, max_discount: null,  min_order: null,   expired_at: future },
  MIN300:  { code: 'MIN300',  discount_percent: 10, max_discount: null,  min_order: 300000, expired_at: future },
  CAP50:   { code: 'CAP50',   discount_percent: 20, max_discount: 50000, min_order: null,   expired_at: future },
  EXPIRED: { code: 'EXPIRED', discount_percent: 10, max_discount: null,  min_order: null,   expired_at: past },
};
// Giả lập chuỗi supabase.from().select().eq().single()
const mockDb = (data, error = null) => supabase.from.mockReturnValue({
  select: () => ({ eq: () => ({ single: async () => ({ data, error }) }) }),
});
const apply = (body) => request(app).post('/vouchers/apply').set('Authorization', AUTH).send(body);

describe('POST /vouchers/apply – đường cơ sở + MC/DC', () => {
  test('WB_01 P1 D1: thiếu code -> 400', async () => {
    expect((await apply({ subtotal: 100000 })).status).toBe(400);
  });
  test('WB_02 MCDC-D1: thiếu subtotal -> 400', async () => {
    expect((await apply({ code: 'VALID10' })).status).toBe(400);
  });
  test('WB_03 P2 D2: mã không tồn tại (error) -> 404', async () => {
    mockDb(null, { code: 'PGRST116' });
    expect((await apply({ code: 'KHONGCO', subtotal: 1 })).status).toBe(404);
  });
  test('WB_04 MCDC-D2: error = null, data = null -> 404', async () => {
    mockDb(null, null);
    expect((await apply({ code: 'X', subtotal: 1 })).status).toBe(404);
  });
  test('WB_05 P3 D3: hết hạn -> 400', async () => {
    mockDb(V.EXPIRED);
    expect((await apply({ code: 'EXPIRED', subtotal: 100000 })).status).toBe(400);
  });
  test('WB_06 P4 D4: MIN300, 299.999 -> 400', async () => {
    mockDb(V.MIN300);
    expect((await apply({ code: 'MIN300', subtotal: 299999 })).status).toBe(400);
  });
  test('WB_07 MCDC-D4: MIN300, 300.000 -> giảm 30.000', async () => {
    mockDb(V.MIN300);
    expect((await apply({ code: 'MIN300', subtotal: 300000 })).body.discount_amount).toBe(30000);
  });
  test('WB_08 P5 D5: CAP50, 1.000.000 -> giảm 50.000', async () => {
    mockDb(V.CAP50);
    expect((await apply({ code: 'CAP50', subtotal: 1000000 })).body.discount_amount).toBe(50000);
  });
  test('WB_09 MCDC-D5: CAP50, 200.000 -> giảm 40.000', async () => {
    mockDb(V.CAP50);
    expect((await apply({ code: 'CAP50', subtotal: 200000 })).body.discount_amount).toBe(40000);
  });
  test('WB_10 P6 mọi quyết định F: valid10, 200.000 -> giảm 20.000', async () => {
    mockDb(V.VALID10);
    const r = await apply({ code: 'valid10', subtotal: 200000 });
    expect(r.status).toBe(200);
    expect(r.body.discount_amount).toBe(20000);
  });
  test('WB_11 P7 DB ném lỗi -> 500', async () => {
    supabase.from.mockImplementation(() => { throw new Error('db down'); });
    expect((await apply({ code: 'VALID10', subtotal: 1 })).status).toBe(500);
    supabase.from.mockReset();
  });
});

describe('100% nhánh nhưng vẫn còn lỗi (kỳ vọng theo đặc tả)', () => {
  test('WB_12 code là số 123 -> mong đợi 400', async () => {
    mockDb(null, { code: 'PGRST116' });
    expect((await apply({ code: 123, subtotal: 1 })).status).toBe(400);
  });
  test('WB_13 subtotal âm -> mong đợi 400', async () => {
    mockDb(V.VALID10);
    expect((await apply({ code: 'VALID10', subtotal: -100000 })).status).toBe(400);
  });
  test('WB_14 subtotal "abc" -> mong đợi 400', async () => {
    mockDb(V.VALID10);
    expect((await apply({ code: 'VALID10', subtotal: 'abc' })).status).toBe(400);
  });
});
```

---

## PHỤ LỤC D – TRUY VẤN KIỂM TRA CSDL (TC_DB)

Chạy trong Supabase SQL Editor sau mỗi thao tác. Chụp kết quả làm bằng chứng.

```sql
-- D1. Đơn mới nhất: tổng lưu trong DB có khớp công thức không? (bảng QĐ 4.3b)
select o.id, u.email, o.status, o.total_price, o.shipping_fee, o.discount_amount, o.voucher_code,
       coalesce(sum(oi.price * oi.quantity), 0)                                  as tam_tinh_db,
       coalesce(sum(oi.price * oi.quantity), 0) + o.shipping_fee - o.discount_amount as tong_tinh_lai,
       count(oi.id)                                                              as so_dong_hang
from orders o
join users u on u.id = o.user_id
left join order_items oi on oi.order_id = o.id
group by o.id, u.email
order by o.id desc limit 5;
-- Mong đợi: total_price = tong_tinh_lai và so_dong_hang > 0 (A1, A19, A20)

-- D2. Đơn không có dòng hàng (A19)
select o.* from orders o where not exists (select 1 from order_items oi where oi.order_id = o.id);

-- D3. Tồn kho sau khi đặt (A2)
select p.name, pv.size, pv.stock from product_variants pv join products p on p.id = pv.product_id
where p.name = '[QA] Tồn kho & biến thể' order by pv.size;

-- D4. Trạng thái + shipper của đơn mẫu (bảng trạng thái 4.4)
select id, status, payment_status, shipper_id is not null as co_shipper from orders where id <= 5 order by id;

-- D5. Doanh thu shop sau khi hoàn thành đơn (A30)
select id, name, balance from shops where id = 1;

-- D6. Mật khẩu dạng rõ sau khi Admin xử lý yêu cầu (A18)
select id, email, status, new_password_plain from password_reset_requests order by id desc;

-- D7. Lịch sử đơn sau khi xóa sản phẩm (A14)
select oi.order_id, oi.variant_id, oi.price, oi.quantity from order_items oi where oi.order_id = 3;

-- D8. Voucher tạo từ form Admin: giờ hết hạn thực tế theo giờ VN (A16)
select code, expired_at, expired_at at time zone 'Asia/Ho_Chi_Minh' as het_han_gio_vn from vouchers order by id desc;
```

---

## PHỤ LỤC E – THAY ĐỔI SO VỚI V1

| Hạng mục | v1 | v2 |
|---|---|---|
| Môi trường | "Repo không có `.env` và schema; URL viết cứng" (đã lỗi thời) | Đã có migration + seed + `.env.example`; thêm `seed_qa.sql` (nạp + reset, đã chạy thử 2 lần); cố định cổng 5173/5174; quy trình tag build |
| Dữ liệu test | Chỉ mô tả | File SQL thật, có sản phẩm giá đúng biên ship/VIP, 2 shipper, VIP hết hạn, TK khóa, đơn ở mọi trạng thái |
| Phụ lục A | 18 giả thuyết, một số dòng lệch/lỗi thời | 30 giả thuyết, đúng số dòng, có "dự đoán thực tế"; 12 giả thuyết mới (3 Critical: A19, A20, A22); A5, A6, A12, A14 được mô tả lại cho khớp mã và schema hiện tại |
| Câu hỏi PO | Q1–Q9 | Q1–Q13 (giá VIP biến thể, quyền xem doanh thu, ai được đặt/upload, mất quyền khi bị khóa) |
| BVA | Không ghi cấp UI/API | Ghi rõ cấp; BVA hạn voucher sửa thành biên **07:00 giờ VN** (đúng cơ chế lỗi) |
| Bảng QĐ voucher | C4/C5 chồng nghĩa | 6 điều kiện nguyên tử, 7 luật, có dữ liệu và kết quả cụ thể |
| Bảng QĐ checkout | Chỉ công thức | 8 luật + R9 với tài khoản, sản phẩm, con số mong đợi cụ thể |
| Chuyển trạng thái | 6 sự kiện | 8 sự kiện (thêm E3' Admin hoàn thành, E7 khách xác nhận), có dòng "dự đoán code" |
| RBAC | Ma trận trộn kỳ vọng và code | Tách "mong đợi" vs "code", chạy data-driven bằng Newman |
| Hộp trắng | V(G)=6, chưa chạy | V(G) 2 mức (6 và 10), 11 test **đã chạy** 100% nhánh, 3 test chứng minh "100% ≠ hết lỗi", mã đầy đủ ở Phụ lục C |
| Phi chức năng | Gần như không có | TC_NFR 01–04 với cách đo và ngưỡng |
| Chỉ số | DRE "không tính được" | Thêm DRE theo giai đoạn (tĩnh vs động) |
| Demo | Ý tưởng | Kịch bản 7 bước cụ thể |
