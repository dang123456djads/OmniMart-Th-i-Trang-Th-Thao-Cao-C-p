# Cấu hình Jira – Nhóm 07

## A. Truy cập
- Site: https://nhom6dacntt.atlassian.net
- Space: OmniMart · khoá: OMNI · team-managed · Scrum (board 37) · gói Free (mọi người trên site là admin)
- Chủ space (quản trị): Đặng Hải Đăng · Administrator thêm: không gán riêng (gói Free "Everyone's an admin": mọi người trên site đều quản trị được; Space settings → Access chỉ liệt kê Hải Đăng Đặng – Administrator, kiểm 19/12/2026)
- Thành viên ↔ tên hiển thị Jira:

| Họ tên | Tên hiển thị Jira | Vai |
|---|---|---|
| Đặng Hải Đăng | Hải Đăng Đặng (đã kiểm 19/12/2026) | Trưởng nhóm, chủ space |
| Lê Quang Trường | Trường Lê Quang (nhóm xác nhận 19/12/2026) | Test Lead |
| Trương Nguyễn Chí Nguyên | Chí Nguyên (nhóm xác nhận 19/12/2026) | Tester |
| Hà Doãn Quân | Hà Doãn Quân (nhóm xác nhận 19/12/2026) | Tester |
| Nguyễn Phan Anh | Phan Anh Nguyễn (nhóm xác nhận 19/12/2026) | Tester |

  Ghi chú: trang Access không liệt kê 4 thành viên này vì họ không có vai riêng; tên do nhóm xác nhận. Giảng viên Đinh Thị Thuý cũng là thành viên site – không giao việc.
- Đưa MSSV, email, điện thoại lên Jira: Không
- Kênh ghi: connector Atlassian (mục G0.7 cách 1)
- Mức xác nhận trước khi ghi: mỗi lần chạy J-PUSH

## B. Work type và trường (tên đúng như trên Jira)
- Dùng nguyên tên ở bảng D3 của sổ tay: Có (Subtask có sẵn đã đổi tên thành "Lần chạy")
- Severity: Nghiêm trọng, Cao, Trung bình, Thấp, Đề xuất cải tiến
- Workflow Bug: NEW, NEED MORE INFO, CONFIRMED, DUPLICATE, NOT A BUG, REJECTED · trạng thái cuối của lỗi hợp lệ: CONFIRMED
- Priority cho Bug: có dùng, Test Lead (Lê Quang Trường) đặt sau khi CONFIRMED
- Labels loại lỗi: functional, validation, ui, compatibility, crash, missing
- Labels cụm: c1, c2, c3, c4, c5, c6, c7
- Loại liên kết: relates to (mọi truy vết), blocks (Bug chặn TC), duplicates (Bug trùng)
- Fix versions: không dùng
- Định dạng Environment: commit <7 ký tự> · <Chrome xxx> · <Windows 11>

## C. Nội dung và nộp bài
- Ngôn ngữ: tiếng Việt có dấu; Summary bắt đầu bằng [mã nghiệp vụ]
- Đính kèm: người tạo work item đính kèm; video > 20 MB để link Google Drive trong Description
- Tài liệu dài: work item loại "Tài liệu"
- Bộ lọc JQL lưu: "Lỗi đang mở", "Lỗi Nghiêm trọng", "Lỗi không hợp lệ", "Ca Không đạt L1"
- Dashboard: Filter Results (Lỗi đang mở), Two Dimensional Filter Statistics (Severity × Status), Pie chart (Bug theo label cụm)
- Yêu cầu nộp của giảng viên: chỉ nộp link Jira (nhóm xác nhận 19/12/2026)
- Dùng ứng dụng quản lý kiểm thử Marketplace: Có – AIO Tests (dùng song song với work type Ca kiểm thử & Lần chạy trên Jira; đồng bộ Test Case từ snapshot Jira sang AIO Tests bằng Import CSV/Excel thủ công, cập nhật kết quả lượt L1 vào Cycle L1 trên AIO Tests; giữ nguyên mô hình D3 và script B13–B14)
