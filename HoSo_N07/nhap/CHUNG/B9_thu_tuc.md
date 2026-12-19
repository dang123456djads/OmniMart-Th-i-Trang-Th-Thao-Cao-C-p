---
buoc: B9
cum: CHUNG
nguoi_viet: Lê Quang Trường
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# Bản nháp B9 – Thủ tục kiểm thử lượt L1

## Căn cứ

- Đọc Jira (chỉ đọc) ngày 19/12/2026 trên space OMNI:
  - 163 Ca kiểm thử của 7 cụm: C1 39, C2 18, C3 25, C4 20, C5 31, C6 15, C7 15.
  - 22 Bộ dữ liệu. Mọi TC đã liên kết ít nhất một DL.
  - Chưa có DOC-04, chưa có TC-000.
- Liên kết TC – DL lấy thẳng từ `issuelinks` của 22 Bộ dữ liệu trên Jira. Ưu tiên, Tự động hoá được, Loại ca, số bước, User Story và hậu điều kiện lấy từ bản nháp B6 của từng cụm (đều đã `DA_DAY_JIRA`).
- Đối chiếu: số ca Cao / Trung bình của C1 trong B6 (29 / 10) khớp với Jira.
- DOC-03 (OMNI-250):
  - Mục 10: chỉ chạy L1 khi TC-000 đạt trên máy người chạy và DOC-03 đã được duyệt.
  - Mục 11: tạm dừng khi TC-000 không đạt, hoặc hơn 30% số ca đã chạy là Bị chặn.
  - Mục 13: B10 từ 10:30 đến 16:00 ngày 20/12.
- RR-03: ca của US-303, US-304, US-506 phải chạy chéo.

## 1. Tài liệu [DOC-04] Thủ tục kiểm thử lượt L1 → `OMNI-614`

- **Work type:** Tài liệu. **Loại tài liệu:** Thủ tục.
- **Summary:** `[DOC-04] Thủ tục kiểm thử lượt L1`
- **Assignee:** Trường Lê Quang. Không có Parent.
- **Liên kết (relates to):** DOC-03 (OMNI-250), TC-000.

**Description**

### 1. Mục đích

Thứ tự chạy 163 ca kiểm thử của lượt L1, người chạy từng ca, việc chuẩn bị và việc dọn dữ liệu. B10 dùng bảng ở mục 5 để tạo phiếu chạy theo người.

### 2. Cách dùng

- Mỗi người chạy trên máy và CSDL Supabase của chính mình. Không ai chạy trên CSDL của người khác.
- Mỗi người làm Bước 1 và Bước 2. Sau đó chỉ chạy các bước có tên mình, theo đúng thứ tự số bước (cột "Các bước" ở mục 4).
- Thứ tự nhóm: khởi động, reset dữ liệu, smoke, chi tiết theo cụm, phân quyền, gọi API. Trong phần chi tiết, ca làm đổi dữ liệu xếp cuối, sau một lần chạy lại seed.
- Ghi mỗi lần chạy vào Jira (Lần chạy, B10) với Environment dạng `commit <7 ký tự> · <Chrome xxx> · <Windows 11>`.

### 3. Điểm dừng

- **TC-000 không đạt:** dừng cả lượt trên máy đó. Báo Test Lead, ghi nguyên nhân vào DOC-00. Chỉ chạy tiếp khi TC-000 đạt lại.
- **Hơn 30% số Lần chạy L1 đã ghi là Bị chặn:** tạm dừng cả nhóm theo DOC-03 mục 11.
- **Ca không đạt:** chạy tiếp các ca khác, báo lỗi theo B11. Test Lead duyệt.

### 4. Tổng thời gian theo người

Ước lượng: 1 phút mỗi bước của ca cộng 2 phút ghi chép. Bước 1 và Bước 2 tính 8 phút cho mỗi người.

| Người chạy | Số ca | Ca ưu tiên Cao | Phút chạy ca | Phút Bước 1–2 | Tổng phút | Tỷ lệ số ca | Các bước |
|---|---|---|---|---|---|---|---|
| Lê Quang Trường | 39 | 29 | 158 | 8 | 166 | 23.9% | 1, 2, 3, 10, 18, 27, 33 |
| Hà Doãn Quân | 36 | 32 | 142 | 8 | 150 | 22.1% | 1, 2, 6, 13, 21, 22, 24, 29, 36, 37 |
| Trương Nguyễn Chí Nguyên | 31 | 19 | 133 | 8 | 141 | 19.0% | 1, 2, 4, 5, 11, 12, 15, 19, 20, 28, 31, 34, 35 |
| Đặng Hải Đăng | 27 | 19 | 140 | 8 | 148 | 16.6% | 1, 2, 7, 14, 23, 30, 38 |
| Nguyễn Phan Anh | 30 | 28 | 138 | 8 | 146 | 18.4% | 1, 2, 8, 9, 16, 17, 25, 26, 32, 39, 40 |
| **Tổng** | **163** | **127** | **711** | **40** | **751** | 100% | |

- Không ai vượt 40% tổng số ca (cao nhất 23,9%), nên không phải chia lại theo luật 40%.
- Mọi người đều dưới 3 giờ, vừa khung B10 từ 10:30 đến 16:00 (330 phút).

### 5. Bảng thủ tục

