---
buoc: B1
cum: CHUNG
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Đặng Hải Đăng
---

# Bản nháp B1 – Thông tin hệ thống, Epic cụm, Nhật ký quyết định

> Ghi chú định dạng: mỗi work item trình bày đầy đủ 6 mục `Work type | Summary | Trường = giá trị | Parent | Labels | Description` theo khuôn Prompt B1, bảng D3 và `HoSo_N07/jira/jira_config.md`.

---

## 1. Bảy Epic cụm (C1 – C7)

### Work item 1 – Epic C1
- **Work type:** Epic
- **Summary:** `[C1] Tài khoản & phân quyền`
- **Trường = giá trị:** `Assignee = Trường Lê Quang` (Lê Quang Trường)
- **Parent:** —
- **Labels:** `c1`
- **Description:**
 Phạm vi cụm C1 (theo `HoSo_N07/cau_hinh_nhom.md` mục 2 và mục D2 sổ tay):
 - Đăng nhập, đăng ký, hồ sơ, ảnh đại diện (` chức năng tương ứng đăng nhập, ` chức năng tương ứng`, ` chức năng tương ứng hồ sơ cá nhân, ` chức năng tương ứng`).
 - Quản lý người dùng, khoá/mở tài khoản, đổi vai trò (trang quản lý người dùng, trang quản lý người dùng/:id/toggle-active`, trang quản lý người dùng/:id/role`).
 - Chặn `customer` truy cập WebAdmin; nhân viên chỉ vào được chức năng đúng vai trò.
 - Dải mã nghiệp vụ: `YC-101…`, `US-101…`, `LN-101…`, `NV-101…`, `KB-101…`, `PT-101…`, `TC-101…`, `DL-101…`, `BUG-101…`.

### Work item 2 – Epic C2
- **Work type:** Epic
- **Summary:** `[C2] Sản phẩm, danh mục, yêu thích`
- **Trường = giá trị:** `Assignee = Hà Doãn Quân` (Hà Doãn Quân)
- **Parent:** —
- **Labels:** `c2`
- **Description:**
 Phạm vi cụm C2 (theo `HoSo_N07/cau_hinh_nhom.md` mục 2 và mục D2 sổ tay):
 - Trang chủ, chi tiết sản phẩm, danh mục, xem danh sách yêu thích (trang chủ, chức năng xem danh sách sản phẩm, chức năng xem danh sách sản phẩm/:id`, ` chức năng tương ứng`).
 - Quản trị sản phẩm, biến thể và danh mục trên WebAdmin (trang quản lý sản phẩm, trang quản lý sản phẩm/:id`, chức năng quản lý biến thể sản phẩm, chức năng quản lý biến thể sản phẩm, trang quản lý danh mục).
 - Dải mã nghiệp vụ: `YC-201…`, `US-201…`, `LN-201…`, `NV-201…`, `KB-201…`, `PT-201…`, `TC-201…`, `DL-201…`, `BUG-201…`.

### Work item 3 – Epic C3
- **Work type:** Epic
- **Summary:** `[C3] Giỏ hàng & đặt hàng`
- **Trường = giá trị:** `Assignee = Chí Nguyên` (Trương Nguyễn Chí Nguyên)
- **Parent:** —
- **Labels:** `c3`
- **Description:**
 Phạm vi cụm C3 (theo `HoSo_N07/cau_hinh_nhom.md` mục 2 và mục D2 sổ tay):
 - Giỏ hàng lưu trên bộ nhớ trình duyệt (giỏ hàng lưu trên trình duyệt), trang thanh toán, sổ địa chỉ, tính phí ship và đặt hàng (chức năng địa chỉ giao hàng, trang thanh toán).
 - Dải mã nghiệp vụ: `YC-301…`, `US-301…`, `LN-301…`, `NV-301…`, `KB-301…`, `PT-301…`, `TC-301…`, `DL-301…`, `BUG-301…`.

### Work item 4 – Epic C4
- **Work type:** Epic
- **Summary:** `[C4] Voucher`
- **Trường = giá trị:** `Assignee = Hà Doãn Quân` (Hà Doãn Quân)
- **Parent:** —
- **Labels:** `c4`
- **Description:**
 Phạm vi cụm C4 (theo `HoSo_N07/cau_hinh_nhom.md` mục 2 và mục D2 sổ tay):
 - Xem danh sách voucher khả dụng, áp dụng mã giảm giá khi thanh toán (trang danh sách mã giảm giá/list`, chức năng áp dụng mã giảm giá).
 - Quản trị voucher trên WebAdmin (trang quản lý mã giảm giá, trang quản lý mã giảm giá/:id`).
 - Dải mã nghiệp vụ: `YC-401…`, `US-401…`, `LN-401…`, `NV-401…`, `KB-401…`, `PT-401…`, `TC-401…`, `DL-401…`, `BUG-401…`.

