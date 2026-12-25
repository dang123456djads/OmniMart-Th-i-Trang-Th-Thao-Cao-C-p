# 05. Xác nhận bug

**Ai:** Trường xác nhận bug của Đăng, Quân, Nguyên, Phan Anh. Đăng xác nhận bug của Trường. **Khi nào:** có người xong bước 4 là làm được phần của người đó.

```text
Đọc HoSo_N07/lam_lai/prompt/QUY_TAC_CHUNG.md và làm đúng các quy tắc trong đó.
Đọc prompt/cau_hinh.md lấy khoá space. Còn CHƯA CHỐT hoặc là OMNI thì dừng.
Chỉ đọc trên Jira, không đổi trạng thái thay tôi. Lấy các thẻ Bug đang ở NEW mà tôi phải xác nhận: tôi là Trường thì lấy bug không do Trường tạo,
tôi là Đăng thì lấy bug do Trường tạo. Tôi là người khác thì dừng.
1. Mỗi bug in ra: khoá, tên, link, mức độ, các bước, kết quả thực tế, kết quả mong đợi, có ảnh hay chưa.
2. Chỉ ra bug thiếu ảnh, thiếu bước, tên nói về nguyên nhân kỹ thuật thay vì điều người dùng gặp, hoặc chưa nối với ca và yêu cầu.
3. Không còn bug NEW nào của những người tôi phụ trách xác nhận, và những người đó đều đã xong bước 4, thì sửa dòng Bước 5 trong chay/tien_do_<Tên>.md của tôi thành Xong. Chưa hết thì ghi Đang làm và số bug còn lại.
```

**Bạn làm tay:** mở từng link, đọc và xem ảnh. Bug nào còn nghi ngờ thì mở trang web làm thử lại theo các bước, không bắt buộc với mọi bug. Đúng là lỗi thì chuyển trạng thái sang CONFIRMED. Không phải lỗi thì chuyển sang NOT A BUG, viết lý do ở phần bình luận và nhắn người tạo xem lại kết quả ca đó. Xong thì dán lại prompt một lần để ghi tiến độ.

**Xong khi:** không còn bug nào ở NEW.
