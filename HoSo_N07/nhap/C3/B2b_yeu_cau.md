---
buoc: B2b
cum: C3
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Nguyễn Phan Anh
---

# Bản nháp B2b – Yêu cầu, Luật nghiệp vụ, Nghi vấn & Phiên khám phá cụm C3 (Giỏ hàng & đặt hàng)

> Parent chung của toàn bộ work item cụm C3: Epic `[C3] Giỏ hàng & đặt hàng` (`OMNI-62`).
> Assignee mặc định: `Chí Nguyên` (Trương Nguyễn Chí Nguyên).
> Mức tin cậy áp dụng đúng `HoSo_N07/cau_hinh_nhom.md` mục 4; giá trị chọn đúng bảng D6 của `testing-deliverables-workflow-v2.md`.

---

## 1. Danh sách Yêu cầu (14 YC: `YC-301` → `YC-314`)

### YC-301
- **Work type:** Yêu cầu
- **Summary:** `[YC-301] Khách đã đăng nhập thêm biến thể sản phẩm vào giỏ hàng, chỉnh số lượng và xoá sản phẩm trên trang giỏ hàng
- **Trường = giá trị:** `Loại YC = Chức năng`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Khách đã đăng nhập (customer/VIP) thêm sản phẩm kèm biến thể (size, màu) từ trang chi tiết sản phẩm vào giỏ hàng, xem danh sách trên trang giỏ hàng, tăng/giảm số lượng và xoá từng sản phẩm khỏi giỏ với tạm tính cập nhật tức thì.
 - **Luật nghiệp vụ kèm theo:** Hai biến thể khác nhau của cùng sản phẩm tách thành 2 dòng riêng; bấm `-` khi số lượng đang là `1` sẽ xoá sản phẩm khỏi giỏ (`LN-303`); khi giỏ rỗng hiển thị trạng thái trống kèm nút `Tiếp tục mua sắm`.
 - **Cách nhóm biết:** CNPM mục 2.1a (tr. 7), mục 5.1 (tr. 22); Quan sát `P-C3-1` dòng 4–6 (`P-C3-1_01.png`);.
 - **Điểm còn nghi vấn:** `NV-302` (trang giỏ hàng không hiển thị tên size/màu đã chọn trên từng dòng).

### YC-302
- **Work type:** Yêu cầu
- **Summary:** `[YC-302] Giỏ hàng WebClient lưu trên bộ nhớ trình duyệt và giữ nguyên số lượng sau khi tải lại trang`
- **Trường = giá trị:** `Loại YC = Giao diện`; `Mức tin cậy = Suy ra từ hành vi`; `Ưu tiên kiểm thử = Trung bình`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Khách sử dụng WebClient giữ nguyên danh sách sản phẩm và số lượng trong giỏ hàng (giỏ hàng lưu trên trình duyệt trên bộ nhớ trình duyệt) khi tải lại trang (F5) hoặc chuyển giữa các trang mua sắm.
 - **Luật nghiệp vụ kèm theo:** Dữ liệu giỏ đọc/ghi đồng bộ với bộ nhớ trình duyệt mỗi khi thêm, sửa số lượng hoặc xoá; badge số lượng trên thanh điều hướng khớp tổng số lượng sản phẩm trong giỏ.
 - **Cách nhóm biết:** Quan sát `P-C3-1` dòng 5, 7 (`P-C3-1_02.png`);.
 - **Điểm còn nghi vấn:** `NV-301` (đăng xuất không xoá giỏ hàng lưu trên trình duyệt làm rò rỉ giỏ sang tài khoản khác); `NV-302` (trang giỏ hàng ghi cứng phí ship `Miễn phí`); `NV-305` (giỏ giữ giá cũ khi Admin sửa giá).

### YC-303
- **Work type:** Yêu cầu
- **Summary:** `[YC-303] Khách chưa đăng nhập bị chặn thêm vào giỏ và bị chuyển về trang đăng nhập khi thanh toán từ trang giỏ hàng
- **Trường = giá trị:** `Loại YC = Bảo mật và phân quyền`; `Mức tin cậy = Suy ra từ hành vi`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Khách chưa đăng nhập bị chặn thao tác thêm sản phẩm vào giỏ trên trang chi tiết sản phẩm (nút hiển thị `"Đăng nhập để mua hàng"`, bấm vào báo alert và chuyển trang đăng nhập) và bị chuyển về trang đăng nhập nếu bấm `"Thanh toán ngay"` từ trang giỏ hàng.
 - **Luật nghiệp vụ kèm theo:** Chưa có phiên đăng nhập (`!user`) → không được thêm item vào giỏ và không được chuyển sang trang thanh toán.
 - **Cách nhóm biết:** Quan sát `P-C3-1` dòng 1–3;.
 - **Điểm còn nghi vấn:** `NV-301` (nếu trình duyệt còn giỏ hàng lưu trên trình duyệt từ phiên cũ, tài khoản khác đăng nhập vào vẫn thấy giỏ cũ).

### YC-304
- **Work type:** Yêu cầu
- **Summary:** `[YC-304] Khách đã đăng nhập xem danh sách địa chỉ trên trang thanh toán, tự chọn mặc định và đổi được địa chỉ giao hàng`
- **Trường = giá trị:** `Loại YC = Chức năng`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Khách đã đăng nhập xem được toàn bộ địa chỉ giao hàng của chính mình (chức năng quản lý địa chỉ giao hàng) trên trang thanh toán; hệ thống tự động chọn sẵn địa chỉ gắn `Mặc định` (`is_default = true`) và cho phép chọn sang địa chỉ khác trước khi đặt hàng.
 - **Luật nghiệp vụ kèm theo:** Tài khoản có ≥ 1 địa chỉ → ưu tiên chọn địa chỉ `is_default`, nếu không có thì chọn địa chỉ đầu tiên (`LN-304`); tài khoản có `0` địa chỉ hiển thị thông báo hướng dẫn thêm địa chỉ mới.
 - **Cách nhóm biết:** README mục Tính năng nổi bật; CNPM mục 2.1a (tr. 7), mục 4.3 (tr. 20); Quan sát `P-C3-1` dòng 8, 11 (`P-C3-1_03.png`, `P-C3-1_05.png`);.
 - **Điểm còn nghi vấn:** Không có.