### Work item 5 – Epic C5
- **Work type:** Epic
- **Summary:** `[C5] Vòng đời đơn hàng`
- **Trường = giá trị:** `Assignee = Hải Đăng Đặng` (Đặng Hải Đăng)
- **Parent:** —
- **Labels:** `c5`
- **Description:**
 Phạm vi cụm C5 (theo `HoSo_N07/cau_hinh_nhom.md` mục 2 và mục D2 sổ tay):
 - Lịch sử đơn, chi tiết đơn và huỷ đơn phía khách hàng (trang danh sách đơn hàng, trang chi tiết đơn hàng, trang chi tiết đơn hàng/status`).
 - Quản trị đơn hàng và dashboard tổng quan trên WebAdmin (trang quản lý đơn hàng, trang quản lý đơn hàng/:id/status`, trang Tổng quan quản trị).
 - Cổng giao vận cho shipper (danh sách đơn chờ giao của shipper, ` chức năng tương ứng danh sách đơn hàng/my-deliveries`, ` chức năng tương ứng chi tiết đơn hàng/claim`, ` chức năng tương ứng chi tiết đơn hàng/complete`).
 - Dải mã nghiệp vụ: `YC-501…`, `US-501…`, `LN-501…`, `NV-501…`, `KB-501…`, `PT-501…`, `TC-501…`, `DL-501…`, `BUG-501…`.

### Work item 6 – Epic C6
- **Work type:** Epic
- **Summary:** `[C6] VIP`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn` (Nguyễn Phan Anh)
- **Parent:** —
- **Labels:** `c6`
- **Description:**
 Phạm vi cụm C6 (theo `HoSo_N07/cau_hinh_nhom.md` mục 2 và mục D2 sổ tay):
 - Nâng cấp/gia hạn gói VIP (` chức năng tương ứng`).
 - Hiển thị và áp dụng giá VIP trên trang ưu đãi, trang chi tiết sản phẩm và trang thanh toán.
 - Dải mã nghiệp vụ: `YC-601…`, `US-601…`, `LN-601…`, `NV-601…`, `KB-601…`, `PT-601…`, `TC-601…`, `DL-601…`, `BUG-601…`.

### Work item 7 – Epic C7
- **Work type:** Epic
- **Summary:** `[C7] Đánh giá & chat hỗ trợ`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn` (Nguyễn Phan Anh)
- **Parent:** —
- **Labels:** `c7`
- **Description:**
 Phạm vi cụm C7 (theo `HoSo_N07/cau_hinh_nhom.md` mục 2 và mục D2 sổ tay):
 - Đánh giá sản phẩm từ đơn hàng (chức năng đánh giá sản phẩm, chức năng đánh giá sản phẩm/:id`).
 - Chat hỗ trợ trực tuyến giữa khách hàng và CSKH/Admin (` chức năng tương ứng sách phiên hỗ trợ, ` chức năng tương ứng`, ` chức năng tương ứng`).
 - Dải mã nghiệp vụ: `YC-701…`, `US-701…`, `LN-701…`, `NV-701…`, `KB-701…`, `PT-701…`, `TC-701…`, `DL-701…`, `BUG-701…`.

---

## 2. Tài liệu [DOC-01] Thông tin hệ thống và phân công

