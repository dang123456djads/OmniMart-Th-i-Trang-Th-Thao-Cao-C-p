# PHÂN CÔNG CÔNG VIỆC TRÊN JIRA (OMNI) – 5 THÀNH VIÊN

**Mục tiêu:** cả 5 người đều có dấu vết thật trên Jira (tạo bug, chuyển trạng thái, comment, retest, chạy AIO Tests). Không ai “chỉ được báo” (I) như RACI cũ.
**Phạm vi kiểm thử:** WebClient và WebAdmin. Các bước API/Newman kiểm tra backend hỗ trợ luồng web; không yêu cầu kiểm thử ứng dụng React Native/Expo, Android/iOS hoặc endpoint chỉ dành cho app. Viewport 390px là kiểm tra responsive của WebClient trên trình duyệt.
**Nguyên tắc chia:** ai phụ trách module nào thì **báo lỗi + retest** module đó; Trường/Phan **sửa lỗi** (vai Developer); Đăng **cấu hình, duyệt, đóng**. Người sửa **không** tự retest (luật Restrict trên *Retest đạt*).

---

## 1. Tổng quan vai trò trên Jira

| Thành viên | Việc trên Jira | Bằng chứng cô sẽ thấy |
|---|---|---|
| **Đăng** (Admin/PO) | Cấu hình space, workflow 15 trạng thái/18 transition, board 8 cột, Releases; tạo Epic; duyệt bug `NEW → ASSIGNED`, đặt **Priority**; merge bản sửa, chuyển `FIXED → PENDING RETEST`; đóng `VERIFIED → CLOSED`; 7 JQL F1–F7, dashboard, Sprint/burndown, Release; **chạy 17 TC chấp nhận (use case E2E)** | History của workflow, các transition duyệt/đóng, dashboard, burndown, kết quả TC Acceptance |
| **Nguyên** (Tester – Khách hàng) | Reporter + retest bug AUTH, PROD, CART, CHAT, UI; chạy AIO Tests folder `Auth & Catalog & Cart`; log 2 bug mới | Bug do Nguyên tạo, transition `RETEST → VERIFIED/REOPENED` |
| **Quân** (Tester – Nghiệp vụ/Quản trị) | Reporter + retest bug CHK, VIP, VOU, ORD, SHP, ADM; chạy AIO Tests folder `Checkout & Voucher & VIP`, `Orders & Shipper`, `Admin Portal`; log 5 bug mới | Bug do Quân tạo, retest, link `duplicates`/`relates to` |
| **Trường** (Dev/Auto – Khách hàng) | Nhận bug phía khách hàng, sửa trên nhánh `fix/OMNI-<số>`, comment cách sửa, `ASSIGNED → OPEN → FIXED`, đặt Fix version `build-1.1`; đính kèm ảnh fail từ `autotest/reports/screens` | Transition FIXED, commit có mã OMNI, comment kỹ thuật |
| **Phan** (Dev/Auto – Quản trị + Security) | Reporter + retest bug SEC/RBAC; nhận bug phía quản trị và sửa như Trường; chạy AIO Tests folder `Security & RBAC`; log 1 bug mới | Bug SEC do Phan tạo, transition FIXED cho bug admin |

> **Bug đã tạo sẵn (OMNI-10 → OMNI-34):** nếu đều do Đăng tạo, **không xóa tạo lại**. Đổi **Assignee** cho đúng người theo bảng 2, người phụ trách module viết **comment xác nhận tái hiện** (kèm ảnh/response) và là người retest. Nếu space cho phép, sửa luôn trường **Reporter**.

---

## 2. Bug đã có – ai theo dõi và retest

