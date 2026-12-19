# Cấu hình nhóm 07 – OmniMart

## 1. Thành viên và cụm
| Họ tên | Cụm đứng tên | Việc thêm |
|---|---|---|
| Đặng Hải Đăng | C5 | Trưởng nhóm, chủ space Jira (G0.6–G0.7); B3, B16 |
| Lê Quang Trường | C1 | Test Lead; B9; duyệt lỗi B11; B15 |
| Trương Nguyễn Chí Nguyên | C3 | B1; chủ biên đặc tả B2d; B14 |
| Hà Doãn Quân | C2, C4 | Selenium B12 |
| Nguyễn Phan Anh | C6, C7 | Hộp trắng B7; chỉ số B13 |

## 2. Cụm chức năng (phạm vi: trang web + endpoint – xem mục D2 sổ tay)
| Cụm | Tên | Phạm vi |
|---|---|---|
| C1 | Tài khoản & phân quyền | Đăng nhập, đăng ký, hồ sơ, ảnh đại diện (/auth, /user/profile, /user/upload-avatar); quản lý người dùng, khoá, đổi vai (/admin/users); chặn customer vào WebAdmin |
| C2 | Sản phẩm, danh mục, yêu thích | Trang chủ, chi tiết, danh mục, yêu thích (/home, /products, /favorites); quản trị sản phẩm/biến thể/danh mục (/admin/products, /admin/variants, /admin/categories) |
| C3 | Giỏ hàng & đặt hàng | Giỏ hàng (localStorage), trang thanh toán, địa chỉ, phí ship, đặt hàng (/addresses, /checkout) |
| C4 | Voucher | /vouchers/list, /vouchers/apply, quản trị voucher (/admin/vouchers) |
| C5 | Vòng đời đơn hàng | Lịch sử/chi tiết/huỷ đơn (/orders), quản trị đơn và dashboard (/admin/orders, /admin/dashboard), cổng shipper (/shipper/*) |
| C6 | VIP | Nâng VIP (/user/upgrade-vip), giá VIP trên trang sản phẩm và thanh toán |
| C7 | Đánh giá & chat hỗ trợ | /reviews, /chat/support/* |

## 3. Kỳ kiểm thử
- Ngày bắt đầu: 19/12/2026
- Ngày nộp: 20/12/2026
- Mốc: B3 xong trước 22:00 19/12/2026 · B6 xong trước 10:00 20/12/2026 · B10 xong trước 16:00 20/12/2026

## 4. Mức tin cậy của yêu cầu
- README / Báo cáo CNPM ghi rõ → Có tài liệu
- Chỉ đọc được từ mã nguồn → Phỏng đoán
- Đã quan sát trên hệ thống chạy ≥ 1 lần → Suy ra từ hành vi
- Đã thử lặp có chủ đích ≥ 2 lần → Đã kiểm chứng

## 5. Tiêu chuẩn của kế hoạch
- Bắt đầu chạy: TC-000 đạt và DOC-03 Kế hoạch đã được cả nhóm duyệt
- Tạm dừng: TC-000 không đạt, hoặc > 30% số ca đã chạy là Bị chặn
- Hoàn thành: 100% ca ưu tiên Cao đã chạy; ≥ 95% tổng ca đã chạy; 100% ca Không đạt có Bug hoặc lý do; mọi Bug Nghiêm trọng có bằng chứng và được Test Lead xác nhận; phủ nhánh trung bình bộ hàm ≥ 80%

## 6. Bộ hàm hộp trắng (Jest)
| Mã | Hàm | Tệp |
|---|---|---|
| WB-F01 | POST /vouchers/apply | MobileApp/backend/src/routes/vouchers.js |
| WB-F02 | POST /checkout | MobileApp/backend/src/routes/checkout.js |
| WB-F03 | PUT /shipper/orders/:id/claim | MobileApp/backend/src/routes/shipper.js |
| WB-F04 | PUT /shipper/orders/:id/complete | MobileApp/backend/src/routes/shipper.js |
| WB-F05 | PUT /orders/:id/status | MobileApp/backend/src/routes/orders.js |

## 7. Selenium
- Ngôn ngữ: Python + pytest + Selenium WebDriver, mẫu Page Object
- Trình duyệt chạy: Chrome
- Số lần chạy lặp mỗi kịch bản để kết luận ổn định: 5
- Báo cáo: --junitxml (không thêm plugin)

## 8. Giờ làm ngoài thời gian chạy (tính chỉ số lỗi/giờ)
- Tổng giờ ước lượng ngoài sổ Jira: CHƯA CHỐT (điền ở B13)

## 9. User Story (bắt buộc theo yêu cầu giảng viên)

### 9.1 Quy tắc
- Tổ chức: Epic = cụm C1–C7 (đơn vị phân công); Story = một mục tiêu của một vai (hoặc một nhóm vai có cùng quyền, VD "admin/thủ kho"),
  Parent = Epic cụm. Không tạo Story theo vai ("Admin") hay theo thuộc tính chất lượng ("Bảo mật").
- Mẫu câu: "Là <vai>, tôi muốn <hành động trên web>, để <lợi ích>"
- Tiêu chí chấp nhận (AC): 3–6 AC mỗi Story, dạng Cho trước/Khi/Thì, đánh mã <mã US>-AC<n> (VD US-303-AC2), mỗi AC trích YC-xxx hoặc LN-xxx.
  Mỗi Story phải có: ≥ 1 AC luồng chính; ≥ 1 AC biên/lỗi; ≥ 1 AC phân quyền (vai không được phép hoặc chưa đăng nhập bị chặn).
- Mỗi YC loại Chức năng, Luật nghiệp vụ, Giao diện, Bảo mật và phân quyền thuộc ≥ 1 Story; YC Phi chức năng gắn vào Story hoặc để riêng.
- Backlog 9.2 là điểm xuất phát rút từ mã nguồn. Ở B2c được: sửa câu chữ, gộp, tách, thêm, bỏ – mỗi thay đổi ghi lý do. Không viết Story
  cho chức năng ở 9.3.
- Story point: không dùng (nhóm kiểm thử, không phát triển).

### 9.2 Backlog Story ban đầu (28 Story)
| Epic | Mã | Story (Là … tôi muốn …) | Trang / endpoint | Giả thuyết D7 |
|---|---|---|---|---|
| C1 | US-101 | Khách đăng ký tài khoản | /signup · POST /auth/register | H-12, H-13 |
| C1 | US-102 | Người dùng đăng nhập WebClient/WebAdmin; tài khoản bị khoá bị chặn | /login · POST /auth/login | H-17 |
| C1 | US-103 | Customer cập nhật hồ sơ và ảnh đại diện | /profile · PUT /user/profile, POST /user/upload-avatar | |
| C1 | US-104 | Admin tìm, khoá/mở, đổi vai người dùng | /admin/users · /admin/users/:id/toggle-active, /role | |
| C1 | US-105 | Nhân viên chỉ vào được chức năng đúng vai; customer bị chặn khỏi WebAdmin | Sidebar.jsx:27-43 · App.jsx allowedRoles · authMiddleware | |
| C2 | US-201 | Khách duyệt trang chủ và danh mục | /, /categories · GET /home | |
| C2 | US-202 | Khách xem chi tiết sản phẩm, biến thể, tồn kho, đánh giá | /product/:id · GET /products/:id, GET /reviews/:id | H-15 |
| C2 | US-203 | Customer xem danh sách yêu thích | /profile (tab yêu thích) · GET /favorites | |
| C2 | US-204 | Admin/thủ kho quản lý sản phẩm và biến thể | /admin/products · /admin/products*, /admin/variants/:id | |
| C2 | US-205 | Admin/thủ kho xem và thêm danh mục | /admin/categories · GET/POST /admin/categories | |
| C3 | US-301 | Khách quản lý giỏ hàng | /cart · localStorage omnimart_cart | H-18 |
| C3 | US-302 | Khách chọn hoặc thêm địa chỉ giao hàng | /checkout · GET/POST /addresses | |
| C3 | US-303 | Khách thấy đúng phí ship và tổng tiền | /checkout · Checkout.jsx:85 | H-01, H-04 |
| C3 | US-304 | Khách đặt hàng thành công hoặc bị từ chối đúng lý do | /checkout · POST /checkout | H-03 |
| C4 | US-401 | Khách xem voucher khả dụng | /vouchers · GET /vouchers/list | |
| C4 | US-402 | Khách áp voucher khi thanh toán | /checkout · POST /vouchers/apply | H-02, H-16 |
| C4 | US-403 | Admin tạo và xoá voucher | /admin/vouchers · /admin/vouchers* | H-10 |
| C5 | US-501 | Khách xem lịch sử và chi tiết đơn | /orders, /orders/:id · GET /orders* | |
| C5 | US-502 | Khách huỷ đơn pending/paid | /orders, /profile · PUT /orders/:id/status | |
| C5 | US-503 | Admin/CSKH/thủ kho xem và đổi trạng thái đơn | /admin/orders · PUT /admin/orders/:id/status | H-09 |
| C5 | US-504 | Shipper nhận đơn chờ giao | /admin/shipper · PUT /shipper/orders/:id/claim | H-05, H-07, H-08 |
| C5 | US-505 | Shipper hoàn tất đơn đang giao | /admin/shipper · PUT /shipper/orders/:id/complete | H-06 |
| C5 | US-506 | Nhân viên xem dashboard tổng quan | /admin · GET /admin/dashboard | |
| C6 | US-601 | Customer nâng cấp VIP | /profile · POST /user/upgrade-vip | H-11 |
| C6 | US-602 | VIP thấy giá và ưu đãi VIP; VIP hết hạn thì không | /special-offers, /product/:id · SpecialOffers.jsx:25 | |
| C6 | US-603 | VIP được tính giá VIP khi thanh toán | /checkout | |
| C7 | US-701 | Khách đánh giá sản phẩm từ chi tiết đơn | /orders/:id · POST /reviews | H-14 |
| C7 | US-702 | Khách chat với bộ phận hỗ trợ | FloatingChat.jsx · /chat/support/messages/:id, /send | |
| C7 | US-703 | CSKH/admin trả lời chat hỗ trợ | /admin/chat · /chat/support/sessions, /send | |

### 9.3 Không viết Story (web không dùng – xem D1 Q1)
Thêm/bỏ yêu thích (/favorites/toggle); quên mật khẩu (/auth/forgot-password, /admin/password-requests/*); seller/shop (/seller/*,
/admin/shops*); chat theo sản phẩm (/chat/messages/:productId, /chat/send, /chat/list); giỏ hàng lưu server (/cart/*); khách xác nhận nhận
hàng (POST /orders/:id/complete); sửa/xoá địa chỉ và sửa/xoá danh mục (web không có chức năng).
