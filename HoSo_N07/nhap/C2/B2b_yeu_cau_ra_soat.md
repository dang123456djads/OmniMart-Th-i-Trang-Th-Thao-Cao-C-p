---
buoc: B2b
cum: C2
ban_nhap: HoSo_N07/nhap/C2/B2b_yeu_cau.md
nguoi_viet: Hà Doãn Quân
nguoi_ra_soat: Đặng Hải Đăng
ngay: 19/12/2026
ket_luan: DAT (lần rà 4)
---

# Rà soát bản nháp B2b cụm C2

## Cách rà soát

Tôi đối chiếu bản nháp với khuôn Prompt B2b và mục D5, D6 của sổ tay. Tôi mở lại hai tệp ghi chép P-C2-1, P-C2-2, danh sách ảnh trong `HoSo_N07/bang_chung/`, và các nguồn mã được trích: `admin.js`, `StoreHome.jsx`, `Categories.jsx`, `init_schema.sql`, README, cùng `cau_hinh_nhom.md` mục 9.

Phần lớn bản nháp tốt. Mã YC, LN, NV đúng dải 2xx. Giá trị Loại YC, Mức tin cậy, Ưu tiên kiểm thử đúng D6. Thống kê khớp với nội dung: 10 YC, 3 LN, 5 NV. Năm Story US-201 đến US-205 đều có YC Bảo mật và phân quyền. Mười ba ảnh được trích đều có trong `bang_chung`. Các dòng mã được trích khớp với mã nguồn, ví dụ phân quyền ở `admin.js:198, 384, 721, 730` và tìm kiếm không phân biệt hoa thường ở `StoreHome.jsx:56`. Không có nội dung Mobile App. Sửa và xoá danh mục được loại đúng theo mục 9.3. Câu hỏi về ngưỡng phi chức năng được để lại đúng cách, không tự đặt.

## Bảng góp ý

| Mã | Tiêu chí | Vấn đề | Đề xuất sửa | Phải sửa/Nên sửa |
|---|---|---|---|---|
| P-C2-1, P-C2-2 | (1) Đúng căn cứ | Cả hai phiên ghi thời lượng 45 phút. Nhưng giờ trong ghi chép P-C2-1 chạy từ 16:27 đến 16:44, P-C2-2 từ 16:30 đến 16:33, và hai phiên chồng giờ lên nhau. Trường Thời lượng phút đẩy lên Jira sẽ không khớp bằng chứng. | Ghi lại giờ bắt đầu, giờ kết thúc và thời lượng thật của từng phiên trong tệp ghi chép, rồi sửa trường Thời lượng phút ở mục 4 cho khớp. | Phải sửa |
| YC-210 | (1) Đúng căn cứ | Phát biểu nói vai shipper bị từ chối 403. Ghi chép không có dòng nào thử bằng tài khoản shipper, chỉ có cskh, thukho và customer. Mức Suy ra từ hành vi chưa đủ căn cứ cho phần shipper. | Thử thêm bằng shipper và ghi vào ghi chép. Nếu không thử, tách phần shipper ra và ghi rõ chỉ đọc từ mã `admin.js:239, 721`. | Phải sửa |
| LN-202 | (1) Đúng căn cứ | Trường Số lần thử lại ghi 2. Ghi chép chỉ có một dòng (16:31), thử một lần với hai biến thể khác nhau S và M, nên đây chưa phải thử lặp. | Đổi Số lần thử lại thành 1, hoặc thử lặp thêm và ghi thêm dòng vào ghi chép. | Phải sửa |
| YC-208 | (4) Đủ biên, ngoại lệ | Xoá sản phẩm sẽ xoá luôn các dòng `order_items` của đơn cũ (`admin.js:398`). Bản nháp chỉ ghi là "cascade" mà không nêu hệ quả: đơn đã đặt có thể mất dòng sản phẩm, ảnh hưởng lịch sử đơn của cụm C5. | Thêm một NV mới, ví dụ NV-206, ghi điểm này và liên kết YC-208. | Nên sửa |
| LN-203 | (1) Đúng căn cứ | Câu "bị từ chối ở tầng CSDL" chưa ghi nguồn. | Thêm nguồn `init_schema.sql` dòng 145, ràng buộc `check (price >= 0)`. | Nên sửa |
| YC-204 | (2) Rõ ràng | Mức Có tài liệu nhưng phần thông báo khi id không tồn tại chỉ đến từ quan sát P-C2-1 dòng 7, không có trong CNPM. | Ghi rõ trong Cách nhóm biết: phần 404 là quan sát, phần còn lại là CNPM mục 2.1a. | Nên sửa |
| P-C2-2 dòng 16:33 | (4) Đủ biên, ngoại lệ | Ghi chép có nghi vấn customer đăng nhập WebAdmin bị đưa về trang login mà không có thông báo lỗi. Nghi vấn này chưa thành NV và chưa được nhắc trong YC-210. | Thêm NV, hoặc ghi vào mục Điểm còn nghi vấn của YC-210. | Nên sửa |

