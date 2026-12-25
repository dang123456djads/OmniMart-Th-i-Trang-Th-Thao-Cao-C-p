# 04. Chạy tay các ca của mình

**Ai:** mọi người, tự bấm trên trình duyệt. **Khi nào:** xong bước 1. Không cần chờ bước 2 và 3.

**Bạn làm tay:**

1. Mở `chay/ket_qua_<Tên>.md`. Ca đã xếp sẵn theo đợt, làm từ trên xuống.
2. Đợt nào ghi "Nạp lại dữ liệu mẫu" thì nạp lại trước khi làm. Cách nạp có ở đầu `KICH_BAN_NHOM_07.md`. Dùng chung cơ sở dữ liệu thì phải báo nhóm trước.
3. Tìm ca đó trong phần của bạn ở `KICH_BAN_NHOM_07.md`, làm đúng từng bước, so màn hình với Kết quả mong đợi.
4. Chụp toàn màn hình, thấy thanh địa chỉ và kết quả. Lưu vào thư mục `anh`, tên là mã ca, ví dụ TC-508.png.
5. Điền ngay vào bảng: Kết quả, Bug gặp, Tên ảnh, Giờ chạy. Khác câu có sẵn thì viết điều bạn thấy vào Ghi chú.

Kết quả ghi thế nào:

- **Đạt** khi màn hình đúng hết như Kết quả mong đợi. Kể cả ca có ghi sẵn bug cần để ý mà bạn không gặp.
- **Không đạt** khi có chỗ khác. Ghi mã bug vào cột Bug gặp.
- **Bị chặn** khi không làm tiếp được các bước. Ghi lý do vào Ghi chú.

Nghỉ giữa chừng hoặc làm xong thì dán prompt này để kiểm phiếu.

```text
Đọc HoSo_N07/lam_lai/prompt/QUY_TAC_CHUNG.md và làm đúng các quy tắc trong đó.
Đọc chay/ket_qua_<Tên>.md của tôi và liệt kê tên tệp trong anh/. Không điền thay, không sửa kết quả, không mở trang web.
1. Báo tôi đã chạy bao nhiêu ca, còn bao nhiêu, bao nhiêu Đạt, Không đạt, Bị chặn.
2. Liệt kê dòng điền thiếu hoặc sai: thiếu Tên ảnh, thiếu Giờ chạy, ảnh không có trong thư mục, Kết quả khác ba chữ Đạt, Không đạt, Bị chặn,
   ca Không đạt mà không có Bug gặp và Ghi chú, ca Đạt mà lại có Bug gặp, ca Bị chặn mà không có Ghi chú.
3. Còn ca chưa chạy thì chép cho tôi ca tiếp theo từ KICH_BAN_NHOM_07.md: Chuẩn bị, Dữ liệu, Các bước, Kết quả mong đợi. Nhắc nếu đợt đó phải nạp lại dữ liệu.
4. Sửa dòng Bước 4 trong chay/tien_do_<Tên>.md của tôi. Ghi Đang làm kèm số ca đã chạy, hoặc Xong nếu đủ hết và không còn dòng lỗi.
```

**Xong khi:** mọi ca có Kết quả, Tên ảnh, Giờ chạy, và ảnh nằm trong thư mục `anh`. Đẩy cả phiếu và ảnh lên git.
