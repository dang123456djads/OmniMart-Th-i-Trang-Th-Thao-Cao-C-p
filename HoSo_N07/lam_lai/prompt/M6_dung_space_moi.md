# M6. Dựng space Jira mới

**Ai:** Đăng. **Khi nào:** sau M0, làm song song với M1 đến M5.

**Bạn làm tay trước:**

1. Dùng space trống N7 đã có sẵn trên Jira. Space này mới có Epic, Story, Bug, Task, Subtask nên vẫn phải làm bước 2. Nếu không dùng N7 thì bấm Create space, loại team-managed, đặt khoá mới, không dùng lại OMNI.
2. Vào Space settings, mục Work types, tạo đủ các loại và trường chọn như trong `cau_hinh.md`. Đổi tên Subtask thành Lần chạy.
3. Sửa luồng trạng thái của Bug theo `cau_hinh.md`.
4. Mời 4 bạn và cô vào space.
5. Điền khoá space vào `cau_hinh.md`, đẩy lên git.

```text
Đọc HoSo_N07/lam_lai/prompt/QUY_TAC_CHUNG.md và làm đúng các quy tắc trong đó.
Đọc prompt/cau_hinh.md. Khoá space mới còn CHƯA CHỐT hoặc là OMNI thì dừng.
1. Chỉ đọc: kiểm tra space mới đã đủ loại mục và trường như cau_hinh.md chưa. Thiếu gì thì liệt kê để tôi tạo tay, rồi dừng.
2. Soạn kế hoạch kiểm thử thủ công vào HoSo_N07/lam_lai/05_ke_hoach_kiem_thu.md, viết thành đoạn ngắn: mục tiêu, phạm vi 7 cụm,
   phần không kiểm thử, cách làm là chạy tay trên màn hình, môi trường và dữ liệu mẫu, phân công, lịch, điều kiện bắt đầu và
   kết thúc, rủi ro. Số liệu lấy từ các tệp trong lam_lai, không tự nghĩ ra.
3. Đưa bản xem trước: 7 Epic, tên lấy theo tên 7 cụm trong 02_yeu_cau.md, dạng "[C1] Tài khoản và phân quyền", và một mục Tài liệu
   "[DOC-01] Kế hoạch kiểm thử thủ công". Mục đã có thì không tạo lại.
4. Hỏi tôi có đồng ý tạo trên space nào, bao nhiêu mục. Tôi đồng ý mới tạo.
5. Ghi mã và khoá Jira vào chay/jira_CHUNG.md. Đẩy lỗi thì dừng, báo nguyên văn.
```

**Xong khi:** `chay/jira_CHUNG.md` có đủ 7 Epic và DOC-01, đã đẩy lên git, đã báo nhóm.
