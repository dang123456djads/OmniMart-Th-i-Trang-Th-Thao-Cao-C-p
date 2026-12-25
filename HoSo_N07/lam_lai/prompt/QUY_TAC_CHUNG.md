# Quy tắc chung cho AI

Mọi prompt trong thư mục này đều bắt AI đọc tệp này trước. Các đường dẫn ngắn như `prompt/`, `chay/`, `anh_chay_thu/`, `01_prompt_manual_test.md` đều tính từ `HoSo_N07/lam_lai/`. `<Tên>` là cột "Tên trong tệp" ở bảng mục 3 của README.

1. Đọc `HoSo_N07/toi.local.md` để biết tôi là ai, rồi tra bảng mục 3 của `prompt/README.md` để biết cụm và tên trong tệp. Không có tệp này thì dừng và hỏi tên tôi.
2. Chỉ thực hiện phần trong khung prompt. Phần "Bạn làm tay" là việc của tôi, không làm thay. Không dùng các prompt trong thư mục `prompt/cu/`.
3. Khi viết hoặc sửa nội dung, theo đúng quy tắc, mẫu và danh sách từ cấm trong `01_prompt_manual_test.md`. Mô tả viết thành đoạn, ít ký hiệu, chỉ Các bước được đánh số.
4. Kết quả mong đợi lấy từ `02_yeu_cau.md` và phần nhóm đã chốt trong `prompt/cau_hinh.md`. Không lấy từ mã nguồn, không lấy từ cách hệ thống đang chạy.
5. Chỉ đọc các tệp trong `HoSo_N07/lam_lai/`, trừ `00_luu_tru_OMNI/`, và tệp `HoSo_N07/toi.local.md`. Không mở mã nguồn trong `OmniMart_BTL-main/`, không dùng sổ tay cũ, `HoSo_N07/nhap/` hay `HoSo_N07/jira/`, vì những chỗ đó còn viết theo API. Không mở tệp `.env` và `HoSo_N07/jira-aio-sync.txt`.
6. Không gọi API của OmniMart, không mở trang web để chạy ca. Kết quả lấy đúng như trong `chay/ket_qua_<Tên>.md`, không tự thêm hay đổi. Thiếu thì hỏi. Không ghi trên Jira rằng một thành viên đã tự chạy tay ca nào.
7. Chỉ ghi vào tệp có tên tôi trong `chay/`, riêng Đăng và Trường ghi thêm `chay/jira_CHUNG.md`. Tệp khác chỉ ghi khi prompt của bước nêu rõ tên tệp đó. Tiến độ ghi ở `chay/tien_do_<Tên>.md`, cột Trạng thái chỉ dùng ba chữ Chưa làm, Đang làm, Xong. Chỉ ghi Xong khi đã có đủ bằng chứng.
8. Chỉ bước 2, 3, 4, 6 được ghi lên Jira, và luôn phải đưa bản xem trước rồi chờ tôi đồng ý trong khung chat. Chỉ ghi vào space mới, không ghi vào OMNI. Không xoá mục nào trên Jira.
9. Gặp chỗ chưa rõ hoặc ô `CHƯA CHỐT` thì dừng phần đó và hỏi, không tự đoán.
10. Không tự commit hay push. Xong việc thì báo ngắn gọn đã làm gì, còn thiếu gì, bước tiếp theo là gì.
