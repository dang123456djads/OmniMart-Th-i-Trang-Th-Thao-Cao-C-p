# 🎯 TÓM TẮT PHẦN VIỆC CỦA ĐẶNG HẢI ĐĂNG & TƯ DUY CƠ SỞ ĐỂ TRẢ LỜI BẢO VỆ

> **Cách đọc tài liệu này:** Không học thuộc lòng. Mỗi phần việc đều đi theo trục **(1) Mình đã làm gì** → **(2) Bản chất / Nguyên lý đứng sau** → **(3) Hướng tự suy luận khi cô hỏi xoáy**. Nắm chắc phần **(2)** là bạn tự suy ra được câu trả lời cho mọi câu hỏi của cô.

---

## TỔNG QUAN 1 CÂU VỀ VAI TRÒ CỦA ĐẶNG HẢI ĐĂNG
Trong Nhóm 07, Đặng Hải Đăng là **Trưởng nhóm & chủ quản không gian Jira `OMNI`**, phụ trách **4 mảng trọng tâm**:
1. **Khởi tạo & cấu hình hạ tầng Jira `OMNI`** (16 loại phiếu, trường tuỳ chỉnh, workflow Bug).
2. **Lập Kế hoạch kiểm thử (`DOC-03` / `OMNI-250`) & quản trị `8` Rủi ro (`RR-01`–`08`)**.
3. **Phụ trách trọn vẹn cụm `C5` (Vòng đời đơn hàng, Dashboard Admin & Cổng Shipper):** `27` ca L1, phát hiện **`4` Bug `CONFIRMED`** (`BUG-501`–`504`).
4. **Rà soát cổng nộp hồ sơ cuối cùng (`B16` / `DOC-08` / `OMNI-821`)**, đính kèm báo cáo phủ `coverage_lcov.zip` và kiểm chứng chạy lại Selenium từ `.venv` sạch (`14/14 passed`).

---

## 1. KHỞI TẠO HẠ TẦNG JIRA `OMNI` (G0.6–G0.7)

- **Đã làm gì:** Tạo space `OMNI` (Scrum), thiết lập đầy đủ **16 work type**, các trường dữ liệu riêng cho kiểm thử (`Severity`, `Kết quả L1`, `Nguồn yêu cầu`, `Loại tài liệu`…), và quy trình trạng thái Bug (`NEW → CONFIRMED / NEED MORE INFO / DUPLICATE / NOT A BUG / REJECTED`).
- **Kiến thức cơ sở (Bản chất):**
  - **Vì sao không dùng mặc định của Jira (`Task/Bug` đơn giản) mà phải tạo workflow Bug riêng?** Trong kiểm thử chuyên nghiệp, không phải cứ Tester báo lỗi là Dev đi sửa ngay — phải có bước **Triage** (`NEW` → Test Lead xác minh thành `CONFIRMED`, hoặc loại bỏ nếu trùng `DUPLICATE` / hiểu nhầm `NOT A BUG`) để tránh lãng phí công sức sửa lỗi giả.
  - **Tách `Severity` (độ nghiêm trọng kỹ thuật) và `Priority` (độ ưu tiên sửa):** Hai khái niệm này không luôn trùng nhau. Ví dụ: lỗi sai chính tả tên thương hiệu ngoài trang chủ có `Severity = Thấp` (không hỏng hệ thống) nhưng `Priority = High` (mất uy tín, cần sửa gấp).
- **Nếu cô hỏi xoáy:** *"Tại sao nhóm dùng gói Jira Free có bị hạn chế gì không?"*  
  → **Suy luận từ nguyên lý:** Nhóm đã lường trước điều này ở rủi ro **`RR-07` (Giới hạn gói Jira Free — mọi người đều là admin)** nên bù lại bằng **quy ước phân quyền con người** (`cau_hinh_nhom.md` + nhật ký `nhat_ky.md`) thay vì phụ thuộc vào khóa quyền phần mềm.

---

## 2. KẾ HOẠCH KIỂM THỬ (`DOC-03`) & QUẢN TRỊ `8` RỦI RO (`RR-01`–`08`)

