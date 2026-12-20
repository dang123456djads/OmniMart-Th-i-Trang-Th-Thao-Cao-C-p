# 🎯 TÓM TẮT PHẦN VIỆC CỦA NGUYỄN PHAN ANH & TƯ DUY CƠ SỞ ĐỂ TRẢ LỜI BẢO VỆ

> **Cách đọc tài liệu này:** Không học thuộc lòng. Mỗi phần việc đều đi theo trục **(1) Mình đã làm gì** → **(2) Bản chất / Nguyên lý đứng sau** → **(3) Hướng tự suy luận khi cô hỏi xoáy**. Nắm chắc phần **(2)** là bạn tự suy ra được câu trả lời cho mọi câu hỏi của cô.

---

## TỔNG QUAN 1 CÂU VỀ VAI TRÒ CỦA NGUYỄN PHAN ANH
Trong Nhóm 07, Nguyễn Phan Anh là **chủ lực Kiểm thử hộp trắng Backend (Jest + Supertest)**, đồng thời phụ trách thiết kế **2 cụm `C6` (VIP) & `C7` (Đánh giá & Chat CSKH)** và **bộ Chỉ số kiểm thử (`B13` / `DOC-05`)**:
1. **Kiểm thử hộp trắng (`B7`):** Viết unit/integration test cho **5 hàm nghiệp vụ cốt lõi (`WB-F01`–`05`)**, đạt độ phủ nhánh trung bình **`99,69%`** (vượt xa mục tiêu `>= 80%`).
2. **Thiết kế đặc tả, Story & `30` Ca kiểm thử cho cụm `C6` (VIP) và `C7` (Đánh giá & Chat)** — phát hiện **`7` Bug `CONFIRMED`** (`BUG-601`–`604`, `BUG-701`–`703`), trong đó có **2 Bug Nghiêm trọng** về bảo mật (`BUG-602`, `BUG-702`).
3. **Phụ trách bộ Chỉ số kiểm thử (`B13` / `DOC-05` / `OMNI-811`):** Đo lường tỷ lệ Đạt, mật độ lỗi, chỉ số nghiêm trọng `DSI` và đánh giá lại điểm 8 Rủi ro (`RR-01`–`08`).

---

## 1. KIỂM THỬ HỘP TRẮNG BACKEND BẰNG JEST + SUPERTEST (`B7`)

- **Đã làm gì:**
  - Chọn đúng **5 hàm xử lý tiền bạc và trạng thái quan trọng nhất** của Backend (`OmniMart_BTL-main/MobileApp/backend/tests/` — 5 tệp `.test.js`):
    - **`WB-F01` (`OMNI-605`):** `POST /vouchers/apply` (tính giảm giá voucher) → **`100%`** câu lệnh & nhánh.
    - **`WB-F02` (`OMNI-606`):** `POST /checkout` (tính tổng tiền & tạo đơn hàng) → **`98,33%`** câu lệnh / **`98,46%`** nhánh.
    - **`WB-F03` (`OMNI-607`):** `PUT /shipper/orders/:id/claim` (shipper nhận đơn) → **`100%`** câu lệnh & nhánh.
    - **`WB-F04` (`OMNI-608`):** `PUT /shipper/orders/:id/complete` (shipper hoàn tất đơn) → **`100%`** câu lệnh & nhánh.
    - **`WB-F05` (`OMNI-609`):** `PUT /orders/:id/status` (đổi trạng thái đơn) → **`100%`** câu lệnh & nhánh.
  - **Độ phủ nhánh trung bình: `99,69%`** (mục tiêu kế hoạch `>= 80%`), xuất báo cáo thật `coverage_lcov.zip` đính kèm lên đủ 5 phiếu.
