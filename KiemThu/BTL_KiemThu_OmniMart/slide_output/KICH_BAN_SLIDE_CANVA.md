# KỊCH BẢN SLIDE CANVA – BÁO CÁO KIỂM THỬ OMNIMART (bản sửa, 2026-12-17)

> **Yêu cầu cho Codex**
> - Làm **15 slide** theo đúng nội dung dưới đây, mỗi slide tối đa 5 ý, mỗi ý ≤ 15 từ; phần chi tiết đưa vào **Ghi chú trình bày** (speaker notes).
> - **Chỉ dùng số liệu trong file này**, không tự thêm/làm tròn số. Số liệu đánh dấu ⟳ phải cập nhật lại ngay trước khi nộp (nhóm còn đang chạy Round 2).
> - Ảnh chụp màn hình Jira/AIO để **khung trống có nhãn** “[Ảnh: …]” – nhóm tự chèn ảnh thật, không dùng ảnh minh họa giả.
> - Phong cách: nền sáng, 1 màu nhấn (xanh teal giống AIO/Jira), font sans-serif, biểu đồ đơn giản, không dùng icon trang trí thừa.
> - Cô chấm **Jira** nhiều nhất → slide 9–12 là trọng tâm, trình bày kỹ và có ảnh thật.

---

## Slide 1 — Kiểm thử hệ thống OmniMart
**Tiêu đề phụ:** Bài tập lớn INT1401 – Kiểm thử và Đảm bảo chất lượng phần mềm · Nhóm 6
- Hệ thống thương mại điện tử thời trang thể thao
- Phạm vi: WebClient, WebAdmin, Backend API
- Thành viên: Đặng Hải Đăng (Test Lead/PO) · Chí Nguyên · Hà Doãn Quân · Lê Quang Trường · Nguyễn Phan Anh

[Ảnh: trang chủ WebClient OmniMart]

## Slide 2 — Phân công nhóm
| Thành viên | Vai trò | Phụ trách |
|---|---|---|
| Đăng | Test Lead / Admin Jira / PO | Test Plan, cấu hình Jira & AIO, duyệt – đóng bug, 17 TC chấp nhận, TSR |
| Nguyên | Tester phía khách hàng | AUTH, PROD, CART, CHAT, UI – log & retest bug |
| Quân | Tester nghiệp vụ / quản trị | CHK, VIP, VOU, ORD, SHP, ADM – log & retest bug |
| Trường | Dev / Automation (khách hàng) | Selenium POM, Jest hộp trắng, smoke, sửa bug phía khách |
| Phan | Dev / Automation (quản trị + bảo mật) | API pytest, Newman RBAC, SEC/DB, sửa bug phía quản trị |

Ghi chú trình bày: người sửa lỗi không tự retest – Jira chặn bằng luật separation of duties (slide 10).

## Slide 3 — Mục tiêu kiểm thử
- Kiểm tra luồng mua hàng và quản trị chính
- Đúng giá, phí ship, voucher, VIP, tồn kho
- Phát hiện lỗi phân quyền, bảo mật, toàn vẹn dữ liệu
- Kiểm tra giao diện, tương thích trình duyệt, hồi quy
- Mọi lỗi có bằng chứng và được theo dõi trên Jira

## Slide 4 — Phạm vi và môi trường
- WebClient (React) `localhost:5174` · WebAdmin (React) `localhost:5173`
- Backend Node.js/Express `localhost:3000`
- Supabase/PostgreSQL + bộ dữ liệu QA `seed_qa.sql`
- Build kiểm thử: `build-1.0` (Round 1) → `build-1.1` (sửa lỗi, Round 2)
- Ngoài phạm vi: Mobile App, kiểm thử tải quy mô lớn

Ghi chú trình bày: Mobile dùng chung backend nên rủi ro nghiệp vụ được kiểm một phần qua API.

## Slide 5 — Quy trình và kỹ thuật
- Quy trình 8 bước trong **mô hình W**: kiểm thử tĩnh trước, động sau
- Kiểm thử tĩnh: review đặc tả, ghi 13 câu hỏi làm rõ (Q1–Q13)
- Hộp đen: phân vùng tương đương, giá trị biên, bảng quyết định, chuyển trạng thái
- Hộp trắng: bao phủ nhánh, MC/DC cho `POST /vouchers/apply`
- Ưu tiên rủi ro: checkout, đơn hàng, bảo mật, phân quyền

