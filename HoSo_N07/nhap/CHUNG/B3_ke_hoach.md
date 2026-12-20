---
buoc: B3
cum: CHUNG
nguoi_viet: Đặng Hải Đăng
trang_thai: DAT
nguoi_ra_soat:
---

# B3 – Kế hoạch kiểm thử và rủi ro (`[DOC-03]` v2.0)

Kế hoạch kiểm thử này được xây dựng dựa trên bản đặc tả yêu cầu phần mềm độc lập **`[DOC-02] Đặc tả yêu cầu phần mềm (SRS) v2.0`** (`OMNI-334`) và phạm vi dự án tại **`[DOC-01]`** (`OMNI-67`), bao phủ trọn vẹn 7 phân hệ (`C1`–`C7`), `29` User Story (`126` AC) và `94` Yêu cầu (`91` YC chức năng/nghiệp vụ/bảo mật/giao diện + `3` YC phi chức năng).

## A. Tài liệu [DOC-03] Kế hoạch kiểm thử v2.0

Work type Tài liệu, Loại tài liệu: Kế hoạch, Assignee: Hải Đăng Đặng.

### 1. Mục tiêu

Đợt kiểm thử phải trả lời được các câu hỏi dưới đây cho phần web của OmniMart. Mỗi câu có tiêu chí đo để biết đã trả lời xong hay chưa.

1. Luồng đặt hàng trên WebClient có tính đúng tổng tiền theo giá VIP, phí ship 30.000₫ hoặc miễn phí từ lỗi xử lý hệ thống.000₫, và voucher không, và tổng lưu ở đơn có khớp tổng hiển thị không? Đo bằng các ca biên 499.999₫, lỗi xử lý hệ thống.000₫, lỗi xử lý hệ thống.001₫ và các voucher seed (C3, C4, C6).
2. Backend có tự tính lại giá, phí ship và giảm giá theo SRS, hay tin số do trình duyệt gửi lên? Đo bằng các ca kiểm thử bảo toàn giá phía máy chủ (`YC-309`, `YC-608`).
3. Đơn hàng có đi đúng vòng đời pending, shipped, completed hoặc cancelled, và có bị đưa lùi hay nhảy sai bước không? Đo bằng ca chuyển trạng thái trên mọi cặp trạng thái nguồn và đích theo đặc tả (`C5`: `YC-507`–`YC-515`).
4. Mỗi vai (khách chưa đăng nhập, customer, VIP, admin, cskh, thukho, shipper) có bị chặn đúng ở cả giao diện lẫn dịch vụ hệ thống khi làm việc không thuộc quyền mình không? Đo bằng ma trận vai và chức năng, mỗi ô ít nhất một ca.
5. Các dữ liệu nhập (đăng ký, voucher, đánh giá, địa chỉ) có bị kiểm hợp lệ đúng biên không? Đo bằng ca lớp tương đương và giá trị biên.
6. Năm hàm backend trong bộ hộp trắng đạt phủ nhánh trung bình bao nhiêu phần trăm, và nhánh nào chưa có ca phủ? Đo bằng `jest --coverage`.
7. Năm kịch bản Selenium chính có chạy ổn định qua 5 lần lặp không? Đo bằng số lần đạt trên số lần chạy.

### 2. Phạm vi sẽ kiểm

