# M3. Tạo phiếu và tự chạy test

> Cách làm cũ, không cần chạy nữa. Xem lộ trình mới ở mục 4 của `README.md`.

**Ai:** mọi người. **Khi nào:** test case của mình đã `DAT`.

```text
Đọc HoSo_N07/lam_lai/prompt/QUY_TAC_CHUNG.md và làm đúng các quy tắc trong đó.
Kiểm tra 03_test_case_<Tên của tôi>.md đã DAT chưa, chưa thì dừng.
Kiểm tra chay/phieu_<Tên của tôi>.md. Đã có thì không ghi đè, báo tôi và dừng.
Tạo tệp đó với khối trạng thái buoc M3, nguoi_viet là tôi, nguoi_ra_soat theo README, trang_thai NHAP. Đầu tệp có ô trống
cho trình duyệt và phiên bản. Tệp có hai phần.

Phần 1, Chạy test case. Xếp ca chỉ xem trước, ca làm thay đổi dữ liệu sau, và nhắc nạp lại dữ liệu mẫu trước ca nào cần dữ liệu
nguyên vẹn. Mỗi ca chép mã, tên, chuẩn bị, dữ liệu, các bước, kết quả mong đợi, rồi các dòng để trống:
Ngày giờ chạy:
Điều nhìn thấy:
Kết quả chạy (Đạt, Không đạt, Bị chặn):
Ảnh: anh/<mã ca>.png
Số phút:

Phần 2, Thử lại bug dự kiến. Lấy trong 04_bug.md các bug ghi tôi là người chạy lại. Mỗi bug chép mã, tên, chuẩn bị, các bước,
kết quả mong đợi. Không chép phần Kết quả thực tế cũ, để tôi không bị ảnh hưởng. Rồi các dòng để trống:
Ngày giờ chạy:
Điều nhìn thấy:
Có gặp lỗi không, mấy lần trên mấy lần thử:
Ảnh: anh/<mã bug>.png

Để trống mọi ô kết quả. Cuối cùng báo số ca và số bug trong phiếu.
```

**Bạn làm tay:**

1. Nạp lại dữ liệu mẫu theo mục G0.3 của sổ tay cũ, xoá sản phẩm còn trong giỏ. Dùng chung cơ sở dữ liệu thì báo nhóm trước.
2. Làm từng ca đúng các bước trong phiếu, dùng chuột và bàn phím như khách.
3. Ghi điều mắt thấy, kể cả câu thông báo và số tiền. Đừng ghi "đúng như mong đợi".
4. Mỗi ca ít nhất một ảnh, bấm Win + Shift + S, lưu vào `anh/` đúng tên trong phiếu. Ảnh thấy cả thanh địa chỉ, không mở công cụ lập trình. Luồng dài thì thêm `TC-801_2.png`, `TC-801_3.png`.
5. Khác mong đợi thì ghi Không đạt và thử lại 2 đến 3 lần. Bug dự kiến không gặp lại thì ghi thẳng là không gặp.
6. Riêng BUG-04, màn hình hiện một câu tiếng Anh có mã lỗi. Chụp cả trang đăng nhập để thấy đây là câu khách đọc được.

**Xong khi:** phiếu không còn ô trống và ảnh đủ. Sang M4.
