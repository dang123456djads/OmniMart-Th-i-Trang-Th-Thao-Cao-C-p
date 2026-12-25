# Kế hoạch làm lại hồ sơ kiểm thử thủ công, Nhóm 07

Đọc tệp này trước. Mọi thẻ Jira đã viết sẵn trong `KICH_BAN_NHOM_07.md`. Bắt đầu bằng `00_toi_lam_gi_tiep.md`, AI sẽ báo bạn đã làm gì và làm gì tiếp. Prompt dán nguyên văn, không phải sửa chữ nào.

Bộ này thay hẳn cho `testing-deliverables-workflow-v2.md`. Sổ tay cũ còn hướng dẫn gọi API nên không dùng nữa.

## 1. Cô yêu cầu gì

- Làm lại từ đầu trên space Jira mới, theo manual test.
- Kiểm thử chức năng và luồng hệ thống trên màn hình, không kiểm thử API.
- Tên bug nói điều người dùng gặp, không nói nguyên nhân kỹ thuật.

Cả 121 ca đều là thao tác trên màn hình. Kết quả và ảnh đã có sẵn từ lượt chạy ngày 24/12/2026, **mọi người không phải chạy lại**. Lượt này do công cụ AI thao tác trên trình duyệt. Kế hoạch và báo cáo tổng kết nêu rõ điều đó một lần, từng thẻ không nhắc lại. Mỗi bạn chỉ đọc lại phần của mình rồi đưa lên Jira.

## 2. Đang có gì

Bộ thẻ đã viết xong, 121 ca đã có kết quả gồm 80 Đạt và 41 Không đạt, gặp 29 bug. Chưa đưa gì lên Jira.

| Tệp | Nội dung |
|---|---|
| `KICH_BAN_NHOM_07.md` | **Tệp chính.** Đủ 23 user story, 31 use case, 53 yêu cầu, 121 ca, 29 bug, chia theo người |
| `chay/ket_qua_<Tên>.md` | Kết quả từng ca, bug đã gặp và tên ảnh, đã điền sẵn |
| `01_prompt_manual_test.md` | Quy tắc viết, mẫu, dữ liệu mẫu |
| `02_yeu_cau.md` | 23 User Story, 53 yêu cầu, 6 câu hỏi cần chốt |
| `03_test_case_<Tên>.md` | 121 ca, chia theo người |
| `04_bug.md` | Nội dung 23 bug đầu. 6 bug thêm sau nằm trong tệp chính |
| `chay/tien_do_<Tên>.md` | Bước nào của từng người đã xong |
| `chay/jira_<Tên>.md` | Danh sách khoá Jira, AI tự tạo ở bước 3 |
| `anh_chay_thu/` | Ảnh của từng ca |

## 3. Ai làm gì

| Người | Tên trong tệp | Cụm | Số ca | Bug | Việc thêm |
|---|---|---|---|---|---|
| Đặng Hải Đăng | `Dang` | C5 | 22 | 17 đến 21, 61 | Bước 2, bước 7, chốt cấu hình, xác nhận bug của Trường |
| Lê Quang Trường | `Truong` | C1 | 28 | 01 đến 08, 25, 31 đến 34 | Bước 6, xác nhận bug của 4 bạn còn lại |
| Hà Doãn Quân | `Quan` | C2, C4 | 28 | 09 và 12 | |
| Trương Nguyễn Chí Nguyên | `Nguyen` | C3 | 20 | 13 đến 16, 51 | |
| Nguyễn Phan Anh | `Phan_Anh` | C6, C7 | 23 | 22 đến 24 | |

## 4. Lộ trình

**Đã xong:** bộ thẻ của cả nhóm đã viết sẵn, gồm 23 user story, 31 use case, 53 yêu cầu, 121 ca và 29 bug. Kết quả và ảnh của 121 ca đã có.

**Sắp làm:**