| Cụm | User Story (Jira) | Dải YC (Jira) | Mức | Người |
|---|---|---|---|---|
| C1 Tài khoản & phân quyền | US-101 đến US-105 (OMNI-319 đến 323) | YC-101 đến YC-125, 25 YC (OMNI-253 đến 279) | Hệ thống, chấp nhận | Lê Quang Trường |
| C2 Sản phẩm, danh mục, yêu thích | US-201 đến US-205 (OMNI-110 đến 114) | YC-201 đến YC-211, 11 YC (OMNI-69 đến 78, OMNI-367) | Hệ thống, chấp nhận | Hà Doãn Quân |
| C3 Giỏ hàng & đặt hàng | US-301 đến US-304 (OMNI-186 đến 189) | YC-301 đến YC-314, 14 YC (OMNI-158 đến 170, YC-314) | Hệ thống, chấp nhận; đơn vị cho WB-F02 | Trương Nguyễn Chí Nguyên |
| C4 Voucher | US-401 đến US-403 (OMNI-115 đến 117) | YC-401 đến YC-408, 8 YC (OMNI-91 đến 98) | Hệ thống, chấp nhận; đơn vị cho WB-F01 | Hà Doãn Quân |
| C5 Vòng đời đơn hàng | US-501 đến US-506 (OMNI-190 đến 195) | YC-501 đến YC-518, 18 YC (OMNI-118 đến 134, OMNI-354) | Hệ thống, chấp nhận; đơn vị cho WB-F03 đến WB-F05 | Đặng Hải Đăng |
| C6 VIP | US-601 đến US-603 (OMNI-236 đến 238) | YC-601 đến YC-609, 9 YC (OMNI-198 đến 206) | Hệ thống, chấp nhận | Nguyễn Phan Anh |
| C7 Đánh giá & chat hỗ trợ | US-701 đến US-703 (OMNI-239 đến 241) | YC-701 đến YC-709, 9 YC (OMNI-219 đến 227) | Hệ thống, chấp nhận | Nguyễn Phan Anh |

Hệ thống được kiểm gồm WebClient (cổng 5174), WebAdmin kèm cổng shipper (cổng 5173) và các chức năng dịch vụ backend (cổng 3000) mà hai web gọi, theo danh sách ở mục D2 của sổ tay. Mã sản phẩm lấy ở commit `5ef5280` của thư mục `OmniMart_BTL-main`.

### 3. Phạm vi không kiểm

| Phần | Lý do | Rủi ro | Cách làm nếu có thêm thời gian |
|---|---|---|---|
| Mobile App (Ứng dụng di động) | Quyết định Q1 (D1): nhóm chỉ kiểm web | Lỗi chỉ có trên ứng dụng di động không được phát hiện | Chạy lại các ca dịch vụ hệ thống của C3 và C5 với phiên đăng nhập lấy từ ứng dụng |
| Chức năng dịch vụ chỉ mobile gọi: giỏ hàng lưu phía máy chủ, ` chức năng tương ứng`, trang quản trị WebAdminphân hệ gian hàngs*`, chức năng quản lý đơn hàng, chức năng quên mật khẩu, chức năng duyệt yêu cầu đặt lại mật khẩu, chức năng danh sách yêu thích, dịch vụ nghiệp vụ tương ứng, chat theo sản phẩm, giỏ hàng lưu server cho mobile | Q1 (D1): hai web không gọi các chức năng dịch vụ này | Lỗi phân quyền ở các chức năng dịch vụ này vẫn khai thác được bằng gọi dịch vụ hệ thống trực tiếp | Thêm ca phân quyền dịch vụ hệ thống cho từng chức năng dịch vụ, ưu tiên ` chức năng tương ứng` và trang quản trị WebAdminphân hệ gian hàngs*` |
| Kiểm thử lại và hồi quy sau khi sửa lỗi | Q4 (D1): nhóm chỉ phát hiện và ghi lỗi, chỉ chạy một lượt L1. Sheet 16 của bộ mẫu yêu cầu ít nhất 2 lượt, nhóm ghi nhận khác biệt này ở đây | Không biết lỗi đã sửa đúng chưa và có sinh lỗi mới không | Chạy lượt L2 cho mọi ca Không đạt sau khi bên phát triển sửa |
| Hiệu năng khi tải lớn (Load / Stress Test) | Ngoài phạm vi môi trường local; nhóm chỉ đo ngưỡng phản hồi đơn lẻ ≤ 2000 ms theo 3 YC phi chức năng (`YC-211`, `YC-314`, `YC-518`) | Trang chậm khi nhiều người dùng đồng thời | Đo tải đồng thời bằng công cụ k6/JMeter trên môi trường staging |
| Tương thích nhiều trình duyệt | Mục 7 của cấu hình nhóm chỉ chốt Chrome | Lỗi hiển thị trên Firefox, Edge, Safari | Chạy lại kịch bản Selenium bằng Firefox và Edge |
| Thanh toán thật | Web chỉ có COD và chuyển khoản ghi nhận, không có cổng thanh toán | Không kiểm được luồng tiền thật | Không áp dụng |

### 4. Mức kiểm thử