### Work item 8 – DOC-01
- **Work type:** Tài liệu
- **Summary:** `[DOC-01] Thông tin hệ thống và phân công`
- **Trường = giá trị:** `Loại tài liệu = Thông tin hệ thống`; `Assignee = Chí Nguyên`
- **Parent:** —
- **Labels:** —
- **Description:**

 **1. Hệ thống và phiên bản**
 - Tên hệ thống: **OmniMart** – Sàn thương mại điện tử Thời trang (mô hình Single-Vendor, theo `OmniMart_BTL-main/README.md`).
 - Mã phiên bản (commit): `1ff9c9c` (lấy bằng `git log -1 --format=%h` tại thư mục gốc do `OmniMart_BTL-main/` không có lịch sử git riêng).
 - Thành phần trong phạm vi (theo mục D2 và `OmniMart_BTL-main/README.md`):
 - Backend dịch vụ hệ thống (`OmniMart_BTL-main/MobileApp/backend`): Express 5, cơ sở dữ liệu PostgreSQL, phiên đăng nhập 7 ngày, mã hoá mật khẩu (cổng `3000`).
 - Web khách hàng (`OmniMart_BTL-main/WebClient`): React 19 + Vite 8 (cổng `5174`).
 - Web quản trị + cổng shipper (`OmniMart_BTL-main/WebAdmin`): React 19 + Vite 8 (cổng `5173`).

 **2. Nguồn**
 - Kho lưu trữ làm việc của nhóm (Git): `https:/ chức năng tương ứng.com/dang123456djads/OmniMart-Th-i-Trang-Th-Thao-Cao-C-p.git`.
 - Đường dẫn GitHub trong `OmniMart_BTL-main/README.md`: không có (tệp README không ghi URL kho nguồn gốc).
 - Không gian Jira quản lý hồ sơ: `https:/ chức năng tương ứng.atlassian.net` (Space: `OmniMart`, khoá: `OMNI`, team-managed Scrum).

 **3. Phạm vi tổng quát**
 - **Trong phạm vi kiểm thử:** Web khách hàng (WebClient), Web quản trị + cổng shipper (WebAdmin), và các chức năng dịch vụ Backend dịch vụ hệ thống mà hai giao diện web gọi (chi tiết tại mục D2 của sổ tay).
 - **Ngoài phạm vi kiểm thử (theo quyết định D1 Q1):** Ứng dụng di động (`OmniMart_BTL-main/Ứng dụng di động – React Native / Expo) và các chức năng dịch vụ chỉ mobile dùng (giỏ hàng lưu phía máy chủ, ` chức năng tương ứng`, trang quản trị WebAdminphân hệ gian hàngs*`, chức năng quản lý đơn hàng, chức năng quên mật khẩu, chức năng duyệt yêu cầu đặt lại mật khẩu, chức năng danh sách yêu thích, dịch vụ nghiệp vụ tương ứng, chat theo sản phẩm, nhánh checkout lấy giỏ từ CSDL).
 - **Phạm vi xử lý lỗi (theo D1 Q4):** Chỉ phát hiện, ghi nhận và phân loại lỗi qua một lượt chạy L1; không sửa mã sản phẩm và không chạy kiểm thử lại sau sửa.

 **4. Môi trường**
 - Hệ điều hành: Windows.
 - Trình duyệt kiểm thử: Chrome.
 - Cơ sở dữ liệu: Mỗi thành viên dựng một project **cơ sở dữ liệu (PostgreSQL)** riêng từ → → (kèm cấp quyền `service_role` cho backend) để tránh xung đột khi reset dữ liệu trước mỗi buổi chạy.
 - Tài khoản seed dùng chung trong môi trường test: theo (mật khẩu `123456`; không ghi thông tin cá nhân thật).

 **5. Công cụ**
 - Kiểm thử tự động giao diện (E2E): **Selenium WebDriver (Python) + pytest**, áp dụng mẫu **Page Object Model**, xuất báo cáo `--junitxml`.
 - Kiểm thử hộp trắng & đo phủ mã nguồn backend: **Jest + supertest** (`npx jest --coverage`).
 - Quản lý hồ sơ kiểm thử và lỗi: **Jira** (kết nối AI agent qua connector Atlassian, không dùng ứng dụng quản lý kiểm thử bên thứ ba trên Marketplace).

 **6. Bảng phân công (Nhóm 07)**

 | Họ tên | Cụm | Dải mã theo A3 | Việc thêm |
 |---|---|---|---|
 | Đặng Hải Đăng | C5 | `YC-501…`, `US-501…`, `TC-501…`, `BUG-501…` | Trưởng nhóm, chủ space Jira (G0.6–G0.7); B3 (Kế hoạch & Rủi ro); B16 (Rà soát cuối) |
 | Lê Quang Trường | C1 | `YC-101…`, `US-101…`, `TC-101…`, `BUG-101…` | Test Lead; B9 (Thủ tục chạy); duyệt lỗi B11; B15 (Báo cáo tổng kết) |
 | Trương Nguyễn Chí Nguyên | C3 | `YC-301…`, `US-301…`, `TC-301…`, `BUG-301…` | B1 (Thông tin, Epic, Nhật ký QĐ); chủ biên đặc tả & kiểm US toàn nhóm B2d; B14 (Ma trận truy vết) |
 | Hà Doãn Quân | C2, C4 | `YC-201…trang chủ401…`, `US-201…trang chủ401…`, `TC-201…trang chủ401…`, `BUG-201…trang chủ401…` | B12 (Kiểm thử tự động Selenium Python Page Object) |
 | Nguyễn Phan Anh | C6, C7 | `YC-601…trang chủ701…`, `US-601…trang chủ701…`, `TC-601…trang chủ701…`, `BUG-601…trang chủ701…` | B7 (Kiểm thử hộp trắng Jest); B13 (Chỉ số & cập nhật rủi ro) |

