# 02. Dựng space Jira mới

**Ai:** Đăng. **Khi nào:** sau bước 1, trước khi mọi người làm bước 3.

**Bạn làm tay trước:**

1. Dùng space trống N7 đã có sẵn trên Jira. Space này mới có Epic, Story, Bug, Task, Subtask nên vẫn phải làm mục 2 và 3 dưới đây. Cần thêm bốn loại Use case, Yêu cầu, Ca kiểm thử, Tài liệu, đổi tên Subtask thành Lần chạy, thêm trường Kết quả chạy cho Lần chạy và trường Mức độ cho Bug. Trường Priority có thì tốt, không có cũng không sao. Nếu không dùng N7 thì bấm Create space, loại team-managed, đặt khoá mới, không dùng lại OMNI.
2. Vào Space settings, mục Work types, tạo đủ các loại và trường chọn như trong `cau_hinh.md`. Đổi tên Subtask thành Lần chạy.
3. Sửa luồng trạng thái của Bug theo `cau_hinh.md`.
4. Kiểm tra 4 bạn và cô đã vào được space N7. Dùng space khác thì mời.
5. Điền khoá space vào `cau_hinh.md`, đẩy lên git.

```text
Đọc HoSo_N07/lam_lai/prompt/QUY_TAC_CHUNG.md và làm đúng các quy tắc trong đó.
Đọc prompt/cau_hinh.md. Khoá space mới còn CHƯA CHỐT hoặc là OMNI thì dừng.
1. Chỉ đọc: kiểm tra space mới đã đủ loại mục và trường như cau_hinh.md chưa. Thiếu gì thì liệt kê để tôi tạo tay, rồi dừng.
2. Soạn kế hoạch kiểm thử thủ công vào HoSo_N07/lam_lai/05_ke_hoach_kiem_thu.md, viết thành đoạn ngắn: mục tiêu, phạm vi 7 cụm,
   phần không kiểm thử, cách làm là thao tác trên màn hình theo từng ca, không kiểm thử API, môi trường và dữ liệu mẫu, phân công, lịch, điều kiện bắt đầu và
   kết thúc, rủi ro. Số liệu lấy từ các tệp trong lam_lai, không tự nghĩ ra.
   Mục cách làm phải có nguyên văn đoạn ở phần "Cách chạy 121 ca" trong cau_hinh.md.
3. Đưa bản xem trước: 7 Epic, tên lấy theo tên 7 cụm trong 02_yeu_cau.md, dạng "[C1] Tài khoản và phân quyền", và một mục Tài liệu
   "[DOC-01] Kế hoạch kiểm thử thủ công". Mục đã có thì không tạo lại.
4. Hỏi tôi có đồng ý tạo trên space nào, bao nhiêu mục. Tôi đồng ý mới tạo.
5. Ghi mã và khoá Jira vào chay/jira_CHUNG.md, mỗi mục một dòng "| Mã | Khoá Jira |", ví dụ "| C1 | N7-1 |". Đẩy lỗi thì dừng, báo nguyên văn.
6. Đủ 7 Epic và DOC-01 thì sửa dòng Bước 2 trong chay/tien_do_Dang.md thành Xong và ghi ngày.
```

**Xong khi:** `chay/jira_CHUNG.md` có đủ 7 Epic và DOC-01, đã đẩy lên git, đã báo nhóm.
