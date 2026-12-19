---
buoc: B2d
cum: CHUNG
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# Bản nháp B2d – Đặc tả yêu cầu toàn nhóm `[DOC-02]`

---

## Work item – DOC-02

- **Work type:** Tài liệu
- **Summary:** `[DOC-02] Đặc tả yêu cầu v1.0`
- **Trường = giá trị:** `Loại tài liệu = Đặc tả`; `Assignee = Chí Nguyên`
- **Parent:** —
- **Labels:** —
- **Description:**

  ### 1. Giới thiệu và cơ sở
  - **Hệ thống:** OmniMart – Sàn thương mại điện tử Thời trang (mô hình Single-Vendor), phiên bản gốc commit `1ff9c9c` (repo nhóm: `OmniMart-Th-i-Trang-Th-Thao-Cao-C-p`).
  - **Thành phần trong phạm vi:** WebClient (`http://localhost:5174`, React 19 + Vite 8), WebAdmin & Cổng Shipper (`http://localhost:5173`, React 19 + Vite 8), và Backend API (`http://localhost:3000`, Node.js + Express 5 + Supabase PostgreSQL) cho các endpoint mà hai web gọi.
  - **Nguồn thông tin dựng đặc tả:** `OmniMart_BTL-main/README.md`, `OmniMart_BTL-main/BaoCao_OmniMart_CNPM.docx`, mã nguồn WebClient/WebAdmin/Backend, bộ dữ liệu `seed_qa.sql`, 14 phiên kiểm thử khám phá (`P-C1-1` → `P-C7-2`) và toàn bộ 91 Yêu cầu, 29 User Story đã đẩy trên Jira space `OMNI` (cập nhật 19/12/2026).

  ### 2. Cách dựng đặc tả

  **Bảng tổng hợp nguồn và mức tin cậy:**

  | Nguồn | Nội dung trích rút | Mức tin cậy (mục 4) | Số YC suy ra |
  |---|---|---|---:|
  | `README.md`, `BaoCao_OmniMart_CNPM.docx` | Chức năng khách hàng, quản trị, shipper, tính giá VIP server-side, RBAC, REST API | Có tài liệu | 38 |
  | Thử lặp có chủ đích ≥ 2 lần trên hệ thống chạy | Biên phí ship `500.000₫`, đăng ký/đăng nhập/phân quyền WebAdmin, quy tắc VIP & đánh giá/chat | Đã kiểm chứng | 16 |
  | Quan sát ≥ 1 lần trên hệ thống chạy (`P-C1-1`..`P-C7-2`) | Hành vi giỏ `localStorage`, địa chỉ, voucher, trạng thái đơn, API 400/401/403 | Suy ra từ hành vi | 28 |
  | Chỉ đọc từ mã nguồn / giả thuyết D7 (chưa có tài liệu xác nhận) | Kỳ vọng trừ tồn kho, hiệu lực khoá/đổi vai với phiên cũ, ràng buộc chuyển trạng thái đơn | Phỏng đoán | 9 |
  | **Tổng cộng** | | | **91** |

  **Danh sách 14 phiên khám phá (tổng thời lượng: 199 phút, ngày 19/12/2026):**

  | Cụm | Mã phiên | Khoá Jira | Ngày | Thời lượng (phút) | Nội dung chính |
  |---|---|---|---|---:|---|
  | C1 | `P-C1-1` | `OMNI-251` | 2026-12-19 | 28 | Khám phá WebClient – Tài khoản phía khách hàng |
  | C1 | `P-C1-2` | `OMNI-252` | 2026-12-19 | 3 | Khám phá WebAdmin – Quản lý người dùng và phân quyền |
  | C2 | `P-C2-1` | `OMNI-89` | 2026-12-19 | 4 | Khám phá WebClient – Trang chủ, Danh mục, Chi tiết SP, Yêu thích |
  | C2 | `P-C2-2` | `OMNI-90` | 2026-12-19 | 4 | Khám phá WebAdmin – Quản lý sản phẩm, biến thể, danh mục & phân quyền |
  | C3 | `P-C3-1` | `OMNI-184` | 2026-12-19 | 10 | Khám phá Giỏ hàng (`US-301`) và Địa chỉ giao hàng (`US-302`) |
  | C3 | `P-C3-2` | `OMNI-185` | 2026-12-19 | 14 | Khám phá Phí ship, Tổng tiền (`US-303`) và Đặt hàng (`US-304`) |
  | C4 | `P-C4-1` | `OMNI-108` | 2026-12-19 | 8 | Khám phá WebClient – Xem & Áp dụng Voucher |
  | C4 | `P-C4-2` | `OMNI-109` | 2026-12-19 | 4 | Khám phá WebAdmin – Quản lý Voucher & Phân quyền |
  | C5 | `P-C5-1` | `OMNI-156` | 2026-12-19 | 35 | Khách và nhân viên xử lý đơn |
  | C5 | `P-C5-2` | `OMNI-157` | 2026-12-19 | 15 | Shipper nhận và giao đơn |
  | C6 | `P-C6-1` | `OMNI-196` | 2026-12-19 | 15 | Khám phá Nâng cấp VIP (`US-601`) và Hiển thị ưu đãi/giá VIP (`US-602`) |
  | C6 | `P-C6-2` | `OMNI-197` | 2026-12-19 | 14 | Khám phá Giá VIP khi thanh toán & Bảo toàn giá server (`US-602`, `US-603`) |
  | C7 | `P-C7-1` | `OMNI-217` | 2026-12-19 | 23 | Khám phá Đánh giá sản phẩm từ chi tiết đơn hàng (`US-701`) |
  | C7 | `P-C7-2` | `OMNI-218` | 2026-12-19 | 17 | Khám phá Chat hỗ trợ trực tuyến hai chiều (`US-702`, `US-703`) |

  ### 3. Vai người dùng

  | Vai | Quyền chính trên Web | Cụm liên quan | Tài khoản test seed (MK `123456`) |
  |---|---|---|---|
  | Khách chưa đăng nhập | Duyệt trang chủ, danh mục, chi tiết SP, xem voucher, đăng ký, đăng nhập; bị chặn mua hàng, checkout, hồ sơ, API cần JWT | C1, C2, C3, C4 | *(ẩn danh)* |
  | `customer` | Mua sắm, quản lý giỏ, địa chỉ, áp voucher, đặt/xem/huỷ đơn, yêu thích, nâng VIP, đánh giá, chat CSKH, sửa hồ sơ; bị chặn vào WebAdmin | C1–C7 | `customer@gmail.com`, `noaddress@gmail.com`, `locked@gmail.com` (bị khoá) |
  | `VIP` | Toàn quyền `customer` + hưởng giá VIP và ưu đãi VIP khi còn hạn 30 ngày (`vip_expire_at > now`) | C3, C6 | `vip@gmail.com` (còn 30 ngày), `vipexpired@gmail.com` (hết hạn 1 ngày) |
  | `admin` | Toàn quyền WebAdmin: dashboard, quản lý người dùng (khoá/đổi vai), sản phẩm/biến thể, danh mục, đơn hàng, voucher, chat hỗ trợ | C1, C2, C4, C5, C7 | `dang@gmail.com` |
  | `cskh` | Vào WebAdmin: xem dashboard, xem/đổi trạng thái đơn hàng, trả lời chat hỗ trợ; bị chặn quản lý người dùng/sản phẩm/voucher | C1, C5, C7 | `cskh@gmail.com` |
  | `thukho` | Vào WebAdmin: xem dashboard, quản lý sản phẩm/biến thể/danh mục, xem/đổi trạng thái đơn hàng | C1, C2, C5 | `thukho@gmail.com` |
  | `shipper` | Vào WebAdmin: xem dashboard, cổng Shipper (xem đơn chờ, nhận đơn, hoàn tất giao); bị chặn quản lý người dùng/voucher/sản phẩm | C1, C5 | `shipper@gmail.com`, `shipper2@gmail.com` |

  ### 4. Cụm và phân công

  | Cụm | Tên cụm | Khoá Epic | Người đứng tên | Số US | Số YC | Số LN | Số NV |
  |---|---|---|---|---:|---:|---:|---:|
  | C1 | Tài khoản & phân quyền | `OMNI-60` | Lê Quang Trường | 5 | 25 | 6 | 18 |
  | C2 | Sản phẩm, danh mục, yêu thích | `OMNI-61` | Hà Doãn Quân | 5 | 10 | 3 | 7 |
  | C3 | Giỏ hàng & đặt hàng | `OMNI-62` | Trương Nguyễn Chí Nguyên | 4 | 13 | 4 | 9 |
  | C4 | Voucher | `OMNI-63` | Hà Doãn Quân | 3 | 8 | 3 | 6 |
  | C5 | Vòng đời đơn hàng | `OMNI-64` | Đặng Hải Đăng | 6 | 17 | 4 | 17 |
  | C6 | VIP | `OMNI-65` | Nguyễn Phan Anh | 3 | 9 | 3 | 7 |
  | C7 | Đánh giá & chat hỗ trợ | `OMNI-66` | Nguyễn Phan Anh | 3 | 9 | 3 | 7 |
  | **Tổng** | | **7 Epic** | **5 thành viên** | **29** | **91** | **26** | **71** |

  ### 5. Danh sách User Story (29 US · 126 AC · phủ 91/91 YC)

  | Epic | Mã US (Jira) | Vai | Số AC | YC thuộc US |
  |---|---|---|---:|---|
  | C1 | `US-101` (`OMNI-319`) | khách chưa đăng nhập | 5 | `YC-101`, `YC-102`, `YC-103`, `YC-104`, `YC-105` |
  | C1 | `US-102` (`OMNI-320`) | người dùng đã có tài khoản | 6 | `YC-106`, `YC-107`, `YC-108`, `YC-109`, `YC-110`, `YC-111` |
  | C1 | `US-103` (`OMNI-321`) | customer | 5 | `YC-112`, `YC-113`, `YC-114`, `YC-115`, `YC-116` |
  | C1 | `US-104` (`OMNI-322`) | admin | 6 | `YC-117`, `YC-118`, `YC-119`, `YC-120`, `YC-121`, `YC-124` |
  | C1 | `US-105` (`OMNI-323`) | nhân viên nội bộ | 4 | `YC-122`, `YC-123`, `YC-124`, `YC-125` |
  | C2 | `US-201` (`OMNI-110`) | khách chưa đăng nhập | 4 | `YC-201`, `YC-202`, `YC-203` |
  | C2 | `US-202` (`OMNI-111`) | khách chưa đăng nhập | 4 | `YC-203`, `YC-204`, `YC-205` |
  | C2 | `US-203` (`OMNI-112`) | customer | 3 | `YC-206`, `YC-207` |
  | C2 | `US-204` (`OMNI-113`) | admin/thủ kho | 4 | `YC-208`, `YC-210` |
  | C2 | `US-205` (`OMNI-114`) | admin/thủ kho | 4 | `YC-209`, `YC-210` |
  | C3 | `US-301` (`OMNI-186`) | customer/VIP | 4 | `YC-301`, `YC-302`, `YC-303` |
  | C3 | `US-302` (`OMNI-187`) | customer/VIP | 4 | `YC-304`, `YC-305`, `YC-306` |
  | C3 | `US-303` (`OMNI-188`) | customer/VIP | 4 | `YC-307`, `YC-308`, `YC-309` |
  | C3 | `US-304` (`OMNI-189`) | customer/VIP | 5 | `YC-310`, `YC-311`, `YC-312`, `YC-313` |
  | C4 | `US-401` (`OMNI-115`) | khách chưa đăng nhập | 4 | `YC-401`, `YC-402` |
  | C4 | `US-402` (`OMNI-116`) | customer | 5 | `YC-402`, `YC-403`, `YC-404`, `YC-405` |
  | C4 | `US-403` (`OMNI-117`) | admin | 4 | `YC-406`, `YC-407`, `YC-408` |
  | C5 | `US-501` (`OMNI-190`) | customer | 4 | `YC-501`, `YC-502`, `YC-503` |
  | C5 | `US-502` (`OMNI-191`) | customer | 4 | `YC-503`, `YC-504`, `YC-505` |
  | C5 | `US-503` (`OMNI-192`) | admin (cùng quyền cskh/thukho) | 5 | `YC-506`, `YC-507`, `YC-508`, `YC-509` |
  | C5 | `US-504` (`OMNI-193`) | shipper | 5 | `YC-510`, `YC-511`, `YC-512`, `YC-515` |
  | C5 | `US-505` (`OMNI-194`) | shipper | 4 | `YC-513`, `YC-514`, `YC-515` |
  | C5 | `US-506` (`OMNI-195`) | nhân viên WebAdmin | 4 | `YC-516`, `YC-517` |
  | C6 | `US-601` (`OMNI-236`) | customer | 3 | `YC-601`, `YC-602` |
  | C6 | `US-602` (`OMNI-237`) | VIP | 4 | `YC-603`, `YC-604`, `YC-605` |
  | C6 | `US-603` (`OMNI-238`) | VIP | 5 | `YC-605`, `YC-606`, `YC-607`, `YC-608`, `YC-609` |
  | C7 | `US-701` (`OMNI-239`) | customer | 5 | `YC-701`, `YC-702`, `YC-703` |
  | C7 | `US-702` (`OMNI-240`) | customer | 4 | `YC-704`, `YC-705`, `YC-706` |
  | C7 | `US-703` (`OMNI-241`) | CSKH/admin | 4 | `YC-707`, `YC-708`, `YC-709` |

  **Bảng thay đổi so với backlog `cau_hinh_nhom.md` mục 9.2:**
  *(Ghi chú: tiêu đề mục 9.2 ghi "28 Story" nhưng bảng backlog thực tế có đúng 29 dòng; toàn bộ 29/29 Story đều được giữ phạm vi, không Tách/Gộp/Thêm/Bỏ).*

  | Mã backlog | Quyết định | Lý do |
  |---|---|---|
  | `US-101` | Sửa | Làm rõ hành vi quan sát: đăng ký xong chuyển `/login`, vai luôn là `customer`. |
  | `US-102` | Sửa | Gộp đăng xuất (`YC-110`) vào cùng Story "vào/ra phiên"; đẩy quên mật khẩu (`H-17`, mục 9.3) sang Ngoài phạm vi. |
  | `US-301`–`US-304` | Sửa | Chuẩn hoá vai từ "Khách" sang nhóm vai chuẩn `customer/VIP`. |
  | `US-501` | Sửa | Chuẩn hoá vai từ "Khách" sang `customer` theo `orders.js:13-15`. |
  | 22 Story còn lại | Giữ | Đủ YC căn cứ từ B2b và 3–6 AC theo quy tắc mục 9.1. |

  ### 6. Thống kê Yêu cầu (91 YC)

  | Cụm | Tổng YC | Chức năng | Luật NV | Bảo mật & PQ | Giao diện | Phi CN | Có tài liệu | Đã kiểm chứng | Suy ra hành vi | Phỏng đoán | Ưu tiên Cao | Trung bình |
  |---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
  | C1 | 25 | 9 | 6 | 10 | 0 | 0 | 2 | 13 | 8 | 2 | 15 | 10 |
  | C2 | 10 | 6 | 1 | 3 | 0 | 0 | 6 | 0 | 3 | 1 | 5 | 5 |
  | C3 | 13 | 4 | 4 | 4 | 1 | 0 | 5 | 1 | 6 | 1 | 12 | 1 |
  | C4 | 8 | 2 | 4 | 2 | 0 | 0 | 5 | 0 | 2 | 1 | 7 | 1 |
  | C5 | 17 | 9 | 3 | 5 | 0 | 0 | 7 | 0 | 6 | 4 | 10 | 7 |
  | C6 | 9 | 2 | 3 | 3 | 1 | 0 | 7 | 1 | 1 | 0 | 8 | 1 |
  | C7 | 9 | 4 | 1 | 3 | 1 | 0 | 6 | 1 | 2 | 0 | 8 | 1 |
  | **Tổng** | **91** | **36** | **22** | **30** | **3** | **0** | **38** | **16** | **28** | **9** | **65** | **26** |

  **Danh sách 65 mã YC ưu tiên Cao:**
  - **C1 (15):** `YC-101`, `YC-103`, `YC-104`, `YC-106`, `YC-107`, `YC-108`, `YC-112`, `YC-113`, `YC-115`, `YC-118`, `YC-119`, `YC-120`, `YC-121`, `YC-122`, `YC-124`.
  - **C2 (5):** `YC-201`, `YC-204`, `YC-205`, `YC-208`, `YC-210`.
  - **C3 (12):** `YC-301`, `YC-303`, `YC-304`, `YC-305`, `YC-306`, `YC-307`, `YC-308`, `YC-309`, `YC-310`, `YC-311`, `YC-312`, `YC-313`.
  - **C4 (7):** `YC-402`, `YC-403`, `YC-404`, `YC-405`, `YC-406`, `YC-407`, `YC-408`.
  - **C5 (10):** `YC-503`, `YC-504`, `YC-507`, `YC-508`, `YC-509`, `YC-511`, `YC-512`, `YC-513`, `YC-514`, `YC-515`.
  - **C6 (8):** `YC-601`, `YC-602`, `YC-603`, `YC-605`, `YC-606`, `YC-607`, `YC-608`, `YC-609`.
  - **C7 (8):** `YC-701`, `YC-702`, `YC-703`, `YC-704`, `YC-706`, `YC-707`, `YC-708`, `YC-709`.

  ### 7. Phạm vi loại trừ (Mobile App & mục 9.3)
  - Loại trừ hoàn toàn Ứng dụng di động (`OmniMart_BTL-main/MobileApp/OmniMart` – React Native / Expo) theo D1 Q1.
  - Loại trừ các endpoint chỉ mobile gọi và chức năng web không có (mục 9.3): giỏ hàng lưu server (`/cart/*`), nhánh checkout lấy giỏ từ CSDL (`checkout.js:43-66`), thêm/bỏ yêu thích (`/favorites/toggle`), quên mật khẩu (`/auth/forgot-password`, `/admin/password-requests/*`), seller/shop (`/seller/*`, `/admin/shops*`), chat theo sản phẩm (`/chat/messages/:productId`, `/chat/send`, `/chat/list`), khách xác nhận nhận hàng (`POST /orders/:id/complete`), sửa/xoá địa chỉ, sửa/xoá danh mục, `POST /upload`.

  ### 8. Lịch sử phiên bản
  - **v1.0** – `19/12/2026` – Trương Nguyễn Chí Nguyên: Gộp đặc tả yêu cầu toàn nhóm từ 7 cụm C1–C7 (`91 YC`, `29 US`, `126 AC`, `14 Phiên khám phá`).

