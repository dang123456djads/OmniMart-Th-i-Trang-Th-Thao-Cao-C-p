# 🎯 TÓM TẮT PHẦN VIỆC CỦA CHÍ NGUYÊN & TƯ DUY CƠ SỞ ĐỂ TRẢ LỜI BẢO VỆ

> **Cách đọc tài liệu này:** Không học thuộc lòng số liệu. Mỗi phần việc đều có **(1) Mình đã làm gì** → **(2) Bản chất / Nguyên lý đứng sau** → **(3) Hướng tự suy luận khi cô hỏi xoáy**. Nắm được phần **(2)** là bạn tự suy ra được câu trả lời cho mọi câu hỏi biến thể của cô.

---

## TỔNG QUAN 1 CÂU VỀ VAI TRÒ CỦA CHÍ NGUYÊN
Trong Nhóm 07, Chí Nguyên phụ trách **5 mảng cốt lõi xuyên suốt từ đầu đến cuối dự án**:
1. **Định khung phạm vi & đặc tả yêu cầu** (`DOC-00`, `DOC-01`, `DOC-02`).
2. **Phụ trách cụm `C3` (Giỏ hàng & Đặt hàng)** + trực tiếp chạy tay **`61` ca L1** (31 ca phần mình + hỗ trợ chạy 30 ca `C6/C7`) & báo cáo lỗi thực tế.
3. **Đo lường, truy vết & viết Báo cáo tổng kết** (`DOC-06`, `DOC-07`, script `truy_vet.py`, `chi_so.py`, rà soát `DOC-08`).
4. **Mở rộng Kiểm thử tự động Selenium** từ 14 ca cốt lõi lên **`103/164` ca (`62,8%`)** & xây chiến lược phân tách Auto/Manual.
5. **Tích hợp AIO Tests + thiết lập Filters, Board & Dashboard lai (Hybrid)** cho toàn nhóm.

---

## 1. ĐỊNH KHUNG PHẠM VI & ĐẶC TẢ (`DOC-00`, `DOC-01`, `DOC-02`)

- **Đã làm gì:** Chốt cấu hình Jira/AIO (`DOC-00`), chốt ranh giới dự án (`DOC-01`: chỉ test WebClient/WebAdmin/Backend API, không test Mobile App, không sửa code), và chủ biên `DOC-02` tổng hợp **`94` Yêu cầu (`YC`)** từ 7 cụm.
- **Kiến thức cơ sở (Bản chất):**
  - Trong kiểm thử, **không có "chuẩn đúng" (Test Oracle) thì không thể kết luận hệ thống sai**. Vì dự án không có tài liệu SRS hoàn chỉnh từ đầu, nhóm phải phân loại độ tin cậy của từng yêu cầu thành 4 mức (`Có tài liệu`, `Suy ra từ hành vi`, `Đã kiểm chứng`, `Phỏng đoán`) và **cấm mở Bug dựa trên `Phỏng đoán`**.
  - Việc viết song song **`29 User Story` (`126 AC`)** và **`94 YC`** là để tách 2 góc nhìn: `Story` mô tả nhu cầu người dùng (quản lý Backlog Agile), còn `YC` là mức đặc tả kỹ thuật mịn hơn (có cả 3 YC phi chức năng về tốc độ/bảo mật) để gắn liên kết trực tiếp tới từng Test Case và Bug.
- **Nếu cô hỏi xoáy:** *"Tại sao không kiểm thử luôn Mobile App / tại sao không sửa code luôn?"*  
  → **Suy luận từ nguyên lý:** Kiểm thử phải có **phạm vi (Scope) rõ ràng** phù hợp thời gian/tài nguyên, và đội QA hoạt động **độc lập với Dev** (tách bạch vai trò phát hiện lỗi và sửa lỗi để giữ tính khách quan).

---

## 2. CỤM `C3` (GIỎ HÀNG & ĐẶT HÀNG) + THỰC THI `61` CA L1 & BÁO CÁO BUG