Kiểm thử chức năng và kiểm thử hệ thống làm trên WebClient và WebAdmin đã tích hợp với backend và CSDL cơ sở dữ liệu riêng của từng người. Kiểm thử chấp nhận đối chiếu với tiêu chí chấp nhận `US-xxx-ACn` của từng Story. Kiểm thử đơn vị theo hộp trắng bằng Jest chỉ áp cho năm hàm ở mục 6. Không làm kiểm thử tích hợp riêng, vì backend và hai web chỉ chạy được cùng nhau.

Kiểm thử tĩnh (mô hình W) được thực hiện bằng việc rà soát chéo đặc tả `[DOC-02]` (SRS v2.0), danh sách `YC`, `Storytrang chủAC` trước khi thiết kế kịch bản và ca kiểm thử. Ở B4 đến B6, mỗi bản nháp kịch bản và ca kiểm thử đều qua rà soát độc lập trước khi đẩy Jira.

### 5. Kỹ thuật hộp đen

| Kỹ thuật | Áp cho điều kiện nào của OmniMart | Số ca dự kiến |
|---|---|---|
| Giá trị biên | Phí ship quanh lỗi xử lý hệ thống.000₫ (499.999, lỗi xử lý hệ thống.000, lỗi xử lý hệ thống.001) trước và sau giá VIP; biên giá VIP; voucher `MIN300` quanh giá trị đơn tối thiểu, `CAP50` quanh mức giảm tối đa; tồn kho biến thể 0, 1 và 100; số sao đánh giá 0, 1, 5, 6 | 12 |
| Lớp tương đương | Dữ liệu đăng ký (email trùng, chữ hoa, mật khẩu ngắn); đầu vào `code` và `subtotal` của chức năng áp dụng mã giảm giá; trường bắt buộc của đánh giá và địa chỉ | 14 |
| Bảng quyết định | Áp voucher theo bốn điều kiện tồn tại, còn hạn, đủ tối thiểu, chạm mức giảm tối đa; ma trận vai và chức năng cho bảy vai | 24 |
| Chuyển trạng thái | Đơn hàng pending, paid, shipped, completed, cancelled qua ba đường: khách hủy, nhân viên đổi trạng thái, shipper nhận và hoàn tất; trạng thái VIP còn hạn và hết hạn | 12 |
| Đoán lỗi | Tình huống gian lận và ngoại lệ nghiệp vụ từ SRS v2.0: giả mạo giá/phí ship/giảm giá, nhận đơn đã hủy, hai shipper nhận cùng lúc, đánh giá đơn chưa hoàn tất | 14 |
| Kiểm thử khám phá | Đã làm ở B2a, hai phiên cho mỗi cụm; không tính vào số ca | 0 |

Tổng dự kiến 76 ca, cao hơn mức tối thiểu 60 ca. Một ca có thể dùng nhiều kỹ thuật, nhưng chỉ được đếm ở kỹ thuật chính của nó.

### 6. Kỹ thuật hộp trắng

Với mỗi hàm, người làm B7 vẽ đồ thị luồng điều khiển (CFG), tính độ phức tạp V(G) = E − N + 2, liệt kê các đường cơ bản và viết ca Jest phủ từng đường. Riêng các điều kiện ghép (ví dụ kiểm quyền shipper hoặc admin ở ) thì thêm ca theo MC/DC. Phủ câu lệnh và phủ nhánh đo thật bằng `npx jest --coverage`, vì script `test` trong của backend chưa gọi Jest. Mẫu ca có sẵn ở `teststrang danh sách mã giảm giá.apply.`.

| Mã | Hàm | Tệp |
|---|---|---|
| WB-F01 | chức năng áp dụng mã giảm giá | |
| WB-F02 | chức năng đặt hàng | |
| WB-F03 | chức năng giao hàng của shipper | |
| WB-F04 | chức năng giao hàng của shipper | |
| WB-F05 | chức năng quản lý đơn hàng | |

Ngưỡng: phủ nhánh trung bình của năm hàm từ 80% trở lên (mục 5 của cấu hình nhóm).

### 7. Môi trường

Máy Windows 11 của từng thành viên chạy ba tiến trình: backend cổng 3000, WebClient cổng 5174, WebAdmin cổng 5173. Trình duyệt là Chrome, ghi phiên bản cụ thể vào trường Environment của từng lần chạy theo dạng `commit <7 ký tự> · <Chrome xxx> · <Windows 11>`. Mỗi người dùng một dự án cơ sở dữ liệu gói Free riêng, đã dựng theo G0.3.

