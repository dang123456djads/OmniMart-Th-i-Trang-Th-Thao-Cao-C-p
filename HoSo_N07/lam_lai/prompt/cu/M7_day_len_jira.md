# M7. Đưa phần của mình lên Jira

> Cách làm cũ, không cần chạy nữa. Xem lộ trình mới ở mục 4 của `README.md`.

**Ai:** mọi người, **dùng tài khoản Jira của chính mình** để người tạo đúng tên. **Khi nào:** test case, phiếu, bug của mình đều `DAT` và M6 đã xong.

**Bạn làm tay trước:** kết nối AI với Jira theo mục G0.7 cách 1 của sổ tay cũ, đăng nhập bằng tài khoản của bạn.

```text
Đọc HoSo_N07/lam_lai/prompt/QUY_TAC_CHUNG.md và làm đúng các quy tắc trong đó.
Đọc prompt/cau_hinh.md, chay/jira_CHUNG.md, phần cụm của tôi trong 02_yeu_cau.md, 03_test_case_<Tên>.md, chay/phieu_<Tên>.md,
chay/bug_<Tên>.md, chay/jira_<Tên>.md nếu có.
1. Test case, phiếu, bug phải DAT hoặc DA_DAY_JIRA, chưa thì dừng. Khoá space còn CHƯA CHỐT hoặc là OMNI thì dừng.
2. Kiểm tra tài khoản Jira đang kết nối đúng là tôi, sai thì dừng.
3. Tìm từ cấm trong mọi nội dung sắp đẩy. Có thì liệt kê và dừng.
4. Lập bản xem trước theo thứ tự Story, Yêu cầu, Ca kiểm thử, Lần chạy, Bug: mã, tên, nằm dưới mục nào, liên kết tới đâu, tên ảnh.
   Tên mục dạng "[TC-501] Tên ca". Mô tả chép đủ nội dung trong tệp, bỏ phần ghi chú nội bộ. Người thực hiện là tôi.
   Lần chạy có tên "[TC-501] Lần chạy 1", ghi ngày giờ, điều nhìn thấy, kết quả chạy. Bug mới để trạng thái NEW.
   Ca luồng TC-801 đến TC-806 đặt dưới Epic của cụm người phụ trách.
   Tìm trên space mới trước, mục đã có thì sửa, không tạo trùng.
5. Báo tổng số mục và hỏi tôi có đồng ý đẩy lên space đó không. Tôi đồng ý mới làm.
6. Làm thử một ca kèm lần chạy của nó trước, đưa link cho tôi xem. Tôi nói được mới làm tiếp phần còn lại.
7. Liên kết relates to: Yêu cầu với Story, Ca kiểm thử với Yêu cầu, Bug với Ca kiểm thử và Yêu cầu. Yêu cầu của cụm khác mà người
   phụ trách chưa đẩy thì ghi lại để nối sau.
8. Đính kèm ảnh vào Lần chạy và Bug. Công cụ không đính kèm được thì đưa danh sách mục, link và tên ảnh để tôi kéo thả tay.
9. Tạo được mục nào ghi ngay mã và khoá Jira vào chay/jira_<Tên>.md, để lỡ dừng giữa chừng thì chạy tiếp không bị trùng.
   Xong hết thì đổi trang_thai ba tệp của tôi thành DA_DAY_JIRA. Có lỗi thì dừng, báo nguyên văn, không tự đổi cấu hình.
```

**Bạn làm tay sau:** kéo thả ảnh nếu AI không đính kèm được. Mở vài mục trên Jira xem chữ và ảnh có hiện đúng không.

**Xác nhận bug:** Trường mở từng bug NEW, đọc và xem ảnh, đúng thì chuyển CONFIRMED, sai thì chuyển NOT A BUG. Bug của Trường do Đăng xác nhận.

**Xong khi:** phần của bạn đủ trên Jira, mỗi lần chạy và mỗi bug có ảnh.