| Bước | Nhóm ca | Mã ca | Việc làm trước | Bộ DL | Ước lượng phút | Tay/Tự động | Người chạy | Việc dọn | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Khởi động | TC-000 | Chạy backend, WebAdmin, WebClient theo G0.4 | – | 5 | Tay | Mỗi người, trên máy mình | Không | **Không đạt thì dừng cả lượt.** Báo Test Lead, ghi nguyên nhân vào DOC-00 |
| 2 | Reset dữ liệu | – | Mở SQL Editor của dự án Supabase của mình | Nền chung của mọi DL | 3 | Tay | Mỗi người, trên CSDL của mình | – | Chạy `seed_qa.sql` (G0.3 Bước 2). Không chạy trên CSDL dự án gốc (RR-02) |
| 3 | Smoke C1 | TC-101 | Đã qua Bước 1–2 | DL-102 | 6 | Tay; 1/1 ca có thể tự động ở B12 | Lê Quang Trường | Không | – |
| 4 | Smoke C2 | TC-201 | Đã qua Bước 1–2 | DL-201 | 5 | Tay; 1/1 ca có thể tự động ở B12 | Trương Nguyễn Chí Nguyên | Không | Cả cụm C2 giao Nguyên để cân tải sau khi chuyển 15 ca C3 đi (mã C2 không do Nguyên viết) |
| 5 | Smoke C3 | TC-301 | Đã qua Bước 1–2 | DL-301, DL-303 | 6 | Tay; 1/1 ca có thể tự động ở B12 | Trương Nguyễn Chí Nguyên | Không | – |
| 6 | Smoke C4 | TC-403 | Đã qua Bước 1–2 | DL-301, DL-303, DL-304 | 4 | Tay; 1/1 ca có thể tự động ở B12 | Hà Doãn Quân | Chạy lại `seed_qa.sql` sau: TC-403 | – |
| 7 | Smoke C5 | TC-520 | Đã qua Bước 1–2 | DL-501, DL-502 | 7 | Tay; 1/1 ca có thể tự động ở B12 | Đặng Hải Đăng | Chạy lại `seed_qa.sql` sau: TC-520 | – |
| 8 | Smoke C6 | TC-601 | Đã qua Bước 1–2 | DL-301, DL-601 | 6 | Tay; 1/1 ca có thể tự động ở B12 | Nguyễn Phan Anh | Chạy lại `seed_qa.sql` sau: TC-601 | – |
| 9 | Smoke C7 | TC-701 | Đã qua Bước 1–2 | DL-301, DL-303, DL-502, DL-701 | 6 | Tay; 1/1 ca có thể tự động ở B12 | Nguyễn Phan Anh | Chạy lại `seed_qa.sql` sau: TC-701 | – |
| 10 | Chi tiết C1 | TC-102, TC-103, TC-104, TC-106, TC-107, TC-109, TC-111, TC-112, TC-113, TC-114, TC-115, TC-116, TC-122, TC-125, TC-126, TC-127, TC-130, TC-131, TC-139 | Seed vừa chạy ở Bước 2 | DL-101, DL-102, DL-301, DL-501, DL-502 | 76 | Tay; 14/19 ca có thể tự động ở B12 | Lê Quang Trường | Không | TC-115, TC-127, TC-130, TC-131 tạo tài khoản `test_c1_` bằng Lệnh 0 trước ca (DL-102) |
| 11 | Chi tiết C2 | TC-202, TC-203, TC-204, TC-205, TC-206, TC-209, TC-212, TC-213, TC-215 | Seed vừa chạy ở Bước 2 | DL-201, DL-202, DL-203, DL-301, DL-303, DL-501 | 39 | Tay; 9/9 ca có thể tự động ở B12 | Trương Nguyễn Chí Nguyên | Không | – |
| 12 | Chi tiết C3 | TC-302, TC-305 | Seed vừa chạy ở Bước 2 | DL-301, DL-303 | 8 | Tay; 2/2 ca có thể tự động ở B12 | Trương Nguyễn Chí Nguyên | Không | – |
| 13 | Chi tiết C4 | TC-401, TC-402, TC-415, TC-416, TC-417, TC-418 | Seed vừa chạy ở Bước 2 | DL-304, DL-401, DL-403, DL-501 | 22 | Tay; 6/6 ca có thể tự động ở B12 | Hà Doãn Quân | Không | – |
| 14 | Chi tiết C5 | TC-501, TC-502, TC-503, TC-507, TC-510, TC-511, TC-519, TC-521, TC-523 | Seed vừa chạy ở Bước 2 | DL-301, DL-501, DL-502, DL-503 | 42 | Tay; 7/9 ca có thể tự động ở B12 | Đặng Hải Đăng | Không | – |
| 15 | Chi tiết C5 | TC-529, TC-531 | Seed vừa chạy ở Bước 2 | DL-501, DL-502 | 8 | Tay; 2/2 ca có thể tự động ở B12 | Trương Nguyễn Chí Nguyên | Không | Chạy chéo theo RR-03: trang Tổng quan do Đăng viết |
| 16 | Chi tiết C6 | TC-604, TC-605, TC-606, TC-607 | Seed vừa chạy ở Bước 2 | DL-301, DL-302, DL-401 | 18 | Tay; 4/4 ca có thể tự động ở B12 | Nguyễn Phan Anh | Không | – |
| 17 | Chi tiết C7 | TC-702, TC-706 | Seed vừa chạy ở Bước 2 | DL-301, DL-502, DL-701 | 7 | Tay; 2/2 ca có thể tự động ở B12 | Nguyễn Phan Anh | Không | – |
| 18 | Chi tiết, làm đổi dữ liệu C1 | TC-110, TC-117, TC-118, TC-120, TC-121 | Chạy lại `seed_qa.sql` trước nhóm này | DL-103, DL-301, DL-303 | 24 | Tay; 3/5 ca có thể tự động ở B12 | Lê Quang Trường | Chạy lại `seed_qa.sql` sau mỗi ca có hậu điều kiện dọn, trước ca kế tiếp cần dữ liệu gốc | TC-120, TC-121: seed không dọn ảnh đại diện, xoá tay tệp trong kho `avatars` (DL-103) |
| 19 | Chi tiết, làm đổi dữ liệu C2 | TC-207, TC-208, TC-211, TC-214 | Chạy lại `seed_qa.sql` trước nhóm này | DL-202, DL-203, DL-301, DL-303, DL-501 | 16 | Tay; 4/4 ca có thể tự động ở B12 | Trương Nguyễn Chí Nguyên | Chạy lại `seed_qa.sql` sau mỗi ca có hậu điều kiện dọn, trước ca kế tiếp cần dữ liệu gốc | – |
| 20 | Chi tiết, làm đổi dữ liệu C3 | TC-303, TC-304, TC-306, TC-307, TC-309 | Chạy lại `seed_qa.sql` trước nhóm này | DL-301, DL-303, DL-305 | 23 | Tay; 3/5 ca có thể tự động ở B12 | Trương Nguyễn Chí Nguyên | Chạy lại `seed_qa.sql` sau mỗi ca có hậu điều kiện dọn, trước ca kế tiếp cần dữ liệu gốc | – |
| 21 | Chi tiết, làm đổi dữ liệu C3 | TC-311, TC-312, TC-313, TC-314, TC-315, TC-316, TC-317, TC-320, TC-321, TC-323 | Chạy lại `seed_qa.sql` trước nhóm này | DL-301, DL-302, DL-303, DL-304 | 45 | Tay; 8/10 ca có thể tự động ở B12 | Hà Doãn Quân | Chạy lại `seed_qa.sql` sau mỗi ca có hậu điều kiện dọn, trước ca kế tiếp cần dữ liệu gốc | Chạy chéo theo RR-03: `checkout.js` do Nguyên viết, `Checkout.jsx` do Đăng viết |
| 22 | Chi tiết, làm đổi dữ liệu C4 | TC-404, TC-405, TC-406, TC-407, TC-408, TC-409, TC-410 | Chạy lại `seed_qa.sql` trước nhóm này | DL-301, DL-302, DL-303, DL-304, DL-401 | 28 | Tay; 7/7 ca có thể tự động ở B12 | Hà Doãn Quân | Chạy lại `seed_qa.sql` sau mỗi ca có hậu điều kiện dọn, trước ca kế tiếp cần dữ liệu gốc | – |
| 23 | Chi tiết, làm đổi dữ liệu C5 | TC-506, TC-512, TC-513, TC-514, TC-522, TC-524, TC-525 | Chạy lại `seed_qa.sql` trước nhóm này | DL-301, DL-501, DL-502, DL-503 | 41 | Tay; 5/7 ca có thể tự động ở B12 | Đặng Hải Đăng | Chạy lại `seed_qa.sql` sau mỗi ca có hậu điều kiện dọn, trước ca kế tiếp cần dữ liệu gốc | – |
| 24 | Chi tiết, làm đổi dữ liệu C5 | TC-530 | Chạy lại `seed_qa.sql` trước nhóm này | DL-301, DL-501, DL-502, DL-503 | 5 | Tay | Hà Doãn Quân | Chạy lại `seed_qa.sql` sau mỗi ca có hậu điều kiện dọn, trước ca kế tiếp cần dữ liệu gốc | Chạy chéo theo RR-03; không giao Nguyên vì ca đụng `orders.js` của Nguyên |
| 25 | Chi tiết, làm đổi dữ liệu C6 | TC-608, TC-609, TC-610, TC-611, TC-612, TC-613, TC-614, TC-615 | Chạy lại `seed_qa.sql` trước nhóm này | DL-301, DL-302, DL-303, DL-304, DL-401, DL-601 | 37 | Tay; 7/8 ca có thể tự động ở B12 | Nguyễn Phan Anh | Chạy lại `seed_qa.sql` sau mỗi ca có hậu điều kiện dọn, trước ca kế tiếp cần dữ liệu gốc | – |
| 26 | Chi tiết, làm đổi dữ liệu C7 | TC-709, TC-711, TC-713, TC-714 | Chạy lại `seed_qa.sql` trước nhóm này | DL-301, DL-501, DL-702 | 21 | Tay; 3/4 ca có thể tự động ở B12 | Nguyễn Phan Anh | Chạy lại `seed_qa.sql` sau mỗi ca có hậu điều kiện dọn, trước ca kế tiếp cần dữ liệu gốc | – |
| 27 | Phân quyền C1 | TC-132, TC-133, TC-134, TC-135, TC-136, TC-137, TC-138 | Mở DevTools tab Network; đăng nhập lần lượt các vai theo ca | DL-301, DL-501 | 25 | Tay; 5/7 ca có thể tự động ở B12 | Lê Quang Trường | Không | – |
| 28 | Phân quyền C2 | TC-216, TC-217, TC-218 | Mở DevTools tab Network; đăng nhập lần lượt các vai theo ca | DL-301, DL-501 | 12 | Tay; 1/3 ca có thể tự động ở B12 | Trương Nguyễn Chí Nguyên | Không | – |
| 29 | Phân quyền C4 | TC-419, TC-420 | Mở DevTools tab Network; đăng nhập lần lượt các vai theo ca | DL-301, DL-501 | 7 | Tay; 1/2 ca có thể tự động ở B12 | Hà Doãn Quân | Không | – |
| 30 | Phân quyền C5 | TC-504, TC-505, TC-508, TC-517, TC-527, TC-528 | Mở DevTools tab Network; đăng nhập lần lượt các vai theo ca | DL-301, DL-501, DL-502, DL-503 | 30 | Tay; 2/6 ca có thể tự động ở B12 | Đặng Hải Đăng | Chạy lại `seed_qa.sql` sau: TC-508 | – |
| 31 | Phân quyền C5 | TC-518 | Mở DevTools tab Network; đăng nhập lần lượt các vai theo ca | DL-301, DL-503 | 6 | Tay | Trương Nguyễn Chí Nguyên | Không | Chạy chéo theo RR-03: trang Tổng quan do Đăng viết |
| 32 | Phân quyền C7 | TC-708, TC-712, TC-715 | Mở DevTools tab Network; đăng nhập lần lượt các vai theo ca | DL-301, DL-303, DL-501, DL-502, DL-701, DL-702 | 14 | Tay | Nguyễn Phan Anh | Chạy lại `seed_qa.sql` sau: TC-708 | – |
| 33 | Gọi API C1 | TC-105, TC-108, TC-119, TC-123, TC-124, TC-128, TC-129 | Mở PowerShell 5.1; lấy token bằng `POST /auth/login` theo ca | DL-102, DL-103, DL-104, DL-301, DL-501 | 27 | Tay | Lê Quang Trường | Không | – |
| 34 | Gọi API C2 | TC-210 | Mở PowerShell 5.1; lấy token bằng `POST /auth/login` theo ca | DL-301 | 3 | Tay | Trương Nguyễn Chí Nguyên | Không | – |
| 35 | Gọi API C3 | TC-308, TC-310 | Mở PowerShell 5.1; lấy token bằng `POST /auth/login` theo ca | DL-301, DL-305, DL-306 | 7 | Tay | Trương Nguyễn Chí Nguyên | Không | – |
| 36 | Gọi API C3 | TC-318, TC-319, TC-322, TC-324, TC-325 | Mở PowerShell 5.1; lấy token bằng `POST /auth/login` theo ca | DL-301, DL-302, DL-304, DL-306 | 19 | Tay | Hà Doãn Quân | Chạy lại `seed_qa.sql` sau: TC-318, TC-319, TC-325 | Chạy chéo theo RR-03: `checkout.js` do Nguyên viết, `Checkout.jsx` do Đăng viết |
| 37 | Gọi API C4 | TC-411, TC-412, TC-413, TC-414 | Mở PowerShell 5.1; lấy token bằng `POST /auth/login` theo ca | DL-301, DL-304, DL-402 | 12 | Tay | Hà Doãn Quân | Không | – |
| 38 | Gọi API C5 | TC-509, TC-515, TC-516, TC-526 | Mở PowerShell 5.1; lấy token bằng `POST /auth/login` theo ca | DL-301, DL-501, DL-502, DL-503 | 20 | Tay | Đặng Hải Đăng | Chạy lại `seed_qa.sql` sau: TC-509, TC-515, TC-516, TC-526 | – |
| 39 | Gọi API C6 | TC-602, TC-603 | Mở PowerShell 5.1; lấy token bằng `POST /auth/login` theo ca | DL-301, DL-501, DL-601 | 10 | Tay | Nguyễn Phan Anh | Chạy lại `seed_qa.sql` sau: TC-602, TC-603 | – |
| 40 | Gọi API C7 | TC-703, TC-704, TC-705, TC-707, TC-710 | Mở PowerShell 5.1; lấy token bằng `POST /auth/login` theo ca | DL-301, DL-303, DL-502, DL-701, DL-702 | 19 | Tay; 1/5 ca có thể tự động ở B12 | Nguyễn Phan Anh | Chạy lại `seed_qa.sql` sau: TC-703, TC-705, TC-707 | – |

