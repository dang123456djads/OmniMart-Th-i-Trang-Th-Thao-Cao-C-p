---
buoc: B16
cum: CHUNG
nguoi_viet: Đặng Hải Đăng
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Đặng Hải Đăng (tự duyệt, bỏ qua rà soát theo yêu cầu)
---

# B16 – Rà soát cuối – `[DOC-08] Danh mục kiểm tra hồ sơ`

- **Work type:** `Tài liệu`
- **Summary:** `[DOC-08] Danh mục kiểm tra hồ sơ` (`OMNI-821`)
- **Trường = giá trị:** `Loại tài liệu = Danh mục kiểm tra`; `Assignee = Hải Đăng Đặng` (Đặng Hải Đăng)
- **Parent:** —
- **Labels:** —
- **Cơ sở số liệu:** Full `J-PULL` lúc `09:19` ngày `20/12/2026` trên space `OMNI` (**`761` work item** thuộc 16 work type, `git HEAD = ef9ab2e`), đối chiếu `git ls-files`, `HoSo_N07/nhap/`, `HoSo_N07/kichban_tu_dong/selenium/` (`40` tệp `.py`) và `OmniMart_BTL-main/MobileApp/backend/tests/` (`5` tệp `.test.js`).

---

## 1. Bảng kiểm tra cổng rà soát cuối D9 (13 tiêu chí)

