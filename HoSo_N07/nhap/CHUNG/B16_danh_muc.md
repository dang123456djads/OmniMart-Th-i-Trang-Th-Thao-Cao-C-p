---
buoc: B16
cum: CHUNG
nguoi_viet: Đặng Hải Đăng
trang_thai: CHO_RA_SOAT
nguoi_ra_soat:
---

# B16 – Rà soát cuối – `[DOC-08] Danh mục kiểm tra hồ sơ`

> **Dữ liệu kiểm chứng thực tế lúc 00:22 ngày 20/12/2026** (chạy full `J-PULL` toàn bộ 16 work type trên space `OMNI` = **657 work item**; kiểm tra `git ls-files` và `HoSo_N07/nhap/`).
> - **Tài liệu:** `[DOC-08] Danh mục kiểm tra hồ sơ` (`Loại tài liệu = Danh mục kiểm tra`)
> - **Lưu ý:** Có thể chạy lại B16 và cập nhật `DOC-08` sau khi các thành viên hoàn tất **B10–B15** để chuyển toàn bộ các dòng `Còn thiếu`/`Chưa làm` thành `Đã đủ`.

---

## 1. Bảng kiểm tra theo cổng rà soát cuối D9

| # | Sản phẩm / Tiêu chí D9 | Work item / Bằng chứng thực tế | Mục tiêu | Tự đánh giá | Ghi chú / Hành động |
|---|---|---|---|---|---|
| 1 | `CHƯA CHỐT` trong cấu hình nhóm & Jira | `HoSo_N07/jira/jira_config.md` (`0` ô); `HoSo_N07/cau_hinh_nhom.md:55` (`1` ô: tổng giờ ngoài sổ Jira) | `0` ô `CHƯA CHỐT` | **Còn thiếu** | Điền dòng 55 `cau_hinh_nhom.md` ở bước **B13** (Nguyễn Phan Anh hỏi cả nhóm). |
| 2 | Yêu cầu (`YC`) & mức tin cậy | `94` `YC` (`38` Có tài liệu, `31` Suy ra từ hành vi, `19` Đã kiểm chứng, `6` Phỏng đoán); `0` Bug liên kết `YC Phỏng đoán` | ≥ 30 YC; ≥ 3 YC PNF; 0 Bug từ YC Phỏng đoán | **Đã đủ** | Vượt xa ngưỡng 30 YC; không Bug nào dựa trên `Phỏng đoán`. |
| 2b | User Story (`Story`) | `29` `Story` (`OMNI` `type = Story`), đủ AC | Đủ backlog mục 9.2; 3–6 AC; phủ 100% | **Còn thiếu** | Chờ **B14 (`DOC-06`)** xác nhận bảng phủ `AC → TC = 100%`. |
| 3 | `DOC-03` tạo trước `TC` đầu tiên | `DOC-03` (`OMNI-250`): `2026-12-19T20:27:48+0700` · `TC` đầu tiên: `2026-12-19T21:22:31+0700` | `DOC-03` trước `TC` đầu tiên | **Đã đủ** | `DOC-03` tạo sớm hơn **54 phút 43 giây**. |
| 4 | Ca kiểm thử (`TC`) & liên kết `YC` | `164` `TC` (`163` liên kết `YC` + `TC-000` khởi động `OMNI-613`) | ≥ 60 TC; mỗi TC liên kết YC | **Đã đủ** | Vượt xa ngưỡng 60 TC; 163/163 TC nghiệp vụ có liên kết `YC`. |
| 5 | Hàm hộp trắng (`WB-F`) | `5` `WB-F` (`OMNI-605`–`OMNI-609`), nhưng cả `5/5` đang có `0` tệp đính kèm trên Jira | Số phủ thật + đính kèm `coverage_lcov.zip` | **Còn thiếu** | Đã có `HoSo_N07/bang_chung/coverage_lcov.zip` trên repo; **Nguyễn Phan Anh** đính kèm lên `OMNI-605`–`OMNI-609`. |
| 6 | Lần chạy L1 (`Lần chạy`) | `98` sub-task (`98/164` TC duy nhất có L1: `83` Đạt, `15` Không đạt) | Mỗi TC có Lần chạy L1 (hoặc lý do) | **Còn thiếu** | Còn **66 TC** chưa có sub-task `Lần chạy` trên Jira (chờ các cụm còn lại đẩy B10). |
| 7 | Bug (`B11`) | `4` Bug cụm C5 (`OMNI-710`, `OMNI-714`, `OMNI-715`, `OMNI-716`): **4/4 `CONFIRMED`**, **`0` ở `NEW`**, 4/4 đủ `YC`+`TC`+ảnh đính kèm | Đủ YC/TC/ảnh/Severity; `status = NEW` = 0 | **Còn thiếu** *(của C5 đã đủ)* | 4 Bug C5 đã duyệt `CONFIRMED` + `Priority`; còn **9** `Lần chạy Không đạt` khác (`15 - 6 = 9`) chưa có Bug/lý do trên Jira. |
| 8 | `DOC-05` Chỉ số kiểm thử | Chưa có trên Jira (`B13`) | Có `DOC-05` đủ chỉ số, mẫu số, nhận xét | **Chưa làm** | **Nguyễn Phan Anh** thực hiện **B13** sau khi đủ B10–B12. |
| 9 | Kịch bản tự động (`KBA`) & Selenium | Mã Selenium đã có (`HoSo_N07/kichban_tu_dong/selenium/`), `B12a`/`B12d` = `DAT`, nhưng `0` `KBA` trên Jira và `0` tệp `.xml` trong `bao_cao/` | Chạy lặp đủ 5 lần; đẩy `KBA` lên Jira | **Còn thiếu** | **Hà Doãn Quân** chạy lặp `--junitxml`, chạy **B12c** và đẩy `KBA` lên Jira. |
| 10 | `DOC-07` Báo cáo tổng kết | Chưa có trên Jira (`B15`) | Có `DOC-07` đủ 13 mục, không viết "không có lỗi" | **Chưa làm** | **Lê Quang Trường** thực hiện **B15** sau B14. |
| 11 | Phạm vi & bảo mật | `0` Summary nhắc "Mobile App"; `.env` duy nhất trong `git ls-files` là `.env.example` | Không Mobile App, không `.env`/token/MSSV | **Đã đủ** | Lưu ý: thu hồi API token cũ từng lộ trong ảnh chụp màn hình. |
| 12 | Hình thức nộp bài | `HoSo_N07/jira/jira_config.md`: chỉ nộp link Jira (đã xác nhận 19/12/2026); đã bật thêm AIO Tests song song (Q14) | Ghi rõ trong `jira_config.md` | **Đã đủ** | Khớp cấu hình `DOC-00` (`Q12`, `Q14`). |