### 6. Phân công khác mặc định

Mặc định mỗi cụm do người đứng tên chạy. Có ba thay đổi, đều theo RR-03 (người viết mã không tự chạy phần mình viết) hoặc để cân tải sau đó.

1. **15 ca C3 của US-303, US-304** (phí ship, giá VIP, voucher, đặt hàng). Mã `checkout.js` do Nguyên viết và `Checkout.jsx` do Đăng viết, nên không giao hai người này. Ca được chia cho người có ít phút nhất trong Trường, Quân, Phan Anh lúc chia. Kết quả: cả 15 ca về Quân.
2. **4 ca C5 của US-506** (Tổng quan). Dashboard do Đăng viết.
   - TC-518, TC-529, TC-531 giao Nguyên, người ít phút nhất lúc chia.
   - TC-530 có bước khách huỷ đơn, đụng `orders.js` do Nguyên viết, nên giao Quân.
3. **18 ca C2 giao Nguyên thay cho Quân.**
   - Lý do: sau hai thay đổi trên, Nguyên còn 13 ca (58 phút), Quân 54 ca (217 phút). Lệch quá xa so với khung B10.
   - Mã C2 (sản phẩm, danh mục, yêu thích) không có trong danh sách mã Nguyên viết theo báo cáo CNPM.