- **Đã làm gì:**
  - Lập **`[DOC-03] Kế hoạch kiểm thử` (`OMNI-250`)** chốt phạm vi, chiến lược, phân công và **3 bộ tiêu chuẩn**: *Tiêu chuẩn bắt đầu (Entry)*, *Tạm dừng (Suspension)* và *Hoàn thành (Exit Criteria)*. Đảm bảo **`DOC-03` được tạo sớm hơn Ca kiểm thử đầu tiên 54 phút 43 giây** (đúng kỷ luật quy trình).
  - Quản trị **8 Rủi ro (`RR-01`–`08`)**: tạm dừng Supabase Free (`RR-01`), lỡ chạy `seed_qa.sql` ghi đè dữ liệu chung (`RR-02`), người viết tự kiểm phần mình (`RR-03`), Selenium dễ vỡ vì thiếu `id` (`RR-04`), nộp bài chỉ bằng Jira (`RR-05`), thiếu thời gian (`RR-06`), giới hạn Jira Free (`RR-07`), đặc tả chưa đủ (`RR-08`).
- **Kiến thức cơ sở (Bản chất):**
  - **Tại sao `DOC-03` bắt buộc phải lập TRƯỚC khi viết Test Case?** Giống như xây nhà phải có bản vẽ trước khi mua gạch — nếu viết test trước khi có kế hoạch, nhóm sẽ không biết dừng ở đâu, không có tiêu chuẩn đo Đạt/Chưa đạt và rất dễ lệch phạm vi (viết lan man sang Mobile App).
  - **Kiểm thử dựa trên rủi ro (Risk-Based Testing):** Không có dự án nào đủ thời gian test vô hạn; quản trị rủi ro giúp ưu tiên nguồn lực vào chỗ dễ hỏng và gây thiệt hại lớn nhất (như đặt hàng, thanh toán, phân quyền).
- **Nếu cô hỏi xoáy:** *"Trong 8 rủi ro, rủi ro nào thực tế đã xảy ra hoặc nhóm đã phòng tránh tốt nhất?"*  
  → **Suy luận từ thực tế:** **`RR-02`** (nhóm dùng chung 1 Supabase nên tuyệt đối không chạy `seed_qa.sql` khi đang test chung, tránh xóa mất dữ liệu của thành viên khác) và **`RR-04`** (Selenium dùng mô hình Page Object + locator ổn định nên chạy lặp 5/5 lần không bị flaky).

---

## 3. CỤM `C5` (VÒNG ĐỜI ĐƠN HÀNG, DASHBOARD ADMIN & CỔNG SHIPPER)

- **Đã làm gì:** Thiết kế & chạy đủ **`27` ca L1** (`21` Đạt, `6` Không đạt), phát hiện **`4` Bug `CONFIRMED`**:
  - **`BUG-501` (`OMNI-710`, Cao):** API quản trị đơn hàng cho phép đổi ngược trạng thái `completed → pending` và nhảy cóc trạng thái.
  - **`BUG-502` (`OMNI-714`, Cao):** API Shipper cho phép nhận cả đơn **đã huỷ (`cancelled`)** và chuyển ngược lại thành đang giao (`shipping`).
  - **`BUG-503` (`OMNI-715`, Thấp):** API Shipper trả mã HTTP `442` không chuẩn thay vì `404` khi nhận đơn không tồn tại.
  - **`BUG-504` (`OMNI-716`, Nghiêm trọng):** API & Cổng Shipper cho phép **hoàn tất (`completed`) cả đơn đã huỷ hoặc còn đang chờ xử lý** → làm sai lệch thẳng doanh thu trên Dashboard Admin!