---

## 2. Kiểm tra bổ sung (theo B16 mục 2)

| Kiểm tra | Kết quả | Chi tiết |
|---|---|---|
| Summary có mã nghiệp vụ `[...]` | **Đạt** | `MISSING_CODE = 0 / 657` work item |
| Không trùng mã nghiệp vụ | **Đạt** | Mọi mã cụm duy nhất (`[L1]` chỉ là tiền tố chung của `[L1][TC-xxx]`) |
| Trạng thái bản nháp `HoSo_N07/nhap/` | **53 `DA_DAY_JIRA` · 2 `DAT` · 1 `CHO_RA_SOAT`** | Chưa `DA_DAY_JIRA`: `B12a_thiet_ke.md` (`DAT`), `B12d_kiem_tra_pom.md` (`DAT`), `B16_danh_muc.md` (`CHO_RA_SOAT`) |
| Yêu cầu xuất tệp theo `jira_config.md` | **Không yêu cầu** | Giảng viên chỉ yêu cầu nộp link Jira (`DOC-00` `Q12`) |

---

## 3. Danh sách việc phải làm trước khi nộp (20/12/2026)

| Ưu tiên | Việc cần làm | Người phụ trách |
|---|---|---|
| **P0** | Hoàn tất đẩy **66 `Lần chạy` L1 còn lại** (để đạt 164/164 TC) | Các thành viên còn thiếu (C2, C3, C4, C6, C7) |
| **P0** | Xử lý **9 `Lần chạy Không đạt` còn lại** (tạo Bug hoặc ghi lý do/NV; duyệt `NEW → CONFIRMED` + `Priority`) | Người chạy từng ca · **Lê Quang Trường** (duyệt) |
| **P1** | Đính kèm `HoSo_N07/bang_chung/coverage_lcov.zip` lên `OMNI-605`–`OMNI-609` (`WB-F01`–`WB-F05`) | **Nguyễn Phan Anh** |
| **P1** | Chạy lặp Selenium `--junitxml`, chạy **B12c** và đẩy `Kịch bản tự động` (`KBA`) lên Jira | **Hà Doãn Quân** |
| **P1** | Điền tổng giờ ngoài sổ Jira (`cau_hinh_nhom.md:55`), chạy **B13** (`DOC-05` + cập nhật `RR`) | **Nguyễn Phan Anh** |
| **P1** | Chạy **B14** (`DOC-06` ma trận truy vết YC/US/AC) | **Trương Nguyễn Chí Nguyên** |
| **P2** | Chạy **B15** (`DOC-07` báo cáo tổng kết kiểm thử) | **Lê Quang Trường** |
| **P2** | Cập nhật lại **B16** (`DOC-08`), đẩy `DOC-08` lên Jira & **Revoke** API token Jira cũ | **Đặng Hải Đăng** |

---

## Tự kiểm cuối bản nháp (theo Prompt B16 & D5 mục 12)
- Đã chạy `J-PULL` đầy đủ 16 work type (**657 work item**).
- Đã kiểm từng dòng **D9 #1–#12** bằng số đếm thật, có đường dẫn tệp và mã `OMNI-*`.
- Không tự sửa bản nháp người khác, không chứa `.env`/token/MSSV.
- **Nguồn đã đọc:** `HoSo_N07/jira/snapshot/latest/*.json` (20/12/2026 00:22), `HoSo_N07/cau_hinh_nhom.md`, `HoSo_N07/jira/jira_config.md`, `git ls-files`, `HoSo_N07/nhap/**`, `testing-deliverables-workflow-v2.md` (B16, D9, D5).
- **Câu hỏi cần chốt:** Không có; chờ các thành viên hoàn tất mục 3 trước khi chốt nộp.
