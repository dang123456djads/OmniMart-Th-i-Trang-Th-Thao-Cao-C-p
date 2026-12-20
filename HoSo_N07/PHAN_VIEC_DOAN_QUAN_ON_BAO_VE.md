# 🎯 TÓM TẮT PHẦN VIỆC CỦA HÀ DOÃN QUÂN & TƯ DUY CƠ SỞ ĐỂ TRẢ LỜI BẢO VỆ

> **Cách đọc tài liệu này:** Không học thuộc lòng. Mỗi phần việc đều đi theo trục **(1) Mình đã làm gì** → **(2) Bản chất / Nguyên lý đứng sau** → **(3) Hướng tự suy luận khi cô hỏi xoáy**. Nắm chắc phần **(2)** là bạn tự suy ra được câu trả lời cho mọi câu hỏi của cô.

---

## TỔNG QUAN 1 CÂU VỀ VAI TRÒ CỦA HÀ DOÃN QUÂN
Trong Nhóm 07, Hà Doãn Quân là **chủ lực Kiểm thử tự động (Selenium WebDriver + POM)** và phụ trách **2 cụm chức năng `C2` (Sản phẩm, Danh mục, Yêu thích) & `C4` (Voucher)**:
1. **Thiết kế & thực thi `36` ca L1** (thuộc cụm `C3` phần đặt hàng/hiệu năng, `C4` Voucher và kiểm tra sản phẩm), phát hiện **`5` Bug `CONFIRMED`** (`BUG-401`, `BUG-303`–`306`) gồm cả lỗi mua hàng **0 đồng** và lỗi **hiệu năng API**.
2. **Xây dựng toàn bộ kiến trúc Kiểm thử tự động Selenium WebDriver (Python + pytest + Page Object Model)** đạt chuẩn **10/10 quy tắc POM** (`B12a`–`B12d`).
3. **Đứng tên `Automation Owner` của toàn bộ bộ tự động hoá (`103` ca trong `OMNI-CY-5`)**, trong đó **5 kịch bản cốt lõi (`KBA-01`–`05`, 14 ca)** đạt **`5/5` lần chạy ổn định 100%**.

---

## 1. XÂY DỰNG KIẾN TRÚC SELENIUM + PAGE OBJECT MODEL (`B12`)

- **Đã làm gì:**
  - Thiết kế bộ khung kiểm thử tự động bằng **Python + `pytest` + Selenium WebDriver** (`40` tệp `.py`), tự kiểm tra đạt **10/10 quy tắc POM** (`B12d_kiem_tra_pom.md`).
  - Xây dựng **5 kịch bản cốt lõi (`KBA-01`–`05` = `OMNI-758`–`762`, 14 ca)** phủ các luồng quan trọng nhất: đăng nhập (`KBA-01`), tìm kiếm/lọc sản phẩm (`KBA-02`), biên phí ship 500.000₫ (`KBA-03`), áp voucher (`KBA-04`), phân quyền Sidebar & Cổng Shipper (`KBA-05`).
  - Chạy lặp **`5/5` lần độc lập** cho cả 5 `KBA` cốt lõi, xuất đầy đủ file báo cáo chuẩn `--junitxml` đính kèm lên Jira → kết luận **`Ổn định` (100% pass, không chập chờn)**.
  - Trên nền khung POM này, bộ tự động hoá được mở rộng lên **`103/164` ca (`62,8%`)** trên AIO Tests Cycle **`OMNI-CY-5`** (`83 Passed / 20 Failed`, `4 Defects`, thời lượng `14m 21s`).
- **Kiến thức cơ sở (Bản chất):**
  - **Page Object Model (POM) là gì và tại sao bắt buộc phải dùng?**
    - Nếu viết code tìm nút bấm (`By.XPATH`, `By.CSS_SELECTOR`) trộn chung vào file test, thì mỗi lần Dev đổi tên 1 nút trên trang Login, bạn phải đi sửa cả chục file test.
    - **POM tách riêng 2 lớp:** lớp **Page** (chỉ chứa vị trí nút/ô nhập và hành động thao tác trang) và lớp **Test** (chỉ chứa kịch bản kiểm tra & câu lệnh `assert`). Giao diện đổi → sửa đúng 1 chỗ ở file Page!
  - **Tại sao phải chạy lặp 5 lần mới kết luận `Ổn định`?**
    - Kiểm thử giao diện trình duyệt rất dễ bị lỗi **Flaky Test** (lúc đỗ lúc trượt dù code không đổi, do mạng chậm hoặc phần tử chưa kịp hiện). Dùng **Explicit Wait (`WebDriverWait`)** thay vì `time.sleep()` cứng và chạy lặp 5/5 lần đạt hết để chứng minh script thực sự tin cậy.
  - **Tại sao báo cáo xuất `--junitxml`?** Vì JUnit XML là định dạng chuẩn quốc tế mà hầu hết công cụ quản lý test (như **AIO Tests**, Jenkins, GitHub Actions) đều đọc và import kết quả tự động được.
