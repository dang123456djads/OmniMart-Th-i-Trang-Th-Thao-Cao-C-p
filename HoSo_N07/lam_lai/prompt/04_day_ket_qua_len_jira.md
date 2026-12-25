# 04. Đưa kết quả chạy và bug lên Jira

**Ai:** mọi người, dùng tài khoản Jira của chính mình. **Khi nào:** đã xong bước 3. Không phải chạy lại ca nào.

**Bạn làm tay trước:** mở `chay/ket_qua_<Tên>.md`, đọc qua kết quả các ca của mình và mở ảnh của các ca Không đạt trong thư mục `anh_chay_thu`. Cô có thể hỏi, nên phải hiểu từng bug của mình. Thấy chỗ nào không đúng thì sửa thẳng vào phiếu hoặc hỏi Đăng.

```text
Việc của bạn là chép kết quả và bug từ tệp lên Jira. Không chạy ca, không sửa chữ, không tự nghĩ thêm. Gặp chỗ không khớp thì dừng và hỏi tôi.

1. Đọc HoSo_N07/toi.local.md để biết tên tôi. Đọc 80 dòng đầu của HoSo_N07/lam_lai/KICH_BAN_NHOM_07.md, tìm dòng của tôi trong bảng "Phần của ai".
2. Đọc trong HoSo_N07/lam_lai: chay/ket_qua_<Tên>.md, chay/jira_<Tên>.md, prompt/cau_hinh.md, chay/jira_CHUNG.md. Khoá space còn CHƯA CHỐT hoặc là OMNI thì dừng. Chưa có tệp jira_<Tên>.md hoặc thiếu ca thì dừng, báo tôi làm bước 3 trước.
3. Kiểm tra phiếu: ca nào cũng có Kết quả, Kết quả thực tế và Tên ảnh, ca Không đạt có Bug gặp, ảnh có trong thư mục anh_chay_thu. Sai chỗ nào thì liệt kê hết rồi dừng.
4. Kiểm tra tài khoản Jira đang kết nối là tôi. Kiểm tra space có loại Lần chạy với trường Kết quả chạy và loại Bug với trường Mức độ, thiếu thì dừng.
5. Báo tôi: khoá space, số lần chạy, số Đạt, số Không đạt, danh sách bug. Hỏi tôi đã đọc phiếu chưa và có đồng ý tạo không. Tôi đồng ý mới làm.
6. Mỗi ca tạo một mục Lần chạy nằm dưới thẻ Ca kiểm thử của nó, tên là "[TC-501] Lần chạy 1" với đúng mã ca. Trường Kết quả chạy chọn theo cột Kết quả. Để trống người thực hiện. Mô tả là một đoạn:
   Ca Đạt: "Chạy ngày 24/12/2026 trên dữ liệu mẫu. <Kết quả thực tế, chép nguyên văn> Ảnh <Tên ảnh>."
   Ca Không đạt: "Chạy ngày 24/12/2026 trên dữ liệu mẫu. <Kết quả thực tế, chép nguyên văn> Ghi vào <Bug gặp>. Ảnh <Tên ảnh>."
   Trước khi tạo, xem ca đó đã có Lần chạy 1 chưa. Đã có thì không tạo nữa, chỉ lấy khoá.
7. Mỗi bug trong bảng "Các bug" của phiếu tạo một thẻ Bug. Đọc thẻ "### [BUG-..]" trong phần của tôi ở KICH_BAN_NHOM_07.md. Tên thẻ là dòng đó bỏ ba dấu thăng, giữ ngoặc vuông. Epic cha và Mức độ lấy ở dòng "Loại:" ngay dưới. Mô tả là toàn bộ chữ giữa <!-- MO_TA --> và <!-- HET -->, chép nguyên văn, không chép hai dấu đó. Người thực hiện là tôi, trạng thái NEW.
   Trước khi tạo, tìm trong space theo mã. Đã có thì không tạo nữa, chỉ lấy khoá.
8. Tạo xong mục nào ghi ngay vào chay/jira_<Tên>.md: Lần chạy ghi "| Mã ca | Khoá Jira |" ở mục "## Lần chạy", bug ghi "| Mã bug | Khoá Jira |" ở mục "## Bug".
9. Sau Lần chạy đầu tiên và Bug đầu tiên, đưa link cho tôi xem. Tôi nói được mới làm tiếp phần còn lại, không hỏi lại từng mục.
10. Nối mỗi bug với các mã trong phần "Nối với" bằng liên kết loại Relates. Liên kết đã có thì bỏ qua.
11. Đính kèm ảnh theo cột Tên ảnh, làm Bug trước, rồi tới ca Không đạt, rồi tới ca Đạt. Kết nối Atlassian có thao tác uploadAttachmentToJiraIssue, tải từng ảnh lên đúng thẻ. Thẻ đã có ảnh cùng tên thì bỏ qua. Công cụ không tải được thì đưa bảng gồm link mục và tên ảnh để tôi kéo thả tay.
12. Cuối cùng báo số mục đã tạo và phần còn thiếu. Đủ hết thì sửa dòng Bước 4 trong chay/tien_do_<Tên>.md của tôi thành Xong và ghi ngày. Gặp lỗi thì dừng và báo nguyên văn. Không xoá gì trên Jira. Không commit, không push.
```

AI bị dừng giữa chừng thì dán lại prompt này, mục đã có sẽ không bị tạo trùng.

**Xong khi:** mỗi ca có một lần chạy, mỗi bug và mỗi ca Không đạt có ảnh. Sau đó Trường và Đăng làm `05_xac_nhan_bug.md`.