- **Kiến thức cơ sở (Bản chất):**
  - **Sự khác nhau giữa Phủ câu lệnh (Statement Coverage) và Phủ nhánh (Branch Coverage):**
    - *Phủ câu lệnh* chỉ đảm bảo mỗi dòng code được chạy ít nhất 1 lần.
    - *Phủ nhánh* chặt hơn nhiều: mỗi câu lệnh `if (điều kiện)` bắt buộc phải có ca làm điều kiện đó **Đúng (`true`)** VÀ ca làm nó **Sai (`false`)**. Đạt phủ nhánh `99,69%` nghĩa là gần như mọi rẽ nhánh logic trong 5 hàm đều đã được kiểm chứng.
  - **Vì sao dùng Mock (giả lập CSDL) khi chạy Jest?** Để test chạy độc lập trong vài giây, không phụ thuộc mạng hay làm bẩn dữ liệu Supabase chung, và dễ dàng ép hệ thống rơi vào các nhánh lỗi hiếm gặp (như lỗi truy vấn DB, hết hạn voucher, đơn không tồn tại).
  - **Hộp trắng có tìm ra lỗi thật không?** **Có!** Chính ca hộp trắng `WB-F02-14` đã soi thẳng vào code `POST /checkout` và chứng minh backend tin thẳng `shipping_fee`/`discount_amount` từ client gửi lên (`BUG-304` mua hàng 0₫).
- **Nếu cô hỏi xoáy:** *"Tại sao `WB-F02` đạt `98,46%` chứ không phải `100%`, có sao không?"*  
  → **Suy luận từ nguyên lý:** Trong thực tế, 1–2% nhánh còn lại thường là nhánh phòng thủ khó kích hoạt hoặc code chết (*defensive/unreachable branch*). Mục tiêu chuẩn công nghiệp là `>= 80%`; việc đạt `98,46%` (trung bình `99,69%`) mà **không bịa/sửa code nguồn** thể hiện tính trung thực khoa học của nhóm.

---

## 2. CỤM `C6` (THÀNH VIÊN VIP) & `C7` (ĐÁNH GIÁ & CHAT HỖ TRỢ)

- **Đã làm gì:**
  - Thiết kế đặc tả, User Story (`US-601`–`603`, `US-701`–`703`) và **`30` Ca kiểm thử** (`TC-601`–`615`, `TC-701`–`715`), đạt `20` Đạt / `10` Không đạt ở L1, liên kết **`7` Bug `CONFIRMED`**:
    - **Cụm `C6` (4 Bug — mật độ `0,444` Bug/YC, cao thứ 2 hệ thống):**
      - **`BUG-602` (`OMNI-802`, Nghiêm trọng):** API `POST /user/upgrade-vip` **lộ nguyên chuỗi `password` hash bcrypt** trong phản hồi JSON và không chặn tài khoản vai `shipper`.
      - **`BUG-601` (`OMNI-801`, Cao):** Gia hạn VIP ghi đè về `hiện tại + 30 ngày` thay vì cộng dồn vào hạn cũ (làm khách đang còn hạn bị mất ngày VIP).
      - **`BUG-603` & `BUG-604` (`OMNI-803`, `804`, Cao):** VIP hết hạn vẫn mở khoá trang `/special-offers`, và trang `/checkout` tính tổng tiền VIP lệch `20.000₫–45.000₫` so với server lưu.
    - **Cụm `C7` (3 Bug):**
      - **`BUG-702` (`OMNI-806`, Nghiêm trọng):** Lỗi bảo mật **IDOR** trên `POST /reviews` — không kiểm tra đơn hàng có thuộc về người đang đăng nhập hay đã `completed` chưa, cho phép đánh giá hộ đơn người khác hoặc dùng tài khoản `shipper` đi đánh giá.
      - **`BUG-701` (`OMNI-805`, Thấp):** Cho phép gửi đánh giá chỉ toàn dấu cách `"   "`.
      - **`BUG-703` (`OMNI-807`, Thấp):** Badge số tin nhắn chưa đọc trên `FloatingChat` hiển thị sai (`1` thay vì `2`).