- **Kiến thức cơ sở (Bản chất):**
  - **Kỹ thuật Chuyển trạng thái (State Transition Testing):** Một đơn hàng phải đi theo máy trạng thái 1 chiều hợp lệ (`pending → processing → shipping → completed`, hoặc rẽ nhánh `cancelled`). Mọi chuyển đổi ngược hoặc nhảy cóc đều là **chuyển đổi bất hợp lệ (Invalid Transition)** — chỉ cần vẽ bảng trạng thái hợp lệ/bất hợp lệ là tự thiết kế ra ngay toàn bộ Test Case bắt sống `BUG-501`, `502`, `504`.
  - **Vì sao `BUG-504` là Nghiêm trọng còn `BUG-503` chỉ là Thấp?** Xếp hạng `Severity` dựa trên **tác động nghiệp vụ/tài chính**: `BUG-504` làm sai sổ sách doanh thu thật, còn `BUG-503` chỉ sai mã HTTP lỗi ở trường hợp biên, không làm hỏng dữ liệu.
- **Nếu cô hỏi xoáy:** *"Tại sao lỗi đổi ngược trạng thái đơn hàng lại nguy hiểm nếu giao diện đã ẩn nút?"*  
  → **Suy luận từ nguyên lý:** Server là nơi giữ tính toàn vẹn dữ liệu (Data Integrity). Nếu API không kiểm tra trạng thái hiện tại trước khi `UPDATE`, chỉ cần lỗi mạng (double-click), 2 nhân viên thao tác song song, hoặc gọi API trực tiếp là dữ liệu doanh thu bị sai lệch ngay lập tức.

---

## 4. RÀ SOÁT CỔNG CUỐI (`B16` / `DOC-08`) & KIỂM CHỨNG ĐỘC LẬP

- **Đã làm gì:**
  - Chạy rà soát toàn bộ **`762` work items** đối chiếu với **13 tiêu chí cổng D9** trong **`[DOC-08]` (`OMNI-821`)** → xác nhận **13/13 Đã đủ (100%)**.
  - Kiểm tra an toàn bảo mật trước khi nộp (`0` file `.env` thật, `0` token lộ trong git, `0` thông tin cá nhân ngoài seed).
  - Đính kèm bằng chứng độ phủ hộp trắng `coverage_lcov.zip` lên đủ 5 phiếu `WB-F01`–`05` (`OMNI-605`–`609`).
  - Tự tạo môi trường ảo **`.venv` sạch hoàn toàn** trên máy khác để cài lại `requirements.txt` và chạy `pytest -m core` → **`14/14 passed` (`107.54s`)**, chứng minh bộ Selenium chạy tái lập được chứ không chỉ "chạy được trên máy người viết".
- **Kiến thức cơ sở (Bản chất):**
  - **Tính tái lập (Reproducibility):** Một bộ kiểm thử tự động chỉ có giá trị khi **một người khác trên máy sạch** có thể cài và chạy ra đúng kết quả đó (tránh hội chứng *"works on my machine"*).
  - **Checklist cổng nộp (Quality Gate):** Rà soát cuối giúp đảm bảo không bị lỗi ngớ ngẩn (thiếu bằng chứng, sót Bug ở `NEW`, lộ mật khẩu/token trên git) trước khi bàn giao.

---

## 🧭 LA BÀN 5 NGUYÊN TẮC GỐC (GẶP CÂU HỎI LẠ CỨ BÁM VÀO ĐÂY MÀ SUY LUẬN)

1. **Kế hoạch (`DOC-03`) luôn đi trước thực thi (`TC`)** để có tiêu chuẩn rõ ràng và tránh làm lệch phạm vi.
2. **Mọi thực thể có vòng đời (như Đơn hàng)** bắt buộc phải kiểm thử bằng **Chuyển trạng thái** (cả luồng hợp lệ lẫn nhảy cóc/đi ngược).
3. **Đánh giá mức độ lỗi (`Severity`) dựa trên tác động tài chính & dữ liệu**, không dựa vào cảm tính.
4. **Tính tái lập là sống còn:** Kiểm thử hộp trắng phải có file coverage thật (`coverage_lcov.zip`), Selenium phải chạy lại được từ `.venv` sạch.
5. **Xong 100% quy trình kiểm thử (`13/13 D9`) ≠ sản phẩm sạch lỗi** — phát hiện 5 Bug Nghiêm trọng (gồm `BUG-504`) chính là giá trị lớn nhất của đội QA.