- **Đã làm gì:**
  - Thiết kế & phụ trách cụm **`C3`** (`4` Story, `14` YC, `25` TC) — đây là **cụm rủi ro cao nhất toàn hệ thống** (`7` Bug / `14` YC = mật độ `0,500`, cao nhất 7 cụm).
  - Trực tiếp thực thi **`61` ca L1** (31 ca `C2/C3/C5` + hỗ trợ chạy trọn 30 ca `C6/C7`), gỡ 2 ca `TC-701/702` khỏi trạng thái `Blocked` bằng cách tạo đơn hàng `completed` thật trên hệ thống (đưa tổng `Blocked` toàn dự án về **`0`**), chụp ảnh bằng chứng và báo cáo các lỗi trọng yếu.
- **Kiến thức cơ sở (Bản chất):**
  - **Kỹ thuật thiết kế hộp đen không phải là "bấm bừa":**
    - *Giá trị biên (BVA):* Phí ship miễn phí ở mốc `500.000₫` → phải thử `499.999₫`, `500.000₫`, `500.001₫`.
    - *Bảng quyết định (Decision Table):* Tổ hợp VIP còn hạn/hết hạn × có/không Voucher × trên/dưới 500k → phát hiện lệch tổng tiền FE–BE (`BUG-303`, `603`, `604`).
    - *Đoán lỗi (Error Guessing) & Test API trực tiếp:* Giao diện Web có thể ẩn nút hoặc tính đúng, nhưng **mọi kiểm tra bảo mật/tiền bạc/tồn kho bắt buộc phải nằm ở Backend (Never Trust the Client)**. Nhờ gọi trực tiếp API, mới bắt sống 3 lỗi cực nặng mà bấm UI bình thường không bao giờ thấy:
      1. **`BUG-304` (Nghiêm trọng):** Sửa payload `shipping_fee=0`, `discount_amount` lớn trên `POST /checkout` → đặt được đơn **0 đồng**.
      2. **`BUG-602` (Nghiêm trọng):** API `POST /user/upgrade-vip` trả về luôn chuỗi **`password` hash bcrypt** và không chặn vai `shipper`.
      3. **`BUG-702` (Nghiêm trọng):** API `POST /reviews` dính lỗi **IDOR** — cho phép đánh giá hộ đơn hàng của người khác hoặc đơn chưa hoàn tất.
  - **Nguyên tắc gom lỗi (Root Cause):** `37` ca Không đạt chỉ tạo `26` Bug vì nhiều ca hỏng do **cùng 1 nguyên nhân gốc ở code** → gom về 1 Bug và liên kết tới tất cả TC liên quan để tránh tạo Bug trùng lặp (`0` lỗi không hợp lệ).
- **Nếu cô hỏi xoáy:** *"Tại sao có ca lỗi giao diện không thấy mà vẫn tính là Bug Nghiêm trọng?"*  
  → **Suy luận từ nguyên lý:** Kẻ gian không dùng giao diện web mà gửi request thẳng tới API (qua Postman/curl/DevTools). Ẩn nút trên giao diện chỉ là trải nghiệm người dùng (UX), **không phải bảo mật**.

---

## 3. TRUY VẾT, CHỈ SỐ & BÁO CÁO TỔNG KẾT (`DOC-06`, `DOC-07`, SCRIPT ĐO ĐẠC)

- **Đã làm gì:**
  - Viết script Python kéo dữ liệu sống từ Jira (`truy_vet.py`, `chi_so.py`) để sinh số liệu chính xác, không đếm tay.
  - Lập **`DOC-06` Ma trận truy vết (`OMNI-812`)**: chứng minh phủ **`126/126 AC (100%)`** và **`29/29 Story`**.
  - Chủ biên **`DOC-07` Báo cáo tổng kết (`OMNI-813`)** và rà soát làm sạch **`DOC-08` (`OMNI-821`)**.