**Ví dụ minh họa (đặt thành 3 thẻ nhỏ):**
- Biên phí ship: 499.999đ → 30.000đ; 500.000đ → miễn phí
- Biên voucher MIN300: 299.999đ bị từ chối; 300.000đ giảm 30.000đ
- Chuyển trạng thái đơn: completed không được quay về pending

## Slide 6 — Công cụ và tự động hóa
- Selenium + pytest, Page Object Model – kiểm thử UI
- pytest + Postman/Newman – API, ma trận RBAC 58 ca, đối chiếu DB
- Jest + Supertest – hộp trắng 14 ca (WB_01–WB_14)
- Jira + AIO Tests – quản lý bug, test case, cycle thực thi
- Thủ công: bố cục, khả dụng, kiểm thử thăm dò

Ghi chú trình bày: script dùng `xfail(strict=True)` – test chỉ Pass khi kết quả đúng như Expected Result, tránh “pass giả”.

## Slide 7 — Kết quả Round 1 (build-1.0) ⟳
**Tổng 280 test case:**
| Bộ | Số TC | Pass | Fail |
|---|---|---|---|
| Master Test Suite (13 phân hệ) | 200 | 138 | 62 |
| Smoke | 8 | 8 | 0 |
| Ma trận RBAC (Newman) | 58 | 48 | 10 |
| Hộp trắng (Jest) | 14 | 11 | 3 |
| **Tổng** | **280** | **205 (73,2%)** | **75** |

Hình: biểu đồ cột Pass/Fail theo phân hệ: AUTH 14/4 · PROD 13/1 · CART 6/4 · CHK 18/6 · VOU 21/5 · ORD 13/5 · SHP 7/5 · ADM 12/10 · CHAT 6/2 · SEC 5/11 · UI 14/4 · DB 5/5 · NFR 4/0.

Ghi chú trình bày: SEC và ADM có tỉ lệ Fail cao nhất → đúng với rủi ro đã ưu tiên. Smoke đạt 8/8 nên build đủ ổn định để kiểm thử sâu.

## Slide 8 — Lỗi phát hiện ⟳
**31 bug trên Jira** (25 bug Round 1 + 6 bug mới log ngày 17/12):
- Theo Severity: Critical 7 · Major 15 · Medium 7 · Minor 2
- Checkout & dữ liệu: giả mạo `discount_amount`, không trừ tồn kho, xóa SP làm mất dòng hàng đơn cũ
- Bảo mật: IDOR xem đơn/địa chỉ người khác, vai trò không đúng vẫn gọi được API
- Đơn hàng & shipper: chuyển trạng thái ngược, claim đơn đã hủy, trả 442 thay vì 404
- Voucher & thời gian: lệch múi giờ UTC/UTC+7, không validate đầu vào

Hình: donut theo Severity (Critical 7 / Major 15 / Medium 7 / Minor 2).

Ghi chú trình bày: còn 2–3 bug đang chờ log (A26 giỏ hàng, A18 mật khẩu reset, Navbar) ⟳.

## Slide 9 — Cấu hình Jira (project OMNI)
- Workflow Bug **15 trạng thái**, 19 transition, đủ nhánh rẽ
- Board 8 cột, Epic theo module (9 Epic), Task giao từng người
- Sprint 1 “Round 1 & sửa lỗi build-1.1” (17–24/12)
- Release `build-1.0` (đã phát hành) → `build-1.1` (Fix version bug đã sửa)
- Trường **Severity** riêng, Priority do PO quyết

[Ảnh: sơ đồ workflow 15 trạng thái] [Ảnh: board 8 cột]

## Slide 10 — Vòng đời bug và luật kiểm soát
**Luồng chính:** NEW → ASSIGNED → OPEN → FIXED → PENDING RETEST → RETEST → VERIFIED → CLOSED
**Nhánh rẽ:** REOPENED · NEED MORE INFO · DUPLICATE · REJECTED · NOT A BUG · DEFERRED · WON'T FIX
- Luật separation of duties: người bấm FIXED **không được** bấm “Retest đạt”
- Retest không đạt / Mở lại → tự gắn label `reopened`
- Mỗi nhánh rẽ có tình huống thật (vd. voucher TODAY hết hạn do seed cũ → REJECTED)