---

## 3. Tài liệu [DOC-00] Nhật ký quyết định

### Work item 9 – DOC-00
- **Work type:** Tài liệu
- **Summary:** `[DOC-00] Nhật ký quyết định`
- **Trường = giá trị:** `Loại tài liệu = Nhật ký quyết định`; `Assignee = Chí Nguyên`
- **Parent:** —
- **Labels:** —
- **Description:**
 Tổng hợp các quyết định đã chốt của Nhóm 07 (nguồn: mục D1 của `testing-deliverables-workflow-v2.md`, `HoSo_N07/cau_hinh_nhom.md` mục 3–7 và `HoSo_N07/jira/jira_config.md`):

 | Mã | Nội dung | Quyết định | Ngày |
 |---|---|---|---|
 | Q1 | Phạm vi kiểm thử Mobile App | Không kiểm thử Mobile App (Ứng dụng di động) và các chức năng dịch vụ chỉ mobile gọi; vẫn kiểm thử Backend dịch vụ hệ thống (`MobileApp/backend`) cho các chức năng dịch vụ WebClient/WebAdmin sử dụng (căn cứ: D1 Q1, quét lời gọi dịch vụ hệ thống hai web). | 19/12/2026 |
 | Q2 | Công cụ & mẫu kiểm thử tự động giao diện | Dùng Selenium WebDriver với Python + pytest, bắt buộc áp dụng mẫu thiết kế Page Object Model (căn cứ: nhóm loại `web_selenium`, D1 Q2). | 19/12/2026 |
 | Q3 | Kiểm thử hộp trắng và bộ mẫu | Bộ mẫu chỉ để tham khảo khung nội dung; kiểm thử hộp trắng làm theo mã nguồn thực tế (JavaScript) bằng Jest + supertest và báo cáo coverage (không dùng C++, căn cứ: D1 Q3). | 19/12/2026 |
 | Q4 | Phạm vi xử lý lỗi và số lượt chạy | Chỉ phát hiện và ghi nhận lỗi qua 1 lượt chạy L1; không sửa mã sản phẩm, không chạy lại sau sửa; dùng workflow Bug rút gọn (trạng thái cuối lỗi hợp lệ là `CONFIRMED`); các chỉ số sửa lỗi (thời gian sửa, DRE, tỷ lệ mở lại) ghi "không áp dụng" (căn cứ: D1 Q4). | 19/12/2026 |
 | Q5 | Nơi lưu trữ toàn bộ sản phẩm hồ sơ | Ghi toàn bộ đầu ra kiểm thử vào Jira theo mô hình dữ liệu D3 (16 work type), mã tự động lưu trên Git (căn cứ: D1 Q5). | 19/12/2026 |
 | Q6 | Tổ chức User Story (yêu cầu GV) | Epic = cụm chức năng C1–C7; Story = mục tiêu của một vai/nhóm vai có cùng quyền (Parent = Epic cụm), khởi điểm 28 Story ở `cau_hinh_nhom.md` mục 9.2; không tạo Story riêng theo vai "Admin" hay thuộc tính "Bảo mật"; mỗi Story có 3–6 AC dạng Cho trước/Khi/Thì trích YC/LN; không dùng Story point (căn cứ: D1 Q6). | 19/12/2026 |
 | Q7 | Kỳ kiểm thử và các mốc tiến độ | Bắt đầu `19/12/2026`, nộp `20/12/2026`; mốc hoàn thành: B3 trước `22:00 19/12/2026`, B6 trước `10:00 20/12/2026`, B10 trước `16:00 20/12/2026` (căn cứ: `cau_hinh_nhom.md` mục 3). | 19/12/2026 |
 | Q8 | Quy ước mức tin cậy yêu cầu | 4 mức: `Có tài liệu` (README/CNPM ghi rõ), `Phỏng đoán` (chỉ đọc từ mã nguồn – không làm căn cứ báo lỗi), `Suy ra từ hành vi` (quan sát hệ thống chạy ≥ 1 lần), `Đã kiểm chứng` (thử lặp có chủ đích ≥ 2 lần) (căn cứ: `cau_hinh_nhom.md` mục 4). | 19/12/2026 |
 | Q9 | Tiêu chuẩn bắt đầu, tạm dừng và hoàn thành | Bắt đầu chạy khi `TC-000` đạt và `DOC-03` được cả nhóm duyệt; tạm dừng khi `TC-000` không đạt hoặc > 30% ca đã chạy bị chặn; hoàn thành khi chạy 100% ca ưu tiên Cao, ≥ 95% tổng ca, 100% ca Không đạt có Bug/lý do, mọi Bug Nghiêm trọng có bằng chứng & Test Lead xác nhận, phủ nhánh trung bình bộ hàm hộp trắng ≥ 80% (căn cứ: `cau_hinh_nhom.md` mục 5). | 19/12/2026 |
 | Q10 | Bộ hàm hộp trắng (Jest) | Chốt 5 hàm: `WB-F01` (chức năng áp dụng mã giảm giá), `WB-F02` (chức năng đặt hàng), `WB-F03` (chức năng giao hàng của shipper), `WB-F04` (chức năng giao hàng của shipper), `WB-F05` (chức năng quản lý đơn hàng) (căn cứ: `cau_hinh_nhom.md` mục 6). | 19/12/2026 |
 | Q11 | Cấu hình chạy Selenium | Python + pytest + Selenium WebDriver (Page Object), chạy trên trình duyệt Chrome, chạy lặp **5 lần** mỗi kịch bản để kết luận ổn định, báo cáo `--junitxml` không thêm plugin (căn cứ: `cau_hinh_nhom.md` mục 7). | 19/12/2026 |
 | Q12 | Cấu hình Jira và hình thức nộp cho GV | Space `OMNI` trên `https:/ chức năng tương ứng.atlassian.net` (team-managed Scrum, gói Free); yêu cầu nộp của giảng viên: chỉ nộp link Jira (căn cứ: `jira_config.md` mục A & C). | 19/12/2026 |
 | Q13 | Gọi dịch vụ hệ thống trực tiếp trong phiên khám phá | Người khám phá được dùng Invoke-RestMethod trong PowerShell để gọi Backend dịch vụ hệ thống với phiên đăng nhập lấy khi đăng nhập tài khoản seed, khi ý tưởng thử không làm được qua giao diện. Không chép phiên đăng nhập vào ghi chép hay ảnh. Test Lead Đặng Hải Đăng quyết định (câu hỏi 2 mục 7 hiến chương C5, áp dụng từ phiên P-C5-2). | 19/12/2026 |