| Bug | Test case liên kết | Phụ trách (retest) |
|---|---|---|
| OMNI-10, 11, 12, 15, 16, 17 | TC_SEC_003…012 | **Phan** |
| OMNI-18, 29 | TC_AUTH_004/007/017/018 | **Nguyên** |
| OMNI-26 | TC_PROD_010, TC_CHK_010 | **Nguyên** |
| OMNI-27, 28 | TC_CART_004, TC_CART_010 | **Nguyên** |
| OMNI-33 | TC_CHAT_001/008 | **Nguyên** |
| OMNI-34 | TC_UI_001/008/017 | **Nguyên** |
| OMNI-13, 14 | TC_CHK_016…019, TC_CART_008, TC_DB_002/003, TC_SEC_007 | **Quân** |
| OMNI-23, 24 | TC_VOU_015/019/024–026, TC_ADM_004, TC_DB_008 | **Quân** |
| OMNI-19 | TC_ORD_010…012 | **Quân** |
| OMNI-20, 21, 22 | TC_SHP_006…011, TC_DB_005 | **Quân** |
| OMNI-30, 31, 32 | TC_ADM_003/009/010/012/017/020, TC_SEC_014 | **Quân** |

Tổng: Nguyên 7 bug · Quân 12 bug · Phan 6 bug.

---

## 3. Bug mới phải log (đang ghi “Cần log Jira” trong Excel)

Mỗi người tự tạo bằng tài khoản của mình, **chạy JQL F3 tìm trùng trước**, viết theo mẫu B2 trong kế hoạch, rồi thay “Cần log Jira (Axx)” trong cột Bug ID của `04_MasterTestSuite.xlsx` bằng mã OMNI thật.

| Lỗi | Nội dung (quan sát được) | Test case | Severity đề xuất | Người log |
|---|---|---|---|---|
| A26 | Thêm giỏ với `quantity: "2"` hai lần → giỏ lưu số lượng sai | TC_CART_009 | Major | **Nguyên** |
| Navbar | Thanh điều hướng trộn nhãn tiếng Anh và tiếng Việt | TC_UI_018 | Minor | **Nguyên** |
| A12 | Đánh giá được đơn chưa hoàn thành; rating 6 trả lỗi CSDL thô | TC_ORD_015, TC_ORD_016 | Major | **Quân** |
| A13 | Gia hạn VIP đặt lại 30 ngày thay vì cộng dồn | TC_CHK_022 | Major | **Quân** |
| A14 | Xóa sản phẩm làm mất dòng hàng của đơn cũ | TC_ADM_015, TC_DB_007 | Critical | **Quân** |
| A15 | Danh sách user trả `total = 0` → phân trang sai | TC_ADM_005 | Medium | **Quân** |
| A29 | Ô tìm user nhận ký tự đặc biệt làm đổi điều kiện lọc / lỗi 500 | TC_ADM_006 | Major | **Quân** |
| A18 | Mật khẩu reset cố định `123456`, lưu dạng rõ | TC_SEC_013 | Major | **Phan** |

Sau bước này: Nguyên 9 bug · Quân 17 bug · Phan 7 bug.

---

## 4. Vòng đời sửa lỗi (để có ≥ 3 bug CLOSED, kèm 1 bug REOPENED)

| Bug | Người sửa (`ASSIGNED → OPEN → FIXED`) | Người retest | Ghi chú |
|---|---|---|---|
| **OMNI-22** (A17) – shipper trả 442 thay vì 404 | **Phan** | **Quân** | Sửa 1 dòng `shipper.js`, dễ retest bằng TC_SHP_009 |
| A15 – `total = 0` khi phân trang user | **Phan** | **Quân** | Thêm `count: 'exact'` vào select |
| A26 – số lượng giỏ hàng sai kiểu | **Trường** | **Nguyên** | Ép kiểu + try/catch trong `cart.js` |
| **OMNI-28** (A9) – Giỏ hiển thị phí vận chuyển sai so với Checkout | **Trường** | **Nguyên** | Sửa `Cart.jsx` theo ngưỡng 500.000đ |

**Tạo một ca REOPENED có chủ đích:** lần retest đầu của A26, Nguyên thử thêm `quantity: "abc"`; nếu còn lỗi → `RETEST → REOPENED` (label `reopened` tự gắn) → Trường sửa lần 2 → retest đạt → CLOSED. Như vậy JQL F4 có dữ liệu.