### YC-305
- **Work type:** Yêu cầu
- **Summary:** `[YC-305] Khách đã đăng nhập thêm địa chỉ giao hàng mới ngay trên trang thanh toán khi nhập đủ 3 trường bắt buộc`
- **Trường = giá trị:** `Loại YC = Chức năng`; `Mức tin cậy = Suy ra từ hành vi`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Khách đã đăng nhập mở form `"Thêm địa chỉ mới"` trên trang thanh toán, nhập họ tên người nhận (`full_name`), số điện thoại (`phone`), địa chỉ cụ thể (`address`) và lưu thành công lên server (chức năng quản lý địa chỉ giao hàng), đồng thời tự chọn địa chỉ vừa tạo.
 - **Luật nghiệp vụ kèm theo:** Bắt buộc đủ 3 trường (thiếu trường ở dịch vụ hệ thống trả `từ chối do dữ liệu không hợp lệ`, để trống trên form bị HTML5 `required` chặn); địa chỉ đầu tiên của tài khoản tự đặt `is_default = true` (`LN-304`).
 - **Cách nhóm biết:** Quan sát `P-C3-1` dòng 9–10, 13 (`P-C3-1_04.png`);.
 - **Điểm còn nghi vấn:** `NV-303` (form và dịch vụ hệ thống chấp nhận chuỗi toàn khoảng trắng `" "` và số điện thoại sai định dạng `"abc"`).

### YC-306
- **Work type:** Yêu cầu
- **Summary:** `[YC-306] Khách chưa đăng nhập bị chặn thực hiện chức năng quản lý địa chỉ giao hàng (từ chối do chưa xác thực); mỗi tài khoản chỉ thấy địa chỉ của mình`
- **Trường = giá trị:** `Loại YC = Bảo mật và phân quyền`; `Mức tin cậy = Suy ra từ hành vi`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Khách chưa đăng nhập (không có phiên đăng nhập phiên đăng nhập hợp lệ) bị backend từ chối khi thực hiện chức năng quản lý địa chỉ giao hàng và chức năng quản lý địa chỉ giao hàng với mã HTTP `từ chối do chưa đăng nhập` (`{"message":"chưa đăng nhập"}`); khách đã đăng nhập chỉ truy vấn được địa chỉ gắn với `req.user.id` của chính mình.
 - **Luật nghiệp vụ kèm theo:** Mọi request đến chức năng địa chỉ giao hàng phải qua cơ chế kiểm tra xác thực; chức năng quản lý địa chỉ giao hàng lọc theo `.eq("user_id", req.user.id)`.
 - **Cách nhóm biết:** CNPM mục 2.2 (tr. 8), mục 4.3 (tr. 20); Quan sát `P-C3-1` dòng 13 (mỗi chức năng dịch vụ `GET` và chức năng quản lý địa chỉ giao hàng không phiên đăng nhập thử 1 lần đều trả `từ chối do chưa đăng nhập`);.
 - **Điểm còn nghi vấn:** Không có.

### YC-307
- **Work type:** Yêu cầu
- **Summary:** `[YC-307] Phí vận chuyển trên trang thanh toán miễn phí khi tạm tính sau giảm VIP ≥ lỗi xử lý hệ thống.000₫, ngược lại 30.000₫`
- **Trường = giá trị:** `Loại YC = Luật nghiệp vụ`; `Mức tin cậy = Đã kiểm chứng`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Khách hàng (thường hoặc VIP) trên trang thanh toán được miễn phí vận chuyển (`0₫`) khi tạm tính sau giảm VIP đạt từ `lỗi xử lý hệ thống.000₫` trở lên, và chịu phí vận chuyển `30.000₫` khi tạm tính sau giảm VIP nhỏ hơn `lỗi xử lý hệ thống.000₫`.
 - **Luật nghiệp vụ kèm theo:** Biên `499.999₫` → `30.000₫`; biên `lỗi xử lý hệ thống.000₫` và `lỗi xử lý hệ thống.001₫` → `Miễn phí` (`0₫`), áp dụng sau khi đã trừ giảm giá VIP (`LN-301`).
 - **Cách nhóm biết:** Quan sát `P-C3-2` dòng 4–5 (`P-C3-2_01.png`, `P-C3-2_02.png`, `P-C3-2_03.png` – đã thử lặp có chủ đích 6 ca biên trên cả tài khoản thường và tài khoản VIP);.
 - **Điểm còn nghi vấn:** `NV-302` (trang giỏ hàng luôn ghi cứng `Miễn phí`); `NV-306` (phí ship chỉ tính ở FE, server tin thẳng phí vận chuyển từ client).

### YC-308
- **Work type:** Yêu cầu
- **Summary:** `[YC-308] trang thanh toán hiển thị hóa đơn chi tiết và tính tổng thanh toán đúng công thức sau VIP, ship và voucher`
- **Trường = giá trị:** `Loại YC = Luật nghiệp vụ`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Khách hàng trên trang thanh toán xem được hóa đơn chi tiết gồm tổng giá gốc, giảm giá VIP (nếu là VIP), giảm giá voucher (nếu áp), phí vận chuyển và tổng thanh toán cuối cùng không âm.
 - **Luật nghiệp vụ kèm theo:** `Tổng thanh toán = max(0, tạm tính sau giảm VIP + phí vận chuyển − giảm giá voucher)`; voucher giảm trên tiền hàng, không trừ vào phí vận chuyển (`LN-302`).
 - **Cách nhóm biết:** README mục Tính năng nổi bật; CNPM mục 5.1 (tr. 22); Quan sát `P-C3-2` dòng 4–6 (`P-C3-2_04.png`);.
 - **Điểm còn nghi vấn:** `NV-304` (tài khoản VIP hết hạn thấy giảm VIP trên trang thanh toán nhưng server lưu giá gốc, chênh `+100.000₫`); `NV-305` (giỏ giữ giá cũ khi Admin đổi giá sản phẩm).