[Ảnh: Jira chặn khi người sửa tự retest] [Ảnh: lịch sử 1 bug đi hết vòng đời] ⟳

## Slide 11 — Severity khác Priority
| Bug | Severity (Tester) | Priority (PO) | Lý do |
|---|---|---|---|
| OMNI-28 – Giỏ ghi “Miễn phí”, Checkout cộng 30.000đ | Medium | High | Khách thấy giá đổi lúc trả tiền → mất niềm tin; sửa nhanh |
| OMNI-32 – Thiếu sửa/xóa danh mục | Medium | Low | Có cách làm vòng, ít dùng |
| OMNI-49 – Xóa SP làm mất dòng hàng đơn cũ | Critical | Highest ⟳ | Mất dữ liệu đơn, không khôi phục được |

Ghi chú trình bày: Severity đo mức hỏng của hệ thống, Priority đo mức cần sửa trước – do PO quyết, có comment lý do trên Jira.

## Slide 12 — Theo dõi: JQL, Dashboard, AIO Tests
- 7 bộ lọc JQL: chờ retest, Critical/Major chưa xong, tìm trùng, từng bị mở lại, kết thúc không sửa, sửa trong build-1.1, theo module
- Dashboard: Severity × Status, Labels × Status, Created vs Resolved, Sprint Burndown
- AIO Tests: 36 case đại diện, 5 folder, cycle `OMNI Cycle build-1.0`; case Failed link đúng mã bug
- Kết quả AIO build-1.0: 10 Passed · 26 Failed ⟳

[Ảnh: dashboard] [Ảnh: cycle AIO]

Ghi chú trình bày: AIO là tập đại diện để minh họa quản lý thực thi trên Jira; toàn bộ 280 TC được quản lý ở Excel và chạy bằng pytest/Newman/Jest.

## Slide 13 — Hạn chế và rủi ro
- Kết quả phụ thuộc dữ liệu seed QA (vd. voucher theo ngày hết hạn)
- Một số test UI không ổn định khi chạy full suite (timeout)
- Ca bố cục, khả dụng cần kiểm tra thủ công
- AIO chỉ chứa 36 case đại diện
- Pass chỉ chứng minh trong phạm vi đã kiểm, không chứng minh hết lỗi

## Slide 14 — Round 2 và kế hoạch tiếp theo ⟳
- build-1.1: sửa OMNI-22, OMNI-28 và 2 bug mới (A15, A26)
- Retest bởi người báo lỗi; hồi quy module bị ảnh hưởng
- Cycle AIO `build-1.1` so sánh với build-1.0
- OMNI-10 (giả mạo giảm giá) DEFERRED sang build-1.2 – sửa lớn

Ghi chú trình bày: cập nhật số bug CLOSED/REOPENED và kết quả cycle build-1.1 trước khi nộp.

## Slide 15 — Kết luận
- build-1.0 còn lỗi ảnh hưởng tiền, dữ liệu và quyền truy cập
- 7 bug Critical, chủ yếu ở checkout, IDOR, toàn vẹn dữ liệu
- Ưu tiên sửa Critical/High, retest và hồi quy sau mỗi bản sửa
- Giữ seed QA thống nhất, lưu bằng chứng trên Jira
- **Đề xuất: HOLD** – chưa phát hành đến khi lỗi Critical được sửa và retest đạt

---

### Số liệu gốc (để Codex đối chiếu, không đưa nguyên vào slide)
- Nguồn: `04_MasterTestSuite.xlsx` (đếm cột Kết quả từng sheet, 2026-12-17), Jira project OMNI (truy vấn 2026-12-17), `07_Jira/AIO_Tests_OMNI_Execution_Report.md`.
- Bug mới 17/12 (do Quân log): OMNI-49 (A14), OMNI-50 (A12), OMNI-51 (A13), OMNI-52 (A15), OMNI-53 (A29), OMNI-54 (voucher TODAY).
- Trạng thái bug 17/12: 25 ASSIGNED, 6 NEW, chưa có bug CLOSED.
