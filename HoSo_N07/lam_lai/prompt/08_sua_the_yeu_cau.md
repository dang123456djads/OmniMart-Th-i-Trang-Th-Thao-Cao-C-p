# 08. Sửa phần cuối của các thẻ Yêu cầu

**Ai:** Trường, Quân, Nguyên, Phan Anh. **Khi nào:** sau khi đã xong bước 3.

**Vì sao sửa:** thẻ Yêu cầu đang nhắc tới "SRS v2.0" và "bản yêu cầu cũ của nhóm". Đó là tài liệu riêng của nhóm, không có trên space mới, nên người đọc thẻ không biết là gì. Kịch bản đã bỏ các chữ này, và ghi luôn tên kèm link của từng ca kiểm tra để người đọc khỏi phải tra mã. Thẻ trên Jira cần sửa theo.

**Bạn làm tay trước:** lấy bản mới nhất.

```powershell
git pull --rebase --autostash
```

```text
Việc của bạn là sửa phần cuối trong mô tả các thẻ Yêu cầu của tôi trên Jira cho giống kịch bản mới. Không sửa gì khác, không tự nghĩ thêm chữ.

1. Đọc HoSo_N07/toi.local.md để biết tên tôi. Đọc 80 dòng đầu của HoSo_N07/lam_lai/KICH_BAN_NHOM_07.md, tìm dòng của tôi trong bảng "Phần của ai". Đọc HoSo_N07/lam_lai/chay/jira_<Tên>.md để lấy khoá Jira.
2. Kiểm tra tài khoản Jira đang kết nối là tôi và space là N7. Sai thì dừng.
3. Liệt kê các thẻ Yêu cầu của tôi, số thẻ phải bằng cột Yêu cầu trong bảng "Phần của ai". Hỏi tôi có đồng ý sửa không. Tôi đồng ý mới làm.
4. Với mỗi thẻ, lấy mô tả là toàn bộ chữ giữa <!-- MO_TA --> và <!-- HET --> trong phần của tôi ở kịch bản, chép nguyên văn cả các link, rồi thay mô tả của thẻ đó trên Jira. Không đổi tên thẻ, Epic, liên kết, Priority hay người thực hiện. Không tạo thẻ mới, không xoá gì.
5. Sửa xong thì đọc lại từng thẻ trên Jira. Không thẻ nào còn chữ "SRS" hoặc "bản yêu cầu cũ". Còn thì sửa tiếp. Bấm thử link ca đầu tiên của 3 thẻ bất kỳ, tên thẻ mở ra phải đúng tên ghi cạnh link.
6. Báo số thẻ đã sửa. Gặp lỗi thì dừng và báo nguyên văn. Không commit, không push.
```

**Xong khi:** mọi thẻ Yêu cầu của bạn kết thúc bằng câu "Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau." và danh sách tên ca có link.