### 8. Dữ liệu

Dữ liệu nền lấy từ gồm mười tài khoản seed mật khẩu `123456`, sản phẩm `[QA]` cho biên phí ship và giá VIP, biến thể tồn kho 0, 1 và 100, sáu voucher và năm đơn mẫu (D2). Dữ liệu do ca tự tạo thêm phải có tiền tố `TEST_` để dễ dọn. Mỗi người chạy seed trên CSDL riêng của mình, không bao giờ chạy trên CSDL của dự án gốc. Bộ dữ liệu chi tiết lập ở B8.

### 9. Công cụ

- Jira (space OMNI) cho toàn bộ đầu ra.
- Selenium WebDriver bằng Python, pytest và mẫu Page Object (B12).
- Jest 30 kèm supertest cho hộp trắng (B7).
- Invoke-RestMethod trong PowerShell để gọi dịch vụ hệ thống trực tiếp ở các ca đoán lỗi (B1 Q13).
- Chrome DevTools để xem request và đo thời gian tải.

### 10. Điều kiện bắt đầu

Chỉ bắt đầu chạy L1 khi cả hai điều kiện sau đều đúng:
- TC-000 (khói: đăng nhập `customer@gmail.com` trên WebClient và `dang@gmail.com` trên WebAdmin) đạt trên máy người chạy
- DOC-03 đã được cả nhóm duyệt.

### 11. Tạm dừng và tiếp tục

Tạm dừng khi TC-000 không đạt, hoặc khi hơn 30% số ca đã chạy có kết quả Bị chặn. Mẫu số là số Lần chạy L1 đã ghi trên Jira tại thời điểm xét. Chỉ tiếp tục khi TC-000 đạt lại và nguyên nhân chặn đã được ghi vào DOC-00.

### 12. Hoàn thành

Đợt kiểm thử hoàn thành khi đạt đủ năm điều kiện sau:

| Điều kiện | Mẫu số |
|---|---|
| 100% ca ưu tiên Cao đã chạy | Số Ca kiểm thử có Ưu tiên kiểm thử = Cao |
| Từ 95% tổng ca đã chạy | Tổng số Ca kiểm thử trên Jira |
| 100% ca Không đạt có Bug hoặc ghi lý do | Số Lần chạy có kết quả Không đạt |
| Mọi Bug Nghiêm trọng có bằng chứng và được Test Lead xác nhận | Số Bug có Severity = Nghiêm trọng |
| Phủ nhánh trung bình của bộ hàm từ 80% | Năm hàm WB-F01 đến WB-F05 |

### 13. Phân công và lịch

Các mốc cố định lấy từ mục 3 của cấu hình nhóm: B3 xong trước 22:00 ngày 19/12, B6 xong trước 10:00 ngày 20/12, B10 xong trước 16:00 ngày 20/12, nộp ngày 20/12. Giờ của các bước còn lại là đề xuất, chờ nhóm duyệt.

| Bước | Việc | Từ | Đến | Người | Đầu ra trên Jira |
|---|---|---|---|---|---|
| B2 (C1) | YC và Story cụm C1 | 19/12 | 19/12 20:30 | Lê Quang Trường | YC-1xx, US-101 đến US-105 |
| B2d | Gộp đặc tả | 19/12 20:30 | 19/12 21:15 | Trương Nguyễn Chí Nguyên | DOC-02 |
| B3 | Kế hoạch và rủi ro | 19/12 19:30 | 19/12 22:00 | Đặng Hải Đăng | DOC-03, RR-01 đến RR-08 |
| B4 đến B6 | Kịch bản, phân tích đầu vào, ca kiểm thử | 19/12 22:00 | 20/12 10:00 | Mỗi người, cụm mình | KB, PT, TC; tổng từ 60 TC |
| B7 | Hộp trắng | 19/12 22:00 | 20/12 12:00 | Nguyễn Phan Anh | WB-F01 đến WB-F05 |
| B8 | Dữ liệu kiểm thử | 20/12 08:00 | 20/12 10:30 | Mỗi người, cụm mình | DL |
| B9 | Thủ tục chạy | 20/12 08:00 | 20/12 10:30 | Lê Quang Trường | DOC-04 |
| B10 | Chạy lượt L1 | 20/12 10:30 | 20/12 16:00 | Mỗi người chạy ca được giao | Lần chạy |
| B11 | Báo cáo và duyệt lỗi | 20/12 10:30 | 20/12 17:00 | Người phát hiện; Trường duyệt | Bug |
| B12 | Selenium | 20/12 08:00 | 20/12 17:00 | Hà Doãn Quân | KBA |
| B13 | Chỉ số, cập nhật rủi ro | 20/12 16:00 | 20/12 18:00 | Nguyễn Phan Anh | DOC-05 |
| B14 | Ma trận truy vết | 20/12 16:00 | 20/12 18:00 | Trương Nguyễn Chí Nguyên | DOC-06 |
| B15 | Báo cáo tổng kết | 20/12 18:00 | 20/12 20:00 | Lê Quang Trường | DOC-07 |
| B16 | Rà soát cuối | 20/12 20:00 | 20/12 21:30 | Đặng Hải Đăng | DOC-08 |

