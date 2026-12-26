# Nhập ca kiểm thử vào AIO Tests cho space N7

Từ ngày 24/12/2026 AIO Tests bị Atlassian tạm khoá. Chỉ làm các bước dưới khi https://status.aiotests.com báo ứng dụng đã hoạt động lại.

## Các tệp

- `N7_ca_kiem_thu_AIO.csv` là tệp để nhập, gồm 121 ca. Một ca có thể chiếm nhiều dòng, mỗi dòng là các bước đi tới một chỗ cần kiểm và kết quả mong đợi của chỗ đó.
- `N7_ket_qua_chay.xlsx` là kết quả lượt chạy ngày 24/12/2026, gồm 80 ca Đạt và 41 ca Không đạt, kèm khoá Jira của bug và tên ảnh. Tệp này để ghi kết quả, không nhập vào phần ca kiểm thử.

## Bước 1. Mở AIO trong space N7

Vào space nhóm 7, bấm dấu cộng cuối thanh điều hướng và chọn AIO Tests. Nếu không thấy, người quản trị Jira kiểm tra ứng dụng đã được bật cho space N7 chưa.

## Bước 2. Nhập thử một ca

1. Tạo bản sao của tệp CSV, chỉ giữ dòng tiêu đề và các dòng của TC-501.
2. Trong AIO, mở Cases, chọn Import Cases, tab File, tải bản sao lên.
3. Ghép cột theo đúng tên. Existing case ID và Title là bắt buộc. Requirements ghép với phần yêu cầu của Jira.
4. Ghép giá trị: Priority là High, Medium. Status là Published. Type là Functional.
5. Bấm nhập, xem kết quả ở tab Jobs. Mở ca vừa nhập, xem đủ hai dòng bước, đúng thư mục C5 và có nối với N7-12.

## Bước 3. Nhập cả tệp

Xoá ca thử, rồi làm lại bước 2 với tệp đủ 121 ca. Xong thì đếm lại theo thư mục.

| Thư mục | Số ca |
|---|---|
| C1. Tài khoản và phân quyền | 28 |
| C2. Sản phẩm và danh mục | 13 |
| C3. Giỏ hàng và đặt hàng | 20 |
| C4. Mã giảm giá | 15 |
| C5. Vòng đời đơn hàng | 22 |
| C6. Thành viên VIP | 12 |
| C7. Đánh giá và chat hỗ trợ | 11 |

## Bước 4. Ghi kết quả

1. Tạo một Cycle tên "Lượt chạy 24/12/2026", thêm đủ 121 ca.
2. Đặt Passed hoặc Failed theo cột Chọn trong AIO của tệp kết quả. Có thể chọn nhiều ca để đặt cùng lúc.
3. Với 41 ca Failed, chép kết quả thực tế và gắn bug theo cột Khoá Jira của bug.
4. Phần mô tả của Cycle ghi: kết quả lấy từ lượt chạy ngày 24/12/2026, cách chạy ghi ở thẻ N7-8.

Không dùng khoá truy cập AIO cũ của nhóm, vì khoá đó đã bị lộ và cần thu hồi.