### YC-309
- **Work type:** Yêu cầu
- **Summary:** `[YC-309] Hệ thống máy chủ ở chức năng đặt hàng phải tính và bảo toàn giá bán, giá VIP, phí ship và giảm giá phía server`
- **Trường = giá trị:** `Loại YC = Bảo mật và phân quyền`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Hệ thống backend khi xử lý chức năng đặt hàng phải lấy giá sản phẩm/biến thể, kiểm tra hiệu lực VIP, tính phí vận chuyển và xác thực mã giảm giá từ CSDL ở phía server để chống giả mạo số tiền từ phía client.
 - **Luật nghiệp vụ kèm theo:** Không chấp nhận phí vận chuyển hoặc số tiền giảm giá tuỳ ý do client gửi lên nếu không khớp quy tắc phí ship và điều kiện voucher hợp lệ trong CSDL.
 - **Cách nhóm biết:** README mục Kiến trúc hệ thống (1. Backend dịch vụ hệ thống); CNPM mục 1.2 (tr. 5), mục 2.2 (tr. 8 – *"Giá VIP và tổng tiền đơn hàng tính phía Backend (server-side) – chống giả mạo từ client"*); Quan sát `P-C3-2` dòng 1–2 (đơn `#7` và `#8`);.
 - **Điểm còn nghi vấn:** `NV-306` (hiện tại chức năng đặt hàng chỉ bảo toàn giá sản phẩm/VIP từ CSDL, còn phí vận chuyển, số tiền giảm giá và `voucher_code` tin thẳng từ request client).

### YC-310
- **Work type:** Yêu cầu
- **Summary:** `[YC-310] Khách đã đăng nhập chọn COD hoặc Chuyển khoản ngân hàng và đặt hàng thành công tạo đơn pending`
- **Trường = giá trị:** `Loại YC = Chức năng`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Khách đã đăng nhập có địa chỉ giao hàng và giỏ không rỗng chọn phương thức thanh toán `COD` hoặc `Chuyển khoản Ngân hàng` (`bank` – hiển thị thông tin Techcombank và mã nội dung `OM<6 ký tự cuối user.id>`) rồi bấm `"Xác nhận Đặt hàng"` để tạo đơn mới ở trạng thái `pending`, xoá rỗng giỏ hàng và chuyển về trang danh sách đơn hàng.
 - **Luật nghiệp vụ kèm theo:** Tạo đồng bộ bản ghi trong `orders` (`status = pending`, `payment_method = cod|bank`), chi tiết dòng sản phẩm trong đơn hàng và `payments` (`status = pending`); hiển thị toast `"Đặt hàng thành công! Cảm ơn bạn đã ủng hộ OmniMart."`.
 - **Cách nhóm biết:** README mục Tính năng nổi bật; CNPM mục 2.1a (tr. 7), mục 4.3 (tr. 20); Quan sát `P-C3-2` dòng 8–9 (`P-C3-2_07.png`);.
 - **Điểm còn nghi vấn:** `NV-307` (trang chi tiết đơn hàng hardcode phương thức COD và địa chỉ mẫu `"Minh Tú (Demo)"`; WebAdmin trang quản lý đơn hàng không hiển thị phương thức thanh toán).

### YC-311
- **Work type:** Yêu cầu
- **Summary:** `[YC-311] Hệ thống từ chối đặt hàng khi chưa chọn địa chỉ giao hàng hoặc giỏ hàng rỗng`
- **Trường = giá trị:** `Loại YC = Luật nghiệp vụ`; `Mức tin cậy = Suy ra từ hành vi`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Khách đặt hàng khi chưa chọn địa chỉ giao hàng hoặc khi giỏ hàng rỗng sẽ bị từ chối ở cả giao diện và backend dịch vụ hệ thống kèm thông báo lỗi rõ ràng, không tạo đơn mới.
 - **Luật nghiệp vụ kèm theo:** Trên trang thanh toán chưa chọn địa chỉ → toast `"Vui lòng chọn hoặc thêm địa chỉ nhận hàng"`; chức năng đặt hàng thiếu `address_id` → HTTP `400` `{"message":"Missing address"}`; `items: []` → HTTP `400` `{"message":"Cart is empty"}`. *(Lưu ý: nhánh đã đăng nhập truy cập trực tiếp trang thanh toán khi giỏ rỗng → chuyển về trang giỏ hàng chỉ đọc từ mã nguồn chưa quan sát chạy tay, sẽ kiểm chứng ở B10).*
 - **Cách nhóm biết:** Quan sát `P-C3-1` dòng 8 (`P-C3-1_03.png`) và `P-C3-2` dòng 3 (mỗi nhánh UI thiếu địa chỉ, dịch vụ hệ thống thiếu `address_id`, dịch vụ hệ thống `items: []` thử 1 lần);.
 - **Điểm còn nghi vấn:** Không có.

### YC-312
- **Work type:** Yêu cầu
- **Summary:** `[YC-312] Hệ thống không cho đặt vượt tồn kho biến thể và trừ tồn kho khi đặt hàng thành công`
- **Trường = giá trị:** `Loại YC = Luật nghiệp vụ`; `Mức tin cậy = Phỏng đoán`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Khách hàng không thể đặt mua biến thể sản phẩm có tồn kho bằng `0` hoặc đặt số lượng lớn hơn tồn kho hiện có (`product_variants.stock`), và tồn kho biến thể phải giảm tương ứng sau khi đơn hàng được tạo thành công.
 - **Luật nghiệp vụ kèm theo:** `quantity ≤ product_variants.stock` và `stock > 0` tại thời điểm chức năng đặt hàng; sau khi tạo đơn, `stock` mới = `stock` cũ − `quantity`.
 - **Cách nhóm biết:** Cột `stock` trong `product_variants` (giả thuyết ``); Quan sát thực tế `P-C3-2` dòng 10–11 (`P-C3-2_08.png`, `P-C3-2_09.png`) cho thấy hiện hệ thống **chưa** kiểm tra và **chưa** trừ tồn kho. (Giữ mức `Phỏng đoán` vì README/CNPM không nêu rõ quy tắc trừ tồn kho ở checkout).
 - **Điểm còn nghi vấn:** `NV-308` (cần nhóm/GV xác nhận đây là yêu cầu bắt buộc trước khi lập Bug cho ``).