### 14. Rủi ro

RR-01 đến RR-08, chi tiết ở phần B của bản nháp này. Mỗi rủi ro là một work item Rủi ro trên Jira.

### 15. Sản phẩm

- Tài liệu DOC-00 đến DOC-08.
- Phiên khám phá, Yêu cầu, Luật nghiệp vụ, Nghi vấn, Story.
- Kịch bản, Phân tích đầu vào, Ca kiểm thử, Lần chạy.
- Bộ dữ liệu, Hàm hộp trắng, Kịch bản tự động.
- Rủi ro, Bug.

Tất cả nằm trong space OMNI, theo mô hình D3. Giảng viên chỉ nhận link Jira.

### 16. Phê duyệt

| Vai | Họ tên | Ngày |
|---|---|---|
| Người lập | Đặng Hải Đăng | 19/12/2026 |
| Người rà soát | | |
| Nhóm duyệt | Cả nhóm (Đăng báo "duyệt đạt hết" trong chat) | 19/12/2026 |

### 17. Lịch sử phiên bản

| Phiên bản | Ngày | Người | Nội dung |
|---|---|---|---|
| 1.0 (nháp) | 19/12/2026 | Đặng Hải Đăng | Bản đầu tiên khởi tạo phạm vi C2–C7 |
| 2.0 | 20/12/2026 | Đặng Hải Đăng | Hoàn thiện kế hoạch kiểm thử bám chuẩn `[DOC-02] Đặc tả yêu cầu phần mềm (SRS) v2.0`; bổ sung đủ phân hệ `C1` (`US-101`–`US-105`, `YC-101`–`YC-125`) và 3 YC phi chức năng (`YC-211`, `YC-314`, `YC-518` → tổng `94 YC`); tách sạch phạm vi hộp đen khỏi tham chiếu mã nguồn |

## B. Rủi ro

Điểm rủi ro = Khả năng × Ảnh hưởng, mỗi thang từ 1 đến 5. Tám rủi ro thuộc đủ sáu loại ở D6.

### [RR-01] cơ sở dữ liệu gói Free tạm dừng dự án

Loại rủi ro: Môi trường. Khả năng 2, Ảnh hưởng 5, Điểm 10.

**Rủi ro.** Dự án cơ sở dữ liệu riêng của một thành viên bị tạm dừng giữa lúc chạy L1. Backend của người đó mất CSDL, mọi ca chạy trên máy ấy bị chặn.

**Căn cứ chấm điểm.** Gói Free có giới hạn thời gian không hoạt động và dung lượng. Đợt kiểm thử chỉ kéo dài hai ngày và CSDL được dùng liên tục, nên khả năng thấp. Nếu xảy ra thì cả cụm của người đó dừng, nên ảnh hưởng cao.

**Phòng ngừa.** Sáng 20/12, mỗi người chạy TC-000 trước khi chạy ca khác. Giữ sẵn để dựng lại CSDL trong khoảng 15 phút.

**Xử lý nếu xảy ra.** Khôi phục dự án trên trang cơ sở dữ liệu. Nếu không được thì tạo dự án mới theo G0.3 và chạy lại seed. Ghi các lần chạy bị ảnh hưởng là Bị chặn, kèm lý do.

**Người theo dõi.** Lê Quang Trường.