### 7. Danh sách gán

| TC | Cụm | Ưu tiên | Bước | Người chạy | Phút |
|---|---|---|---|---|---|
| TC-000 | Chung | Cao | 1 | Mỗi người | 5 |
| TC-101 | C1 | Cao | 3 | Lê Quang Trường | 6 |
| TC-102 | C1 | Cao | 10 | Lê Quang Trường | 4 |
| TC-103 | C1 | Cao | 10 | Lê Quang Trường | 4 |
| TC-104 | C1 | Cao | 10 | Lê Quang Trường | 4 |
| TC-105 | C1 | Cao | 33 | Lê Quang Trường | 4 |
| TC-106 | C1 | Cao | 10 | Lê Quang Trường | 4 |
| TC-107 | C1 | Cao | 10 | Lê Quang Trường | 4 |
| TC-108 | C1 | Trung bình | 33 | Lê Quang Trường | 4 |
| TC-109 | C1 | Cao | 10 | Lê Quang Trường | 4 |
| TC-110 | C1 | Cao | 18 | Lê Quang Trường | 6 |
| TC-111 | C1 | Cao | 10 | Lê Quang Trường | 3 |
| TC-112 | C1 | Cao | 10 | Lê Quang Trường | 3 |
| TC-113 | C1 | Cao | 10 | Lê Quang Trường | 3 |
| TC-114 | C1 | Cao | 10 | Lê Quang Trường | 3 |
| TC-115 | C1 | Cao | 10 | Lê Quang Trường | 7 |
| TC-116 | C1 | Trung bình | 10 | Lê Quang Trường | 4 |
| TC-117 | C1 | Cao | 18 | Lê Quang Trường | 5 |
| TC-118 | C1 | Cao | 18 | Lê Quang Trường | 4 |
| TC-119 | C1 | Cao | 33 | Lê Quang Trường | 4 |
| TC-120 | C1 | Cao | 18 | Lê Quang Trường | 5 |
| TC-121 | C1 | Cao | 18 | Lê Quang Trường | 4 |
| TC-122 | C1 | Trung bình | 10 | Lê Quang Trường | 4 |
| TC-123 | C1 | Cao | 33 | Lê Quang Trường | 3 |
| TC-124 | C1 | Cao | 33 | Lê Quang Trường | 3 |
| TC-125 | C1 | Trung bình | 10 | Lê Quang Trường | 4 |
| TC-126 | C1 | Trung bình | 10 | Lê Quang Trường | 4 |
| TC-127 | C1 | Cao | 10 | Lê Quang Trường | 5 |
| TC-128 | C1 | Cao | 33 | Lê Quang Trường | 6 |
| TC-129 | C1 | Cao | 33 | Lê Quang Trường | 3 |
| TC-130 | C1 | Cao | 10 | Lê Quang Trường | 4 |
| TC-131 | C1 | Cao | 10 | Lê Quang Trường | 4 |
| TC-132 | C1 | Trung bình | 27 | Lê Quang Trường | 3 |
| TC-133 | C1 | Trung bình | 27 | Lê Quang Trường | 3 |
| TC-134 | C1 | Trung bình | 27 | Lê Quang Trường | 3 |
| TC-135 | C1 | Trung bình | 27 | Lê Quang Trường | 3 |
| TC-136 | C1 | Cao | 27 | Lê Quang Trường | 4 |
| TC-137 | C1 | Cao | 27 | Lê Quang Trường | 4 |
| TC-138 | C1 | Cao | 27 | Lê Quang Trường | 5 |
| TC-139 | C1 | Trung bình | 10 | Lê Quang Trường | 4 |
| TC-201 | C2 | Cao | 4 | Trương Nguyễn Chí Nguyên | 5 |
| TC-202 | C2 | Thấp | 11 | Trương Nguyễn Chí Nguyên | 4 |
| TC-203 | C2 | Trung bình | 11 | Trương Nguyễn Chí Nguyên | 6 |
| TC-204 | C2 | Cao | 11 | Trương Nguyễn Chí Nguyên | 5 |
| TC-205 | C2 | Trung bình | 11 | Trương Nguyễn Chí Nguyên | 4 |
| TC-206 | C2 | Cao | 11 | Trương Nguyễn Chí Nguyên | 4 |
| TC-207 | C2 | Cao | 19 | Trương Nguyễn Chí Nguyên | 4 |
| TC-208 | C2 | Cao | 19 | Trương Nguyễn Chí Nguyên | 4 |
| TC-209 | C2 | Trung bình | 11 | Trương Nguyễn Chí Nguyên | 4 |
| TC-210 | C2 | Trung bình | 34 | Trương Nguyễn Chí Nguyên | 3 |
| TC-211 | C2 | Cao | 19 | Trương Nguyễn Chí Nguyên | 4 |
| TC-212 | C2 | Cao | 11 | Trương Nguyễn Chí Nguyên | 4 |
| TC-213 | C2 | Cao | 11 | Trương Nguyễn Chí Nguyên | 4 |
| TC-214 | C2 | Trung bình | 19 | Trương Nguyễn Chí Nguyên | 4 |
| TC-215 | C2 | Trung bình | 11 | Trương Nguyễn Chí Nguyên | 4 |
| TC-216 | C2 | Cao | 28 | Trương Nguyễn Chí Nguyên | 4 |
| TC-217 | C2 | Cao | 28 | Trương Nguyễn Chí Nguyên | 4 |
| TC-218 | C2 | Cao | 28 | Trương Nguyễn Chí Nguyên | 4 |
| TC-301 | C3 | Cao | 5 | Trương Nguyễn Chí Nguyên | 6 |
| TC-302 | C3 | Cao | 12 | Trương Nguyễn Chí Nguyên | 4 |
| TC-303 | C3 | Trung bình | 20 | Trương Nguyễn Chí Nguyên | 4 |
| TC-304 | C3 | Trung bình | 20 | Trương Nguyễn Chí Nguyên | 5 |
| TC-305 | C3 | Cao | 12 | Trương Nguyễn Chí Nguyên | 4 |
| TC-306 | C3 | Cao | 20 | Trương Nguyễn Chí Nguyên | 5 |
| TC-307 | C3 | Cao | 20 | Trương Nguyễn Chí Nguyên | 5 |
| TC-308 | C3 | Cao | 35 | Trương Nguyễn Chí Nguyên | 4 |
| TC-309 | C3 | Trung bình | 20 | Trương Nguyễn Chí Nguyên | 4 |
| TC-310 | C3 | Cao | 35 | Trương Nguyễn Chí Nguyên | 3 |
| TC-311 | C3 | Cao | 21 | Hà Doãn Quân | 5 |
| TC-312 | C3 | Cao | 21 | Hà Doãn Quân | 4 |
| TC-313 | C3 | Cao | 21 | Hà Doãn Quân | 4 |
| TC-314 | C3 | Cao | 21 | Hà Doãn Quân | 4 |
| TC-315 | C3 | Cao | 21 | Hà Doãn Quân | 4 |
| TC-316 | C3 | Cao | 21 | Hà Doãn Quân | 4 |
| TC-317 | C3 | Cao | 21 | Hà Doãn Quân | 5 |
| TC-318 | C3 | Cao | 36 | Hà Doãn Quân | 3 |
| TC-319 | C3 | Cao | 36 | Hà Doãn Quân | 4 |
| TC-320 | C3 | Cao | 21 | Hà Doãn Quân | 5 |
| TC-321 | C3 | Cao | 21 | Hà Doãn Quân | 5 |
| TC-322 | C3 | Cao | 36 | Hà Doãn Quân | 5 |
| TC-323 | C3 | Cao | 21 | Hà Doãn Quân | 5 |
| TC-324 | C3 | Cao | 36 | Hà Doãn Quân | 4 |
| TC-325 | C3 | Trung bình | 36 | Hà Doãn Quân | 3 |
| TC-401 | C4 | Trung bình | 13 | Hà Doãn Quân | 4 |
| TC-402 | C4 | Trung bình | 13 | Hà Doãn Quân | 3 |
| TC-403 | C4 | Cao | 6 | Hà Doãn Quân | 4 |
| TC-404 | C4 | Cao | 22 | Hà Doãn Quân | 4 |
| TC-405 | C4 | Cao | 22 | Hà Doãn Quân | 4 |
| TC-406 | C4 | Cao | 22 | Hà Doãn Quân | 4 |
| TC-407 | C4 | Cao | 22 | Hà Doãn Quân | 4 |
| TC-408 | C4 | Cao | 22 | Hà Doãn Quân | 4 |
| TC-409 | C4 | Cao | 22 | Hà Doãn Quân | 4 |
| TC-410 | C4 | Cao | 22 | Hà Doãn Quân | 4 |
| TC-411 | C4 | Cao | 37 | Hà Doãn Quân | 3 |
| TC-412 | C4 | Cao | 37 | Hà Doãn Quân | 3 |
| TC-413 | C4 | Cao | 37 | Hà Doãn Quân | 3 |
| TC-414 | C4 | Cao | 37 | Hà Doãn Quân | 3 |
| TC-415 | C4 | Cao | 13 | Hà Doãn Quân | 6 |
| TC-416 | C4 | Cao | 13 | Hà Doãn Quân | 3 |
| TC-417 | C4 | Cao | 13 | Hà Doãn Quân | 3 |
| TC-418 | C4 | Cao | 13 | Hà Doãn Quân | 3 |
| TC-419 | C4 | Cao | 29 | Hà Doãn Quân | 4 |
| TC-420 | C4 | Cao | 29 | Hà Doãn Quân | 3 |
| TC-501 | C5 | Trung bình | 14 | Đặng Hải Đăng | 4 |
| TC-502 | C5 | Trung bình | 14 | Đặng Hải Đăng | 4 |
| TC-503 | C5 | Trung bình | 14 | Đặng Hải Đăng | 5 |
| TC-504 | C5 | Cao | 30 | Đặng Hải Đăng | 4 |
| TC-505 | C5 | Cao | 30 | Đặng Hải Đăng | 4 |
| TC-506 | C5 | Cao | 23 | Đặng Hải Đăng | 6 |
| TC-507 | C5 | Cao | 14 | Đặng Hải Đăng | 5 |
| TC-508 | C5 | Trung bình | 30 | Đặng Hải Đăng | 5 |
| TC-509 | C5 | Trung bình | 38 | Đặng Hải Đăng | 5 |
| TC-510 | C5 | Trung bình | 14 | Đặng Hải Đăng | 5 |
| TC-511 | C5 | Trung bình | 14 | Đặng Hải Đăng | 5 |
| TC-512 | C5 | Cao | 23 | Đặng Hải Đăng | 7 |
| TC-513 | C5 | Cao | 23 | Đặng Hải Đăng | 6 |
| TC-514 | C5 | Cao | 23 | Đặng Hải Đăng | 5 |
| TC-515 | C5 | Cao | 38 | Đặng Hải Đăng | 5 |
| TC-516 | C5 | Cao | 38 | Đặng Hải Đăng | 5 |
| TC-517 | C5 | Cao | 30 | Đặng Hải Đăng | 6 |
| TC-518 | C5 | Cao | 31 | Trương Nguyễn Chí Nguyên | 6 |
| TC-519 | C5 | Trung bình | 14 | Đặng Hải Đăng | 5 |
| TC-520 | C5 | Cao | 7 | Đặng Hải Đăng | 7 |
| TC-521 | C5 | Cao | 14 | Đặng Hải Đăng | 5 |
| TC-522 | C5 | Cao | 23 | Đặng Hải Đăng | 5 |
| TC-523 | C5 | Cao | 14 | Đặng Hải Đăng | 4 |
| TC-524 | C5 | Cao | 23 | Đặng Hải Đăng | 6 |
| TC-525 | C5 | Cao | 23 | Đặng Hải Đăng | 6 |
| TC-526 | C5 | Cao | 38 | Đặng Hải Đăng | 5 |
| TC-527 | C5 | Cao | 30 | Đặng Hải Đăng | 6 |
| TC-528 | C5 | Cao | 30 | Đặng Hải Đăng | 5 |
| TC-529 | C5 | Trung bình | 15 | Trương Nguyễn Chí Nguyên | 4 |
| TC-530 | C5 | Trung bình | 24 | Hà Doãn Quân | 5 |
| TC-531 | C5 | Trung bình | 15 | Trương Nguyễn Chí Nguyên | 4 |
| TC-601 | C6 | Cao | 8 | Nguyễn Phan Anh | 6 |
| TC-602 | C6 | Cao | 39 | Nguyễn Phan Anh | 5 |
| TC-603 | C6 | Cao | 39 | Nguyễn Phan Anh | 5 |
| TC-604 | C6 | Cao | 16 | Nguyễn Phan Anh | 5 |
| TC-605 | C6 | Trung bình | 16 | Nguyễn Phan Anh | 3 |
| TC-606 | C6 | Cao | 16 | Nguyễn Phan Anh | 4 |
| TC-607 | C6 | Cao | 16 | Nguyễn Phan Anh | 6 |
| TC-608 | C6 | Cao | 25 | Nguyễn Phan Anh | 5 |
| TC-609 | C6 | Cao | 25 | Nguyễn Phan Anh | 5 |
| TC-610 | C6 | Cao | 25 | Nguyễn Phan Anh | 5 |
| TC-611 | C6 | Cao | 25 | Nguyễn Phan Anh | 5 |
| TC-612 | C6 | Cao | 25 | Nguyễn Phan Anh | 5 |
| TC-613 | C6 | Cao | 25 | Nguyễn Phan Anh | 4 |
| TC-614 | C6 | Cao | 25 | Nguyễn Phan Anh | 4 |
| TC-615 | C6 | Cao | 25 | Nguyễn Phan Anh | 4 |
| TC-701 | C7 | Cao | 9 | Nguyễn Phan Anh | 6 |
| TC-702 | C7 | Cao | 17 | Nguyễn Phan Anh | 4 |
| TC-703 | C7 | Cao | 40 | Nguyễn Phan Anh | 4 |
| TC-704 | C7 | Cao | 40 | Nguyễn Phan Anh | 4 |
| TC-705 | C7 | Cao | 40 | Nguyễn Phan Anh | 4 |
| TC-706 | C7 | Cao | 17 | Nguyễn Phan Anh | 3 |
| TC-707 | C7 | Cao | 40 | Nguyễn Phan Anh | 3 |
| TC-708 | C7 | Cao | 32 | Nguyễn Phan Anh | 5 |
| TC-709 | C7 | Cao | 26 | Nguyễn Phan Anh | 5 |
| TC-710 | C7 | Cao | 40 | Nguyễn Phan Anh | 4 |
| TC-711 | C7 | Trung bình | 26 | Nguyễn Phan Anh | 5 |
| TC-712 | C7 | Cao | 32 | Nguyễn Phan Anh | 5 |
| TC-713 | C7 | Cao | 26 | Nguyễn Phan Anh | 6 |
| TC-714 | C7 | Cao | 26 | Nguyễn Phan Anh | 5 |
| TC-715 | C7 | Cao | 32 | Nguyễn Phan Anh | 4 |

