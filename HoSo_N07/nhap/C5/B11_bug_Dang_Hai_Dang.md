---
buoc: B11
cum: C5
nguoi_viet: Đặng Hải Đăng
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Đặng Hải Đăng (chốt nâng mức tin cậy YC và duyệt báo lỗi)
---

# B11 – Báo cáo lỗi – Cụm C5 (Đặng Hải Đăng)

> **Đã đẩy thành công lên Jira (`OMNI`, ngày 20/12/2026):**
> - Đã nâng `Mức tin cậy` lên **`Đã kiểm chứng`** cho 3 yêu cầu: `YC-508` (`OMNI-125`), `YC-512` (`OMNI-129`), `YC-514` (`OMNI-131`).
> - Đã tạo **4 Bug chính thức** (`BUG-501`–`BUG-504`), **16 liên kết `Relates`** tới `TC`/`YC`/`Lần chạy`, và đính kèm **6/6 ảnh PNG** (`HTTP 200`).
> - `Priority` để trống đúng quy định **B11 mục 4** để Test Lead (**Lê Quang Trường**) duyệt chuyển trạng thái `NEW → CONFIRMED` và đặt `Priority`.

---

## 1. Danh sách 4 Bug đã tạo trên Jira

| Mã Bug | Khoá Jira | Summary | Severity | Tần suất tái hiện | Labels | Liên kết `Relates` (`TC` / `YC` / `Lần chạy`) | Ảnh đính kèm |
|---|---|---|---|---|---|---|---|
| `BUG-501` | `OMNI-710` | `[BUG-501] API quản trị đơn hàng – cho phép đổi ngược completed→pending và nhảy cóc pending→completed` | `Cao` | `Luôn tái hiện` | `functional`, `c5` | `OMNI-388` (`TC-515`), `OMNI-389` (`TC-516`), `OMNI-125` (`YC-508`), `OMNI-669`, `OMNI-670` | `BUG-501.png`, `TC-516-L1.png` |
| `BUG-502` | `OMNI-714` | `[BUG-502] API Shipper – cho phép nhận đơn đã hủy (cancelled) và chuyển sang đang giao (shipped)` | `Cao` | `Chỉ một lần` | `functional`, `c5` | `OMNI-402` (`TC-522`), `OMNI-129` (`YC-512`), `OMNI-675` | `BUG-502.png` |
| `BUG-503` | `OMNI-715` | `[BUG-503] API Shipper – trả mã HTTP 442 không chuẩn thay vì 404 khi nhận đơn không tồn tại` | `Thấp` | `Luôn tái hiện` | `functional`, `c5` | `OMNI-403` (`TC-523`), `OMNI-129` (`YC-512`), `OMNI-676` | `BUG-503.png` |
| `BUG-504` | `OMNI-716` | `[BUG-504] API & cổng Shipper – cho phép hoàn tất đơn đã hủy (cancelled) hoặc đang chờ xử lý (pending)` | `Nghiêm trọng` | `Luôn tái hiện` | `functional`, `c5` | `OMNI-423` (`TC-525`), `OMNI-424` (`TC-526`), `OMNI-131` (`YC-514`), `OMNI-678`, `OMNI-679` | `BUG-504.png`, `TC-526-L1.png` |

---

## 2. Quan sát bổ sung từ các ca `Đạt` (không báo lỗi)

- `TC-512` (`OMNI-666`): Sau khi admin chuyển đơn `#1` từ `pending → shipped → completed`, `payment_status` vẫn giữ `pending` (khớp ghi nhận tại `NV-519`).
- `TC-524` (`OMNI-677`): Trên `http://localhost:5174/orders/2` sau khi hoàn thành, giao diện hiển thị `Tạm tính: 330,000₫`, `Phí vận chuyển: Miễn phí`, `Tổng cộng: 330,000₫` trong khi giá dòng hàng là `300,000₫` (khớp ghi nhận tại `NV-502`).

---

## Tự kiểm cuối bản nháp (theo Prompt B11 & D5 mục 12)

| # | Tiêu chí kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Mọi ca `Không đạt` của C5 (6/6) đều truy về Bug chính thức | Đạt | `TC-515`/`516` → `BUG-501`, `TC-522` → `BUG-502`, `TC-523` → `BUG-503`, `TC-525`/`526` → `BUG-504` |
| 2 | Đã nâng `Mức tin cậy` của 3 YC trên Jira trước khi báo lỗi | Đạt | `OMNI-125`, `OMNI-129`, `OMNI-131` = `Đã kiểm chứng` |
| 3 | Đủ liên kết `Relates` tới `TC`, `YC`, `Lần chạy` và đính kèm ảnh PNG | Đạt | 16 liên kết + 6 tệp đính kèm HTTP `200` |
| 4 | Không đề xuất sửa lỗi, không lập kế hoạch kiểm lại (B11 mục 6) | Đạt | Tuân thủ đúng |
| 5 | `Priority` để trống chờ Test Lead đặt sau khi `CONFIRMED` | Đạt | Tuân thủ đúng |
| 6 | Không chứa token, mật khẩu thật, dữ liệu cá nhân | Đạt | Tuân thủ đúng |

### Nguồn đã đọc
- Jira trực tiếp (`OMNI`): `OMNI-125`, `OMNI-129`, `OMNI-131`, `OMNI-710`, `OMNI-714`, `OMNI-715`, `OMNI-716`
- `HoSo_N07/jira/jira_config.md`, `HoSo_N07/jira/nhat_ky.md`
- `HoSo_N07/nhap/C5/B2b_yeu_cau.md`, `B10_phieu_L1_Dang_Hai_Dang.md`, `B10_lan_chay_Dang_Hai_Dang.md`
- `HoSo_N07/bang_chung/BUG-50{1..4}.png`, `TC-516-L1.png`, `TC-526-L1.png`