| Bước | Tệp | Ai | Bắt đầu khi | Xong khi |
|---|---|---|---|---|
| 1 | `01_chuan_bi.md` | Mọi người, Đăng chốt cấu hình | Ngay | AI nhận đúng tên và đúng tài khoản Jira |
| 2 | `02_dung_space_jira.md` | Đăng | Đăng xong bước 1 | Space có đủ loại mục, 7 Epic và DOC-01 |
| 3 | `03_day_the_len_jira.md` | Mọi người | Đăng xong bước 2 | User story, use case, yêu cầu, ca kiểm thử của mình có trên Jira |
| 4 | `04_day_ket_qua_len_jira.md` | Mọi người | Mình xong bước 3 | Kết quả và bug của mình có trên Jira |
| 5 | `05_xac_nhan_bug.md` | Trường, Đăng | Có người xong bước 4 | Không còn bug nào ở NEW |
| 6 | `06_tong_ket.md` | Trường | Cả nhóm xong bước 4 và 5 | Báo cáo tổng kết có trên Jira |
| 7 | `07_kiem_tra_cuoi.md` | Đăng | Xong bước 6 | Không còn lỗi phải sửa, đã gửi link cho cô |

Tiến độ từng người ghi ở `chay/tien_do_<Tên>.md`. Muốn xem mình và cả nhóm tới đâu thì chạy `00_toi_lam_gi_tiep.md`. Thư mục `cu` là cách làm cũ, không cần chạy.

Muốn sửa nội dung một thẻ thì sửa thẳng trong `KICH_BAN_NHOM_07.md` trước bước 3. Đã lên Jira rồi thì sửa cả hai nơi.

Cô chưa chốt hạn. Nếu nộp tối 26/12 thì chia như sau:

| Ngày | Việc |
|---|---|
| Chiều 25/12 | Bước 1, Đăng làm bước 2 |
| Tối 25/12 | Bước 3 và 4 |
| Sáng 26/12 | Làm nốt bước 4, bước 5 |
| Chiều 26/12 | Bước 6 và 7, gửi cô |

## 5. Cách chạy một bước

1. Lấy bản mới nhất về máy:

```powershell
git pull --rebase --autostash
```

2. Mở AI (Claude Code, Antigravity hoặc Copilot) tại thư mục gốc của project.
3. Mở tệp của bước, làm phần "Bạn làm tay" ghi trước khung, rồi copy phần trong khung dán cho AI. Hoặc gõ ngắn gọn: `Đọc và làm theo prompt trong HoSo_N07/lam_lai/prompt/00_toi_lam_gi_tiep.md`
4. Đọc lại thứ AI làm. AI sẽ hỏi bạn hai lần: trước khi tạo, và sau thẻ đầu tiên. Xem kỹ thẻ đầu tiên rồi mới cho làm tiếp.
5. Lưu lên git để người khác thấy, chạy lần lượt:

```powershell
git add HoSo_N07/lam_lai
```

```powershell
git commit -m "Cap nhat tien do manual test"
```

```powershell
git pull --rebase --autostash
```

```powershell
git push
```

## 6. Biết mình đang ở đâu

Chạy `00_toi_lam_gi_tiep.md`. AI đọc danh sách khoá Jira và tệp tiến độ rồi báo bạn đã xong gì, đang dở gì, làm gì tiếp, đang chờ ai, và bảng tiến độ của cả nhóm. Làm xong bước nào nhớ push, nếu không người khác vẫn thấy là chưa xong.

## 7. Tránh giẫm chân nhau

- Chỉ sửa tệp có tên mình trong `chay/`. Trong `KICH_BAN_NHOM_07.md` chỉ sửa phần của mình. Không sửa các dấu MO_TA, HET và dòng "# PHẦN CỦA".
- Bug mới, không có trong 29 bug đã có, lấy số theo dải: Trường 35 đến 39, Quân 41 đến 49, Nguyên 52 đến 59, Đăng 62 đến 69, Phan Anh 71 đến 79.