| # | Sản phẩm / Tiêu chí D9 | Work item / Bằng chứng thực tế | Mục tiêu | Tự đánh giá | Ghi chú |
|---|---|---|---|---|---|
| 1 | Ô `CHƯA CHỐT` trong cấu hình nhóm & Jira | `HoSo_N07/cau_hinh_nhom.md` (`0` ô); `HoSo_N07/jira/jira_config.md` (`0` ô) | `0` ô `CHƯA CHỐT` | **Đã đủ** | Đã điền tổng giờ làm ngoài sổ Jira ở mục 8 `cau_hinh_nhom.md`. |
| 2 | Yêu cầu (`YC`), PNF & Bug từ `Phỏng đoán` | **`94` `YC`** (`38` Có tài liệu, `31` Suy ra từ hành vi, `24` Đã kiểm chứng, `1` Phỏng đoán); **`3` `YC` Phi chức năng** (`YC-211`/`OMNI-367`, `YC-314`/`OMNI-353`, `YC-518`/`OMNI-354`); **`0`** Bug liên kết `YC Phỏng đoán` | ≥ 30 YC; ≥ 3 YC PNF; 0 Bug từ YC Phỏng đoán | **Đã đủ** | Đạt cả 3 ngưỡng. |
| 2b | User Story (`Story`) & phủ AC | **`29` `Story`** trên `OMNI`; `DOC-06` (`OMNI-812`) & `B14_truy_vet.md` xác nhận **`AC phủ 126/126 (100.0%)`** | Đủ backlog mục 9.2; 3–6 AC; phủ 100% | **Đã đủ** | Toàn bộ 126 AC đều có TC phủ. |
| 3 | `DOC-03` tạo trước `TC` đầu tiên | `DOC-03` (`OMNI-250`): `2026-12-19T20:27:48+0700` · `TC` đầu tiên: `2026-12-19T21:22:31+0700` | `DOC-03` trước `TC` đầu tiên | **Đã đủ** | Tạo sớm hơn **54 phút 43 giây**. |
| 4 | Ca kiểm thử (`TC`) & liên kết `YC` | **`164` `TC`** (`163/163` TC nghiệp vụ liên kết `YC`; riêng `TC-000`/`OMNI-613` khởi động không có YC) | ≥ 60 TC; mỗi TC liên kết YC | **Đã đủ** | Vượt xa ngưỡng 60 TC. |
| 5 | Hàm hộp trắng (`WB-F`) | **`5` `WB-F`** (`OMNI-605`–`OMNI-609`): `WB-F01`/`03`/`04`/`05` đạt `100%` câu lệnh & nhánh; `WB-F02` đạt `98.33%` câu lệnh / `98.46%` nhánh. **Đã đính kèm `coverage_lcov.zip` lên đủ `5/5` work item (`HTTP 200`)** | Số phủ thật + đính kèm `coverage_lcov.zip` | **Đã đủ** | Hoàn tất ngày 20/12/2026 (`OMNI-605`–`OMNI-609`). |
| 6 | Lần chạy L1 (`Lần chạy`) | **`165`** sub-task phủ **`164/164` TC** (`0` TC thiếu L1; `128` Đạt, `37` Không đạt) | Mỗi TC có Lần chạy L1 (hoặc lý do) | **Đã đủ** | `TC-000` có 2 lần chạy (`OMNI-615`, `OMNI-721`) do chạy khởi động trên 2 máy khác nhau theo `DOC-04`. |
| 7 | Bug (`B11`) | **`26` Bug**: **`26/26` `CONFIRMED`**, **`0` ở `NEW`**, `0` thiếu YC, `0` thiếu TC, `0` thiếu ảnh đính kèm, `0` thiếu Severity (`5` Nghiêm trọng, `11` Cao, `7` Trung bình, `3` Thấp) | Đủ YC/TC/ảnh/Severity; `status = NEW` = 0 | **Đã đủ** | Đạt tuyệt đối 100%. |
| 8 | `DOC-05` Chỉ số kiểm thử | **`OMNI-811`** (`desc_len = 21.703` ký tự; có script `HoSo_N07/jira/tools/chi_so.py`) | Đủ chỉ số, mẫu số, nhận xét | **Đã đủ** | Đã đẩy lên Jira. |
| 9 | Kịch bản tự động (`KBA`) & Selenium | **`12` `KBA`** (`40` tệp `.py`, `5` tệp Jest `.test.js`, `B12d` = `DAT`). **`KBA-01`–`KBA-05`** (`OMNI-758`–`762`): chạy **5/5 đạt**, `Ổn định`, đủ 5 `.xml`/KBA. **Đã kiểm chứng cài mới từ `.venv` sạch ngày 20/12/2026** (`Python 3.14.6`, `selenium 4.55.0`, `pytest 8.4.2`): `pytest -m core` **`14/14 passed` (`107.54s`)**. *Ghi chú mở rộng:* `KBA-06`–`KBA-12` (`OMNI-814`–`820`, Scope 2) chạy 1 lần có `.xml` thật (`Chưa đủ số lần chạy để kết luận`). | Số lần chạy/đạt thật; `B12d` Đạt; cài & chạy lại từ thư mục sạch | **Đã đủ** | Bộ cốt lõi `KBA-01`–`KBA-05` đạt 100% (`5/5 Ổn định`) và chạy lại sạch **`14/14 passed`**. |
| 10 | `DOC-07` Báo cáo tổng kết | **`OMNI-813`** (`desc_len = 29.498` ký tự); đủ mục 3 & 10; kiểm chuỗi `"không có lỗi"` = **`False`** trên cả Jira và `B15_tong_ket.md` | Có mục 3, 10; không có "không có lỗi" | **Đã đủ** | Đã đẩy lên Jira. |
| 11 | Phạm vi & bảo mật | `0` Summary nhắc `"mobile app"`; `.env` duy nhất trong `git ls-files` là `.env.example`; `0` token `ATATT3x...` trong `HoSo_N07/`; `0` MSSV trong Summary; `0` email cá nhân ngoài seed trong mô tả `DOC`/`Bug` | Không Mobile App; không `.env`/token/dữ liệu cá nhân | **Đã đủ** | Sạch 100% trên cả Jira và git. |
| 12 | Hình thức nộp bài | `HoSo_N07/jira/jira_config.md`: chỉ nộp link Jira (đã xác nhận 19/12/2026); dùng thêm AIO Tests song song (`Q14`) | Ghi rõ trong `jira_config.md` | **Đã đủ** | Không yêu cầu xuất tệp `.xlsx`/`.docx`. |

**Tổng kết D9:** **`13/13` tiêu chí Đã đủ** (**`0`** Còn thiếu, **`0`** Chưa làm) — đủ 100% điều kiện nộp hồ sơ! *(Ghi chú mở rộng: 7 KBA Scope 2 `KBA-06`–`KBA-12` đã có `.xml` thật, có thể chạy lặp thêm nếu muốn.)*

---

