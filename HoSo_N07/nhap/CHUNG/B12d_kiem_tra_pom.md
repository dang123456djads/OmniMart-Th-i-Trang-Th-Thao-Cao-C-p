---
buoc: B12d
cum: CHUNG
nguoi_viet: Hà Doãn Quân
trang_thai: DAT
nguoi_ra_soat: Hà Doãn Quân (tự rà theo quyết định nhóm)
---

# B12d – Kiểm tra tuân thủ Page Object Model (P1–P10)

## 1. Kết quả kiểm tra tự động chuỗi cấm (B12d mục 1)
- Trong `tests/`: tìm `find_element`, `import By`, `from selenium.webdriver.common.by`, `WebDriverWait`, `time.sleep` → **0 kết quả**.
- Trong `pages/` và `utils/`: tìm `assert `, `time.sleep` → **0 kết quả**.
- Trong mọi tệp: tìm `implicitly_wait` khác `0` → **0 kết quả** (`conftest.py` đặt `drv.implicitly_wait(0)`).
- Chuỗi giống token/mật khẩu thật ngoài mật khẩu seed `123456` → **0 kết quả**.

## 2. Bảng kiểm tra 10 quy tắc Page Object (P1–P10)

| Quy tắc | Đạt/Không đạt | Tệp:dòng vi phạm | Đề xuất sửa |
|---|---|---|---|
| P1 – Mỗi trang/route một lớp trong `pages/`; component chung trong `pages/components/` | Đạt | Không | — |
| P2 – Mọi lớp trang/component kế thừa `BasePage` | Đạt | Không | — |
| P3 – Locator là hằng tuple đầu lớp có chú thích nguồn `JSX:dòng` | Đạt | Không | — |
| P4 – `tests/` không gọi `find_element`, không import `By`, `WebDriverWait` | Đạt | Không | — |
| P5 – Hàm lớp trang là hành động nghiệp vụ | Đạt | Không | — |
| P6 – Hàm chuyển trang trả về trang đích; hàm đọc trả về giá trị Python (không trả WebElement) | Đạt | Không | — |
| P7 – Không `assert` trong `pages/` và `utils/` | Đạt | Không | — |
| P8 – Chỉ chờ tường minh trong `BasePage`; `implicitly_wait = 0`; không `time.sleep` | Đạt | Không | — |
| P9 – Chuyển tiền VND nằm trong `utils/money.py` (`parse_vnd`) | Đạt | Không | — |
| P10 – Đăng nhập theo vai, dọn localStorage là fixture trong `conftest.py`; dữ liệu đọc từ `data/*.csv` | Đạt | Không | — |

## 3. Đối chiếu với B12a
- Đầy đủ 2 phần: Phần 1 (`-m core`, 5 KBA / 14 ca quan trọng) và Phần 2 (`-m extended`, 7 tệp cụm C1–C7 / 89 ca mở rộng), tổng **103 ca kiểm thử** khớp toàn bộ 103 TC `Tự động hoá được = Có` trên Jira `OMNI`; 22 lớp trang/component kế thừa `BasePage`, 3 tệp dữ liệu `data/*.csv`, `tools/tong_hop.py`, `README.md`. Không có lớp thừa hoặc thiếu.

## 4. Kết luận
**Đạt.** Dự án Selenium tuân thủ đầy đủ 10/10 quy tắc Page Object Model (P1–P10), sẵn sàng chạy lặp 5 lần và tổng hợp đẩy Jira ở B12c.