## Kết luận

CAN_SUA. Ba điểm Phải sửa đều là chỗ dữ liệu đẩy lên Jira chưa khớp ghi chép: thời lượng phiên, phần shipper của YC-210, và số lần thử của LN-202. Sửa xong thì chuyển lại trạng thái CHO_RA_SOAT. B2c của C2 dựa trên B2b, nên tôi sẽ rà sau khi B2b đạt.

## Lần rà 2 (19/12/2026, bản sửa ở commit a11c58d)

Quân đã sửa đủ các góp ý nội dung. LN-202 còn 1 lần thử. YC-210 có thêm dòng 17:10 thử bằng shipper. LN-203 có nguồn `init_schema.sql:145`. YC-204 tách rõ phần đọc từ CNPM và phần quan sát. NV-206 và NV-207 được thêm. Chú thích ở `admin.js:397` khớp với điều NV-206 nêu. Thời lượng phiên đã khớp giờ trong ghi chép.

Còn một điểm. Ở P-C2-1, giờ của bảy dòng quan sát bị đổi sau lần rà 1. Dòng thêm vào giỏ đổi từ 16:31 sang 16:29, dòng vip đổi từ 16:32 sang 16:29, và phiên kết thúc lúc 16:30 thay vì 16:33. Mục Lịch sử sửa ghi lý do là để "khớp tệp ghi chép không chồng giờ". Như vậy giờ mới được chỉnh cho khỏi chồng nhau, chứ không lấy từ một nguồn nào. Ghi chép là bằng chứng gốc, nên giờ của từng dòng không được chỉnh sau phiên nếu không có căn cứ.

| Vị trí | Tiêu chí | Vấn đề | Đề xuất | Mức |
|---|---|---|---|---|
| Ghi chép P-C2-1, các dòng 16:26 đến 16:30; B2b mục P-C2-1 | (1) Có nguồn | Giờ quan sát bị đổi sau rà soát để tránh chồng giờ, không nêu nguồn của giờ mới. | Nếu có căn cứ như giờ tạo ảnh hay lịch sử trình duyệt thì ghi nguồn đó vào ghi chép. Nếu không có, trả lại giờ gốc 16:27 đến 16:33, giữ thời lượng thật, và ghi một câu rằng P-C2-1 và P-C2-2 chạy xen nhau từ 16:30 đến 16:33. | Phải sửa |
| Đầu hai tệp ghi chép | (1) Có nguồn | Ghi chép nói đã chạy seed_qa.sql trước 16:26. Lúc 16:45, CSDL dùng cho phiên C5 vẫn còn 140 đơn, tức là chưa chạy seed. | Cần xác minh Quân dùng CSDL Supabase nào và chạy seed lúc nào. Ghi rõ vào phần Môi trường. | Nên sửa |

## Kết luận lần rà 2

CAN_SUA. Chỉ còn một điểm Phải sửa là nguồn của giờ quan sát trong P-C2-1. Phiên ngắn hoặc chạy xen nhau vẫn chấp nhận được, miễn là ghi đúng. Sửa xong chuyển lại CHO_RA_SOAT.

## Lần rà 3 (19/12/2026, bản sửa ở commit 85e3c66)