## 2. Work item [TC-000] → `OMNI-613`

- **Work type:** Ca kiểm thử. Không có Parent (ca chung, không thuộc Epic cụm nào). Không gắn nhãn cụm.
- **Summary:** `[TC-000] Khởi động backend, WebClient, WebAdmin và đăng nhập được customer, dang`
- **Loại ca:** Luồng chính. **Ưu tiên kiểm thử:** Cao. **Tự động hoá được:** Không.
- **Assignee:** Trường Lê Quang.
- **Liên kết (relates to):** DOC-04.

**Description**

**Mục đích.** Ca khói chạy đầu mỗi buổi, trên máy của từng người. Không đạt thì dừng cả lượt (DOC-03 mục 10, 11).

**Tiền điều kiện.** Đã cài Node.js và đã dựng Supabase riêng theo G0.3. Tệp `.env` của backend trỏ tới dự án Supabase của chính người chạy.

**Dữ liệu.** `customer@gmail.com` / `123456`, `dang@gmail.com` / `123456` (seed).

**Bước.**
1. Cửa sổ PowerShell 1, backend cổng 3000: `Set-Location OmniMart_BTL-main\MobileApp\backend`, rồi `npm run dev`.
2. Cửa sổ 2, WebAdmin cổng 5173: `Set-Location OmniMart_BTL-main\WebAdmin`, rồi `npm run dev -- --port 5173 --strictPort`.
3. Cửa sổ 3, WebClient cổng 5174: `Set-Location OmniMart_BTL-main\WebClient`, rồi `npm run dev -- --port 5174 --strictPort`.
4. Cửa sổ 4, chạy:

```powershell
Invoke-RestMethod http://localhost:3000/home | Out-Null; "Backend OK"
$body = @{ email = "customer@gmail.com"; password = "123456" } | ConvertTo-Json
$r = Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType "application/json" -Body $body
"Dang nhap API OK, vai tro: " + $r.user.role
Start-Process http://localhost:5174
Start-Process http://localhost:5173
```

5. Ở `http://localhost:5174/login`, đăng nhập `customer@gmail.com` / `123456`.
6. Ở `http://localhost:5173/login`, đăng nhập `dang@gmail.com` / `123456`.

Lần đầu chạy thì thêm `npm install` trước `npm run dev` ở mỗi cửa sổ.

**Kết quả mong đợi.**
- Bước 4 in "Backend OK" và "Dang nhap API OK, vai tro: customer", trình duyệt mở hai trang.
- Bước 5 vào được trang chủ WebClient.
- Bước 6 vào được trang quản trị WebAdmin.
- Cổng không đổi (cờ `--strictPort`).

**Nếu không đạt.** Xem D8 của sổ tay. Ghi lỗi và nguyên nhân vào DOC-00, không chạy ca nào khác.

**Hậu điều kiện.** Giữ ba tiến trình chạy suốt buổi. Không cần dọn.

## 3. Tự kiểm