### [RR-02] Lỡ chạy lên CSDL thật

Loại rủi ro: Dữ liệu. Khả năng 2, Ảnh hưởng 5, Điểm 10.

**Rủi ro.** Một thành viên chạy hoặc ca tạo dữ liệu `TEST_` trên CSDL của dự án gốc thay vì CSDL riêng. Dữ liệu thật bị ghi đè hoặc lẫn dữ liệu thử.

**Căn cứ chấm điểm.** Mỗi người đã có CSDL riêng từ G0.3, nhưng tệp `.env` có thể bị chép nhầm giữa các máy. Dữ liệu thật hỏng thì không khôi phục được.

**Phòng ngừa.** Trước khi chạy seed, kiểm tên dự án cơ sở dữ liệu trong `.env`. Không chia sẻ `.env` qua git hay nhóm chat. Đầu thủ tục B9 có bước "xác nhận URL cơ sở dữ liệu là của mình".

**Xử lý nếu xảy ra.** Dừng ngay, báo trưởng nhóm. Ghi sự cố vào DOC-00 và xóa các bản ghi có tiền tố `TEST_`.

**Người theo dõi.** Đặng Hải Đăng.

### [RR-03] Người viết mã tự kiểm phần mình

Loại rủi ro: Nhân sự. Khả năng 4, Ảnh hưởng 3, Điểm 12.

**Rủi ro.** Thành viên tự kiểm phần mã mình viết dễ thiên vị, bỏ sót lỗi.

**Căn cứ chấm điểm.** Theo mục 6.1 của `BaoCao_OmniMart_CNPM.docx`, hai thành viên nhóm kiểm thử đã viết mã của chính hệ thống này:
- Đặng Hải Đăng viết và `Dashboard` của WebAdmin.
- Chí Nguyên viết và.

Nguyên đứng tên C3, có. Đăng đứng tên C5, có trang dashboard (US-506). Báo cáo còn ghi "Hải Đăngg" viết và nhóm cần xác nhận người này là ai.

**Phòng ngừa.** Bản nháp KB và TC của C3 do người không viết mã rà soát (Nguyễn Phan Anh). Ca của US-506 do Lê Quang Trường rà soát. Ca của US-303, US-304 và US-506 chạy chéo, tức người chạy L1 không phải tác giả mã.

**Xử lý nếu xảy ra.** Khi B13 thấy tỷ lệ lỗi của phần này thấp bất thường so với phần khác, cho một người khác chạy khám phá thêm 30 phút trên phần đó.

**Người theo dõi.** Lê Quang Trường.

### [RR-04] Kịch bản Selenium dễ vỡ vì giao diện ít id

Loại rủi ro: Công cụ. Khả năng 4, Ảnh hưởng 3, Điểm 12.

**Rủi ro.** Bộ chọn phần tử dựa vào văn bản hoặc cấu trúc DOM sẽ hỏng khi giao diện đổi nhẹ hoặc khi trang tải chậm. Kết quả là kịch bản tự động không ổn định qua 5 lần lặp.

**Căn cứ chấm điểm.** Các tệp `.jsx` trong `WebClient/src` không có thuộc tính `id`, `WebAdmin/src` chỉ có 1, và cả hai không có `data-testid` (đếm bằng grep ngày 19/12/2026).

**Phòng ngừa.** Trong Page Object, ưu tiên bộ chọn theo `name`, `placeholder` và nhãn nút. Dùng chờ tường minh (WebDriverWait), không dùng sleep cố định. Gom bộ chọn vào một chỗ để sửa một lần.

**Xử lý nếu xảy ra.** Ghi KBA là "Không ổn định" kèm nguyên nhân, và giữ ca thủ công tương ứng làm kết quả chính.

**Người theo dõi.** Hà Doãn Quân.

### [RR-05] Hình thức nộp bài chỉ bằng Jira

Loại rủi ro: Phạm vi và yêu cầu. Khả năng 2, Ảnh hưởng 4, Điểm 8.

**Rủi ro.** Giảng viên chấm theo sheet 16 của bộ mẫu, vốn yêu cầu tệp `.xlsx` hoặc `.docx`, trong khi nhóm chỉ nộp link Jira.

