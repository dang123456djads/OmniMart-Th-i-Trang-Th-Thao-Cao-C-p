---
buoc: B1
cum: CHUNG
ban_nhap: HoSo_N07/nhap/CHUNG/B1_thong_tin.md
nguoi_viet: Trương Nguyễn Chí Nguyên
nguoi_ra_soat: Đặng Hải Đăng
ngay: 19/12/2026
ket_luan: DAT
---

# Rà soát bản nháp B1 – Thông tin hệ thống, Epic cụm, Nhật ký quyết định

## Cách rà soát

Tôi đối chiếu bản nháp với khuôn Prompt B1 và mục "Xong khi" của B1 trong sổ tay. Tôi mở lại từng nguồn được trích để kiểm: `cau_hinh_nhom.md` mục 1 đến 9, `jira_config.md` mục A đến C, các mục D1, D2, D3 và D6 của sổ tay, và `OmniMart_BTL-main/README.md`.

Bản nháp có đủ 9 work item. Assignee của 7 Epic khớp mục 1 của `cau_hinh_nhom.md` và dùng đúng tên hiển thị Jira trong `jira_config.md`. Labels c1 đến c7 khớp `jira_config.md` mục B. Phạm vi của từng Epic khớp mục 2 của `cau_hinh_nhom.md`, chỉ thêm các endpoint con lấy từ bảng D2. DOC-01 có đủ 6 mục, không có MSSV, email hay số điện thoại. Mật khẩu seed 123456 được phép theo D5 quy tắc 9.

README đúng là không ghi đường dẫn GitHub, chỉ có liên kết supabase.com và các cổng localhost. Danh sách endpoint chỉ dành cho mobile ở mục ngoài phạm vi khớp D1 Q1. DOC-00 có Q1 đến Q6 lấy từ D1, và Q7 đến Q11 khớp mục 3 đến 7 của `cau_hinh_nhom.md`. Q12 lấy từ `jira_config.md` mục A và C, có ghi nguồn. Tên work type "Tài liệu" và giá trị "Thông tin hệ thống", "Nhật ký quyết định" đúng D3 và D6. Không có nội dung kiểm thử Mobile App.

## Bảng góp ý

| Mã | Tiêu chí | Vấn đề | Đề xuất sửa | Phải sửa/Nên sửa |
|---|---|---|---|---|
| DOC-00 Q5 | (1) Đúng căn cứ | Câu "mã tự động lưu trên Git" không ghi nguồn. D1 Q5 chỉ nói ghi toàn bộ đầu ra vào Jira. | Thêm nguồn: sổ tay mục B12, thư mục `HoSo_N07/kichban_tu_dong/selenium/`. | Nên sửa |
| DOC-01 mục 1 | (2) Rõ ràng | Commit `1ff9c9c` là commit của kho hồ sơ. Người đọc có thể tưởng đây là phiên bản riêng của mã OmniMart. | Thêm một câu: mã OmniMart_BTL-main không có lịch sử git riêng, nên dùng commit của kho nhóm lúc soạn. Khi chạy L1, ghi commit thật vào trường Environment. | Nên sửa |
| DOC-01, DOC-00 | (5) Đúng khuôn | Description có bảng Markdown lớn. Theo D4 K-07, bảng có thể hiển thị sai khi đẩy qua API. | Không cần sửa bản nháp. Lúc chạy J-PUSH, kiểm tra hiển thị và đổi sang danh sách nếu bảng bị lỗi. | Nên sửa |

## Kết luận

DAT. Không có lỗi phải sửa. Ba góp ý "Nên sửa" có thể xử lý ngay lúc chạy J-PUSH mà không cần một vòng rà soát mới.
