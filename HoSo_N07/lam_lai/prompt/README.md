# Kế hoạch làm lại hồ sơ kiểm thử thủ công, Nhóm 07

Đọc tệp này trước. Mỗi bước là một tệp prompt trong thư mục này, dán nguyên văn cho AI, không phải sửa chữ nào.

Bộ này thay cho `testing-deliverables-workflow-v2.md`. Sổ tay cũ còn hướng dẫn gọi API nên chỉ dùng mục G0.2 đến G0.4 để cài máy và chạy hệ thống.

## 1. Cô yêu cầu gì

- Làm lại từ đầu trên space Jira mới, theo manual test.
- Kiểm thử chức năng và luồng hệ thống trên màn hình, không kiểm thử API.
- Tên bug nói điều người dùng gặp, không nói nguyên nhân kỹ thuật.

Vì vậy **người phải tự chạy từng ca, tự chụp ảnh và tự ghi kết quả**. AI chỉ viết, sắp xếp và kiểm tra.

## 2. Đang có gì

Bản nháp đã viết xong, chưa chạy ca nào và chưa đưa gì lên Jira.

| Tệp | Nội dung |
|---|---|
| `01_prompt_manual_test.md` | Quy tắc viết, mẫu, dữ liệu mẫu |
| `02_yeu_cau.md` | 23 User Story, 53 yêu cầu, 6 câu hỏi cần chốt |
| `03_test_case_<Tên>.md` | 121 ca, chia theo người |
| `04_bug.md` | 23 bug dự kiến, phải chạy lại mới được dùng |
| `chay/` | Phiếu chạy, bug đã xác nhận, danh sách mã Jira của từng người |
| `anh/` | Ảnh chụp khi chạy |

## 3. Ai làm gì

| Người | Tên trong tệp | Cụm | Số ca | Bug cần thử lại | Rà soát bài của | Việc thêm |
|---|---|---|---|---|---|---|
| Đặng Hải Đăng | `Dang` | C5 | 22 | 17 đến 21 | Trường | M0, M6, M9 |
| Lê Quang Trường | `Truong` | C1 | 28 | 01 đến 08, 25 | Quân | M8, xác nhận bug |
| Hà Doãn Quân | `Quan` | C2, C4 | 28 | 09 và 12 | Nguyên | |
| Trương Nguyễn Chí Nguyên | `Nguyen` | C3 | 20 | 13 đến 16 | Phan Anh | |
| Nguyễn Phan Anh | `Phan_Anh` | C6, C7 | 23 | 22 đến 24 | Đăng | |

## 4. Lộ trình

| Bước | Tệp prompt | Ai | Bắt đầu khi | Xong khi |
|---|---|---|---|---|
| M0 | Không có, làm tay | Đăng, rồi mọi người | Ngay | `cau_hinh.md` đã chốt, máy ai cũng mở được hai trang web |
| M1 | `M1_doc_va_sua.md` | Mọi người | Sau M0 | Yêu cầu và test case của mình đọc hiểu, đúng tên nút |
| M2 | `R_ra_soat.md`, `S_sua_theo_gop_y.md` | Mọi người | Sau M1 | Test case có trạng thái DAT |
| M3 | `M3_tao_phieu_chay.md` | Mọi người | Sau M2 | Chạy tay xong, phiếu đã điền, có ảnh |
| M4 | `M4_kiem_phieu.md` | Mọi người | Sau M3 | Phiếu DAT |
| M5 | `M5_viet_bug.md` | Mọi người | Sau M4 | Bug DAT |
| M6 | `M6_dung_space_moi.md` | Đăng | Sau M0, làm song song M1 đến M5 | Space mới có đủ loại mục và 7 Epic |
| M7 | `M7_day_len_jira.md` | Mọi người, tài khoản của mình | Sau M5 và M6 | Phần của mình có đủ trên Jira |
| M8 | `M8_tong_ket.md` | Trường | Sau khi cả nhóm xong M7 | Báo cáo tổng kết có trên Jira |
| M9 | `M9_kiem_tra_cuoi.md` | Đăng | Sau M8 | Không còn lỗi phải sửa, gửi link cho cô |