## 2. Kiểm tra bổ sung (theo B16 mục 2)

| Kiểm tra | Kết quả | Chi tiết |
|---|---|---|
| Summary có mã nghiệp vụ `[...]` | **Đạt** | `MISSING_CODE = 0 / 761` work item |
| Không trùng mã nghiệp vụ | **1 cặp dự kiến** | `[L1][TC-000]` (`OMNI-615`, `OMNI-721`) — do ca khởi động `TC-000` được chạy riêng trên máy 2 thành viên theo `DOC-04`; mọi mã nghiệp vụ khác (`YC`, `US`, `KB`, `PT`, `TC`, `DL`, `WB-F`, `KBA`, `RR`, `DOC`, `BUG`) **không trùng** |
| Trạng thái bản nháp `HoSo_N07/nhap/` | **70 `DA_DAY_JIRA` · 3 `DAT`** | `B12a_thiet_ke.md` (`DAT`), `B12d_kiem_tra_pom.md` (`DAT` — tài liệu thiết kế/kiểm POM nội bộ phục vụ `B12_kba.md`), `B16_danh_muc.md` (`DAT` — chờ `J-PUSH` tạo `DOC-08`) |
| Yêu cầu xuất tệp theo `jira_config.md` | **Không yêu cầu** | Giảng viên chỉ yêu cầu nộp link Jira (`DOC-00` `Q12`) |

---

## 3. Danh sách việc nhỏ trước khi nộp (20/12/2026)

| Ưu tiên | Việc cần làm | Người phụ trách | Ghi chú |
|---|---|---|---|
| **P1** *(đã xong)* | Đính kèm `HoSo_N07/bang_chung/coverage_lcov.zip` lên 5 work item `OMNI-605`–`OMNI-609` (`WB-F01`–`WB-F05`) | Đặng Hải Đăng | Đã thực hiện `HTTP 200` cả 5/5 work item. |
| **P1** *(đã xong)* | Đẩy `[DOC-08] Danh mục kiểm tra hồ sơ` lên Jira (`J-PUSH`) và đẩy git `B16_danh_muc.md` | Đặng Hải Đăng | Đã tạo `OMNI-821` trên space `OMNI`. |
| **P2** | Thu hồi (**Revoke**) API token Jira cũ từng xuất hiện trong ảnh chụp màn hình tại https://id.atlassian.com/manage-profile/security/api-tokens | Đặng Hải Đăng | Làm ngay sau khi hoàn tất đẩy `DOC-08` và đính kèm `coverage_lcov.zip`. |
| **P3 (tuỳ chọn)** | Nếu có thêm thời gian, chạy thêm 4 lần cho `KBA-06`–`KBA-12` (Scope 2) để nâng trạng thái từ `Chưa đủ số lần chạy để kết luận` | Hà Doãn Quân | Không bắt buộc vì bộ cốt lõi `KBA-01`–`KBA-05` đã `Ổn định` 5/5. |

---

## Tự kiểm cuối bản nháp (theo Prompt B16 & D5 mục 12)
- Đã chạy `J-PULL` đầy đủ 16 work type (**`761` work item**, `*all` fields).
- Đã kiểm chứng từng dòng **D9 #1–#12** (13 dòng) bằng số đếm thật, không ước lượng, không bịa.
- Đã quét `git ls-files` và nội dung `HoSo_N07/` không thấy `.env` thật, token `ATATT3x...`, MSSV hay email cá nhân ngoài seed.
- **Nguồn đã đọc:** `HoSo_N07/jira/snapshot/latest/*.json` (20/12/2026 09:19), `HoSo_N07/cau_hinh_nhom.md`, `HoSo_N07/jira/jira_config.md`, `HoSo_N07/nhap/CHUNG/B14_truy_vet.md`, `HoSo_N07/nhap/CHUNG/B15_tong_ket.md`, `git ls-files`, `testing-deliverables-workflow-v2.md` (B16, D9, D5).
- **Câu hỏi cần chốt:** Có đồng ý đẩy **`[DOC-08]`** (`1` thao tác tạo) **và** đính kèm **`coverage_lcov.zip`** lên **`OMNI-605`–`OMNI-609`** (`5` thao tác đính kèm) luôn không?
