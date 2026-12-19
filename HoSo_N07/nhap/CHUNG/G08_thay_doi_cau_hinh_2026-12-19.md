---
buoc: G0.8
cum: CHUNG
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# G0.8 – Thay đổi cấu hình giữa kỳ: Bổ sung sử dụng song song AIO Tests (19/12/2026)

> Ủy quyền thực hiện: Trưởng nhóm **Đặng Hải Đăng** đã đồng ý ủy quyền cho **Trương Nguyễn Chí Nguyên** thực hiện bước G0.8 này.

---

## 1. Bảng thay đổi (`git diff HEAD -- HoSo_N07/cau_hinh_nhom.md HoSo_N07/jira/jira_config.md`)

| Tệp | Mục | Trước | Sau | Lý do |
|---|---|---|---|---|
| `HoSo_N07/jira/jira_config.md` | Mục C – Ứng dụng quản lý kiểm thử Marketplace | `Dùng ứng dụng quản lý kiểm thử Marketplace: Không` | `Dùng ứng dụng quản lý kiểm thử Marketplace: Có – AIO Tests (dùng song song với work type Ca kiểm thử & Lần chạy trên Jira; đồng bộ Test Case từ snapshot Jira sang AIO Tests bằng Import CSV/Excel thủ công, cập nhật kết quả lượt L1 vào Cycle L1 trên AIO Tests; giữ nguyên mô hình D3 và script B13–B14)` | Ban đầu nhóm nhầm không bật AIO Tests; bổ sung dùng song song để hiển thị đầy đủ Test Case / Test Cycle / Report trên giao diện AIO Tests mà vẫn bảo toàn toàn bộ dữ liệu B1–B8 và các script B13–B14 trên Jira chuẩn. |

---

## 2. Đối chiếu với sổ tay (`testing-deliverables-workflow-v2.md`) – "Sổ tay cần sửa"

| Vị trí trong sổ tay | Hiện tại trong sổ tay | Chỗ lệch sau G0.8 | Đề xuất (không tự sửa sổ tay) |
|---|---|---|---|
| G0.6 Bước 5 (khối mẫu `jira_config.md`) | `- Dùng ứng dụng quản lý kiểm thử Marketplace: Không` | Khác với `jira_config.md` thực tế đã bật song song AIO Tests | Ghi chú tùy chọn `Có – AIO Tests (song song)` nếu muốn đồng bộ mẫu |
| D4 – `K-05` | `Jira Free không có ma trận truy vết/quản lý kiểm thử → Script truy_vet.py (B14)` | Vẫn giữ `truy_vet.py` làm nguồn chính, nay có thêm AIO Tests song song | Có thể bổ sung ghi chú "kết hợp AIO Tests song song" (không bắt buộc vì script B14 vẫn giữ nguyên) |

*(Bảng A2 phân công và mẫu G0.5 `cau_hinh_nhom.md` không thay đổi).*

---

## 3. Ảnh hưởng trên Jira (các thao tác cho Prompt J-PUSH)

| Hành động | Mã nghiệp vụ | Khoá Jira | Nội dung cập nhật |
|---|---|---|---|
| Sửa | `DOC-00` | `OMNI-68` | Thêm dòng quyết định **`Q13`** (`19/12/2026`): Bổ sung sử dụng song song ứng dụng **AIO Tests** (Import CSV/Excel từ `Ca kiểm thử` Jira và cập nhật kết quả lượt L1 vào Cycle `L1` trên AIO Tests); giữ nguyên mô hình work type D3 (`Ca kiểm thử`, `Lần chạy`) và các script B13–B14. |
| Sửa | `DOC-01` | `OMNI-67` | Cập nhật mục **5. Công cụ**: đổi ghi chú từ *"không dùng ứng dụng quản lý kiểm thử bên thứ ba trên Marketplace"* thành *"kết hợp song song ứng dụng AIO Tests (Import CSV/Excel từ Ca kiểm thử Jira) để hiển thị giao diện Test Case / Test Cycle / Report"*. |

*(Không thay đổi Assignee của 7 Epic `OMNI-60`–`OMNI-66`; không xoá hay sửa bất kỳ work type/trường nào của mô hình D3).*

---

## 4. Việc làm tay trên giao diện Jira / AIO Tests (AI không làm được – D4 K-03)

