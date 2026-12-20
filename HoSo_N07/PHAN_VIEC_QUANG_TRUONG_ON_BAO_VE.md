# 🎯 TÓM TẮT PHẦN VIỆC CỦA LÊ QUANG TRƯỜNG & TƯ DUY CƠ SỞ ĐỂ TRẢ LỜI BẢO VỆ

> **Cách đọc tài liệu này:** Không học thuộc lòng. Mỗi phần việc đều đi theo trục **(1) Mình đã làm gì** → **(2) Bản chất / Nguyên lý đứng sau** → **(3) Hướng tự suy luận khi cô hỏi xoáy**. Nắm chắc phần **(2)** là bạn tự suy ra được câu trả lời cho mọi câu hỏi của cô.

---

## TỔNG QUAN 1 CÂU VỀ VAI TRÒ CỦA LÊ QUANG TRƯỜNG
Trong Nhóm 07, Lê Quang Trường giữ vai trò **Test Lead (Trưởng nhóm kỹ thuật kiểm thử)**, phụ trách **3 mảng cốt lõi**:
1. **Lập Thủ tục thực thi kiểm thử lượt L1 (`B9` / `DOC-04` / `OMNI-614`)** để cả 5 thành viên chạy test đồng nhất, có bằng chứng rõ ràng.
2. **Phụ trách cụm `C1` (Tài khoản, Xác thực & Phân quyền):** cụm lớn nhất với **`40` ca L1** (`TC-000` + `39` ca C1), phát hiện **`3` Bug `CONFIRMED`** về thiếu tính năng và lỗ hổng thu hồi phiên (`BUG-101`–`103`).
3. **Thực hiện Triage (kiểm duyệt lỗi) cho toàn bộ `26/26` Bug của nhóm** (chuyển `NEW → CONFIRMED`, gán `Priority`), nâng cấp 3 yêu cầu `Phỏng đoán` lên `Đã kiểm chứng`, và gom 3 Bug gốc quan trọng (`BUG-203`, `BUG-307`, `BUG-402`).

---

## 1. THỦ TỤC THỰC THI KIỂM THỬ (`B9` / `DOC-04`)

- **Đã làm gì:**
  - Ban hành **`[DOC-04] Thủ tục kiểm thử lượt L1` (`OMNI-614`)** quy định chuẩn chung trước khi cả nhóm chạy test:
    - Thứ tự bắt buộc: chạy ca khởi động (**Smoke Test `TC-000`**) trước để chắc chắn WebClient, WebAdmin và Backend/Supabase đều sống; sau đó chạy ưu tiên các ca **Cao** trước.
    - Quy chuẩn dữ liệu môi trường (`Environment`: commit + trình duyệt + hệ điều hành) và quy chuẩn **bằng chứng** (chụp ảnh màn hình/raw API cho ca Không đạt, không đè dữ liệu của thành viên khác trên Supabase chung).
    - Nguyên tắc xử lý ca **Bị chặn (`Blocked`)**: không tự ý bỏ qua mà phải ghi rõ nguyên nhân chặn và gỡ chặn ngay khi đủ điều kiện.
- **Kiến thức cơ sở (Bản chất):**
  - **Smoke Test (`TC-000`) là gì và tại sao chạy đầu tiên?** Là bài kiểm tra nhanh xem hệ thống có "sống" và kết nối được CSDL hay không. Nếu `TC-000` trượt mà vẫn chạy tiếp 163 ca còn lại thì sẽ tốn công vô ích vì mọi lỗi lúc đó chỉ là lỗi môi trường.
  - **Vì sao cần Thủ tục thực thi (`DOC-04`) khi làm việc nhóm 5 người?** Nếu không có chuẩn chung, mỗi người ghi kết quả một kiểu, người quên chụp ảnh, người chạy `seed_qa.sql` xóa sạch đơn hàng của bạn mình → hồ sơ không thể tổng hợp và không có giá trị làm bằng chứng.
- **Nếu cô hỏi xoáy:** *"Tại sao `TC-000` lại có tới 2 `Lần chạy` (`165` Lần chạy cho `164` TC)?"*  
  → **Suy luận từ nguyên lý:** Vì `TC-000` là bài kiểm tra khởi động môi trường cục bộ; 2 thành viên chạy trên 2 máy tính khác nhau theo đúng quy định `DOC-04` đều phải kiểm tra môi trường máy mình đạt chuẩn trước khi chạy phần test của mình.

---

## 2. CỤM `C1` (TÀI KHOẢN, XÁC THỰC & PHÂN QUYỀN — `40` CA L1)

- **Đã làm gì:**
  - Thiết kế & chạy **`40` ca L1** (`37` Đạt – `92,5%`, `3` Không đạt), phụ trách toàn bộ luồng đăng ký, đăng nhập, hồ sơ, tải ảnh đại diện, quản lý người dùng (khoá/mở/đổi vai) và chặn `customer` vào WebAdmin.
  - Phát hiện **`3` Bug `CONFIRMED`**:
    1. **`BUG-101` (`OMNI-768`, Trung bình — `missing`):** Tab **"Bảo mật"** trên trang `/profile` bị trống hoàn toàn, không có form đổi mật khẩu như đặc tả.
    2. **`BUG-102` (`OMNI-769`, Cao — `functional`):** Tài khoản **đã bị Admin khoá (`is_active = false`)** nhưng nếu đang giữ token cũ thì **vẫn gọi được API lưu/sửa hồ sơ thành công**.
    3. **`BUG-103` (`OMNI-770`, Cao — `functional`):** Tài khoản nhân viên **đã bị Admin hạ vai về `customer`** nhưng dùng token cũ **vẫn xem được dữ liệu Cổng Shipper và gọi được API shipper**.
