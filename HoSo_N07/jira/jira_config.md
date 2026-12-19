# Cấu hình Jira – Nhóm 07

## A. Truy cập
- Site: CHƯA CHỐT (dạng https://<tên>.atlassian.net)
- Space: OmniMart Kiểm thử N07 · khoá: OMT · team-managed · Kanban
- Chủ space (quản trị): Đặng Hải Đăng · Administrator thêm: Lê Quang Trường (Test Lead)
- Thành viên ↔ tên hiển thị Jira: CHƯA CHỐT (bảng: Họ tên | Tên hiển thị Jira | Vai: Test Lead/Tester)
- Đưa MSSV, email, điện thoại lên Jira: Không
- Kênh ghi: connector Atlassian (mục G0.7 cách 1)
- Mức xác nhận trước khi ghi: mỗi lần chạy J-PUSH

## B. Work type và trường (tên đúng như trên Jira)
- Dùng nguyên tên ở bảng D3 của sổ tay: Có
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
- Yêu cầu nộp của giảng viên: CHƯA CHỐT (hỏi GV: chỉ link Jira, hay cần xuất tệp)
- Dùng ứng dụng quản lý kiểm thử Marketplace: Không