- **Về work type & trường Jira (D3):** Không thiếu work type/trường/giá trị Dropdown nào (giữ nguyên 100% mô hình D3, không cần chạy lại J-PRE).
- **Việc làm tay trên giao diện AIO Tests (chủ space Đặng Hải Đăng hoặc Trương Nguyễn Chí Nguyên thực hiện):**
  1. Mở dự án `OMNI` trên Jira → menu bên trái chọn **AIO Tests** → tab **Cases**.
  2. Bấm **Import Cases** (biểu tượng mũi tên nhập / nút `... → Import`) → chọn **CSV / Excel**.
  3. Tải lên tệp `HoSo_N07/jira/aio_tests_cases.csv` (xuất từ script `HoSo_N07/jira/tools/export_aio_csv.py`).
  4. Map các cột khớp tên (`Title`, `Description`, `Pre-condition`, `Folder`, `Priority`, `Status`, `Type`, `Automation Status`, `Tags`, `Requirements`, `Step`, `Data`, `Expected Result`) → chọn **Import**.
  5. Đến bước **B10 (Thực thi lượt L1)**: vào **AIO Tests → Cycles → Create Cycle** tên `L1 - Thực thi toàn hệ thống OmniMart`, thêm các Case vào Cycle và cập nhật trạng thái `Passed / Failed / Blocked` song song với sub-task `Lần chạy` trên Jira.

---

## 5. Ảnh hưởng tới bản nháp trong `HoSo_N07/nhap/`

| Tệp bản nháp | Ảnh hưởng | Đề xuất xử lý |
|---|---|---|
| `HoSo_N07/nhap/CHUNG/B1_thong_tin.md` | Có chứa nội dung cũ của `DOC-00` và `DOC-01` (`DA_DAY_JIRA`) | Giữ nguyên bản nháp gốc làm lịch sử; thay đổi trên Jira được thực hiện trực tiếp qua bản G0.8 này. |
| `HoSo_N07/nhap/CHUNG/B3_ke_hoach.md` | Mục 9 (Công cụ) nêu công cụ kiểm thử (`DOC-03`, `OMNI-250`) | Không bắt buộc sửa ngay; Đặng Hải Đăng có thể ghi chú bổ sung AIO Tests song song nếu cập nhật `DOC-03` v1.1. |
| Toàn bộ bản nháp `C1`–`C7` (B2a–B8) | Không bị ảnh hưởng | Giữ nguyên, không phải sửa. |

---

## 6. Tin nhắn thông báo cho nhóm (copy gửi vào nhóm chat)

> **[Thông báo G0.8 – Cập nhật cấu hình Jira]**
> Nhóm đã bổ sung dùng **song song AIO Tests** (được Đăng ủy quyền, chốt 19/12/2026) để hiển thị giao diện Test Case / Test Cycle / Report trên Jira mà **không làm ảnh hưởng** đến dữ liệu B1–B8 hay script B13–B14.
> - **Ai bị ảnh hưởng:** Cả 5 thành viên (chỉ ảnh hưởng từ B10 trở đi: ngoài tạo sub-task `Lần chạy` trên Jira, cập nhật thêm kết quả vào Cycle `L1` trên AIO Tests).
> - **Test Case hiện có:** Đã có script `HoSo_N07/jira/tools/export_aio_csv.py` xuất sẵn tệp `HoSo_N07/jira/aio_tests_cases.csv` để Import 1 lần vào AIO Tests.
> - **Việc mọi người cần làm:** Chạy `git pull --rebase` và tiếp tục quy trình bình thường (chạy `Prompt 00` nếu cần kiểm tra tiến độ).

---

## Tự kiểm & câu hỏi cần chốt

| # | Tiêu chí kiểm tra G0.8 | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đã sửa `jira_config.md` trước khi chạy Prompt CFG và lấy đúng `git diff` | Đạt | Mục 1 |
| 2 | Đủ 6 mục theo Prompt CFG (bảng đổi, đối chiếu sổ tay, ảnh hưởng Jira, việc làm tay, bản nháp, tin nhắn ≤ 10 dòng) | Đạt | Mục 1–6 |
| 3 | Không tự sửa sổ tay và không sửa các bản nháp khác | Đạt | Chỉ ghi đề xuất ở mục 2 & 5 |

### Câu hỏi cần chốt
- Không có (cả 4 điểm đã được chốt rõ trước khi chạy G0.8).