- **Kiến thức cơ sở (Bản chất):**
  - **Bản chất của lỗi JWT stateless (`BUG-102`, `BUG-103`):** Hệ thống dùng **JWT Token** chứa sẵn `role` và `userId` lúc đăng nhập. Nếu middleware ở Backend chỉ giải mã chữ ký JWT mà **không truy vấn lại trạng thái `is_active` và `role` mới nhất trong CSDL** (hoặc không có cơ chế thu hồi token/blacklist), thì mọi lệnh "Khoá tài khoản" hay "Hạ quyền" của Admin đều vô hiệu cho đến khi token cũ tự hết hạn!
  - **Kiểm thử phân quyền đa vai (RBAC Testing):** Với hệ thống có 5 vai trò (`customer`, `shipper`, `staff/CSKH`, `warehouse`, `admin`), phải kiểm tra theo ma trận **Vai trò × Chức năng** để đảm bảo cả 2 chiều: *vai được phép thì vào được*, và *vai không được phép (hoặc vừa bị hạ quyền) phải bị chặn ở cả UI lẫn API*.
- **Nếu cô hỏi xoáy:** *"Tại sao `BUG-102` và `BUG-103` lại là lỗi Cao chứ không phải Trung bình?"*  
  → **Suy luận từ nguyên lý:** Đây là lỗ hổng quản trị truy cập (**Broken Access Control**). Trong thực tế, khi một nhân viên nghỉ việc hoặc một tài khoản gian lận bị Admin khoá khẩn cấp mà họ vẫn tiếp tục thao tác được vào hệ thống nội bộ thì rủi ro thất thoát dữ liệu rất lớn.

---

## 3. VAI TRÒ TEST LEAD: TRIAGE BUG & KIỂM SOÁT CHẤT LƯỢNG LỖI (`B11`)

- **Đã làm gì:**
  - Rà soát và **duyệt `CONFIRMED` cho toàn bộ `26/26` Bug** (`0` Bug bị bỏ quên ở `NEW`, `0` Bug thiếu ảnh, `0` Bug thiếu liên kết `YC`/`TC`), đồng thời đặt **`Priority`** (`Highest` → `Low`) cho từng Bug để đội Dev biết lỗi nào sửa trước.
  - Trước khi cho phép mở 3 Bug mới ở các cụm khác, kiểm chứng trực tiếp lại hành vi hệ thống để **nâng cấp 3 yêu cầu từ `Phỏng đoán` lên `Đã kiểm chứng`** (`YC-205`, `YC-312`, `YC-405`) — đảm bảo giữ vững kỷ luật **`0` Bug nào được mở từ `YC Phỏng đoán`**.
  - Gom và lập 3 Bug gốc rất nặng cho các ca Không đạt chưa có phiếu:
    - **`BUG-307` (`OMNI-809`, Nghiêm trọng):** Đặt hàng vượt tồn kho / khi tồn kho biến thể bằng `0` (không trừ kho).
    - **`BUG-203` (`OMNI-808`, Cao):** Giao diện chi tiết sản phẩm cho thêm biến thể hết hàng (`stock = 0`) hoặc vượt tồn kho vào giỏ.
    - **`BUG-402` (`OMNI-810`, Trung bình):** API `POST /vouchers/apply` không chặn `subtotal` âm (`-100000`) hoặc chuỗi (`"abc"`).
- **Kiến thức cơ sở (Bản chất):**
  - **Bug Triage là gì và tại sao Test Lead phải làm?** Triage là bước "lọc và phân loại lỗi" trước khi chuyển sang Dev: kiểm tra xem lỗi có tái hiện được không, có bị trùng với Bug của thành viên khác không, có đủ bằng chứng chưa, mức `Severity` có hợp lý không, và gán `Priority` theo thứ tự ưu tiên kinh doanh. Nhờ bước này, nhóm đạt **`0` Bug không hợp lệ** (`Lỗi không hợp lệ = 0`).
  - **Tại sao không được mở Bug từ yêu cầu `Phỏng đoán`?** Vì nếu chưa kiểm chứng được hệ thống *lẽ ra phải chạy thế nào*, thì cái bạn tưởng là "lỗi" rất có thể chỉ là hành vi thiết kế bình thường → mở Bug vội sẽ bị Dev từ chối (`NOT A BUG`).

---

## 🧭 LA BÀN 5 NGUYÊN TẮC GỐC (GẶP CÂU HỎI LẠ CỨ BÁM VÀO ĐÂY MÀ SUY LUẬN)

1. **Luôn chạy Smoke Test (`TC-000`) trước** để loại trừ lỗi môi trường trước khi chạy đại trà.
2. **Xác thực JWT mà không kiểm tra lại `is_active` & `role` mới nhất** sẽ tạo lỗ hổng thu hồi phiên nghiêm trọng (`BUG-102`, `103`).
3. **Không có bằng chứng tái hiện & yêu cầu đã kiểm chứng thì chưa mở Bug** (tránh `NOT A BUG` và `0` Bug từ `Phỏng đoán`).
4. **Triage (chuyển `NEW → CONFIRMED` + đặt `Priority`) là màng lọc chất lượng của Test Lead**, giúp Dev tập trung xử lý đúng 5 lỗi Nghiêm trọng trước tiên.
5. **Gom nhiều ca Không đạt cùng nguyên nhân gốc về 1 Bug** (37 Failed → 26 Bug) để theo dõi gọn, không thổi phồng số lượng lỗi.