- **Kiến thức cơ sở (Bản chất):**
  - **Ma trận truy vết (RTM)** trả lời 2 câu hỏi sống còn: *(1) Có yêu cầu nào bị bỏ sót chưa test không?* và *(2) Khi 1 Bug xảy ra, nó ảnh hưởng tới những yêu cầu/tính năng nào?*
  - **Phân biệt rạch ròi 2 khái niệm dễ nhầm:**
    1. **Hoàn thành kế hoạch kiểm thử (`Exit Criteria` = Đạt 100%):** Đã chạy đủ `164/164` ca, `0` ca Bị chặn, mọi ca Không đạt đều có Bug `CONFIRMED`, phủ nhánh hộp trắng `99,69% >= 80%`.
    2. **Điều kiện phát hành sản phẩm (`Go / No-Go` = `No-Go`):** Vẫn còn **`5` Bug Nghiêm trọng** (tài chính & bảo mật) và chỉ số nghiêm trọng `DSI = 2,69/4,00` → **chưa thể phát hành** dù đội QA đã làm xong 100% phần việc của mình.
  - **Không bao giờ viết "hệ thống không có lỗi":** Theo nguyên lý kiểm thử (ISTQB), kiểm thử chỉ chứng minh sự *tồn tại* của lỗi chứ không thể chứng minh hệ thống *vắng mặt hoàn toàn lỗi*.
- **Nếu cô hỏi xoáy:** *"Nhóm đạt 100% chỉ tiêu kế hoạch rồi, sao lại kết luận chưa phát hành được?"*  
  → **Suy luận từ nguyên lý:** Kế hoạch kiểm thử là thước đo *chất lượng công việc của đội QA*, còn quyết định phát hành dựa trên *mức độ rủi ro của sản phẩm* (còn lỗi Nghiêm trọng = dừng release).

---

## 4. MỞ RỘNG KIỂM THỬ TỰ ĐỘNG SELENIUM (`103/164` CA — `62,8%`)

- **Đã làm gì:**
  - Dựa trên kiến trúc Page Object Model (POM) 14 ca cốt lõi (`KBA-01`–`05`) do Hà Doãn Quân xây dựng, phân tích toàn bộ 164 TC để phân loại rõ **103 ca tự động hoá được** vs **61 ca nên giữ chạy tay**.
  - Chạy mở rộng thêm 7 bộ kịch bản `KBA-06`–`12` (`OMNI-814`–`820`, 89 ca), xuất báo cáo JUnit XML thật (`83 Passed / 20 Failed` trong `13–14` phút) và bổ sung chiến lược phân tầng **L1/L2** vào `DOC-07`.
- **Kiến thức cơ sở (Bản chất):**
  - **Không bao giờ tự động hoá 100% (Bài toán ROI):**
    - *Nên tự động hoá (`103` ca):* Các luồng lặp lại nhiều lần (đăng nhập, tìm kiếm, đặt hàng, phân quyền, hồi quy sau khi Dev sửa Bug), đầu vào/đầu ra rõ ràng.
    - *Giữ chạy tay (`61` ca):* Các ca cần cảm quan giao diện (UI/layout), tải file thực tế, đo thời gian phản hồi, kiểm thử khám phá hoặc thao tác môi trường phức tạp (viết code tự động tốn công bảo trì hơn chạy tay).
  - **Mô hình Page Object Model (POM):** Tách riêng phần *tìm phần tử giao diện (Locator)* khỏi *logic kịch bản test* → khi giao diện đổi 1 nút bấm, chỉ sửa đúng 1 file Page chứ không phải sửa cả 100 file test.
- **Nếu cô hỏi xoáy:** *"Tại sao không chạy tự động hết 164 ca luôn cho nhanh?"*  
  → **Suy luận từ nguyên lý:** Chi phí viết & bảo trì script cho 61 ca đặc thù cao hơn lợi ích mang lại; tự động hoá tốt nhất là kết hợp **Regression tự động (`103` ca)** + **Manual/Exploratory (`61` ca)**.

---

## 5. TÍCH HỢP AIO TESTS, FILTERS, BOARD & DASHBOARD HYBRID

