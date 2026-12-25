# 00. Tôi đã làm gì, sắp làm gì?

**Ai:** mọi người. **Khi nào:** đầu mỗi buổi làm, hoặc bất cứ lúc nào không biết bước tiếp theo.

**Bạn làm tay trước:** lấy bản mới nhất để thấy việc của người khác.

```powershell
git pull --rebase --autostash
```

```text
Đọc HoSo_N07/toi.local.md để biết tôi là ai. Chưa có tệp này thì hỏi tên tôi rồi chỉ tôi làm bước 1, không làm gì thêm.
Đọc trong HoSo_N07/lam_lai: prompt/README.md, prompt/cau_hinh.md, 80 dòng đầu của KICH_BAN_NHOM_07.md, và mọi tệp có trong chay/ (tien_do_*.md, ket_qua_*.md, jira_*.md). Tệp jira_*.md chưa có nghĩa là bước đó chưa làm, không phải lỗi.
Chỉ đọc. Không sửa tệp nào, không vào Jira, không mở mã nguồn.

Xét từng bước theo bằng chứng dưới đây, không chỉ tin cột Trạng thái. Hai bên lệch nhau thì báo ở mục CẦN XEM LẠI.
Bước 1 của mỗi người: dòng Bước 1 trong tien_do_<Tên>.md ghi Xong. Phần chung của Đăng xong khi cau_hinh.md không còn ô CHƯA CHỐT, không tính ô Khoá space mới.
Bước 2: cau_hinh.md đã có khoá space, và jira_CHUNG.md có đủ 7 Epic và DOC-01.
Bước 3 của mỗi người: số dòng ở mục Thẻ trong jira_<Tên>.md bằng tổng Story, Use case, Yêu cầu, Ca kiểm thử của người đó ở bảng "Phần của ai". Mục Chờ nối còn dòng nào thì ghi là còn nối.
Bước 4 của mỗi người: số dòng ở mục Lần chạy trong jira_<Tên>.md bằng số ca của người đó, và mọi bug trong bảng "Các bug" của ket_qua_<Tên>.md có ở mục Bug.
Bước 5: dòng Bước 5 trong tien_do_Truong.md và tien_do_Dang.md đều ghi Xong.
Bước 6: jira_CHUNG.md có DOC-02.
Bước 7: dòng Bước 7 trong tien_do_Dang.md ghi Xong.

Trả lời ngắn gọn theo đúng thứ tự sau:
BẠN LÀ: họ tên, cụm, số ca, việc thêm.
ĐÃ XONG: các bước của tôi đã xong. Nhắc thêm một câu là bộ thẻ và kết quả chạy 121 ca của cả nhóm đã có sẵn, không phải chạy lại.
ĐANG DỞ: bước đang làm, còn thiếu cụ thể cái gì. Bước 3 và 4 thì ghi đã lên bao nhiêu mục trên tổng số.
LÀM TIẾP: đúng một bước, tên tệp trong prompt/ cần mở, và việc đầu tiên phải làm trong tệp đó. Bước đó phải chờ người khác thì gợi ý tôi đọc trước phiếu ket_qua_<Tên>.md và ảnh của các bug của mình.
ĐANG CHỜ: bước nào của tôi chưa làm được, chờ ai làm xong bước nào. Không chờ ai thì ghi Không.
SẮP TỚI: các bước còn lại của tôi theo thứ tự.
CẢ NHÓM: một bảng, mỗi người một dòng, các cột là Bước 1, Bước 3, Bước 4. Dưới bảng ghi một dòng cho bước 2, 5, 6, 7.
CẦN XEM LẠI: chỗ lệch nhau. Không có thì bỏ mục này.
```

**Lưu ý:** AI chỉ thấy phần người khác đã đẩy lên git. Bạn nào làm xong mà chưa push thì bảng vẫn báo là chưa xong.
