# Lệnh "Add run" để biểu đồ Est. Effort Distribution lên số

**Vì sao cần làm:** Đăng đã đặt Estimated effort = 6 phút cho cả 280 ca. Nhưng cycle OMNI-CY-3 vẫn giữ bản test case cũ (chưa có số ước tính), nên trên dashboard thanh của bạn đang là **0m**. Mỗi ca trong tab Execution có dấu **!** màu cam. Bấm **Add run** và tích **"Copy the latest run results"** thì AIO tạo Run 2 lấy bản mới và **chép nguyên kết quả, bug, thời gian của Run 1** sang. Bạn không phải ghi lại gì.

Phần của Đăng (22 ca TC_ADM) đã làm xong: thanh Đăng hiện **2h 12m Completed**.

**Thứ tự bắt buộc:** ghi xong Passed/Failed cho ca (theo file `LENH_GHI_KET_QUA_AIO.md`) **rồi mới** Add run. Nếu Add run khi ca còn Not Run, Run 2 cũng là Not Run và thanh sẽ hiện Remaining.

> Tự làm tay, mỗi ca khoảng 15 giây: Execution → tìm mã ca → bấm dòng tiêu đề → **Add run** (góc phải trên) → tích 2 ô → **Add**.

---

## Lệnh chung (mỗi người thay phần [TÊN] và [DANH SÁCH TIỀN TỐ])

Dán vào Claude in Chrome sau khi đã đăng nhập Jira bằng tài khoản của chính mình:

```text
Bạn đang ở Jira https://nhom6dacntt.atlassian.net, tôi đã đăng nhập bằng tài khoản [TÊN].
Việc: tạo lần chạy mới (Add run) có chép kết quả cho các test case của tôi trong AIO Tests, cycle OMNI-CY-3, để cycle nhận Estimated effort mới.

Mở: https://nhom6dacntt.atlassian.net/jira/apps/c26d62cc-e411-43f4-b971-d9426e75eb4c/96c07964-d01a-4cc4-99c6-96ded8340f06/?ac.project.id=10036&ac.page=cycle-details&ac.params=%7B%22cycleId%22%3A%2212%22%7D&ac.tab=cycle-execution
(AIO Tests nằm trong iframe, nên dùng click theo toạ độ + chụp màn hình để kiểm tra.)

Với TỪNG ca có tiền tố trong danh sách bên dưới:
1. Ô tìm kiếm "Key, title or automation key" (trên cùng): xoá chữ cũ, gõ ĐÚNG mã ca (vd TC_AUTH_001), Enter.
2. Bấm vào DÒNG TIÊU ĐỀ của thẻ ca ở cột trái. KHÔNG bấm vào mã OMNI-TC-xxx (nó mở popup).
3. Kiểm tra: cạnh số phiên bản "1" có dấu ! màu cam. Nếu KHÔNG có dấu ! thì ca này đã làm rồi, bỏ qua.
4. Kiểm tra lần chạy hiện tại đã có trạng thái Passed (✓ xanh) hoặc Failed (✗ đỏ). Nếu còn Not Run thì DỪNG ca này, ghi vào danh sách báo lại, không Add run.
5. Bấm nút "Add run (1)" ở góc phải trên khung chi tiết.
6. Trong hộp "Add new run" tích CẢ HAI ô:
   - "Get the latest updates for case version 1"
   - "Copy the latest run results to the new run"; khi đó hiện thêm Custom fields / Defects / Attachments đã tích sẵn, giữ nguyên.
7. Bấm "Add". Chờ thông báo "Changes saved".
8. Kiểm tra: tiêu đề lần chạy giờ là "Run 2", trạng thái giống Run 1, ca Failed vẫn có số 1 trên biểu tượng con bọ, và dấu ! cam đã mất.

Quy tắc:
- Chỉ làm các ca có tiền tố trong danh sách của tôi. KHÔNG đụng ca của người khác.
- Không đổi assignee, không sửa test case, không xoá run.
- Mỗi ca chỉ Add run MỘT lần (không có dấu ! thì bỏ qua).
Làm xong báo lại: số ca đã Add run, số Passed/Failed của Run 2, và các ca bị bỏ qua (kèm lý do).

DANH SÁCH TIỀN TỐ CỦA TÔI: [DANH SÁCH TIỀN TỐ]
```

---

## Điền cho từng người

| Người | [TÊN] | [DANH SÁCH TIỀN TỐ] | Số ca | Tình trạng ghi kết quả |
|---|---|---|---|---|
| Nguyên | Chí Nguyên | TC_AUTH_001–018, TC_PROD_001–014, TC_CART_001–010, TC_CHAT_001–008, TC_UI_001–018 | 68 | Đã ghi xong → làm Add run luôn |
| Quân | Hà Doãn Quân | TC_CHK, TC_VOU, TC_ORD, TC_SHP | 80 | Đã ghi xong → làm Add run luôn |
| Trường | Trường Lê Quang | SMK_01–08, WB_01–14 | 22 | Đã ghi xong → làm Add run luôn |
| Phan | Phan Anh Nguyễn | TC_SEC, TC_RBAC, TC_DB, TC_NFR | 88 | **Chưa ghi (88 Not Run)** → chạy lệnh Phan trong `LENH_GHI_KET_QUA_AIO.md` trước, xong mới Add run |

Mẹo: gõ tiền tố (vd `TC_CHK`) vào ô tìm kiếm để xem cả nhóm. Ca nào còn dấu ! cam là ca chưa Add run.

## Kiểm tra sau khi làm

Mở dashboard **Báo cáo Kiểm thử OmniMart – Nhóm 6** → gadget **AIO Tests – Execution Distribution** → biểu đồ **Est. Effort Distribution**. Thanh của bạn phải bằng **số ca × 6 phút**, toàn bộ ở phần Completed:

| Người | Mong đợi |
|---|---|
| Nguyên | 6h 48m |
| Quân | 8h 0m |
| Phan | 8h 48m |
| Trường | 2h 12m |
| Đăng | 2h 12m (đã xong) |

Lưu ý: số "Actual effort" ở đầu cycle sẽ cộng dồn cả Run 1 và Run 2 nên tăng gấp đôi. Đó là cách AIO tính, không phải lỗi.
