# 09. Sửa đề mục bị hiện ký hiệu trên thẻ của Quân

**Ai:** Quân. **Khi nào:** trước khi chuyển các thẻ sang Done.

**Vì sao sửa:** 38 thẻ của Quân đang hiện nguyên ký hiệu `####` hoặc `**` trong mô tả, ví dụ "#### Chuẩn bị" thay vì đề mục Chuẩn bị. Chữ trong thẻ vẫn đúng, chỉ sai cách hiển thị. Các thẻ gồm 28 ca kiểm thử, 8 use case (UC-201 tới UC-204, UC-401 tới UC-404) và 2 bug (BUG-09, BUG-12).

**Bạn làm tay trước:** lấy bản mới nhất.

```powershell
git pull --rebase --autostash
```

```text
Việc của bạn là sửa cách hiển thị mô tả của 38 thẻ của tôi trên Jira. Không đổi chữ nào, không tự nghĩ thêm chữ.

1. Đọc HoSo_N07/toi.local.md, tên tôi phải là Quân. Đọc HoSo_N07/lam_lai/chay/jira_Quan.md để lấy khoá Jira. Kiểm tra tài khoản Jira đang kết nối là tôi và space là N7. Sai thì dừng.
2. Các thẻ cần sửa là toàn bộ 28 ca kiểm thử của tôi, 8 use case UC-201, UC-202, UC-203, UC-204, UC-401, UC-402, UC-403, UC-404 và 2 bug BUG-09, BUG-12. Liệt kê 38 thẻ kèm khoá Jira, hỏi tôi có đồng ý sửa không. Tôi đồng ý mới làm.
3. Với mỗi thẻ, lấy chữ nằm giữa <!-- MO_TA --> và <!-- HET --> của thẻ đó trong phần của tôi ở HoSo_N07/lam_lai/KICH_BAN_NHOM_07.md. Đổi sang HTML: dòng bắt đầu bằng #### thành thẻ h4, chữ nằm giữa hai dấu ** thành strong, danh sách đánh số thành ol và li, đoạn văn thành p. Giữ nguyên mọi chữ. Gửi lên Jira với định dạng nội dung là html.
4. Làm thử TC-201 trước, đọc lại thẻ ở dạng html. Phải thấy <h4>Chuẩn bị</h4> và không còn ký hiệu ####. Đúng rồi mới làm 37 thẻ còn lại.
5. Chỉ sửa mô tả. Không đổi tên thẻ, trạng thái, liên kết, Priority, người thực hiện, ảnh đính kèm. Không tạo thẻ mới, không xoá gì.
6. Đọc lại cả 38 thẻ ở dạng html. Không thẻ nào còn #### hoặc **. Báo số thẻ đã sửa. Gặp lỗi thì dừng và báo nguyên văn. Không commit, không push.
```

**Xong khi:** mở TC-201, UC-201 và BUG-09 trên Jira, các đề mục hiện chữ đậm, không còn ký hiệu.