| # | Tiêu chí | Kết quả |
|---|---|---|
| 1 | Bước 1 là TC-000 với câu "Không đạt thì dừng cả lượt" | Đạt |
| 2 | Bước 2 reset dữ liệu bằng `seed_qa.sql` trên CSDL của người chạy | Đạt |
| 3 | Thứ tự smoke, chi tiết theo cụm (ca làm đổi dữ liệu để cuối), phân quyền, gọi API | Đạt, Bước 3–9 smoke, 10–26 chi tiết, 27–32 phân quyền, 33–40 API |
| 4 | Mỗi cụm có ít nhất một ca smoke ưu tiên Cao, luồng chính | Đạt, 7 ca: TC-101, TC-201, TC-301, TC-403, TC-520, TC-601, TC-701 |
| 5 | Đủ 163 TC trong bảng thủ tục và danh sách gán, mỗi TC đúng một người chạy | Đạt, đã đếm bằng script |
| 6 | Không ai vượt 40% số ca | Đạt, cao nhất 23,9% |
| 7 | Người viết mã không chạy phần mình viết (RR-03) | Đạt cho US-303, US-304, US-506. Xem câu hỏi 2 về các mã khác |
| 8 | Ước lượng theo công thức 1 phút/bước + 2 phút | Đạt; số bước đếm từ B6 |
| 9 | Có tổng thời gian theo người | Đạt, mục 4 |