Quân đã nêu nguồn giờ là dấu thời gian tạo tệp ảnh gốc, và ghi rõ CSDL Supabase riêng `omnimart-test-quan` chạy seed lúc 12:08. Câu hỏi về CSDL ở lần rà 2 đã có trả lời. Giờ trong P-C2-1 nay khớp với giờ ghi cạnh từng ảnh. Thời lượng ở B2b khớp ghi chép. Cách lấy giờ từ tệp ảnh chấp nhận được, miễn là giờ các dòng và giờ ảnh không mâu thuẫn nhau.

Tôi không tự kiểm được giờ tạo tệp. Ảnh PNG trong repo không lưu giờ chụp bên trong tệp, và giờ tệp trên máy người khác là giờ pull về. Vì vậy cần một bằng chứng để người khác đối chiếu.

| Vị trí | Tiêu chí | Vấn đề | Đề xuất | Mức |
|---|---|---|---|---|
| Ghi chép P-C2-2, phần đầu và ba dòng 16:33 | (1) Có nguồn | Phần đầu ghi phiên chạy 16:30 đến 16:32 theo giờ ảnh, và Lịch sử sửa ghi ảnh cuối lúc 16:32:28. Nhưng ba dòng có ảnh P-C2-2_04, _05, _06 vẫn ghi 16:33, tức là sau giờ kết thúc. | Ghi giờ ảnh cạnh từng ảnh như đã làm ở P-C2-1, rồi sửa giờ dòng hoặc giờ kết thúc cho khớp. | Phải sửa |
| Ghi chép P-C2-1, ảnh _01 và _02 | (1) Có nguồn | Hai ảnh khác nhau cùng ghi 16:27:15. Nếu đây là giờ lưu tệp chứ không phải giờ chụp, giờ các dòng có thể lệch. | Kiểm lại giờ hai ảnh. Lưu một ảnh chụp danh sách tệp kèm cột giờ tạo, ví dụ cửa sổ Explorer hoặc lệnh `dir /T:C`, vào `bang_chung` làm căn cứ. | Nên sửa |

## Kết luận lần rà 3

CAN_SUA. Còn một điểm Phải sửa là giờ trong ghi chép P-C2-2. Sửa xong là đạt. B2c C2 sẽ rà ngay sau đó.

## Lần rà 4 (19/12/2026, bản sửa ở commit 136f70c)

Điểm Phải sửa của lần rà 3 đã xong. Ghi chép P-C2-2 không còn dòng 16:33. Giờ từng dòng nằm trong khoảng 16:30 đến 16:32, khớp với giờ ảnh. Bằng chứng `P-C2_dau_thoi_gian_anh_goc.png` liệt kê giờ tạo và giờ ghi của 13 tệp ảnh gốc, khớp với giờ ghi trong hai tệp ghi chép.

| Vị trí | Tiêu chí | Vấn đề | Đề xuất | Mức |
|---|---|---|---|---|
| Ghi chép P-C2-1, P-C2-2, mục Người thực hiện | (1) Có nguồn | Tên tệp ảnh gốc có dạng `step_4_shot_1`, `step_4_shot_2`, và hai ảnh này được tạo cách nhau 3 mili giây. Đây là dấu hiệu ảnh được chụp bằng công cụ tự động. | Nếu phiên có dùng công cụ hay tác tử tự động điều khiển trình duyệt, ghi rõ vào phần Người thực hiện hoặc Môi trường để ghi chép đúng thực tế. | Nên sửa |
| Các mục Cách nhóm biết trích "P-C2-1 dòng ..." | (1) Có nguồn | Lần sửa trước đã đổi thứ tự dòng trong P-C2-1: Yêu thích từ dòng 8 lên dòng 6, VIP thành dòng 7, trang 404 thành dòng 8. Số dòng được trích chưa đổi theo, ví dụ YC-204 vẫn ghi dòng 7 cho trang 404, YC-206 vẫn ghi dòng 8 cho Yêu thích. Tên ảnh đi kèm vẫn đúng. | Cập nhật số dòng theo thứ tự mới. | Nên sửa |

## Kết luận lần rà 4

DAT. Không còn điểm Phải sửa. Có thể rà B2c C2.
