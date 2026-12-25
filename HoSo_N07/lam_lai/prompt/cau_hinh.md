# Cấu hình làm lại, Nhóm 07

Đăng sửa tệp này ở bước 1. AI đọc tệp này ở mọi bước. Ô nào còn `CHƯA CHỐT` thì bước cần đến ô đó phải dừng lại hỏi.

## Thông tin chung

| Mục | Giá trị |
|---|---|
| Hạn nộp cô | CHƯA CHỐT (đề xuất tối 26/12/2026) |
| Trang bán hàng | http://localhost:5174 |
| Trang quản trị | http://localhost:5173 |
| Site Jira | https://nhom6dacntt.atlassian.net |
| Khoá space mới | CHƯA CHỐT (Jira đang có space trống khoá N7, tên nhóm 7, do Đăng tạo. Dùng space này thì điền N7) |
| Space cũ | OMNI, chỉ xem, không ghi thêm gì |

## Cách chạy 121 ca

Kết quả của 121 ca lấy từ lượt chạy ngày 24/12/2026. Trong lượt này, công cụ AI mở trang web trên trình duyệt và thao tác theo các bước của từng ca, dùng một bản dữ liệu mẫu riêng. Các thành viên đọc lại kết quả và ảnh của cụm mình trước khi đưa lên Jira.

Đoạn trên chỉ ghi ở kế hoạch kiểm thử (DOC-01) và báo cáo tổng kết (DOC-02), không ghi ở từng thẻ.

## Loại mục trên Jira

| Loại mục | Dùng cho | Nằm dưới |
|---|---|---|
| Epic | 7 cụm chức năng | |
| Story | User Story | Epic của cụm |
| Use case | Use case | Epic của cụm |
| Yêu cầu | Yêu cầu | Epic của cụm |
| Ca kiểm thử | Test case | Epic của cụm |
| Lần chạy (Subtask đổi tên) | Kết quả một lần chạy | Ca kiểm thử |
| Bug | Bug | Epic của cụm |
| Tài liệu | Kế hoạch, báo cáo tổng kết | |

Trường chọn "Kết quả chạy" của Lần chạy có các giá trị Đạt, Không đạt, Bị chặn. Trường "Mức độ" của Bug có Nghiêm trọng, Cao, Trung bình, Thấp. Bug dùng ba trạng thái NEW, CONFIRMED, NOT A BUG. Các mục nối với nhau bằng liên kết relates to. Lần này không dùng AIO Tests, kết quả nằm ở Lần chạy.

Tên hiển thị trên Jira: Hải Đăng Đặng, Trường Lê Quang, Chí Nguyên, Hà Doãn Quân, Phan Anh Nguyễn. Không giao việc cho cô.

## Trả lời các câu hỏi về yêu cầu

Nội dung đầy đủ ở cuối tệp `02_yeu_cau.md`. Đồng ý với đề xuất thì chép đề xuất sang cột chốt.

| Mã | Đề xuất | Nhóm chốt | Liên quan |
|---|---|---|---|
| NV-01 | Mật khẩu tối thiểu 6 ký tự | CHƯA CHỐT | TC-103, BUG-02 |
| NV-02 | Mỗi tài khoản một giỏ hàng riêng | CHƯA CHỐT | TC-303, BUG-13 |
| NV-04 | Số điện thoại chỉ có chữ số, dài 10 số | CHƯA CHỐT | TC-108, TC-308 |
| NV-05 | Chưa viết ca, để thành câu hỏi | CHƯA CHỐT | Chưa có ca |
| NV-06 | Chỉ kiểm hai tổng tiền phải bằng nhau | CHƯA CHỐT | TC-611, BUG-23 |
| NV-07 | Phí vận chuyển của VIP tính theo YC-306, chưa theo câu quảng cáo ở trang Hồ sơ | CHƯA CHỐT | TC-604, TC-605, TC-609, TC-610, TC-611, BUG-23 |