### YC-313
- **Work type:** Yêu cầu
- **Summary:** `[YC-313] Khách chưa đăng nhập bị chặn truy cập trang thanh toán (chuyển trang đăng nhập) và bị từ chối thực hiện chức năng đặt hàng (từ chối do chưa xác thực)`
- **Trường = giá trị:** `Loại YC = Bảo mật và phân quyền`; `Mức tin cậy = Suy ra từ hành vi`; `Ưu tiên kiểm thử = Cao`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Khách chưa đăng nhập khi truy cập trực tiếp trang thanh toán bị chuyển hướng ngay về trang đăng nhập kèm thông báo `"Vui lòng đăng nhập để thanh toán"`, và khi gọi trực tiếp chức năng đặt hàng không có phiên đăng nhập bị từ chối với HTTP `từ chối do chưa đăng nhập` (`{"message":"chưa đăng nhập"}`).
 - **Luật nghiệp vụ kèm theo:** Mọi request đặt hàng đều yêu cầu phiên đăng nhập hợp lệ qua cơ chế kiểm tra xác thực.
 - **Cách nhóm biết:** CNPM mục 2.2 (tr. 8), mục 4.3 (tr. 20); Quan sát `P-C3-1` dòng 2 (UI, thử 1 lần) và `P-C3-2` dòng 3 (dịch vụ hệ thống, thử 1 lần);.
 - **Điểm còn nghi vấn:** `NV-309` (nhấn F5 trực tiếp trên trang thanh toán khi đã đăng nhập vẫn bị đẩy về trang đăng nhập).

### YC-314
- **Work type:** Yêu cầu
- **Summary:** `[YC-314] Thời gian phản hồi tạo đơn hàng chức năng đặt hàng không vượt quá 2.000 ms trên môi trường kiểm thử`
- **Trường = giá trị:** `Loại YC = Phi chức năng`; `Mức tin cậy = Suy ra từ hành vi`; `Ưu tiên kiểm thử = Trung bình`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Phát biểu:** Khi khách đã đăng nhập gửi yêu cầu đặt hàng hợp lệ (chức năng đặt hàng, 1–5 sản phẩm, thanh toán COD hoặc chuyển khoản) trên môi trường kiểm thử local, hệ thống phải trả về phản hồi hoàn tất tạo đơn trong thời gian `≤ 2.000 ms`.
 - **Luật nghiệp vụ kèm theo:** Ngưỡng đo: thời gian phản hồi `≤ 2.000 ms` (trung bình qua 3 lần đo độc lập). Cách đo: xem cột `Time` của request chức năng đặt hàng trong Chrome DevTools → tab Network hoặc đo bằng PowerShell `Measure-Command { Invoke-RestMethod... }`.
 - **Cách nhóm biết:** CNPM mục 2.2 (tr. 8 – tiêu chí Phi chức năng: Hiệu năng / Tốc độ phản hồi); quan sát thực tế tại `P-C3-2` dòng 8–9 (đặt đơn COD/chuyển khoản hoàn tất tức thì < 2 giây); ngưỡng `≤ 2.000 ms` được nhóm thống nhất bổ sung để đạt tiêu chí cổng D9 mục 2.
 - **Điểm còn nghi vấn:** Không có (YC Phi chức năng độc lập, kiểm thử hiệu năng cơ bản ở B6/B10).

---

## 2. Luật nghiệp vụ (4 LN: `LN-301` → `LN-304`)

### LN-301
- **Work type:** Luật nghiệp vụ
- **Summary:** `[LN-301] Ngưỡng miễn phí vận chuyển lỗi xử lý hệ thống.000₫ tính trên tạm tính sau giảm VIP`
- **Trường = giá trị:** `Số lần thử lại = 6`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Luật:** Trên trang thanh toán, nếu `subtotalAfterVip ≥ lỗi xử lý hệ thống.000₫` thì `shippingFee = 0₫` (`Miễn phí`), ngược lại `shippingFee = 30.000₫`.
 - **Phép thử đã làm:** Thử lần lượt 6 sản phẩm `[QA]` ở `P-C3-2` dòng 4–5: khách thường (`499.999₫` → `30.000₫`; `lỗi xử lý hệ thống.000₫` → `0₫`; `lỗi xử lý hệ thống.001₫` → `0₫`) và khách VIP (`600.000₫` giảm VIP còn `499.999₫` → `30.000₫`; còn `lỗi xử lý hệ thống.000₫` → `0₫`; còn `lỗi xử lý hệ thống.001₫` → `0₫`).
 - **Số lần thử lại:** 6
 - **YC liên quan:** `YC-307`

### LN-302
- **Work type:** Luật nghiệp vụ
- **Summary:** `[LN-302] Công thức tổng thanh toán không âm và voucher không giảm phí vận chuyển`
- **Trường = giá trị:** `Số lần thử lại = 2`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Luật:** `Tổng thanh toán = max(0, tạm tính sau giảm VIP + phí vận chuyển − giảm giá voucher)`. Voucher 100% (`PCT100`) chỉ giảm tối đa bằng tiền hàng sau VIP, không trừ vào phí vận chuyển `30.000₫`.
 - **Phép thử đã làm:** Thử 2 trường hợp ở `P-C3-2` dòng 6 (`P-C3-2_04.png`): `[QA] Biên ship lỗi xử lý hệ thống.000` + `PCT100` → `0₫`; `[QA] Biên ship 499.999` + `PCT100` → giảm `-499.999₫`, còn phí ship `30.000₫`, tổng `30.000₫`.
 - **Số lần thử lại:** 2
 - **YC liên quan:** `YC-308`

### LN-303
- **Work type:** Luật nghiệp vụ
- **Summary:** `[LN-303] Giảm số lượng trên trang giỏ hàng xuống dưới 1 tự động xoá sản phẩm khỏi giỏ`
- **Trường = giá trị:** `Số lần thử lại = 1`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Luật:** Khi người dùng bấm nút `-` trên dòng sản phẩm có số lượng bằng `1` tại trang giỏ hàng, hệ thống gọi `removeFromCart(id)` và xoá ngay sản phẩm khỏi giỏ hàng lưu trên trình duyệt không hiển thị hộp thoại xác nhận.
 - **Phép thử đã làm:** Thử ở `P-C3-1` dòng 6: bấm `-` trên dòng `[QA] Tồn kho & biến thể` (`350.000₫`, SL `1`) → sản phẩm biến mất ngay, tạm tính giảm tương ứng.
 - **Số lần thử lại:** 1
 - **YC liên quan:** `YC-301`

