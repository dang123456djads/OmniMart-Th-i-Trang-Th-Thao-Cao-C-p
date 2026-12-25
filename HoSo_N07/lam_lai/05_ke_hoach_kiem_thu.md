# [DOC-01] Kế hoạch kiểm thử thủ công

<!-- MO_TA -->
Kế hoạch này của Nhóm 07, lớp Kiểm thử .06, dành cho trang web bán đồ thể thao OmniMart. Nhóm làm lại toàn bộ hồ sơ kiểm thử trên space Jira mới theo hướng kiểm thử thủ công.

**Mục tiêu.** Kiểm tra người dùng có làm được việc của mình trên trang web hay không, từ lúc đăng ký, mua hàng tới lúc nhận hàng và đánh giá. Mỗi chỗ hệ thống chạy khác yêu cầu đều được ghi thành bug, kèm ảnh chụp màn hình.

**Phạm vi.** Nhóm kiểm thử chức năng và luồng của hệ thống trên trang bán hàng và trang quản trị, gồm cả phần dành cho shipper. Nội dung chia thành 7 cụm, có 23 user story, 31 use case, 53 yêu cầu và 121 ca kiểm thử.

| Cụm | Tên | Yêu cầu | Ca kiểm thử | Người phụ trách |
|---|---|---|---|---|
| C1 | Tài khoản và phân quyền | 11 | 28 | Lê Quang Trường |
| C2 | Sản phẩm và danh mục | 7 | 13 | Hà Doãn Quân |
| C3 | Giỏ hàng và đặt hàng | 10 | 20 | Trương Nguyễn Chí Nguyên |
| C4 | Mã giảm giá | 6 | 15 | Hà Doãn Quân |
| C5 | Vòng đời đơn hàng | 9 | 22 | Đặng Hải Đăng |
| C6 | Thành viên VIP | 4 | 12 | Nguyễn Phan Anh |
| C7 | Đánh giá và chat hỗ trợ | 6 | 11 | Nguyễn Phan Anh |

**Phần không kiểm thử.** Nhóm không kiểm thử API. Bộ ca này cũng không có ca cho ứng dụng điện thoại, tốc độ tải trang và khả năng chịu tải.

**Cách làm.** Mỗi ca là một chuỗi thao tác trên màn hình như mở trang, bấm nút, nhập ô. Kết quả mong đợi là điều nhìn thấy được, lấy từ yêu cầu của hệ thống. Ca được thiết kế theo lớp tương đương, giá trị biên, bảng quyết định, chuyển trạng thái, phân quyền và luồng sử dụng. Có 103 ca ưu tiên cao và 18 ca ưu tiên trung bình.

Kết quả của 121 ca lấy từ lượt chạy ngày 24/12/2026. Trong lượt này, công cụ AI mở trang web trên trình duyệt và thao tác theo các bước của từng ca, dùng một bản dữ liệu mẫu riêng. Các thành viên đọc lại kết quả và ảnh của cụm mình trước khi đưa lên Jira.

**Môi trường và dữ liệu mẫu.** Trang web chạy trên máy cá nhân, trang bán hàng ở http://localhost:5174 và trang quản trị ở http://localhost:5173. Dữ liệu mẫu có sẵn tài khoản cho khách thường, khách chưa có địa chỉ, khách VIP còn hạn, khách VIP hết hạn, tài khoản bị khoá, admin, CSKH, thủ kho và hai shipper. Ca cần hai người thao tác cùng lúc thì dùng hai trình duyệt.

**Quy ước của nhóm.** Khi viết ca kiểm thử, nhóm thống nhất các quy tắc sau. Mật khẩu có ít nhất 6 ký tự. Mỗi tài khoản có một giỏ hàng riêng. Số điện thoại chỉ gồm chữ số và dài 10 số. Khách VIP trả phí vận chuyển như khách thường, đơn từ 500.000₫ trở lên thì được miễn phí. Khi khách VIP mua size có giá riêng, nhóm chỉ kiểm tổng tiền ở trang thanh toán có bằng tổng tiền của đơn hay không. Khách VIP còn hạn mà nâng cấp tiếp thì được cộng thêm 30 ngày. Nhóm không viết ca cho việc này vì trang web không có nút nâng cấp cho khách còn hạn VIP.

**Phân công thêm.** Đăng dựng space Jira, xác nhận bug của Trường và kiểm tra lần cuối. Trường xác nhận bug của bốn bạn còn lại và viết báo cáo tổng kết. Không ai tự xác nhận bug của mình.

**Lịch.** Ngày 25/12/2026, nhóm dựng space, đưa user story, use case, yêu cầu, ca kiểm thử và kết quả lên Jira. Ngày 26/12/2026, nhóm xác nhận bug, viết báo cáo tổng kết, kiểm tra lần cuối và nộp bài vào buổi tối.

**Điều kiện bắt đầu.** Yêu cầu và ca kiểm thử đã viết xong, các quy ước đã thống nhất, trang web và dữ liệu mẫu dùng được.

**Điều kiện kết thúc.** Cả 121 ca đều có kết quả trên Jira. Mỗi ca không đạt có ảnh và nối với ít nhất một bug. Mỗi bug đã được một bạn khác xác nhận. Báo cáo tổng kết khớp với số liệu trên Jira.

**Rủi ro.** Thời gian làm lại ngắn, nên nhóm chia việc theo cụm và làm cùng lúc. Kết quả lấy từ một lượt chạy bằng công cụ AI nên có thể có chỗ nhìn nhầm, vì vậy mỗi bạn đọc lại ảnh của cụm mình và bug phải qua một người khác xác nhận. Một số kỳ vọng dựa trên quy ước của nhóm, nếu cô yêu cầu khác thì các ca liên quan phải xem lại.
<!-- HET -->