Mỗi người có 20 đến 28 ca, cần khoảng 4 đến 6 giờ, lâu nhất là chạy tay ở M3 (5 đến 10 phút một ca).

Cô chưa chốt hạn. Nếu nộp tối 26/12 thì chia như sau:

| Ngày | Việc |
|---|---|
| Tối 24/12 | M0, M1, M2. Đăng làm thêm M6 |
| 25/12 | M3, M4, M5 |
| Sáng 26/12 | M7 |
| Chiều 26/12 | M8, M9, gửi cô |

## 5. Cách chạy một prompt

**Chuẩn bị một lần.** Lấy bản mới nhất về máy:

```powershell
git pull --rebase
```

Kiểm tra tệp khai báo tên mình:

```powershell
Get-Content -Encoding UTF8 HoSo_N07\toi.local.md
```

Chưa có thì tạo, thay bằng đúng họ tên của bạn trong bảng mục 3:

```powershell
Set-Content -Encoding UTF8 HoSo_N07\toi.local.md "HO_TEN: Lê Quang Trường"
```

**Mỗi bước làm 4 việc:**

1. Mở AI (Claude Code, Antigravity hoặc Copilot) tại thư mục gốc của project.
2. Mở tệp prompt của bước, copy phần trong khung, dán vào AI. Hoặc gõ ngắn gọn: `Đọc và làm theo prompt trong HoSo_N07/lam_lai/prompt/M1_doc_va_sua.md`
3. Đọc lại thứ AI viết, rồi làm phần "Bạn làm tay" nếu có.
4. Lưu lên git để người khác thấy.

```powershell
git add HoSo_N07/lam_lai
```

```powershell
git commit -m "Cap nhat ho so manual test"
```

```powershell
git pull --rebase
```

```powershell
git push
```

Không biết làm gì tiếp thì chạy `00_toi_lam_gi_tiep.md`.

## 6. Trạng thái

Đầu mỗi tệp test case, phiếu chạy và tệp bug có khối này. AI đọc nó để biết việc nào đang chờ ai.

```text
---
buoc: M1
nguoi_viet: Lê Quang Trường
nguoi_ra_soat: Đặng Hải Đăng
trang_thai: NHAP
---
```

`NHAP` là đang làm. `CHO_RA_SOAT` là chờ người kia xem. `CAN_SUA` là phải sửa. `DAT` là dùng được. `DA_DAY_JIRA` là đã có trên Jira.

## 7. Tránh giẫm chân nhau

- Chỉ sửa tệp có tên mình. Trong `02_yeu_cau.md` chỉ sửa cụm của mình. Không ai sửa `04_bug.md`, bug thật viết vào `chay/bug_<Tên>.md`.
- Nếu nhiều người đang dùng chung một cơ sở dữ liệu thì hẹn giờ, mỗi lúc một người chạy. Người này nạp lại dữ liệu mẫu là mất dữ liệu của người kia. Tốt nhất mỗi người một cơ sở dữ liệu riêng, theo mục G0.3 của sổ tay cũ.
- Bug mới, không có trong 23 bug dự kiến, lấy số theo dải: Trường 31 đến 39, Quân 41 đến 49, Nguyên 51 đến 59, Đăng 61 đến 69, Phan Anh 71 đến 79.

## 8. M0, chuẩn bị

**Đăng:** họp nhóm 15 phút, điền hết các ô `CHƯA CHỐT` trong `cau_hinh.md` (trừ khoá space, điền ở M6), rồi đẩy lên git.

**Mọi người:** chạy hệ thống theo mục G0.4 của sổ tay cũ, chỉ cần ba cửa sổ đầu, bỏ phần kiểm tra bằng lệnh. Sau đó mở http://localhost:5174 đăng nhập customer@gmail.com, mở http://localhost:5173 đăng nhập dang@gmail.com, mật khẩu đều là 123456. Vào được cả hai là xong.