---

## Việc các cụm phải bổ sung (kết quả kiểm toàn nhóm mục 1)

| # | Tiêu chí kiểm B2d | Kết quả | Cụm cần xử lý / Ghi chú |
|---|---|---|---|
| 1 | Tổng YC ≥ 30 | **Đạt** (`91 YC`) | Không cần bổ sung |
| 2 | **≥ 3 YC Phi chức năng có ngưỡng đo được** | **CHƯA ĐẠT (`0 / 3`)** | **Cần bổ sung ít nhất 3 YC `Phi chức năng` có ngưỡng đo được và cách đo** (đề xuất phân bổ: **C1** – thời gian phản hồi đăng nhập `/auth/login`; **C3** – thời gian phản hồi đặt hàng `POST /checkout`; **C7** – độ trễ polling nhận tin nhắn chat hỗ trợ `/chat/support/messages/:id`, hoặc **C2** – thời gian tải `/home`). Chủ biên không tự viết thay cụm khác; các cụm cần thống nhất ngưỡng đo và bổ sung ở B2b rồi cập nhật DOC-02. |
| 3 | Cụm nào cũng có YC | **Đạt** (`8–25 YC/cụm`) | Không cần bổ sung |
| 4 | Mỗi vai (`admin`, `cskh`, `shipper`, `thukho`, `customer`, `VIP`) có ≥ 1 YC `Bảo mật và phân quyền` | **Đạt** (`30 YC` trải đều 7 cụm) | Không cần bổ sung |
| 5 | Backlog Story 9.2 đầy đủ, không thuộc mục 9.3, mỗi vai có ≥ 1 Story, mỗi Story 3–6 AC đủ 3 loại, phủ 100% YC bắt buộc | **Đạt** (`29 US`, `126 AC`, `91/91 YC` liên kết trên Jira) | Lưu ý nhỏ: tên vai ở `US-102` ("người dùng đã có tài khoản"), `US-105` ("nhân viên nội bộ"), `US-506` ("nhân viên WebAdmin") là tên gộp nhóm vai có cùng quyền (hợp lệ theo mục 9.1). |
| 6 | Điểm giao thoa / trùng ý giữa các cụm (tránh báo Bug trùng ở B11) | **Lưu ý phối hợp** | (a) `YC-309` (C3) ↔ `YC-606`/`YC-608` (C6): bảo toàn giá VIP & `vipexpired` ở `POST /checkout`; (b) `NV-117` (C1) ↔ C4 (`US-403`): `shipper` mở `/admin/vouchers`; (c) `NV-307` (C3) ↔ C5 (`US-501`): `/orders/:id` hardcode COD & địa chỉ mẫu. |