### LN-304
- **Work type:** Luật nghiệp vụ
- **Summary:** `[LN-304] Tự đặt mặc định cho địa chỉ đầu tiên và ưu tiên chọn địa chỉ mặc định trên trang thanh toán
- **Trường = giá trị:** `Số lần thử lại = 1`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Luật:** Khi thêm địa chỉ đầu tiên cho tài khoản có `0` địa chỉ (`addresses.length === 0`), hệ thống tự gửi `is_default: true`. Khi mở trang thanh toán với tài khoản có nhiều địa chỉ, hệ thống tự chọn địa chỉ có `is_default = true` bất kể vị trí trong danh sách.
 - **Phép thử đã làm:** Mỗi vế của luật thử 1 lần ở `P-C3-1` dòng 9 (`noaddress@gmail.com` thêm địa chỉ đầu tiên tự gắn badge `Mặc định`) và dòng 11 (`customer@gmail.com` tự chọn địa chỉ `12 Nguyễn Trãi…` có badge `Mặc định` dù nằm thứ 2).
 - **Số lần thử lại:** 1
 - **YC liên quan:** `YC-304`, `YC-305`

---

## 3. Nghi vấn (9 NV: `NV-301` → `NV-309`)

### NV-301
- **Work type:** Nghi vấn
- **Summary:** `[NV-301] Giỏ hàng bộ nhớ trình duyệt không xoá khi đăng xuất, gây rò rỉ giỏ sang tài khoản khác`
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Điểm chưa rõ:** Đăng xuất `customer@gmail.com` rồi đăng nhập `noaddress@gmail.com` trên cùng trình duyệt vẫn thấy sản phẩm trong giỏ cũ (`P-C3-1` dòng 7, `P-C3-1_02.png`).
 - **Vì sao:** lưu giỏ hàng chung một khoá giỏ hàng lưu trên trình duyệt không gắn `user_id` và `Logout` không gọi `clearCart`.
 - **Cách xử lý:** Ghi nhận vào ca kiểm thử biên/bảo mật ở B6; thống nhất với Test Lead xem có báo lỗi theo `YC-302trang chủYC-303` hay không.
 - **Ảnh hưởng:** Khách dùng chung máy có thể đặt nhầm sản phẩm của tài khoản trước.
 - **YC liên quan:** `YC-302`, `YC-303`

### NV-302
- **Work type:** Nghi vấn
- **Summary:** `[NV-302] trang giỏ hàng không hiển thị biến thể size/màu và ghi cứng Phí vận chuyển: Miễn phí`
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Điểm chưa rõ:** Khi thêm 2 biến thể (size L `300.000₫` và XL `350.000₫`), trang giỏ hàng không hiện size/màu (`P-C3-1_01.png`); đồng thời với đơn `300.000₫` hoặc `499.999₫` (trang giỏ hàng vẫn ghi cứng `Phí vận chuyển: Miễn phí`, trái với trang thanh toán tính `30.000₫`, `P-C3-1_02.png`).
 - **Vì sao:** không render `selectedSizetrang chủselectedColor` và hardcode chuỗi `"Miễn phí"`.
 - **Cách xử lý:** Thiết kế TC đối chiếu hiển thị trang giỏ hàng với trang thanh toán ở B6; kiểm tra mâu thuẫn với `YC-307`.
 - **Ảnh hưởng:** Khách hàng bị nhầm tưởng miễn phí ship và không biết đang mua size/màu nào trên trang giỏ hàng.
 - **YC liên quan:** `YC-301`, `YC-302`, `YC-307`

### NV-303
- **Work type:** Nghi vấn
- **Summary:** `[NV-303] Thêm địa chỉ chấp nhận toàn khoảng trắng và số điện thoại không đúng định dạng`
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Điểm chưa rõ:** Form `"Thêm địa chỉ mới"` và chức năng quản lý địa chỉ giao hàng chấp nhận lưu địa chỉ toàn dấu cách `" "` và SĐT `"abc"` (`P-C3-1` dòng 9, `P-C3-1_04.png`).
 - **Vì sao:** và chỉ kiểm `!full_name || !phone || !address` mà không `trim` và không kiểm regex SĐT.
 - **Cách xử lý:** Đưa vào phân tích đầu vào (B5) và ca kiểm thử lớp không hợp lệ (B6).
 - **Ảnh hưởng:** Tạo địa chỉ rác khiến shipper không liên hệ hoặc không giao được hàng.
 - **YC liên quan:** `YC-305`

### NV-304
- **Work type:** Nghi vấn
- **Summary:** `[NV-304] Lệch tổng tiền 100.000₫ giữa trang thanh toán và đơn hàng lưu trên server với tài khoản VIP hết hạn`
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Điểm chưa rõ:** Tài khoản `vipexpired@gmail.com` thấy tổng thanh toán `lỗi xử lý hệ thống.000₫` trên trang thanh toán (`P-C3-2_05.png`), nhưng sau khi đặt hàng, **Đơn #9** lưu trên server lại là `600.000₫` (`P-C3-2_06.png`).
 - **Vì sao:** chỉ kiểm `user?.membership_type === 'vip'` (bỏ qua thời hạn hiệu lực VIP), trong khi có kiểm `new Date(thời hạn hiệu lực VIP) > new Date`.
 - **Cách xử lý:** Đưa vào TC ưu tiên Cao ở B6 để xác nhận và báo lỗi ở B11 căn cứ `YC-308` (`Có tài liệu`).
 - **Ảnh hưởng:** Khách bị tính tiền cao hơn số tiền đã xác nhận ở màn hình thanh toán.
 - **YC liên quan:** `YC-308`

### NV-305
- **Work type:** Nghi vấn
- **Summary:** `[NV-305] Đổi giá sản phẩm trên WebAdmin không đồng bộ giá biến thể; giỏ bộ nhớ trình duyệt giữ giá cũ`
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Điểm chưa rõ:** Khi Admin đổi giá `[QA] Biên ship 499.999` thành `600.000₫`, biến thể `M / Đen` vẫn giữ giá `499.999₫` (và UI Admin không có nút sửa giá biến thể); giỏ bộ nhớ trình duyệt giữ nguyên giá `499.999₫` và đơn `#6` vẫn lưu `529.999₫` (`P-C3-1` dòng 12, `P-C3-1_06.png`, `P-C3-1_07.png`).
 - **Vì sao:** `CartContext` lưu snapshot giá lúc thêm giỏ; ưu tiên `product_variants.price` nếu có mã biến thể sản phẩm.
 - **Cách xử lý:** Thiết kế TC thử cả sản phẩm có biến thể và không có biến thể (hoặc đổi giá biến thể qua dịch vụ nghiệp vụ tương ứng) ở B6 để kiểm chứng thêm giả thuyết ``.
 - **Ảnh hưởng:** Có nguy cơ lệch giá hiển thị trên trang thanh toán và giá đơn hàng khi biến thể thay đổi giá.
 - **YC liên quan:** `YC-302`, `YC-308`

