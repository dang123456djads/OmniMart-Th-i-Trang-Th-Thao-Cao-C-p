# Kiểm thử tự động Selenium (Python + pytest + Page Object) – OmniMart Nhóm 07

Dự án gồm **2 phần** (tổng **103 ca kiểm thử** khớp toàn bộ 103 TC `Tự động hoá được = Có` trên Jira `OMNI`):
- **Phần 1 (`-m core` – 14 ca quan trọng / 5 KBA):** chạy lặp 5 lần để đánh giá độ ổn định cho **B12c** và **DOC-03**.
- **Phần 2 (toàn bộ 103 ca C1→C7):** chạy 1 lần quét toàn diện (`14 core + 89 extended = 103 TC`).

## 1. Cài đặt (PowerShell)
```powershell
Set-Location HoSo_N07\kichban_tu_dong\selenium
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 2. Chạy Phần 1 – 14 ca quan trọng (lặp 5 lần cho B12c)
```powershell
$env:HEADLESS="1"
1..5 | ForEach-Object { .\.venv\Scripts\python -m pytest -m core -q --junitxml="bao_cao/ket_qua_$_.xml" }
.\.venv\Scripts\python tools/tong_hop.py
```

## 3. Chạy Phần 2 – Toàn bộ 103 ca (chạy 1 lần)
```powershell
$env:HEADLESS="1"
.\.venv\Scripts\python -m pytest -v --junitxml=bao_cao/ket_qua_full_103.xml
```

Chạy riêng từng cụm (khi cần debug): `.\.venv\Scripts\python -m pytest -m c2 -v` (thay `c1`..`c7`).

## 4. Quy tắc Page Object (P1–P10)
- Mọi trang/component kế thừa `BasePage` trong `pages/`; locator hằng đầu lớp kèm `# File.jsx:dòng`.
- `tests/` không gọi `find_element`, `By`, `WebDriverWait`, `time.sleep`; `pages/` & `utils/` không có `assert` hay `time.sleep`; `implicitly_wait(0)`.