- **Nếu cô hỏi xoáy:** *"Trong `OMNI-CY-5` có 103 ca mà sao có 20 ca Failed? Có phải script viết sai không?"*  
  → **Suy luận từ nguyên lý:** **Không!** Trong kiểm thử, một ca tự động **Failed** khi hệ thống thật **đang có Bug** (ví dụ `BUG-401`, `BUG-303`, `BUG-603`, `BUG-604`, `BUG-203` chưa được Dev sửa) chính là dấu hiệu **script hoạt động đúng** vì nó đã bắt lại được lỗi! Riêng 14 ca cốt lõi (`KBA-01`–`05`) là các ca thuộc tính năng đang hoạt động đúng nên đạt `14/14 passed` cả 5 lần lặp.

---

## 2. CỤM `C2` (SẢN PHẨM, DANH MỤC) & `C4` (VOUCHER) + `36` CA L1

- **Đã làm gì:**
  - Thiết kế đặc tả, User Story (`US-201`–`205`, `US-401`–`403`) và kịch bản cho cụm **Sản phẩm/Danh mục (`C2`)** và **Voucher (`C4`)**.
  - Trực tiếp thực thi **`36` ca L1** (`24` Đạt, `12` Không đạt) và phát hiện **`5` Bug `CONFIRMED`** cực kỳ giá trị:
    1. **`BUG-304` (`OMNI-765`, Nghiêm trọng):** API `POST /checkout` tin thẳng `shipping_fee` và `discount_amount` từ client gửi lên → cho phép gian lận đặt đơn **0 đồng**.
    2. **`BUG-303` (`OMNI-764`, Cao):** Tài khoản **VIP đã hết hạn** vẫn bị tính giá VIP (500.000₫) thay vì giá gốc ở trang thanh toán.
    3. **`BUG-401` (`OMNI-763`, Cao):** Tạo voucher sai biên/thiếu trường trên WebAdmin làm Backend văng lỗi **HTTP 500 Server Error** thay vì trả `400 Bad Request` kèm thông báo rõ ràng.
    4. **`BUG-306` (`OMNI-767`, Trung bình — Phi chức năng):** Đo thời gian phản hồi API `POST /checkout` trung bình **`3.858,8 ms`**, vượt xa ngưỡng yêu cầu phi chức năng **`2.000 ms`** (`YC-314`).
    5. **`BUG-305` (`OMNI-766`, Trung bình — UI):** Trang chi tiết đơn `/orders/:id` không hiển thị địa chỉ nhận hàng thật và sai nhãn phương thức thanh toán.
- **Kiến thức cơ sở (Bản chất):**
  - **Lỗi HTTP `500` khi nhập liệu sai (`BUG-401`):** Nguyên tắc thiết kế API là **mọi lỗi do người dùng nhập sai** phải được kiểm tra và trả về mã nhóm **`4xx` (`400 Bad Request` / `422`)**; trả về **`500 Internal Server Error`** nghĩa là server bị crash/chưa bắt ngoại lệ (*unhandled exception*).
  - **Kiểm thử Phi chức năng (`BUG-306`):** Kiểm thử không chỉ là *"chức năng có chạy được không?"* mà còn là *"chạy có đủ nhanh không?"*. Nhờ đo thời gian phản hồi nhiều lần lấy trung bình (`3.858,8 ms > 2.000 ms`), nhóm có bằng chứng định lượng rõ ràng cho `YC-314`.
  - **Kiểm thử giá trị biên & tổ hợp (BVA & Decision Table):** Rất hiệu quả với Voucher và VIP (ngày hết hạn `vip_expire_at < hiện tại`, `% giảm giá` âm hoặc > 100%, đơn hàng quanh mốc `500.000₫`).
- **Nếu cô hỏi xoáy:** *"Tại sao lỗi HTTP 500 ở màn hình tạo voucher lại được xếp mức Cao?"*  
  → **Suy luận từ nguyên lý:** Mã `500` chứng tỏ server không kiểm soát được dữ liệu đầu vào trước khi ghi vào CSDL, vừa làm người dùng (Admin) không hiểu mình nhập sai ở đâu, vừa tiềm ẩn rủi ro lỗi dây chuyền hoặc lộ thông tin nội bộ của database.

---

## 🧭 LA BÀN 5 NGUYÊN TẮC GỐC (GẶP CÂU HỎI LẠ CỨ BÁM VÀO ĐÂY MÀ SUY LUẬN)

1. **POM tách Locator khỏi Logic Test** để giảm chi phí bảo trì khi giao diện thay đổi.
2. **Dùng Explicit Wait + chạy lặp 5/5 lần** để loại trừ Flaky Test và chứng minh độ ổn định.
3. **Auto test Failed vì hệ thống đang có Bug = script tốt** (đang làm đúng nhiệm vụ phát hiện lỗi hồi quy).
4. **Lỗi do người dùng nhập sai phải trả `4xx`, tuyệt đối không được để server văng `500`.**
5. **Kiểm thử phải phủ cả Chức năng lẫn Phi chức năng** (như hiệu năng `BUG-306`) và **không tin dữ liệu tiền bạc gửi từ Client** (`BUG-304`).