- **Đã làm gì:**
  - Thiết lập **AIO Tests** chạy song song với Jira: viết `export_aio_csv.py` (đưa 164 ca lên AIO), `sync_aio_l1.py` (đồng bộ kết quả L1 & 26 Defects qua REST API vào **`OMNI-CY-4`**), import JUnit XML 103 ca Selenium vào **`OMNI-CY-5`** (`4` Defects), phân bổ `User Assignment` & `Owner` cho đủ 5 thành viên.
  - Chuẩn hoá trạng thái Jira (`736` phiếu non-Bug → `Done`, giữ `26` Bug ở `CONFIRMED`), tạo **4 JQL Filters**, mở **Sprint 1** trên Board (`26` Bug `Confirmed` + `9` `DOC` `Done`), và xây **Dashboard Hybrid 6 ô** (`OmniMart N07`).
- **Kiến thức cơ sở (Bản chất):**
  - **Vì sao dùng song song Jira + AIO Tests?** Jira thuần mạnh về quản trị quy trình, liên kết phiếu và xử lý Bug (`Triage`, `Filters`, `Board`), nhưng yếu về quản lý *đợt chạy kiểm thử* (`Cycle`) và vẽ biểu đồ tiến độ theo thành viên. AIO Tests bù đúng khoảng trống đó.
  - **Tại sao `Filters` là nền móng của `Dashboard`?** `Filters` lưu sẵn câu truy vấn JQL để tra cứu 1 chạm và cấp **dữ liệu sống (real-time)** cho các biểu đồ Jira trên Dashboard (sửa 1 Bug → Dashboard tự nhảy số, không phải làm báo cáo Excel thủ công).
  - **Tại sao Dashboard của nhóm kết hợp cả 2 (Hybrid)?** Tầng trên (AIO Tests) cho thấy **tiến độ thực thi của 5 thành viên + kết quả Selenium**; tầng dưới (Jira thuần) cho thấy **phân bổ mức độ nghiêm trọng của 26 Bug + ghim ngay 5 lỗi Nghiêm trọng** → 1 màn hình phục vụ cả QA Lead, PM lẫn Dev.
- **Nếu cô hỏi xoáy:** *"Sao trên Jira các ca Không đạt L1 lại ở trạng thái `Done`, còn trong AIO có tận 267 case?"*  
  → **Suy luận từ nguyên lý:**
  - `Done` là trạng thái **công việc** (đã chạy xong ca đó rồi), còn `Không đạt` là **kết quả kiểm thử** (khác với Bug đang mở ở `CONFIRMED` chờ Dev sửa).
  - `267` case trong AIO = `164` ca Manual (`OMNI-CY-4`) + `103` ca Selenium (`OMNI-CY-5`) — hai bộ khác mục đích nên tách riêng, không tính trùng.

---

## 🧭 LA BÀN 5 NGUYÊN TẮC GỐC (GẶP CÂU HỎI LẠ CỨ BÁM VÀO ĐÂY MÀ SUY LUẬN)

1. **Mục tiêu kiểm thử là phát hiện rủi ro, không phải chứng minh "hết lỗi".**
2. **Đừng tin giao diện (Client) — quy tắc tiền bạc, tồn kho và phân quyền phải được kiểm tra ở Server (API/Hộp trắng).**
3. **Mọi kết luận phải dựa trên số liệu truy vết thật** (từ Yêu cầu → TC → Lần chạy → Ảnh/XML bằng chứng → Bug), tuyệt đối không ước lượng hay dựa vào phỏng đoán.
4. **Chọn đúng công cụ cho đúng việc:** Chạy tay cho khám phá & nghiệp vụ phức tạp; Hộp trắng (Jest) cho nhánh logic tính toán; Tự động (Selenium POM) cho hồi quy lặp lại; Jira cho quản trị Bug & truy vết; AIO Tests cho tiến độ thực thi.
5. **Tách bạch "hoàn thành việc kiểm thử" (100% Done) với "sản phẩm đủ chuẩn ra mắt" (No-Go vì còn 5 Bug Nghiêm trọng).**
