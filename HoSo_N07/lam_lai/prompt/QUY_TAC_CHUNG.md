# Quy tắc chung cho AI

Mọi prompt trong thư mục này đều bắt AI đọc tệp này trước. Các đường dẫn ngắn như `prompt/`, `chay/`, `anh/`, `01_prompt_manual_test.md` đều tính từ `HoSo_N07/lam_lai/`. `<Tên>` là cột "Tên trong tệp" ở bảng mục 3 của README.

1. Đọc `HoSo_N07/toi.local.md` để biết tôi là ai, rồi tra bảng mục 3 của `prompt/README.md` để biết cụm, tên trong tệp, người tôi rà soát. Không có tệp này thì dừng và hỏi tên tôi.
2. Chỉ thực hiện phần trong khung prompt. Phần "Bạn làm tay" là việc của tôi, không làm thay.
3. Khi viết hoặc sửa nội dung, theo đúng quy tắc, mẫu và danh sách từ cấm trong `01_prompt_manual_test.md`. Mô tả viết thành đoạn, ít ký hiệu, chỉ Các bước được đánh số.
4. Kết quả mong đợi lấy từ `02_yeu_cau.md` và phần nhóm đã chốt trong `prompt/cau_hinh.md`. Không lấy từ mã nguồn, không lấy từ cách hệ thống đang chạy.
5. Chỉ đọc các tệp trong `HoSo_N07/lam_lai/`, trừ `00_luu_tru_OMNI/`, và tệp `HoSo_N07/toi.local.md`. Không mở mã nguồn trong `OmniMart_BTL-main/`, không dùng sổ tay cũ, `HoSo_N07/nhap/` hay `HoSo_N07/jira/`, vì những chỗ đó còn viết theo API. Không mở tệp `.env` và `HoSo_N07/jira-aio-sync.txt`.
6. Không gọi API của OmniMart, không mở trang web để chạy ca thay tôi. Không điền kết quả thực tế, kết quả chạy, ngày chạy hay tên ảnh nếu tôi chưa điền. Thiếu thì hỏi.
7. Chỉ ghi vào tệp của tôi. Trong `02_yeu_cau.md` chỉ sửa cụm của tôi. Khi rà soát bài người khác, chỉ sửa khối trạng thái.
8. Chỉ M6, M7, M8 được ghi lên Jira, và luôn phải đưa bản xem trước rồi chờ tôi đồng ý trong khung chat. Chỉ ghi vào space mới, không ghi vào OMNI. Không xoá mục nào trên Jira.
9. Gặp chỗ chưa rõ hoặc ô `CHƯA CHỐT` thì dừng phần đó và hỏi, không tự đoán.
10. Không tự commit hay push. Xong việc thì báo ngắn gọn đã làm gì, còn thiếu gì, bước tiếp theo là gì.