---

## Tự kiểm cuối bản nháp (theo Prompt B1 & D5 mục 12)

| # | Tiêu chí kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đủ 9 work item (7 Epic C1–C7, DOC-01, DOC-00) | Đạt | 7 Epic + 2 Tài liệu |
| 2 | Mỗi Epic có Assignee đúng theo `cau_hinh_nhom.md` mục 1 và tên hiển thị Jira ở `jira_config.md` | Đạt | Đã đối chiếu đủ 7 Epic |
| 3 | DOC-01 đủ 6 mục (Hệ thống & phiên bản, Nguồn, Phạm vi, Môi trường, Công cụ, Bảng phân công) | Đạt | Đủ 6/6 mục; commit thật `1ff9c9c` |
| 4 | DOC-00 có bảng Q1–Q6 (D1) và các quyết định từ `cau_hinh_nhom.md` mục 3–7 | Đạt | Q1–Q12 đầy đủ |
| 5 | Đúng hệ mã A3, đúng tên work type & trường D3/D6 (`Tài liệu`, `Loại tài liệu`) | Đạt | `[C1]`–`[C7]`, `[DOC-01]`, `[DOC-00]` |
| 6 | Không đưa MSSV, email cá nhân, số điện thoại lên Jira; không đưa Mobile App vào phạm vi kiểm | Đạt | Đã kiểm tra |
| 7 | Khối trạng thái đầu tệp đúng chuẩn (`buoc: B1`, `cum: CHUNG`, `trang_thai: CHO_RA_SOAT`) | Đạt | Sẵn sàng cho Đăng rà soát |

### Nguồn đã đọc
- `HoSo_N07/toi.local.md`
- `HoSo_N07/cau_hinh_nhom.md` (mục 1–9)
- `HoSo_N07/jira/jira_config.md` (mục A–C)
- `OmniMart_BTL-main/README.md`
- `testing-deliverables-workflow-v2.md` (mục A3, B1, D1, D2, D3, D5, D6)
- Lệnh Git: `git log -1 --format=%h` (`1ff9c9c`), `git remote get-url origin`

### Câu hỏi cần chốt
- Không có. (Mọi thông tin truy cập Jira, phân công, ngày mốc và hình thức nộp cho giảng viên đều đã được chốt trong `cau_hinh_nhom.md` và `jira_config.md`.)