### NV-306
- **Work type:** Nghi vấn
- **Summary:** `[NV-306] chức năng đặt hàng tin trực tiếp phí vận chuyển, số tiền giảm giá từ client và không kiểm lại voucher`
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Điểm chưa rõ:** Gọi chức năng đặt hàng với phí vận chuyển: 0`, số tiền giảm giá: 499999` (không voucher) tạo thành công **Đơn #7** với `total_price: 0`; gửi `voucher_code: "EXPIRED"`, số tiền giảm giá: 50000` tạo thành công **Đơn #8** (`P-C3-2` dòng 1–2).
 - **Vì sao:** dùng thẳng phí vận chuyển và số tiền giảm giá từ dữ liệu gửi lên, không gọi lại logic kiểm tra voucher/phí ship trên server; mâu thuẫn trực tiếp với CNPM mục 2.2 (tr. 8).
 - **Cách xử lý:** Thiết kế TC dịch vụ hệ thống bảo mật ưu tiên Cao ở B6 và kiểm thử hộp trắng `WB-F02` (B7) để làm căn cứ báo lỗi Nghiêm trọng ở B11 (theo `YC-309` mức `Có tài liệu`).
 - **Ảnh hưởng:** Nghiêm trọng – kẻ xấu có thể đặt bất kỳ đơn hàng nào với giá `0₫` hoặc dùng mã giảm giá hết hạn.
 - **YC liên quan:** `YC-309`

### NV-307
- **Work type:** Nghi vấn
- **Summary:** `[NV-307] Trang chi tiết đơn trang chi tiết đơn hàng hardcode phương thức COD và địa chỉ mẫu dù đơn lưu chuyển khoản`
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Điểm chưa rõ:** Đơn `#11` đặt bằng `Chuyển khoản Ngân hàng` (chức năng quản lý đơn hàng trả `payment_method: "bank"`), nhưng mở chi tiết đơn hàng lại hiện `"Thanh toán khi nhận hàng (COD)"` và địa chỉ `"Minh Tú (Demo)"` (`P-C3-2` dòng 9).
 - **Vì sao:** Giao diện hardcode thông tin người nhận `"Minh Tú (Demo)"` và phương thức `"Thanh toán khi nhận hàng (COD)"` thay vì đọc từ dữ liệu đơn hàng dịch vụ hệ thống.
 - **Cách xử lý:** Phối hợp cụm C5 (vòng đời đơn hàng – `US-501`) khi thiết kế TC kiểm tra chi tiết đơn sau đặt hàng.
 - **Ảnh hưởng:** Khách hàng xem sai phương thức thanh toán và sai địa chỉ nhận hàng sau khi đặt.
 - **YC liên quan:** `YC-310`