## 4. Nguồn đã đọc

- `testing-deliverables-workflow-v2.md` (B9, B10, G0.4, D3, D5)
- `HoSo_N07/cau_hinh_nhom.md` (mục 1, 3, 5)
- `HoSo_N07/nhap/CHUNG/B3_ke_hoach.md` (DOC-03 mục 7–13, RR-02, RR-03)
- Bản nháp B6 và B8 của C1 đến C7
- Jira OMNI: 163 Ca kiểm thử, 22 Bộ dữ liệu cùng liên kết

## 5. Câu hỏi cần chốt

1. **Đổi người chạy C2 và 15 ca C3** (mục 6 của DOC-04). Quân và Nguyên có đồng ý đổi chéo như vậy không? Nếu giữ C2 cho Quân thì Nguyên chỉ còn 58 phút, còn Quân lên 217 phút.
2. **RR-03 chỉ nêu US-303, US-304, US-506.** Báo cáo CNPM còn ghi Nguyên viết `orders.js`, `vouchers.js`, `auth.js`, `reviews.js`. Bảng này không giao Nguyên ca nào của C1, C4, C5 (trừ phần Tổng quan) và C7. Báo cáo cũng ghi "Hải Đăngg" viết `admin.js`, `shipper.js`; nếu đó là Đăng thì phần lớn C5 nên chạy chéo. Cần nhóm xác nhận.
3. **Số bước** đếm theo danh sách đánh số ở B6. Ca gọi API ghi các lệnh trong một khối, nên có thể bị đếm thiếu. Ước lượng thực tế có thể cao hơn khoảng 10–15%.

## 6. Đã đẩy lên Jira

Ngày 19/12/2026, J-PUSH đã làm:

| Mã | Khoá | Hành động |
|---|---|---|
| TC-000 | OMNI-613 | Tạo Ca kiểm thử; Loại ca Luồng chính, Ưu tiên Cao, Tự động hoá được Không; không Parent |
| DOC-04 | OMNI-614 | Tạo Tài liệu; Loại tài liệu Thủ tục; Description gồm mục 1–7 ở trên |
| DOC-04 ↔ DOC-03 | link 11652 | relates to (OMNI-614 ↔ OMNI-250) |
| DOC-04 ↔ TC-000 | link 11653 | relates to (OMNI-614 ↔ OMNI-613) |

- Kiểm trên Jira: hai work item đúng Work type, trường và Assignee Trường Lê Quang; DOC-04 có hai liên kết. Tìm theo nội dung xác nhận Description của DOC-04 có đủ đến dòng TC-715 và mục "Phân công khác mặc định".
- Trước khi đẩy đã sửa một số liệu ở mục 6 của DOC-04: nếu giữ C2 cho Quân thì Quân có 54 ca (217 phút), bản nháp đầu ghi nhầm 56 ca.
- Từng thao tác ghi ở `HoSo_N07/jira/nhat_ky.md`, ánh xạ ở `HoSo_N07/jira/id_map.json`.

## Lịch sử sửa

- 19/12/2026: Tạo bản nháp DOC-04 (40 bước, 163 TC, 5 người chạy, tổng 751 phút) và TC-000. Bỏ qua rà soát theo yêu cầu, trạng thái DAT.
- 19/12/2026 23:40 – Lê Quang Trường: J-PUSH B9, tạo TC-000 (OMNI-613), DOC-04 (OMNI-614), 2 liên kết. Chuyển DA_DAY_JIRA.