---

## Tự kiểm cuối bản nháp (theo Prompt B2d & D5 mục 12)

| # | Tiêu chí kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đã đọc toàn bộ 7 cụm `C1`–`C7` (`B2b`, `B2c`) và snapshot Jira mới nhất (`274` work item) | Đạt | Số liệu khớp 100% snapshot Jira |
| 2 | `DOC-02` đủ 8 mục nội dung theo Prompt B2d | Đạt | Mục 1–8 |
| 3 | Ghi trung thực kết quả kiểm mục 1 vào "Việc các cụm phải bổ sung", không tự bịa YC thay cụm khác | Đạt | Đã chỉ rõ thiếu 3 YC Phi chức năng |
| 4 | Đúng loại work item (`Tài liệu`), `Loại tài liệu = Đặc tả`, mã `[DOC-02]` | Đạt | Khớp D3, D6 |

### Nguồn đã đọc
- `HoSo_N07/cau_hinh_nhom.md` (mục 1–9), `HoSo_N07/jira/jira_config.md`
- `HoSo_N07/nhap/C1`..`C7`: toàn bộ 14 tệp `B2b_yeu_cau.md` và `B2c_user_story.md` (`DA_DAY_JIRA`)
- `HoSo_N07/jira/snapshot/latest/` (`yeu_cau.json`, `story.json`, `phien_kham_pha.json`, `luat_nghiep_vu.json`, `nghi_van.json`)
- `testing-deliverables-workflow-v2.md` (mục B2d, D1, D3, D5, D6)

### Câu hỏi cần chốt
1. Nhóm chốt 3 cụm bổ sung **3 YC `Phi chức năng`** có ngưỡng đo được (đề xuất C1, C3, C7) để đạt cổng D9 mục 2 (`≥ 3 YC Phi chức năng có ngưỡng`).