**Căn cứ chấm điểm.** Khó khăn K-14 ở D4. Nhóm đã xác nhận ngày 19/12/2026 rằng giảng viên chỉ nhận link Jira (`jira_config.md` mục C), nên khả năng thấp. Nếu sai thì phải xuất lại toàn bộ hồ sơ, nên ảnh hưởng cao.

**Phòng ngừa.** Giữ đủ bản nháp Markdown trong `HoSo_N07/nhap/` để chuyển sang `.docx` hoặc `.xlsx` khi cần. Đặt quyền xem Jira cho giảng viên trước khi nộp.

**Xử lý nếu xảy ra.** Xuất bộ lọc Jira ra CSV và chuyển các tài liệu DOC sang `.docx` trong buổi tối 20/12.

**Người theo dõi.** Đặng Hải Đăng.

### [RR-06] Thiếu thời gian

Loại rủi ro: Thời gian. Khả năng 4, Ảnh hưởng 4, Điểm 16.

**Rủi ro.** Từ B3 đến hạn nộp chỉ còn khoảng một ngày, nên các bước B4 đến B16 có thể không kịp mốc.

**Căn cứ chấm điểm.** Mốc ở mục 3 của cấu hình nhóm: B6 trước 10:00 và B10 trước 16:00 ngày 20/12. Lúc viết bản nháp này, C1 còn chưa xong B2.

**Phòng ngừa.**
- Chạy ca ưu tiên Cao trước.
- Mỗi cụm viết trước khoảng 10 ca để chạm mức 60 ca, phần còn lại viết sau.
- B7 và B12 chạy song song với B4 đến B6.
- Rà soát chéo theo cặp cố định để không phải chờ.

**Xử lý nếu xảy ra.** Bỏ bớt ca ưu tiên Thấp và ghi lý do vào DOC-07. Không bỏ ca ưu tiên Cao.

**Người theo dõi.** Đặng Hải Đăng.

### [RR-07] Giới hạn của gói Jira Free

Loại rủi ro: Công cụ. Khả năng 3, Ảnh hưởng 3, Điểm 9.

**Rủi ro.** Ghi hàng loạt bị giới hạn tốc độ (lỗi 429), dung lượng đính kèm có hạn, không có Resolution, không có ma trận truy vết. Có thể không đẩy kịp đầu ra hoặc không đính kèm đủ bằng chứng.

**Căn cứ chấm điểm.** Các khó khăn K-05, K-08, K-09 và K-12 ở D4. Đến nay đã đẩy hơn 240 work item mà chưa gặp lỗi 429.

**Phòng ngừa.**
- Đẩy theo từng bản nháp.
- Video lớn hơn 20 MB để link Google Drive.
- Chỉ số tính theo Status.
- Ma trận truy vết làm bằng script (B14).

**Xử lý nếu xảy ra.** Khi gặp 429 thì dừng J-PUSH và đợi vài phút rồi đẩy tiếp phần chưa xong, ghi rõ trong `nhat_ky.md`.

**Người theo dõi.** Đặng Hải Đăng.

### [RR-08] Đặc tả chưa đủ trước khi viết ca

Loại rủi ro: Phạm vi và yêu cầu. Khả năng 4, Ảnh hưởng 3, Điểm 12.

**Rủi ro.** Ca kiểm thử viết trên đặc tả còn thiếu, nên không kết luận được lỗi hoặc thiếu ca.

**Căn cứ chấm điểm.** Lúc viết bản nháp này:
- C1 chưa có YC và Story trên Jira.
- Toàn nhóm chưa có YC nào loại Phi chức năng, trong khi B2d cần ít nhất 3 YC như vậy có ngưỡng đo được.
- Nhiều YC luật trạng thái ở mức Phỏng đoán (ví dụ YC-508, YC-512, YC-514), nên chưa đủ căn cứ báo lỗi.

**Phòng ngừa.** B2d liệt kê việc các cụm phải bổ sung. Nhóm chốt kỳ vọng cho các YC Phỏng đoán trước B6. Thêm YC Phi chức năng có ngưỡng, ví dụ thời gian tải trang dashboard.

**Xử lý nếu xảy ra.** Ca dựa trên YC Phỏng đoán mà Không đạt thì ghi là Nghi vấn, không ghi là Bug.

**Người theo dõi.** Trương Nguyễn Chí Nguyên.

## C. Tự kiểm

