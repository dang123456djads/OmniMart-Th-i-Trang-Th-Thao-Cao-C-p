# 03. Đưa bộ thẻ của mình lên Jira

**Ai:** mọi người, dùng tài khoản Jira của chính mình. **Khi nào:** Đăng báo space và 7 Epic đã có (bước 2).

**Bạn làm tay trước:** đã xong bước 1, rồi lấy bản mới nhất bằng `git pull --rebase --autostash` để có khoá của 7 Epic.

```text
Việc của bạn là chép thẻ từ tệp lên Jira. Không viết thêm, không rút gọn, không sửa chữ, không tự nghĩ ra thẻ mới. Gặp chỗ không khớp thì dừng và hỏi tôi.

1. Đọc HoSo_N07/toi.local.md để biết tên tôi. Đọc 80 dòng đầu của HoSo_N07/lam_lai/KICH_BAN_NHOM_07.md, tìm dòng của tôi trong bảng "Phần của ai".
2. Đọc phần của tôi, từ dòng bắt đầu tới dòng kết thúc. Tệp dài thì đọc từng đoạn 400 dòng. Dòng đầu phần đó phải là "# PHẦN CỦA" kèm tên tôi. Nếu số dòng bị lệch thì tìm dòng "# PHẦN CỦA" có tên tôi và đọc tới trước dòng "# PHẦN CỦA" kế tiếp. Không đọc phần của người khác, không mở mã nguồn, không mở tệp .env và jira-aio-sync.txt.
3. Đọc HoSo_N07/lam_lai/prompt/cau_hinh.md lấy site và khoá space mới. Khoá còn CHƯA CHỐT hoặc là OMNI thì dừng. Đọc HoSo_N07/lam_lai/chay/jira_CHUNG.md lấy khoá của các Epic. Chưa có tệp đó thì dừng, báo tôi chờ Đăng.
4. Kiểm tra tài khoản Jira đang kết nối là tôi. Kiểm tra space có đủ loại Story, Use case, Yêu cầu, Ca kiểm thử. Sai hoặc thiếu thì dừng.
5. Đếm số thẻ Story, Use case, Yêu cầu, Ca kiểm thử trong phần của tôi và so với bảng ở đầu tệp. Lệch thì dừng. Thẻ Bug bỏ qua ở bước này.
6. Báo tôi: tài khoản, space, số thẻ từng loại, tổng số thẻ. Hỏi tôi có đồng ý tạo không. Tôi đồng ý mới làm.
7. Tạo thẻ theo đúng thứ tự trong tệp. Mỗi thẻ làm như sau.
   Tên thẻ là dòng "### [Mã] Tên", bỏ ba dấu thăng, giữ ngoặc vuông.
   Loại, Epic cha và Priority lấy ở dòng "Loại:" ngay dưới tên. Loại nào không có trường Priority thì bỏ qua trường đó.
   Mô tả là toàn bộ chữ nằm giữa <!-- MO_TA --> và <!-- HET -->, chép nguyên văn, giữ tiêu đề và số thứ tự, gửi ở dạng markdown. Không chép hai dấu đó.
   Người thực hiện là tôi.
   Trước khi tạo, tìm trong space thẻ cùng loại có tên bắt đầu bằng đúng mã trong ngoặc vuông. Đã có thì không tạo nữa, chỉ lấy khoá. Mục Lần chạy không tính.
   Tạo xong ghi ngay một dòng "| Mã | Khoá Jira |" vào mục "## Thẻ" của HoSo_N07/lam_lai/chay/jira_<Tên trong tệp của tôi>.md. Thẻ đã có sẵn cũng ghi. Mỗi mã chỉ một dòng.
8. Sau thẻ đầu tiên, đưa link cho tôi xem. Tôi nói được mới làm tiếp các thẻ còn lại, không hỏi lại từng thẻ.
9. Tạo hết thẻ rồi mới nối liên kết. Mỗi mã trong phần "Nối với" là một liên kết loại Relates. Liên kết đã có thì bỏ qua. Mã của người khác chưa có trên Jira thì ghi vào mục "## Chờ nối" cuối tệp jira_<Tên>.md. Nối được rồi thì bỏ dòng đó.
10. Mở lại 3 thẻ bất kỳ trên Jira, so mô tả với tệp. Có chỗ khác thì sửa thẻ đó cho đúng tệp rồi kiểm tra hết các thẻ còn lại.
11. Cuối cùng báo: số thẻ đã tạo, số thẻ đã có sẵn, số liên kết, danh sách chờ nối. Đủ số thẻ thì sửa dòng Bước 3 trong chay/tien_do_<Tên>.md của tôi thành Xong, ghi ngày, còn chờ nối thì ghi số lượng vào Ghi chú. Gặp lỗi thì dừng và báo nguyên văn. Không xoá gì trên Jira. Không commit, không push.
```

**Xong khi:** số thẻ trên Jira bằng số ở bảng đầu tệp. Còn mục "Chờ nối" thì đợi cả nhóm đẩy xong, dán lại prompt này. AI bị dừng giữa chừng cũng dán lại prompt này. Thẻ đã có sẽ không bị tạo trùng.
