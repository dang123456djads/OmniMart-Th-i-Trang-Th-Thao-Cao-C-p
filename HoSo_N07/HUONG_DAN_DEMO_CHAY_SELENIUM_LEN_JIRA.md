# 🚀 HƯỚNG DẪN CHẠY LẠI AUTO TEST SELENIUM & GHI KẾT QUẢ LÊN JIRA / AIO TESTS (KHI BẢO VỆ)

> **Mục tiêu:** Khi giảng viên yêu cầu *"Chạy lại bộ Selenium trực tiếp rồi đẩy kết quả lên Jira/AIO Tests cho cô xem"*, bạn chỉ cần làm lần lượt **4 bước** trong file này — kèm giải thích rõ **tại sao phải làm bước đó** để vừa thao tác mượt, vừa trả lời được câu hỏi kỹ thuật của cô.

---

## SƠ ĐỒ LUỒNG CHẠY TỪ ĐẦU ĐẾN CUỐI (4 BƯỚC)

```
Bước 1: Bật 3 server OmniMart (Backend :3000 + WebAdmin :5173 + WebClient :5174)
   ↓
Bước 2: Kích hoạt môi trường Python (.venv) & thư viện Selenium/pytest
   ↓
Bước 3: Chạy pytest Selenium → Tự xuất file kết quả chuẩn JUnit XML (.xml) + Ảnh lỗi (.png)
   ↓
Bước 4: Đẩy kết quả lên AIO Tests (OMNI-CY-5 → Dashboard tự nhảy số) & Đính kèm XML lên Jira (KBA)
```

---

## BƯỚC 1. KHỞI ĐỘNG 3 SERVER OMNIMART (BẮT BUỘC CHẠY TRƯỚC)

**Giải thích:** Selenium đóng vai một người dùng thật mở trình duyệt Chrome truy cập `http://localhost:5174` (WebClient) và `http://localhost:5173` (WebAdmin), còn 2 trang web này gọi API sang `http://localhost:3000` (Backend kết nối Supabase). Nếu thiếu 1 trong 3 server, test sẽ báo lỗi kết nối (`ERR_CONNECTION_REFUSED`).

Mở **3 cửa sổ PowerShell riêng** tại thư mục gốc dự án `OmniMart-Th-i-Trang-Th-Thao-Cao-C-p`:

### Cửa sổ 1 — Chạy Backend API (cổng `:3000`)
```powershell
Set-Location OmniMart_BTL-main\MobileApp\backend
npm start
```
*(Chờ thấy dòng báo server chạy ở cổng `3000` và kết nối Supabase thành công.)*

### Cửa sổ 2 — Chạy WebAdmin (cổng `:5173`)
```powershell
Set-Location OmniMart_BTL-main\WebAdmin
npm run dev -- --port 5173
```

### Cửa sổ 3 — Chạy WebClient (cổng `:5174`)
```powershell
Set-Location OmniMart_BTL-main\WebClient
npm run dev -- --port 5174
```

### Kiểm tra nhanh cả 3 server đã sống chưa (cửa sổ PowerShell thứ 4)
```powershell
@(3000, 5173, 5174) | ForEach-Object {
    $ok = (Test-NetConnection -ComputerName localhost -Port $_ -WarningAction SilentlyContinue).TcpTestSucceeded
    "Port $_ : $ok"
}
```
> **Kết quả mong đợi:** Cả 3 dòng đều báo **`True`**.  
> **Lưu ý sống còn:** **KHÔNG chạy `seed_qa.sql`** vì cả nhóm dùng chung 1 cơ sở dữ liệu Supabase — chạy sẽ làm mất dữ liệu đơn hàng/tài khoản đang có!

---

## BƯỚC 2. CHUẨN BỊ MÔI TRƯỜNG PYTHON SELENIUM

Mở cửa sổ PowerShell thứ 4 và đi vào thư mục Selenium:
```powershell
Set-Location HoSo_N07\kichban_tu_dong\selenium
```

### Trường hợp A — Máy đã có sẵn thư mục `.venv` (khuyên dùng lúc bảo vệ cho nhanh)
```powershell
.\.venv\Scripts\Activate.ps1
```