### NV-308
- **Work type:** Nghi vấn
- **Summary:** `[NV-308] Đặt hàng không kiểm tra và không trừ tồn kho biến thể`
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Điểm chưa rõ:** Đặt được size `S` tồn kho `0` (**Đơn #12**) và size `M` tồn kho `1` với SL `2` (**Đơn #13**); sau khi đặt, tồn kho size `M` trên WebAdmin vẫn nguyên là `1` (`P-C3-2` dòng 10–11, `P-C3-2_08.png`, `P-C3-2_09.png`).
 - **Vì sao:** không truy vấn/so sánh `product_variants.stock` và không có câu lệnh giảm `stock`; tuy nhiên README/CNPM không mô tả rõ quy tắc trừ tồn kho nên `YC-312` đang ở mức `Phỏng đoán`.
 - **Cách xử lý:** Đưa vào mục "Câu hỏi cần chốt" để nhóm/GV xác nhận có nâng `YC-312` thành yêu cầu nghiệp vụ chuẩn hay ghi nhận là thiếu chức năng ngoài đặc tả (không báo Bug trực tiếp khi `YC-312` còn ở mức `Phỏng đoán`).
 - **Ảnh hưởng:** Có thể bán vượt tồn kho thực tế dẫn đến không có hàng giao.
 - **YC liên quan:** `YC-312`

### NV-309
- **Work type:** Nghi vấn
- **Summary:** `[NV-309] Nhấn F5 trực tiếp trên trang thanh toán đẩy người dùng đã đăng nhập về trang đăng nhập
- **Trường = giá trị:** `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Điểm chưa rõ:** Khi đã đăng nhập (bộ nhớ trình duyệt còn `omnimart_token` và `omnimart_user`) và nhấn F5 trên trang thanh toán, trang tự chuyển hướng về trang đăng nhập (`P-C3-1` dòng 10).
 - **Vì sao:** kiểm tra `if (!user)` ngay lúc mount trước khi `AuthContext` hoàn tất khôi phục trạng thái đăng nhập (đồng thời ở `P-C3-1` dòng 2 toast bị nhân đôi do StrictMode).
 - **Cách xử lý:** Đưa vào TC trạng thái phiên trên trang thanh toán ở B6; ghi chú rõ cho nhóm tự động Selenium (B12) tránh reload trực tiếp trang thanh toán.
 - **Ảnh hưởng:** Trải nghiệm kém – khách lỡ F5 ở bước thanh toán bị văng ra trang đăng nhập.
 - **YC liên quan:** `YC-313`

---

## 4. Phiên khám phá (2 phiên: `P-C3-1`, `P-C3-2`)

### P-C3-1
- **Work type:** Phiên khám phá
- **Summary:** `[P-C3-1] Khám phá Giỏ hàng (US-301) và Địa chỉ giao hàng (US-302)`
- **Trường = giá trị:** `Ngày = 2026-12-19`; `Thời lượng phút = 10`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Hiến chương:** Phủ `US-301` (quản lý giỏ hàng bộ nhớ trình duyệt, phân quyền chưa đăng nhập, đổi tài khoản, đổi giá sản phẩm ``) và `US-302` (chọn địa chỉ mặc định/phụ, tài khoản 0 địa chỉ, thêm địa chỉ hợp lệ & không hợp lệ, phân quyền dịch vụ hệ thống chức năng địa chỉ giao hàng) trên WebClient cổng WebClient, WebAdmin cổng WebAdmin, Backend máy chủ nghiệp vụ.
 - **Thời lượng thực tế:** 10 phút (`17:08 – 17:18`, ngày 19/12/2026; phần kiểm tra dịch vụ hệ thống chức năng địa chỉ giao hàng lúc `17:18` chạy nối tiếp ngay trước phần dịch vụ hệ thống của `P-C3-2`).
 - **Phát hiện chính:** (1) Đăng xuất không xoá giỏ hàng lưu trên trình duyệt gây rò rỉ giỏ hàng sang tài khoản khác (`P-C3-1_02.png`); (2) trang giỏ hàng không hiện size/màu và ghi cứng `Phí vận chuyển: Miễn phí` (`P-C3-1_01.png`, `P-C3-1_02.png`); (3) Lưu được địa chỉ toàn khoảng trắng và SĐT `"abc"` (`P-C3-1_04.png`); (4) F5 trực tiếp trang thanh toán đẩy người đã đăng nhập về trang đăng nhập; (5) Đổi giá gốc sản phẩm không đồng bộ sang biến thể (`P-C3-1_06.png`, `P-C3-1_07.png`); (6) chức năng quản lý địa chỉ giao hàng không phiên đăng nhập trả đúng `từ chối do chưa đăng nhập`.
 - **YC / NV sinh ra:** `YC-301`, `YC-302`, `YC-303`, `YC-304`, `YC-305`, `YC-306`, `YC-311`, `YC-313`; `LN-303`, `LN-304`; `NV-301`, `NV-302`, `NV-303`, `NV-305`, `NV-309`.

### P-C3-2
- **Work type:** Phiên khám phá
- **Summary:** `[P-C3-2] Khám phá Phí ship, Tổng tiền (US-303) và Đặt hàng (US-304)`
- **Trường = giá trị:** `Ngày = 2026-12-19`; `Thời lượng phút = 14`; `Assignee = Chí Nguyên`
- **Parent:** `[C3] Giỏ hàng & đặt hàng`
- **Labels:** `c3`
- **Description:**
 - **Hiến chương:** Phủ `US-303` (biên phí ship `499.999 / lỗi xử lý hệ thống.000 / lỗi xử lý hệ thống.001` cho khách thường & VIP ``, voucher `PCT100`, VIP hết hạn) và `US-304` (đặt hàng COD & chuyển khoản, tồn kho `0` và vượt tồn ``, giả mạo phí vận chuyển/số tiền giảm giá ``, voucher hết hạn ``, phân quyền dịch vụ hệ thống trang thanh toán).
 - **Thời lượng thực tế:** 14 phút (`17:18 – 17:32`, ngày 19/12/2026; 3 ý tưởng gọi dịch vụ hệ thống trang thanh toán chạy mở đầu lúc `17:18` ngay sau phần dịch vụ hệ thống `P-C3-1`, sau đó chạy tuần tự 8 ý tưởng UI `17:19 – 17:32`).
 - **Phát hiện chính:** (1) Biên phí ship `≥ lỗi xử lý hệ thống.000₫` sau giảm VIP hoạt động đúng trên trang thanh toán (`P-C3-2_01.png`–`03.png`); (2) `PCT100` chỉ giảm tiền hàng, không giảm phí ship (`P-C3-2_04.png`); (3) VIP hết hạn (`vipexpired@gmail.com`) bị lệch `+100.000₫` giữa trang thanh toán (`lỗi xử lý hệ thống.000₫`) và **Đơn #9** (`600.000₫`, `P-C3-2_05.png`–`06.png`); (4) Trang chi tiết đơn hàng hardcode COD và địa chỉ mẫu; (5) Đặt được hàng tồn kho `0` (**Đơn #12**) và vượt tồn `1` (**Đơn #13**), tồn kho không trừ (`P-C3-2_08.png`–`09.png`); (6) chức năng đặt hàng chấp nhận giả mạo `total_price: 0` (**Đơn #7**) và voucher `EXPIRED` (**Đơn #8**); (7) Thiếu phiên đăng nhập/địa chỉ/giỏ rỗng trả đúng `401trang chủ400`.
 - **YC / NV sinh ra:** `YC-307`, `YC-308`, `YC-309`, `YC-310`, `YC-311`, `YC-312`, `YC-313`; `LN-301`, `LN-302`; `NV-304`, `NV-306`, `NV-307`, `NV-308`.

---

## 5. Liên kết cần tạo trên Jira

| Nguồn | Loại liên kết | Đích |
|---|---|---|
| `YC-301`, `YC-302`, `YC-303`, `YC-304`, `YC-305`, `YC-306`, `YC-311`, `YC-313` | `relates to` | `P-C3-1` |
| `YC-307`, `YC-308`, `YC-309`, `YC-310`, `YC-311`, `YC-312`, `YC-313` | `relates to` | `P-C3-2` |
| `LN-301` | `relates to` | `YC-307` |
| `LN-302` | `relates to` | `YC-308` |
| `LN-303` | `relates to` | `YC-301` |
| `LN-304` | `relates to` | `YC-304`, `YC-305` |
| `NV-301` | `relates to` | `YC-302`, `YC-303` |
| `NV-302` | `relates to` | `YC-301`, `YC-302`, `YC-307` |
| `NV-303` | `relates to` | `YC-305` |
| `NV-304` | `relates to` | `YC-308` |
| `NV-305` | `relates to` | `YC-302`, `YC-308` |
| `NV-306` | `relates to` | `YC-309` |
| `NV-307` | `relates to` | `YC-310` |
| `NV-308` | `relates to` | `YC-312` |
| `NV-309` | `relates to` | `YC-313` |

---

## 6. Thống kê, tự kiểm & câu hỏi cần chốt

### Thống kê cụm C3 (14 YC, 4 LN, 9 NV, 2 Phiên)
- **Theo Loại YC:** Chức năng: `4` (`YC-301`, `YC-304`, `YC-305`, `YC-310`) · Luật nghiệp vụ: `4` (`YC-307`, `YC-308`, `YC-311`, `YC-312`) · Bảo mật và phân quyền: `4` (`YC-303`, `YC-306`, `YC-309`, `YC-313`) · Giao diện: `1` (`YC-302`) · Phi chức năng: `1` (`YC-314`).
- **Theo Mức tin cậy:** Có tài liệu: `5` (`YC-301`, `YC-304`, `YC-308`, `YC-309`, `YC-310`) · Đã kiểm chứng: `1` (`YC-307`) · Suy ra từ hành vi: `7` (`YC-302`, `YC-303`, `YC-305`, `YC-306`, `YC-311`, `YC-313`, `YC-314`) · Phỏng đoán: `1` (`YC-312`).
- **Theo Ưu tiên kiểm thử:** Cao: `12` · Trung bình: `2` (`YC-302`, `YC-314`) · Thấp: `0`.

### Bảng tự kiểm (theo Prompt B2b & D5 mục 12)

| # | Tiêu chí kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đúng hệ mã cụm C3 (`YC-301…`, `LN-301…`, `NV-301…`, `P-C3-1/2`) và giá trị chọn D6 | Đạt | Đã đối chiếu bảng A3, D3, D6 |
| 2 | Mọi YC có đủ 4 phần Description và mức tin cậy đúng `cau_hinh_nhom.md` mục 4 | Đạt | Không nâng mức khống |
| 3 | Cả 4 Story cụm C3 (`US-301` → `US-304`) đều có ≥ 1 YC `Bảo mật và phân quyền` | Đạt | `YC-303` (US-301), `YC-306` (US-302), `YC-309` (US-303), `YC-313` (US-304) |
| 4 | Không đưa chức năng Mobile App và mục 9.3 (giỏ hàng lưu phía máy chủ, sửa/xoá địa chỉ, nhánh DB cart) | Đạt | Đã loại hoàn toàn |
| 5 | Phiên khám phá `P-C3-1`, `P-C3-2` có `Ngày`, `Thời lượng phút`, phát hiện chính & YC/NV sinh ra | Đạt | 10 phút (`17:08–17:18`) & 14 phút (`17:18–17:32`), ngày `2026-12-19` |
| 6 | Có danh sách liên kết `YC ↔ P`, `LN ↔ YC`, `NV ↔ YC` | Đạt | Bảng mục 5 |

### Nguồn đã đọc
- `HoSo_N07/toi.local.md`, `HoSo_N07/cau_hinh_nhom.md` (mục 1, 2, 4, 9), `HoSo_N07/jira/jira_config.md`
- `HoSo_N07/nhap/C3/B2a_hien_chuong.md`, `B2a_ghi_chep_P-C3-1.md`, `B2a_ghi_chep_P-C3-2.md`
- `OmniMart_BTL-main/README.md`, `OmniMart_BTL-main/BaoCao_OmniMart_CNPM.docx` (mục 1.2, 2.1a, 2.2, 4.3, 5.1)
- 

### Câu hỏi cần chốt
1. **YC Phi chức năng (hiệu năng checkout):** CNPM mục 2.2 (tr. 8) có nhắc tiêu chí "Tốc độ phản hồi" nhưng không có con số ngưỡng cụ thể (ms/giây). Nhóm có muốn chốt một ngưỡng đo được cho thời gian phản hồi chức năng đặt hàng (VD ≤ 2 giây trên môi trường local) để bổ sung `YC-314` loại `Phi chức năng` không?
2. **Mức tin cậy của `YC-312` (`NV-308` – kiểm tra & trừ tồn kho):** Hiện `YC-312` để mức `Phỏng đoán` vì README/CNPM không nêu rõ quy tắc trừ tồn kho ở checkout. Nhóm/Test Lead có chốt đưa vào phạm vi báo lỗi ở B11 hay chỉ ghi nhận là nghi vấn thiếu chức năng?

---

## Lịch sử sửa
- **19/12/2026** (theo góp ý rà soát của Hà Doãn Quân tại `B2b_yeu_cau_ra_soat.md`):
 - **Phải sửa:** (1) Khớp mốc giờ và `Thời lượng phút` của `P-C3-1` (`17:08–17:18`, 10 phút) và `P-C3-2` (`17:18–17:32`, 14 phút) với tệp ghi chép, sắp xếp đúng thứ tự giờ cho 3 dòng dịch vụ hệ thống lúc `17:18` ở `B2a_ghi_chep_P-C3-2.md` (giữ nguyên giờ gốc) và cập nhật số dòng tham chiếu tương ứng; (2) Hạ `Mức tin cậy` của `YC-311` xuống `Suy ra từ hành vi` và ghi rõ nhánh giỏ rỗng vào trang thanh toán chỉ đọc từ (chưa quan sát chạy tay); (3) Hạ `Mức tin cậy` của `YC-306`, `YC-313` xuống `Suy ra từ hành vi` và cập nhật lại thống kê mục 6.
 - **Nên sửa:** (4) Cập nhật số dòng trích dẫn (`YC-308`) và (`YC-310`); (5) Bổ sung vào `NV-307`; (6) Đặt `Số lần thử lại = 1` cho `LN-304` (ghi rõ mỗi vế thử 1 lần).
- **19/12/2026 (bổ sung cho cổng D9):** Thêm `YC-314` (`Loại YC = Phi chức năng`, ngưỡng thời gian phản hồi chức năng đặt hàng ≤ 2.000 ms`, cách đo qua Chrome DevTools Network / PowerShell `Measure-Command`); cập nhật thống kê lên `14 YC`; đặt `trang_thai: DAT` để đẩy lên Jira.
