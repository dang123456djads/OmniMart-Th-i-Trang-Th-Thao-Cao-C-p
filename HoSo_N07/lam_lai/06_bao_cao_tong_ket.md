# [DOC-02] Báo cáo tổng kết kiểm thử thủ công

<!-- MO_TA -->
Báo cáo này tổng kết kết quả kiểm thử thủ công của Nhóm 07 trên trang web bán đồ thể thao OmniMart tại space Jira N7.

Kết quả của 121 ca lấy từ lượt chạy ngày 24/12/2026. Trong lượt này, công cụ AI mở trang web trên trình duyệt và thao tác theo các bước của từng ca, dùng một bản dữ liệu mẫu riêng. Các thành viên đọc lại kết quả và ảnh của cụm mình trước khi đưa lên Jira.

**Phạm vi đã kiểm.** Nhóm đã kiểm tra chức năng và luồng sử dụng trên màn hình của cả trang bán hàng và trang quản trị, bao gồm cả cổng giao hàng của shipper. Hồ sơ trên Jira có đủ 7 cụm chức năng, 23 user story, 31 use case, 53 yêu cầu, 121 ca kiểm thử, 121 lần chạy và 29 bug, khớp hoàn toàn với tệp kết quả của năm thành viên. Cả 29 bug đều đã được thành viên khác rà soát ảnh và xác nhận.

**Kết quả chạy theo từng cụm.** Trong tổng số 121 ca kiểm thử đã thực hiện, có 80 ca Đạt, 41 ca Không đạt và 0 ca Bị chặn. Tỷ lệ đạt toàn hệ thống là 66,1 phần trăm. Cụm C7 và cụm C2 có tỷ lệ đạt cao nhất, trong khi cụm C1 có số ca không đạt và số bug nhiều nhất.

| Cụm | Tên cụm | Yêu cầu | Ca kiểm thử | Đạt | Không đạt | Bị chặn | Bug |
|---|---|---|---|---|---|---|---|
| C1 | Tài khoản và phân quyền | 11 | 28 | 13 | 15 | 0 | 13 |
| C2 | Sản phẩm và danh mục | 7 | 13 | 11 | 2 | 0 | 1 |
| C3 | Giỏ hàng và đặt hàng | 10 | 20 | 13 | 7 | 0 | 5 |
| C4 | Mã giảm giá | 6 | 15 | 11 | 4 | 0 | 1 |
| C5 | Vòng đời đơn hàng | 9 | 22 | 14 | 8 | 0 | 6 |
| C6 | Thành viên VIP | 4 | 12 | 8 | 4 | 0 | 2 |
| C7 | Đánh giá và chat hỗ trợ | 6 | 11 | 10 | 1 | 0 | 1 |
| Tổng | Cả hệ thống | 53 | 121 | 80 | 41 | 0 | 29 |

**Phân loại bug theo mức độ.** Toàn bộ 29 bug đã được xác nhận gồm 2 bug mức Nghiêm trọng, 9 bug mức Cao, 14 bug mức Trung bình và 4 bug mức Thấp. Không còn bug nào ở trạng thái mới tạo.

**Các lỗi ảnh hưởng nhiều nhất tới người dùng.** Nhóm ghi nhận hai lỗi Nghiêm trọng ảnh hưởng trực tiếp tới hàng hoá và doanh thu. Ở BUG-16, khách đặt được nhiều hơn số hàng còn lại và số tồn trên trang quản trị không giảm sau khi đặt, dẫn tới nguy cơ bán vượt tồn kho. Ở BUG-19, shipper vẫn bấm hoàn tất được đơn hàng mà admin đã huỷ từ trước, làm đơn huỷ chuyển thành hoàn thành và bị cộng sai vào doanh thu.

Ở nhóm 9 lỗi mức Cao, nổi bật là các lỗi sai lệch tiền thanh toán, kiểm soát tồn kho, vòng đời đơn và phân quyền. Khách VIP gặp tình trạng tổng tiền ở trang thanh toán thấp hơn tổng tiền ghi trên đơn hàng (BUG-23), còn tài khoản VIP đã hết hạn vẫn vào được khu ưu đãi và thấy giá VIP nhưng đơn đặt xong lại tính giá thường (BUG-22). Khách cũng thêm được size đã hết hàng hoặc vượt số lượng tồn vào giỏ (BUG-09), và tài khoản đăng nhập sau trên cùng trình duyệt vẫn thấy giỏ hàng của người trước (BUG-13). Ở vòng đời đơn và quản trị, admin vẫn huỷ được đơn shipper đã giao xong (BUG-17), shipper vẫn nhận được đơn khách vừa huỷ (BUG-18), nhân viên CSKH, thủ kho và shipper xem được doanh thu của cửa hàng (BUG-21). Về tài khoản, người đã bị admin khoá vẫn sửa được hồ sơ nếu đang mở sẵn trang (BUG-07), còn shipper đã bị đổi về vai khách hàng vẫn vào được cổng shipper để xem đơn và địa chỉ người nhận (BUG-08).

**Yêu cầu chưa kiểm được và lý do.** Nhóm chưa viết ca kiểm thử cho trường hợp khách đang còn hạn VIP tiếp tục nâng cấp để cộng thêm 30 ngày, vì trên trang web hiện không có nút nâng cấp cho tài khoản còn hạn VIP. Ngoài ra, đúng theo phạm vi của kế hoạch kiểm thử DOC-01, đợt kiểm thử này chưa kiểm ứng dụng điện thoại, tốc độ tải trang và khả năng chịu tải.

**Đánh giá chung.** Các luồng mua bán cơ bản như xem sản phẩm, tìm kiếm, áp mã giảm giá, đánh giá sản phẩm và chat hỗ trợ nhìn chung hoạt động ổn định. Tuy nhiên, hệ thống hiện chưa sẵn sàng đưa vào vận hành thực tế vì còn 2 bug Nghiêm trọng và 9 bug Cao liên quan trực tiếp đến tồn kho, tính tiền cho khách VIP, trạng thái đơn hàng khi thao tác đồng thời và kiểm soát quyền truy cập. Nhóm kiến nghị ưu tiên khắc phục 11 bug Nghiêm trọng và Cao trước, sau đó kiểm tra lại toàn bộ các ca không đạt và các luồng liên quan ở lượt kiểm thử kế tiếp.
<!-- HET -->