### Trường hợp B — Cô yêu cầu cài mới hoàn toàn từ đầu để chứng minh tính tái lập
```powershell
Remove-Item -Recurse -Force .venv -ErrorAction SilentlyContinue
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
**Giải thích:**
- `python -m venv .venv`: Tạo môi trường Python cô lập, không xung đột thư viện với máy tính.
- `pip install -r requirements.txt`: Cài đúng các gói cần thiết (`selenium`, `pytest`). Selenium 4+ tích hợp sẵn **Selenium Manager**, tự tải đúng `chromedriver` khớp phiên bản Chrome trên máy nên **không cần tải tay chromedriver**.

---

## BƯỚC 3. CHẠY AUTO TEST SELENIUM (CHỌN 1 TRONG 3 KỊCH BẢN)

> **Biến môi trường `HEADLESS`:**
> - `$env:HEADLESS = "0"` → **Hiện cửa sổ Chrome thật** chạy ngay trên màn hình (rất ấn tượng khi demo cho cô xem trực tiếp 1–14 ca!).
> - `$env:HEADLESS = "1"` → **Chạy ẩn (Headless)** nhanh hơn ~30% (nên dùng khi chạy toàn bộ 103 ca).

### Kịch bản 1 (Khuyên dùng khi bảo vệ — ~1,5 đến 2 phút): Chạy 14 ca cốt lõi (`-m core`)
```powershell
$env:HEADLESS = "0"   # Đổi thành "1" nếu muốn chạy ẩn cho nhanh
.\.venv\Scripts\python -m pytest -m core -v --junitxml=bao_cao/ket_qua_demo_core.xml
```
- **Kết quả mong đợi:** **`14 passed` (`100%`)** trong khoảng `1,5 – 2` phút.
- **Giải thích cho cô:** Đây là **5 kịch bản cốt lõi (`KBA-01`–`05`)** phủ các luồng sống còn (*Đăng nhập, Tìm kiếm/Danh mục, Biên phí ship 500.000₫, Voucher, Phân quyền Shipper/Admin*), đã chứng minh chạy lặp 5/5 lần ổn định 100%.

### Kịch bản 2 (Khi cô yêu cầu chạy TOÀN BỘ 103 ca — ~13 đến 14 phút)
```powershell
$env:HEADLESS = "1"
.\.venv\Scripts\python -m pytest -v --junitxml=bao_cao/ket_qua_full_103.xml
```
- **Kết quả mong đợi:** **`94 passed, 9 failed`** trong khoảng `13 – 14` phút (trên CSDL đã nạp `seed_qa.sql` sạch trong ngày).
- **Giải thích ngay cho cô nếu thấy 9 ca `FAILED`:**  
  > *"9 ca Failed không phải lỗi script, mà là **các ca đang bắt đúng 9 lỗi sản phẩm thật trên hệ thống OmniMart chưa được Dev sửa** (`TC-107`, `TC-207`, `TC-208`, `TC-416..418`, `TC-607`, `TC-608`, `TC-613`, gắn với `BUG-401`, `BUG-303`, `BUG-603`, `BUG-604`, `BUG-203`...). Mỗi ca Failed đều được fixture `conftest.py` tự động chụp ảnh màn hình lưu tại `bao_cao/anh_loi/` theo đúng quy tắc P10."*

### Kịch bản 3 (Khi cô chỉ định chạy thử 1 cụm bất kỳ — ~20 đến 40 giây)
```powershell
$env:HEADLESS = "0"
.\.venv\Scripts\python -m pytest -m c4 -v --junitxml=bao_cao/ket_qua_c4.xml
```
*(Thay `c4` bằng `c1`..`c7` hoặc `kba01`..`kba05` theo danh sách marker trong `pytest.ini`.)*

### Đầu ra tự động sau khi chạy xong & Xem báo cáo HTML ngay lập tức
1. **File JUnit XML:** `HoSo_N07/kichban_tu_dong/selenium/bao_cao/ket_qua_full_103.xml` (chứa tên từng ca, trạng thái Pass/Fail, thời gian chạy từng ca theo giây, log lỗi chi tiết).
2. **Ảnh chụp màn hình tự động (nếu có ca Failed):** `HoSo_N07/kichban_tu_dong/selenium/bao_cao/anh_loi/*.png`.
3. **Xuất & tự động mở báo cáo HTML trực quan (kèm bảng Automation Coverage theo cụm C1–C7):**
```powershell
# Nếu vừa chạy toàn bộ 103 ca:
.\.venv\Scripts\python tools/xuat_html.py --xml bao_cao/ket_qua_full_103.xml --open

# Nếu vừa chạy 14 ca cốt lõi (-m core):
.\.venv\Scripts\python tools/xuat_html.py --xml bao_cao/ket_qua_demo_core.xml --open
```
*(Lệnh mất chưa tới 1 giây, tự xuất file `.html` mới nhất và bật ngay trên trình duyệt để chiếu cho cô xem!)*

---

## BƯỚC 4. GHI KẾT QUẢ TEST LÊN AIO TESTS & JIRA

Trong dự án OmniMart N07, kết quả Selenium được đẩy lên **2 nơi** (cả 2 đều chạy bằng lệnh, không phải nhập tay):

### 4A. Đẩy tự động vào AIO Tests Cycle `OMNI-CY-5` (Dashboard tự cập nhật ngay lập tức!)

**Chuẩn bị token:** Lấy AIO API Token từ **AIO Tests → My Settings → API Token** rồi gán vào biến môi trường tạm trong PowerShell (không lưu vào file):
```powershell
$env:AIO_API_TOKEN = "YzM3YzQ1ZmYtZDhiOC00ODcxLWI3NTMtNGU1MDMxZjdjOWY1LjFiZWNhZWI1LWFiN2YtNDNmZi1hNjdkLWY2MTA1OGZkYjU1OA=="
```

**Chạy 1 lệnh đẩy file JUnit XML lên Cycle `OMNI-CY-5`:**
```powershell
curl.exe -s -X POST `
  "https://tcms.aiojiraapps.com/aio-tcms/api/v1/project/OMNI/testcycle/OMNI-CY-5/import/results?type=JUnit" `
  -H "Authorization: AioAuth $env:AIO_API_TOKEN" `
  -F "file=@bao_cao/ket_qua_full_103.xml" `
  -F "createNewRun=false" `
  -F "addCaseToCycle=true" `
  -F "createCase=true" `
  -F "bddForceUpdateCase=false"
```
**Giải thích từng tham số (để trả lời cô nếu cô hỏi):**
- `type=JUnit`: Báo cho AIO Tests biết file gửi lên là báo cáo chuẩn JUnit XML do `pytest` sinh ra.
- `createNewRun=false`: Cập nhật đè vào lượt chạy hiện có trong Cycle `OMNI-CY-5` (không tạo nhân bản thừa).
- `addCaseToCycle=true` & `createCase=true`: Nếu có ca mới trong file XML thì tự tạo và thêm vào Cycle.
- **Kiểm chứng ngay trước mặt cô:** Mở lại [Dashboard OmniMart N07](https://nhom6dacntt.atlassian.net/jira/dashboards/10035) → bấm nút **Refresh** ở góc trên phải → gadget **`AIO Tests – Execution Distribution (OMNI-CY-5)`** sẽ tự cập nhật đúng số Passed / Failed / Actual Effort mới nhất!

### 4B. Đính kèm file kết quả `.xml` vào phiếu `KBA` trên Jira (bằng `twg` CLI)

**Giải thích:** Trên Jira thuần, mỗi bộ kịch bản tự động là một work item loại `Kịch bản tự động` (`OMNI-758`–`762` cho `KBA-01`–`05`, và `OMNI-814`–`820` cho `KBA-06`–`12`). Để lưu bằng chứng bất biến ngay trên phiếu Jira, ta đính kèm file `.xml` vừa chạy:

```powershell
# Ví dụ đính kèm file kết quả vừa chạy lên KBA-01 (OMNI-758)
& "$env:LOCALAPPDATA\Programs\twg\bin\twg.exe" --mode user jira workitem attachment add `
  --site nhom6dacntt.atlassian.net `
  --id OMNI-758 `
  --file "bao_cao/ket_qua_full_103.xml"
```

*(Hoặc nếu muốn đính kèm hàng loạt lên cả 7 phiếu mở rộng `OMNI-814`–`820` trong 1 vòng lặp PowerShell):*
```powershell
814..820 | ForEach-Object {
    & "$env:LOCALAPPDATA\Programs\twg\bin\twg.exe" --mode user jira workitem attachment add `
      --site nhom6dacntt.atlassian.net `
      --id "OMNI-$_" `
      --file "bao_cao/ket_qua_full_103.xml"
}
```

---

## 🛟 CHECKLIST XỬ LÝ NHANH 5 SỰ CỐ HAY GẶP KHI DEMO TRỰC TIẾP

| Sự cố lúc demo | Nguyên nhân | Cách xử lý trong 10 giây |
|---|---|---|
| 1. `ERR_CONNECTION_REFUSED` ngay ca đầu tiên | Quên bật 1 trong 3 server (`3000`, `5173`, `5174`) | Kiểm tra lại 3 cửa sổ server ở **Bước 1**. |
| 2. Ca đầu tiên timeout / phản hồi chậm bất thường | Dự án **Supabase Free** ngủ đông (`RR-01`) sau thời gian không có request | Mở `http://localhost:5174` bấm F5 một lần cho Supabase tỉnh dậy rồi chạy lại `pytest`. |
| 3. PowerShell báo lỗi chặn chạy `Activate.ps1` | Chính sách ExecutionPolicy của Windows | Bỏ qua bước `Activate.ps1`, cứ gọi thẳng `.\.venv\Scripts\python -m pytest ...` như các lệnh ở Bước 3 (không cần activate vẫn chạy bình thường!). |
| 4. Lệnh `curl.exe` đẩy AIO trả `HTTP 401` | Chưa đặt `$env:AIO_API_TOKEN` hoặc token cũ đã bị Revoke | Vào **AIO Tests → My Settings → API Token** tạo/copy token mới rồi gán lại `$env:AIO_API_TOKEN`. |
| 5. Lệnh `twg` báo `authentication required` | Phiên đăng nhập `twg` hết hạn | Chạy `& "$env:LOCALAPPDATA\Programs\twg\bin\twg.exe" login --force` để đăng nhập lại 1 chạm rồi chạy lại lệnh đính kèm. |