| Mục | Kết quả | Ghi chú |
|---|---|---|
| 1 Mục tiêu dạng câu hỏi đo được, không ghi "để tìm lỗi" | Đạt | 7 câu hỏi, mỗi câu có cách đo |
| 2 Phạm vi sẽ kiểm theo Cụm, US, dải YC, Mức, Người | Đạt | Đầy đủ 7 cụm C1–C7, 29 US, 94 YC theo DOC-02 v2.0 |
| 3 Phạm vi không kiểm có đủ 6 mục bắt buộc | Đạt | Mobile App, chức năng dịch vụ chỉ mobile, hồi quy, hiệu năng, trình duyệt, thanh toán thật |
| 4 Mức kiểm thử | Đạt | |
| 5 Kỹ thuật hộp đen có đủ 5 nhóm điều kiện mà prompt nêu | Đạt | 76 ca dự kiến |
| 6 Kỹ thuật hộp trắng, bộ hàm, ngưỡng | Đạt | |
| 7 Môi trường, 8 Dữ liệu, 9 Công cụ | Đạt | |
| 10 đến 12 Bắt đầu, Tạm dừng, Hoàn thành chép đúng mục 5 và có mẫu số | Đạt | |
| 13 Phân công và lịch | Đạt một phần | Giờ ngoài các mốc cố định là đề xuất |
| 14 đến 17 | Đạt | Mục 16 để trống người rà soát và ngày duyệt |
| Ít nhất 7 RR, thuộc ít nhất 4 loại, đủ 7 rủi ro bắt buộc | Đạt | 8 RR, đủ 6 loại |
| Không có nội dung Mobile App ngoài phần loại trừ | Đạt | |

## Nguồn đã đọc

- `cau_hinh_nhom.md` mục 1, 2, 3, 5, 6, 7, 9 và `jira/jira_config.md`.
- Sổ tay mục A2, B3, D1, D2, D3, D4, D6, D7.
- Jira OMNI, đọc lúc 19:30 ngày 19/12/2026: Epic, Story, Yêu cầu, Tài liệu, Rủi ro. Trên Jira chưa có Rủi ro và chưa có DOC-02.
- Slide `Bai2_Ke_hoach_kiem_thu.pptx.pdf`, phần tiêu chí vào và ra đo được, IEEE 829, ma trận kiểm thử.
- `BaoCao_OmniMart_CNPM.docx` mục 6.1.
- `tests/`.

Chưa chạy J-PULL đầy đủ nên `jira/snapshot/latest/` chưa có; số liệu Jira lấy bằng truy vấn đọc trực tiếp.

## Câu hỏi cần chốt

1. Giờ đề xuất ở mục 13 (C1 xong B2 lúc 20:30, B2d xong 21:15) có phù hợp không? Trường và Nguyên cần xác nhận.
2. "Hải Đăngg" trong `BaoCao_OmniMart_CNPM.docx` (người viết và ) có phải Đặng Hải Đăng không? Nếu phải thì C5 cũng có phần tự kiểm, cần thêm người chạy chéo cho US-503 đến US-505.
3. Ai thêm YC Phi chức năng có ngưỡng, và thêm ở cụm nào? Đề xuất: thời gian tải dashboard (C5), thời gian phản hồi trang thanh toán (C3), thời gian tải trang chủ (C2).
4. Cặp rà soát chéo cố định cho B4 đến B6 có theo đề xuất ở RR-03 (Phan Anh rà C3, Trường rà US-506) không?

## Đã đẩy lên Jira

J-PUSH chạy lúc 20:28 ngày 19/12/2026 sau khi Đăng đồng ý trong chat. Đã tạo 9 work item, tất cả thành công. Trên Jira, mục 14 của DOC-03 ghi khóa của từng RR, mục 16 ghi "Nhóm duyệt: Cả nhóm, 19/12/2026" và mục 17 ghi phiên bản 1.0.

| Mã | Khóa Jira |
|---|---|
| RR-01 | OMNI-242 |
| RR-02 | OMNI-243 |
| RR-03 | OMNI-244 |
| RR-04 | OMNI-245 |
| RR-05 | OMNI-246 |
| RR-06 | OMNI-247 |
| RR-07 | OMNI-248 |
| RR-08 | OMNI-249 |
| DOC-03 | OMNI-250 |