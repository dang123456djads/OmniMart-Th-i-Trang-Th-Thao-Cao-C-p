---
buoc: B2b
cum: C4
ban_nhap: HoSo_N07/nhap/C4/B2b_yeu_cau.md
nguoi_viet: Hà Doãn Quân
nguoi_ra_soat: Đặng Hải Đăng
ngay: 19/12/2026
ket_luan: CAN_SUA
---

# Rà soát bản nháp B2b cụm C4

## Cách rà soát

Tôi đối chiếu bản nháp với khuôn Prompt B2b và mục D5, D6 của sổ tay. Tôi mở lại hai tệp ghi chép P-C4-1 và P-C4-2, các ảnh trong `HoSo_N07/bang_chung/`, cùng các nguồn được trích: `vouchers.js`, `admin.js`, `server.js`, `WebAdmin/src/pages/Vouchers.jsx`, migration `init_schema.sql`, và báo cáo CNPM.

Bản nháp làm tốt phần căn cứ. Các khẳng định quan trọng đều khớp với mã:
- `server.js:41-42` gắn `admin.js` trước `vouchers.js`, nên `POST /admin/vouchers` đi vào `admin.js` và không qua kiểm tra hợp lệ ở `vouchers.js:46-86`.
- Migration có `check (discount_percent between 1 and 100)` và `code ... unique` ở dòng 246-247. Vì vậy câu "bị DB chặn" là đúng.
- CNPM có đúng câu "Tạo/sửa/xóa voucher với validation đầy đủ".

Mã YC, LN, NV đúng dải 4xx. Giá trị chọn đúng D6. Thống kê khớp nội dung. Ba Story US-401 đến US-403 đều có YC phân quyền. Bảy ảnh được trích đều có trong thư mục bằng chứng. Không có nội dung Mobile App.

## Bảng góp ý

| Mã | Tiêu chí | Vấn đề | Đề xuất sửa | Phải sửa/Nên sửa |
|---|---|---|---|---|
| P-C4-1, P-C4-2 | (1) Đúng căn cứ | Cả hai phiên ghi thời lượng 45 phút, nhưng giờ trong ghi chép chỉ từ 16:35 đến 16:44 và từ 16:41 đến 16:44, lại chồng lên nhau. Hai phiên này cũng trùng giờ với hai phiên của C2 (16:27 đến 16:44). Trường Thời lượng phút đẩy lên Jira sẽ không khớp bằng chứng. | Ghi lại giờ bắt đầu, giờ kết thúc và thời lượng thật của từng phiên, rồi sửa trường Thời lượng phút ở mục 4. | Phải sửa |
| YC-408 | (1) Đúng căn cứ | Phát biểu nói cskh và shipper bị từ chối 403. Ghi chép chỉ thử thukho (giao diện và console 403) và customer (API 403). Phần cskh, shipper chưa có quan sát nên chưa đủ căn cứ cho mức Suy ra từ hành vi. | Thử thêm với cskh và shipper rồi ghi vào ghi chép. Nếu không thử, ghi rõ phần đó chỉ đọc từ mã `admin.js:689, 698, 711`. | Phải sửa |
| NV-403 | (2) Rõ ràng | Mục "Vì sao" ghi `admin.js` không có route `PUT /admin/vouchers/:id`. Người đọc dễ hiểu là backend không sửa được voucher. Thực tế request PUT sẽ đi tiếp vào `vouchers.js:89` (`server.js:42`), nên API vẫn sửa được, chỉ giao diện thiếu nút. | Viết lại: API sửa vẫn có qua `vouchers.js:89`, chỉ giao diện WebAdmin không có chức năng sửa. | Nên sửa |
| YC-404 | (2) Rõ ràng | Mã trạng thái 404 và 400 lấy từ mã nguồn. Trên giao diện, ghi chép chỉ thấy thông báo, không thấy mã HTTP. | Ghi rõ trong Cách nhóm biết: thông báo là quan sát, mã HTTP là đọc từ `vouchers.js:143-155`. | Nên sửa |
| P-C4-1 dòng 16:37 | (4) Đủ biên, ngoại lệ | Ghi chép có nghi vấn: khi đã đăng nhập, tải lại thẳng `/checkout` vẫn bị đẩy về `/login`. Nghi vấn này chưa thành NV. Nó thuộc trang thanh toán (cụm C3) nhưng ảnh hưởng việc áp voucher. | Thêm một NV, hoặc chuyển nghi vấn này cho Nguyên (C3) và ghi chú lại. | Nên sửa |

## Kết luận

CAN_SUA. Hai điểm Phải sửa giống với B2b C2: thời lượng phiên không khớp giờ ghi chép, và YC phân quyền khẳng định cho những vai chưa thử. Sửa xong thì chuyển lại trạng thái CHO_RA_SOAT. B2c C4 dựa trên bản này nên sẽ rà sau khi B2b đạt.