**Ca rẽ nhánh:** xem mục 9 – đủ 6 nhánh rẽ (NEED MORE INFO, DEFERRED, DUPLICATE, REJECTED, NOT A BUG, WON'T FIX) bằng tình huống có thật trong dự án.

---

## 5. AIO Tests (36 case, cycle `OMNI Cycle build-1.0` và `build-1.1`)

| Folder | Người chạy và ghi kết quả |
|---|---|
| Auth & Catalog & Cart | **Nguyên** |
| Checkout & Voucher & VIP | **Quân** |
| Orders & Shipper | **Quân** |
| Admin Portal | **Quân** (Phan hỗ trợ) |
| Security & RBAC | **Phan** |

Mỗi case Failed: người chạy tự bấm *Add Defect* và link đúng mã OMNI (không tạo bug trùng). Cycle `build-1.1` (retest + hồi quy) do **cùng người** chạy lại sau khi các bug ở mục 4 đã FIXED.

---

## 6. Task trong Epic (mỗi người tự chuyển trạng thái task của mình)

| Epic | Task | Assignee |
|---|---|---|
| Static Review | Review đặc tả, ghi Q1–Q13 | Nguyên (Scribe), Quân |
| Test Plan & Env | Test Plan v1.0; dựng môi trường QA, `seed_qa.sql` | Đăng; Trường + Phan |
| Auth & Catalog & Cart | Thiết kế + thực thi TC AUTH/PROD/CART/CHAT/UI | Nguyên |
| Checkout & Voucher & VIP | Thiết kế + thực thi TC CHK/VIP/VOU | Quân |
| Orders & Shipper | Thiết kế + thực thi TC ORD/SHP | Quân |
| Admin Portal | Thiết kế + thực thi TC ADM | Quân |
| Security & RBAC | RBAC Newman 58 case, TC SEC, đối chiếu DB | Phan |
| Automation | Khung POM + auto UI khách; unit test Jest | Trường |
| Automation | Auto API/Admin, chạy full pytest, xuất report | Phan |
| Reporting | Daily report (mỗi người 1 bản/ngày thực thi) | Cả 5 |
| Reporting | Dashboard, metrics, Test Summary Report | Đăng |

---

## 7. Việc kèm theo ngoài Jira

- **Excel `04_MasterTestSuite.xlsx` – cột Tester (ĐÃ SỬA 2026-12-17, 258/258 TC):** người viết script + người review module.
  - AUTO-UI / AUTO-UNIT → `Trường (Auto) / <owner> review`; AUTO-API (kể cả 58 TC_RBAC) → `Phan (Auto) / <owner> review`; MANUAL → `<owner> (Manual)`.
  - Owner: Nguyên (AUTH, PROD, CART, CHAT, UI) · Quân (CHK, VOU, ORD, SHP, ADM) · Đăng (SEC, DB, NFR, RBAC).
  - Phân bố: Trường 84 · Phan 164 · Manual 10 (Nguyên 7, Quân 1, Đăng 2). Người review phải **thực sự** mở report/ảnh của TC mình review và ghi vào daily report.
- **Ảnh chụp cho `07_Jira/`:** mỗi người chụp 1 bug mình tạo (đủ trường), 1 lịch sử transition; Đăng chụp workflow, board, dashboard, 6 bộ lọc JQL.
- **Comment bằng chứng:** mỗi lần retest ghi build, TC, kết quả, kèm ảnh/response.

## 8. Thứ tự làm

1. Đăng: kiểm tra workflow/board, đổi Assignee các bug cũ theo mục 2.
2. Nguyên, Quân, Phan: log 8 bug mới ở mục 3, cập nhật Excel.
3. Đăng duyệt → ASSIGNED cho Trường/Phan theo mục 4.
4. Trường, Phan sửa → FIXED; Đăng tạo `build-1.1` → PENDING RETEST.
5. Nguyên, Quân retest → VERIFIED/REOPENED; chạy cycle AIO `build-1.1`.
6. Đăng đóng bug, chụp dashboard, viết TSR.

---

## 9. Đủ 6 nhánh rẽ của workflow (tình huống có thật, không bịa lỗi)

| Nhánh | Tình huống trong dự án | Người báo | Người chuyển trạng thái | Kết thúc |
|---|---|---|---|---|
| **NEED MORE INFO** | TC_PROD_004 (lọc danh mục rỗng) bị timeout ở lần chạy full nhưng pass khi chạy lại | Nguyên log bug “Lọc danh mục rỗng đôi khi treo” | Trường (Dev): `OPEN → NEED MORE INFO`, hỏi tần suất, console log, thời điểm | Nguyên bổ sung log → `NEED MORE INFO → OPEN` |
| **NOT A BUG** | Cùng bug trên: Trường tái hiện 10 lần đều nhanh, nguyên nhân là máy chạy full suite quá tải | — | Trường đề xuất, **Đăng (PO)** chốt `OPEN → NOT A BUG`, ghi lý do + ghi vào rủi ro “test không ổn định” | F5 có dữ liệu |
| **REJECTED** | TC_VOU_014/017 fail vì voucher `TODAY` trong seed đã hết hạn (dữ liệu cũ, không phải lỗi phần mềm) | Quân log | Đăng: `OPEN → REJECTED`, comment “chạy lại `seed_qa.sql` trước mỗi vòng” | Bài học kinh nghiệm cho TSR |
| **DUPLICATE** | A14 lộ ra ở 2 TC: TC_ADM_015 (Quân) và TC_DB_007 (Phan) | Phan log từ TC_DB_007 **sau** Quân | Đăng: `OPEN → DUPLICATE`, link `duplicates` tới bug của Quân | Phan comment “chưa chạy F3 trước khi log” → minh họa quy tắc tìm trùng |
| **DEFERRED** | OMNI-10 (A1) – checkout tin `discount_amount`/`shipping_fee` từ client (Critical, sửa lớn, đụng nhiều file) | Phan (từ TC_SEC_005/006) | Đăng: `OPEN → DEFERRED`, ghi “dự kiến build-1.2” | Rủi ro còn lại trong TSR, ảnh hưởng GO/HOLD |
| **WON'T FIX** | Navbar trộn Anh–Việt (TC_UI_018, Minor) | Nguyên | Đăng (PO): `OPEN → WON'T FIX`, lý do “giữ nhãn tiếng Anh theo nhận diện thương hiệu, cập nhật đặc tả” | Ghi vào kiến nghị |

> Ghi chú: “Người chuyển trạng thái” là người **bấm transition trên Jira** → lịch sử issue ghi tên người đó. Mỗi người đều có ít nhất 1 transition khác nhau.

**Thử luật Restrict (chụp ảnh làm bằng chứng):** sau khi Trường chuyển A26 sang FIXED, Đăng đưa lên PENDING RETEST rồi **Trường thử bấm “Retest đạt”** → Jira không hiện nút / báo lỗi → chụp màn hình. Sau đó Nguyên mới retest.

---

## 10. Severity khác Priority (≥ 2 ví dụ có lý do)

| Bug | Severity (Tester đề xuất) | Priority (Đăng – PO quyết) | Lý do |
|---|---|---|---|
| A9 – Giỏ ghi “Miễn phí”, Checkout cộng 30.000đ | Minor | **High** | Chỉ là hiển thị, nhưng khách thấy giá thay đổi ngay lúc trả tiền → mất niềm tin, khiếu nại; sửa 1 dòng nên ưu tiên build-1.1 |
| A13 – Gia hạn VIP đặt lại 30 ngày thay vì cộng dồn | Major | **Low** | Sai nghiệp vụ, nhưng chỉ xảy ra khi khách VIP gia hạn sớm, hiện ít người dùng; có cách vòng (gia hạn khi hết hạn) |
| A14 – Xóa sản phẩm làm mất dòng hàng đơn cũ | Critical | **Highest** | Mất dữ liệu đơn hàng, không khôi phục được |

---

## 11. Sprint, Release, Labels, Linked items

**Sprint (space Scrum) – Đăng tạo, mỗi người kéo task của mình vào Sprint:**

| Sprint | Nội dung | Task chính |
|---|---|---|
| Sprint 1 | GĐ1–3: review tĩnh, Test Plan, môi trường, cấu hình Jira | Nguyên, Quân: review + Q1–Q13 · Trường, Phan: môi trường, smoke · Đăng: Test Plan, Jira |
| Sprint 2 | GĐ4–5: thiết kế TC, khung tự động | Nguyên, Quân: TC theo module · Trường: POM, Jest · Phan: Newman, RBAC |
| Sprint 3 | GĐ6 Round 1 + GĐ7 log bug | Cả nhóm chạy R1, log bug, daily report, phiên thăm dò |
| Sprint 4 | Sửa lỗi, Round 2–3, báo cáo | Trường, Phan sửa · Nguyên, Quân retest · Đăng TSR, slide |

Đăng chụp **Burndown chart** và **Sprint report** cuối mỗi Sprint (dùng cho SV/EV trong TSR).

**Release / Fix version (Đăng):** `build-1.0` (Release khi bắt đầu Round 1) → `build-1.1` (gắn Fix version cho bug Trường/Phan sửa; bấm *Release* khi Round 2 xong) → `build-1.2` (nếu có Round 3; bug DEFERRED đặt vào đây). JQL F6 lấy theo `fixVersion`.

**Labels (người log bug tự gắn):** 1 label module (`auth`, `catalog`, `cart`, `checkout`, `voucher`, `vip`, `order`, `shipper`, `admin`, `chat`, `ui`) + 1 label loại (`functional`, `validation`, `ui`, `security`, `missing`, `data`, `compatibility`). Label `reopened` do luật tự gắn.

**Linked items:** mỗi bug `relates to` task/TC tương ứng (ghi mã TC trong summary hoặc link tới Test Case AIO); bug trùng dùng `duplicates`.

---

## 12. 7 JQL và Dashboard

| Bộ lọc | Mục đích | Người tạo & lưu | Ai dùng hằng ngày |
|---|---|---|---|
| F1 Chờ tôi retest | `PENDING RETEST` + `assignee = currentUser()` | Đăng (share cho nhóm) | Nguyên, Quân, Phan |
| F2 Critical/Major chưa xong | Theo dõi rủi ro | Đăng | Đăng (họp ngắn) |
| F3 Tìm trùng | Trước khi log bug | Đăng | Người log bug |
| F4 Từng bị mở lại | Kiểm tra chất lượng sửa | Đăng | Trường, Phan |
| F5 Kết thúc không sửa | Nhánh rẽ ở mục 9 | Đăng | TSR |
| F6 Sửa trong build-1.1 | Danh sách retest Round 2 | Đăng | Nguyên, Quân |
| F7 Theo module | Đổi label theo module mình | Đăng tạo mẫu `checkout`; Nguyên tạo bản `cart`, Quân bản `order` | Từng người |

**Dashboard (Đăng):** *Filter Results* (F2) · *Two Dimensional Filter Statistics* (Severity × Status; Labels × Status) · *Pie Chart* theo Labels · *Created vs Resolved* · *Sprint Burndown*. Chụp ảnh 2 lần: cuối Round 1 và cuối Round 2.

---

## 13. Đủ các kiểu kiểm thử – ai làm, bằng chứng gì

| Kiểu kiểm thử | Phạm vi / TC | Người làm | Bằng chứng | Ghi Jira |
|---|---|---|---|---|
| Kiểm thử tĩnh (review đặc tả, Q1–Q13) | Review log ≥ 15 dòng | Nguyên (Scribe), Quân; Đăng điều phối | `02_ReviewLog.xlsx` | Epic Static Review; lỗi tĩnh tính DRE |
| Review mã, đo V(G) | `checkout.js`, `vouchers.js` | Trường, Quân | `05_PhanTichKyThuat.docx` | Task trong Epic Automation |
| Smoke 8 ca, đầu mỗi build | SMK_01–08 | Trường (`pytest -m smoke`) | Report HTML theo build | Task mỗi build; smoke fail → bug Blocker |
| Kiểm thử chức năng hộp đen (EP, BVA, bảng QĐ, chuyển trạng thái) | 200 TC trong 13 sheet | Nguyên, Quân thiết kế; Trường, Phan tự động | Excel + `full_report_strict.html` | Bug liên kết TC |
| Kiểm thử chấp nhận (use case E2E) | 17 TC Level Acceptance | **Đăng** | Kết quả Round, ảnh | AIO case “Acceptance” |
| Hộp trắng (Jest: nhánh, MC/DC, coverage) | WB_01–WB_14 | Trường | Ảnh coverage `unit-tests` | Task Automation |
| API + RBAC data-driven | 58 TC_RBAC + TC API | Phan | Newman report | Bug SEC |
| Bảo mật thủ công (IDOR, sửa request) | TC_SEC | Phan | Ảnh Postman, response JSON | Label `security` |
| Đối chiếu UI–DB | TC_DB_001–010 | Phan (TC_DB_006 thủ công bằng SQL) | Kết quả truy vấn | Label `data` |
| Hiệu năng cơ bản | TC_NFR_01 | Phan | Thời gian phản hồi API chính | Task |
| Tương thích trình duyệt | TC_NFR_02 (smoke trên Chrome/Firefox/Edge) | Trường | 3 report smoke | Label `compatibility` |
| Khả dụng / giao diện (thủ công) | TC_NFR_03, 7 TC_UI manual | Nguyên | Checklist + ảnh | Label `ui` |
| Kiểm thử thăm dò (60 phút/phiên) | ≥ 3 phiên | Nguyên (Giỏ/Chat), Quân (Checkout/Voucher), Phan (Admin/RBAC) | Charter theo mẫu B4 | Bug tìm được ghi nguồn “Exploratory” |
| Retest | Bug FIXED trong build-1.1 | Người báo lỗi (Nguyên, Quân, Phan) | AIO cycle build-1.1 | `RETEST → VERIFIED/REOPENED` |
| Hồi quy | Round 2: module bị ảnh hưởng; Round 3: toàn bộ TC High | Phan (tự động), Nguyên/Quân (thủ công) | Report Round 2/3 | Task “Regression build-1.1” |

**AIO Tests chỉ có 36 case:** ghi rõ trong TSR là **tập đại diện** (mỗi folder chọn TC High + TC có bug) để minh họa quản lý thực thi trên Jira; toàn bộ 258 TC được quản lý ở Excel và chạy bằng pytest/Newman.

---

## 14. Checklist chụp ảnh cho `07_Jira/` (để nộp)

- [ ] Workflow: Text view + Diagram (15 trạng thái, 18 transition) – Đăng
- [ ] Luật Restrict bị chặn khi Trường tự retest – Trường
- [ ] Board 8 cột – Đăng
- [ ] 7 bộ lọc đã lưu – Đăng
- [ ] Dashboard (Round 1 và Round 2) – Đăng
- [ ] Burndown + Sprint report – Đăng
- [ ] Release `build-1.1` với danh sách bug – Đăng
- [ ] 1 bug đầy đủ trường do mình log – Nguyên, Quân, Phan (mỗi người 1 ảnh)
- [ ] Lịch sử issue đi hết vòng đời đến CLOSED (≥ 3 bug) – người retest
- [ ] Mỗi nhánh rẽ ở mục 9 (6 ảnh) – người bấm transition
- [ ] AIO cycle build-1.0 và build-1.1 – Nguyên, Quân, Phan theo folder

---

## 15. Trạng thái Jira sau khi Đăng cập nhật (2026-12-17)

- Priority 25 bug theo Severity (Critical→Highest, Major→High, Medium→Medium, Minor→Low); ngoại lệ có comment lý do: **OMNI-28** Medium/High, **OMNI-32** Medium/Low.
- 25 bug đã duyệt `NEW → ASSIGNED`: **Trường** OMNI-10–14, 17, 18, 25–29, 33, 34 · **Phan** OMNI-15, 16, 19–24, 30–32.
- Release: `build-1.0` 14–16/12 (Released) · `build-1.1` 17–24/12; Fix version `build-1.1` cho OMNI-22 và OMNI-28.
- Task OMNI-35 → OMNI-48 dưới 9 Epic, đã giao người (OMNI-37 Test Plan: Done).
- Sprint 1 “Round 1 & sửa lỗi build-1.1” đang chạy 17–24/12, gồm OMNI-10 → OMNI-48.
- 9 Epic ở In Progress; Đăng chuyển Epic sang Done khi các Task con đã Done.
- Workflow đã có: Restrict (separation of duties OPEN→FIXED) trên *Retest đạt*; gắn label `reopened` trên *Retest không đạt* và *Mở lại*.

**Việc tiếp theo của thành viên:** tự chuyển Task của mình; Trường/Phan bấm `ASSIGNED → OPEN` các bug được giao (ưu tiên OMNI-28, OMNI-22); Nguyên/Quân/Phan log 8 bug mới ở mục 3.