- **Kiến thức cơ sở (Bản chất):**
  - **Lỗi IDOR (Insecure Direct Object Reference — `BUG-702`) là gì?** Là lỗ hổng phân quyền khi API chỉ kiểm tra *"bạn đã đăng nhập chưa?"* (Authentication) mà **quên kiểm tra** *"bạn có phải chủ sở hữu của đơn hàng `#id` này không?"* (Authorization). Chỉ cần đổi `order_id` trong request là thao tác được dữ liệu người khác.
  - **Lỗi rò rỉ dữ liệu nhạy cảm (`BUG-602`):** API không bao giờ được `SELECT *` rồi trả nguyên dòng bảng `users` (chứa cột `password`) về trình duyệt, kể cả khi mật khẩu đã mã hoá hash.
  - **Nhất quán Frontend – Backend (`BUG-603`, `604`):** Nếu FE và BE tự viết 2 công thức tính tiền/kiểm tra hạn VIP riêng nhau mà không đồng bộ, khách hàng sẽ thấy một giá khi bấm đặt hàng nhưng hoá đơn lưu lại là một giá khác.
- **Nếu cô hỏi xoáy:** *"Tại sao `BUG-702` lại xếp Nghiêm trọng trong khi chỉ là chức năng đánh giá sản phẩm?"*  
  → **Suy luận từ nguyên lý:** Vì đây là **lỗ hổng bảo mật phân quyền (IDOR)** cho phép vượt quyền thao tác trên dữ liệu của người dùng khác và làm giả toàn bộ hệ thống uy tín/đánh giá sản phẩm bằng tài khoản bất kỳ.

---

## 3. CHỈ SỐ KIỂM THỬ (`B13` / `DOC-05`)

- **Đã làm gì:** Xây dựng bảng chỉ số đo lường chất lượng toàn dự án (`OMNI-811`):
  - Tỷ lệ chạy L1: `164/164 (100%)` · Tỷ lệ Đạt: `127/164 (77,44%)` · `0` Bị chặn.
  - Mật độ lỗi chung: `26 / 94 = 0,277` Bug/YC (nóng nhất là `C3: 0,500` và `C6: 0,444`).
  - **Chỉ số nghiêm trọng trung bình (`DSI`):** **`2,69 / 4,00`** (quy trọng số: Nghiêm trọng = 4, Cao = 3, Trung bình = 2, Thấp = 1).
- **Kiến thức cơ sở (Bản chất):**
  - **Tại sao không chỉ nhìn vào tổng số Bug mà cần thêm `DSI` và Mật độ lỗi?**
    - 10 Bug lỗi chính tả (`DSI ≈ 1,0`) ít nguy hiểm hơn nhiều so với 5 Bug mất tiền/lộ mật khẩu (`DSI = 4,0`).
    - **`DSI = 2,69 / 4,00`** cho thấy trung bình mỗi Bug đều nằm gần mức **Cao**, kết hợp mật độ lỗi tập trung vào **C3 (đặt hàng)** và **C6 (VIP)** → đây là căn cứ định lượng vững chắc để khuyến nghị **chưa phát hành**.

---

## 🧭 LA BÀN 5 NGUYÊN TẮC GỐC (GẶP CÂU HỎI LẠ CỨ BÁM VÀO ĐÂY MÀ SUY LUẬN)

1. **Phủ nhánh (Branch Coverage) mạnh hơn Phủ câu lệnh** vì ép kiểm tra cả nhánh `true` lẫn `false` của mọi điều kiện.
2. **Hộp đen + Hộp trắng bổ trợ nhau:** Hộp đen kiểm tra trải nghiệm tổng thể, Hộp trắng soi tận góc khuất tính toán trong code Backend.
3. **Authentication (đã đăng nhập) ≠ Authorization (có quyền trên dữ liệu đó)** — thiếu bước thứ 2 sẽ sinh ra lỗi **IDOR** (`BUG-702`).
4. **Không bao giờ trả cột `password` (kể cả đã hash) trong JSON response** (`BUG-602`).
5. **Chỉ số kiểm thử (`DSI`, Mật độ lỗi) dùng để ra quyết định quản trị**, không phải để trang trí báo cáo.
