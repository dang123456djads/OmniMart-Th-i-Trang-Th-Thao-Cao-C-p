---
buoc: B15
cum: CHUNG
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DAT
nguoi_ra_soat:
---

# B15 – Báo cáo tổng kết kiểm thử (`[DOC-07]` v2.0)

- **Work type:** `Tài liệu`
- **Summary:** `[DOC-07] Báo cáo tổng kết kiểm thử v2.0`
- **Assignee:** `Chí Nguyên` (`712020:fa251b1c-c51d-4104-a03c-beeddeeffffc`)
- **Labels:** *(trống)*
- **Chuỗi tài liệu chuẩn hoá v2.0:** `[DOC-01]` (Phạm vi) → `[DOC-02]` (SRS độc lập v2.0, không chứa tham chiếu mã nguồn) → `[DOC-03]` (Kế hoạch kiểm thử v2.0, đủ C1–C7 & 94 YC) → `[DOC-04]` & `164 TC` chuẩn hoá (`aio_tests_cases_v3_verified.csv`) → `[DOC-05]` (Chỉ số) → `[DOC-06]` (RTM v2.0) → `[DOC-07]` (Tổng kết v2.0).

---

## Thông tin chung & Bảng đóng góp thực tế của nhóm

- **Hệ thống kiểm thử:** OmniMart · **Commit:** `650a134`
- **Kỳ kiểm thử:** `19/12/2026` – `20/12/2026` (lượt chạy chính `L1` theo `[DOC-04]` / `OMNI-614`)
- **Tổng giờ công ghi nhận trên Jira:** `5,51` giờ (`159,34` phút thực thi 165 `Lần chạy` + `171` phút 14 `Phiên khám phá`; giờ làm ngoài chưa chốt riêng tại mục 8 `cau_hinh_nhom.md`).
- **Thứ tự mức độ đóng góp thực tế của thành viên (theo thống nhất nhóm):**

| Thứ tự đóng góp | Thành viên | Vai trò & Đóng góp thực tế nổi bật |
|---:|---|---|
| **Top 1** | **Trương Nguyễn Chí Nguyên** | Chủ biên 5 tài liệu lớn (`DOC-00`, `DOC-01`, `DOC-02`, `DOC-06`, `DOC-07`), cụm C3, thiết lập & tích hợp song song **AIO Tests** (`G0.8`, import 164 TC, `OMNI-CY-4`, `OMNI-CY-5`, viết script ), trực tiếp thực thi 61 ca L1 (31 ca phần mình + hỗ trợ chạy trọn vẹn 30 ca C6–C7), báo cáo 14 Bug (`OMNI-717`–`720`, `OMNI-801`–`810`) và hỗ trợ hoàn tất B13 (`DOC-05`). |
| **Top 2** | **Đặng Hải Đăng** | Trưởng nhóm, chủ space Jira `OMNI` (khởi tạo dự án G0.6–G0.7), lập kế hoạch kiểm thử & quản trị 8 rủi ro (`DOC-03`, `RR-01`–`08`), hoàn thành toàn diện cụm C5 (`B2`–`B11`: 27/27 ca L1, 4 Bug `CONFIRMED`), rà soát hồ sơ cuối (`B16`). |
| **Top 3** | **Hà Doãn Quân** | Phụ trách 2 cụm C2 & C4 (`B2`–`B8`), chạy 37 ca L1 + lập 5 Bug (`OMNI-763`–`767`), xây dựng toàn bộ bộ kiểm thử tự động **Selenium WebDriver (Python + pytest + Page Object Model)** đạt 10/10 quy tắc POM (`B12a`–`B12d`, 5 `KBA` chạy lặp 5/5 ổn định). |
| **Top 4** | **Nguyễn Phan Anh** | Phụ trách kiểm thử hộp trắng Backend bằng **Jest + Supertest** (`B7`: 5 hàm `WB-F01`–`05` đạt phủ nhánh trung bình `99,69%`), thiết kế đặc tả & ca kiểm thử 2 cụm C6 & C7 (`B2`–`B8`). |
| **Top 5** | **Lê Quang Trường** | Test Lead, lập thủ tục kiểm thử lượt L1 (`DOC-04`), phụ trách cụm C1 (`B2`–`B11`: 40 ca L1, 3 Bug `CONFIRMED`), tham gia rà soát & xác nhận lỗi. |

---

## 1. Tóm tắt điều hành (Executive Summary)

Nhóm 07 đã hoàn thành trọn vẹn đợt kiểm thử hệ thống **OmniMart** (WebClient, WebAdmin và Backend dịch vụ hệ thống) theo mô hình kiểm thử có cấu trúc trên Jira `OMNI` kết hợp **AIO Tests**. Tổng cộng nhóm đã xây dựng và truy vết **753 work items** bao gồm `29` User Story, `126` Tiêu chí chấp nhận (`AC`), `94` Yêu cầu (`YC`), `71` Kịch bản (`KB`), `164` Ca kiểm thử (`TC`) và thực thi đạt **100% (`164/164`)** ở lượt L1 với **0 ca Bị chặn**. Kết quả lượt L1 ghi nhận **127 ca Đạt (`77,44%`)** và **37 ca Không đạt (`22,56%`)**, từ đó mở và xác nhận (`CONFIRMED`) **26 Bug hợp lệ** gồm `5` Bug Nghiêm trọng, `11` Bug Cao, `7` Bug Trung bình và `3` Bug Thấp (`DSI = 2,69`). Song song với kiểm thử hộp đen, kiểm thử hộp trắng bằng Jest/Supertest đạt **99,69%** độ phủ nhánh trên 5 hàm nghiệp vụ cốt lõi và kiểm thử tự động Selenium POM đạt **5/5 lần ổn định (100%)** cho 14 ca cốt lõi (`OMNI-CY-5`). Toàn bộ **5/5 tiêu chuẩn hoàn thành** của kế hoạch `DOC-03` mục 12 đã đạt, tuy nhiên do còn **5 Bug Nghiêm trọng** chưa được khắc phục (nhóm chỉ kiểm thử, không sửa mã), hệ thống **chưa đủ điều kiện phát hành ngay** nếu chưa vá các lỗi bảo mật và nghiệp vụ trọng yếu này.

---

## 2. Phạm vi đã kiểm thử (theo bảng US của `DOC-06`)

| Cụm | Tên phân hệ | Số US đã kiểm / tổng | Số YC phủ / tổng | Số TC đã chạy | US có lỗi (Không đạt) |
|---|---|---:|---:|---:|---|
| **C1** | Tài khoản & phân quyền | `5 / 5` | `25 / 25` | `40` | `US-103`, `US-104`, `US-105` |
| **C2** | Sản phẩm, danh mục, yêu thích | `5 / 5` | `10 / 11`* | `18` | `US-202`, `US-204`, `US-205` |
| **C3** | Giỏ hàng & đặt hàng | `4 / 4` | `14 / 14` | `25` | `US-301`, `US-302`, `US-303`, `US-304` |
| **C4** | Voucher | `3 / 3` | `8 / 8` | `20` | `US-402`, `US-403` |
| **C5** | Vòng đời đơn hàng & Dashboard | `6 / 6` | `17 / 18`* | `31` | `US-503`, `US-504`, `US-505` |
| **C6** | VIP & ưu đãi | `3 / 3` | `9 / 9` | `15` | `US-601`, `US-602`, `US-603` |
| **C7** | Đánh giá & chat hỗ trợ | `3 / 3` | `9 / 9` | `15` | `US-701`, `US-702` |
| **Tổng** | **7 cụm + `TC-000` Smoke** | **`29 / 29` (100%)** | **`92 / 94` (97,87%)** | **`164`** | **`19 / 29` US có lỗi** |

*(Ghi chú: 2 YC `Phi chức năng` bổ sung cho cổng D9 là `YC-211` và `YC-518` để riêng ngoài KB/TC chức năng; `YC-314` đại diện phi chức năng đã đo thực tế tại `TC-325` và mở `BUG-306`.)*

---

## 3. Phạm vi chưa kiểm thử và lý do

- **Mobile App & các chức năng dịch vụ chỉ dành cho Mobile (`DOC-01` Q1, `DOC-03` mục 3):** giỏ hàng lưu phía máy chủ (giỏ lưu server), ` chức năng tương ứng`, trang quản trị WebAdminphân hệ gian hàngs*`, chức năng quản lý đơn hàng, chức năng quên mật khẩu, chức năng duyệt yêu cầu đặt lại mật khẩu, chức năng thêm/bỏ sản phẩm yêu thích, ` chức năng tương ứng`, chat theo sản phẩm — ngoài phạm vi WebClient/WebAdmin.
- **Kiểm thử tải / chịu tải lớn (Load / Stress Test) & bảo mật chuyên sâu (Penetration Test):** Ngoài phạm vi đồ án trên môi trường local + cơ sở dữ liệu Free.
- **Sửa lỗi và kiểm thử hồi quy lượt L2 (`DOC-01` Q4):** Nhóm chỉ phát hiện và ghi nhận lỗi (không sửa mã nguồn nên không có L2).
- **YC chưa chạy ở `DOC-06`:** `0` YC chưa chạy; 2 YC `Phi chức năng` (`YC-211`, `YC-518`) không tạo TC riêng như đã giải trình ở `DOC-06`.

---

## 4. Tổng hợp số liệu (từ `DOC-05` / `OMNI-811`)

| Chỉ số | Giá trị thực tế | Kế hoạch (`DOC-03` mục 12) | Đánh giá |
|---|---|---|---|
| Tỷ lệ phủ AC (`AC có TC / tổng AC`) | `126 / 126` (`100%`) | `100%` | **Đạt** |
| Tổng số Ca kiểm thử (`TC`) | `164` | `≥ 60` | **Vượt mục tiêu** |
| Tỷ lệ TC đã chạy L1 | `164 / 164` (`100%`) | `≥ 95%` | **Đạt** |
| Ca ưu tiên Cao đã chạy | `128 / 128` (`100%`) | `100%` | **Đạt** |
| Kết quả thực thi (`Đạt / Không đạt / Bị chặn`) | `127 / 37 / 0` (`77,44%` Đạt) | — | Hoàn tất 100%, 0 Bị chặn |
| Bug hợp lệ còn mở (`CONFIRMED`) | `26 / 26` (`100%`) | `100%` ca Không đạt có Bug | **Đạt** |
| Mật độ lỗi (`Bug / YC`) | `0,277` Bug/YC | — | Cao nhất ở C3 (`0,lỗi xử lý hệ thống`) & C6 (`0,444`) |
| Chỉ số nghiêm trọng (`DSI`) | `2,69 / 4,00` | — | Mức rủi ro cao |
| Phủ nhánh trung bình hộp trắng (`WB-F01`–`05`) | `99,69%` | `≥ 80%` | **Vượt mục tiêu** |
| Tự động hoá Selenium (`B12`) | `103 / 164` (`62,80%`, 12 KBA) | Ổn định 5/5 lần | **Đạt** (`OMNI-CY-5`: `14/14`) |

---

## 5. Phân bố lỗi

- **Theo Cụm × Severity (`26` Bug `CONFIRMED`):**
 - `C3`: **7 Bug** (`2 Nghiêm trọng`, `2 Cao`, `3 Trung bình` — mật độ `0,lỗi xử lý hệ thống` Bug/YC, cao nhất hệ thống).
 - `C6`: **4 Bug** (`1 Nghiêm trọng`, `2 Cao`, `1 Trung bình` — mật độ `0,444` Bug/YC).
 - `C5`: **4 Bug** (`1 Nghiêm trọng`, `2 Cao`, `1 Thấp` — mật độ `0,222` Bug/YC).
 - `C1`: **3 Bug** (`2 Cao`, `1 Trung bình` — `0,120`).
 - `C2`: **3 Bug** (`2 Cao`, `1 Trung bình` — `0,273`).
 - `C7`: **3 Bug** (`1 Nghiêm trọng`, `2 Thấp` — `0,333`).
 - `C4`: **2 Bug** (`1 Cao`, `1 Trung bình` — `0,250`).
- **Theo Kỹ thuật thiết kế:** **Đoán lỗi (Error Guessing)** phát hiện nhiều nhất (`19` lượt), tiếp theo là **Chuyển trạng thái** (`11` lượt), **Bảng quyết định** (`6`), **Lớp tương đương** (`5`), **Biên & tương đương** (`4`), **Giá trị biên** (`3`).

---

## 6. Ba lỗi đáng chú ý nhất (giá trị học tập cao)

1. **`[BUG-304]` (`OMNI-765`, Nghiêm trọng) – Giả mạo phí vận chuyển & số tiền giảm giá lưu đơn 0₫ trên chức năng đặt hàng:**
 - *Kỹ thuật tìm ra:* Đoán lỗi + Kiểm thử hộp trắng (`WB-F02-14`).
 - *Vì sao dễ bỏ sót:* Nếu chỉ test qua giao diện WebClient bình thường, FE gửi đúng phí ship và giảm giá nên không bao giờ lộ lỗi; chỉ khi gọi trực tiếp dịch vụ hệ thống giả mạo payload mới phát hiện backend tin thẳng tham số từ client.
2. **`[BUG-602]` (`OMNI-802`, Nghiêm trọng) – chức năng nâng cấp VIP lộ `password` hash mã hoá mật khẩu & không chặn vai `shipper`:**
 - *Kỹ thuật tìm ra:* Đoán lỗi + Kiểm thử phân quyền dịch vụ hệ thống (`TC-603`).
 - *Vì sao dễ bỏ sót:* Giao diện trang hồ sơ cá nhân không hiển thị trường `password` và ẩn nút với `shipper`; chỉ khi soi raw dữ liệu phản hồi response và gọi dịch vụ hệ thống bằng phiên đăng nhập nhân viên mới phát hiện rò rỉ hash mật khẩu.
3. **`[BUG-702]` (`OMNI-806`, Nghiêm trọng) – chức năng đánh giá sản phẩm cho phép IDOR (đánh giá đơn của người khác), vai `shipper` và đơn chưa hoàn thành:**
 - *Kỹ thuật tìm ra:* Chuyển trạng thái + Đoán lỗi (`TC-707`, `TC-708`).
 - *Vì sao dễ bỏ sót:* Giao diện trang chi tiết đơn hàng đã ẩn nút `"Viết đánh giá"` ở đơn chưa hoàn thành, tạo cảm giác an toàn giả tạo trong khi dịch vụ hệ thống backend hoàn toàn thiếu kiểm tra quyền sở hữu đơn và trạng thái `completed`.

---

## 7. Lỗi đang mở và rủi ro nếu phát hành

Tất cả **26/26 Bug hợp lệ** hiện đều ở trạng thái **`CONFIRMED`** (mở, chưa sửa theo Q4). Nếu phát hành ngay, hệ thống đối mặt rủi ro trực tiếp:
- **Rủi ro tài chính & gian lận (5 Bug Nghiêm trọng):** `BUG-304` (mua hàng 0₫), `BUG-307` (bán vượt tồn kho / không trừ tồn kho), `BUG-504` (shipper hoàn tất đơn đã hủy/pending làm sai lệch doanh thu), `BUG-602` (lộ hash mật khẩu & nâng VIP trái vai), `BUG-702` (IDOR tạo đánh giá giả mạo).
- **Rủi ro trải nghiệm & tính đúng đắn (11 Bug Cao):** Lệch tổng tiền `20k–100k` giữa trang thanh toán và trang danh sách đơn hàng cho VIP (`BUG-303`, `603`, `604`), rò rỉ giỏ hàng bộ nhớ trình duyệt giữa các tài khoản (`BUG-301`), thiếu phân quyền giao diện WebAdmin (`BUG-202`), tài khoản bị khoá/hạ vai vẫn dùng được phiên cũ (`BUG-102`, `103`).

---

## 8. Đánh giá tiêu chuẩn hoàn thành (`DOC-03` mục 12)

| # | Tiêu chí hoàn thành (`DOC-03` mục 12) | Thực tế | Kết luận |
|---|---|---|---|
| 1 | 100% ca ưu tiên Cao đã chạy | `128 / 128` (`100%`) | **Đạt** ✅ |
| 2 | Từ 95% tổng ca đã chạy | `164 / 164` (`100%`) | **Đạt** ✅ |
| 3 | 100% ca Không đạt có Bug hoặc ghi lý do | `37 / 37` ca Không đạt đã gắn `26` Bug | **Đạt** ✅ |
| 4 | Mọi Bug Nghiêm trọng có bằng chứng & Test Lead xác nhận | `5 / 5` Bug Nghiêm trọng có ảnh + `CONFIRMED` | **Đạt** ✅ |
| 5 | Phủ nhánh trung bình bộ hàm hộp trắng ≥ 80% | `99,69%` (`WB-F01`–`WB-F05`) | **Đạt** ✅ |

---

## 9. Vùng nghi ngờ còn lỗi

- **Luồng đồng thời (Concurrency / Race Condition):** Chưa kiểm thử nhiều người dùng đặt cùng 1 biến thể `stock = 1` đồng thời hoặc dùng chung 1 mã voucher giới hạn lượt (`usage_limit`) cùng lúc.
- **Bảo mật phiên & phiên đăng nhập:** Các dịch vụ hệ thống khác ngoài ` chức năng tương ứng hồ sơ cá nhân và chức năng giao hàng của shipper có thể vẫn chưa kiểm tra trạng thái hoạt động tài khoản thời gian thực (tương tự `BUG-102`, `BUG-103`).
- **Hiệu năng dưới tải cao:** `TC-325` (`BUG-306`) đã ghi nhận chức năng đặt hàng mất trung bình `3.858,8 ms` vượt ngưỡng `2.000 ms` ngay cả khi chỉ có 1 người dùng local.

---

## 10. Kết luận và kiến nghị phát hành

**Trong phạm vi đã kiểm thử với tiêu chuẩn đã đặt (`DOC-03`), quy trình kiểm thử đạt 5/5 tiêu chuẩn hoàn thành, nhưng chất lượng sản phẩm OmniMart CHƯA ĐẠT ngưỡng để phát hành chính thức; các vùng chưa kiểm thử (Mobile App, tải cao, đồng thời) còn là rủi ro chưa biết.**

- **Kiến nghị phát hành có điều kiện:**
 - **Bắt buộc vá trước khi phát hành (Blocker):** Toàn bộ **5 Bug Nghiêm trọng** (`OMNI-716`, `765`, `802`, `806`, `809`) và nhóm Bug Cao về lệch tiền thanh toán / phân quyền (`OMNI-718`, `719`, `764`, `769`, `770`, `803`, `804`, `808`).
 - **Khuyến nghị vá ở đợt kế tiếp:** 7 Bug Trung bình và 3 Bug Thấp (validate đầu vào, badge chat, hiển thị chi tiết đơn).
 - Sau khi vá cần chạy lại kiểm thử hồi quy lượt **L2** trên toàn bộ 37 ca Không đạt và bộ Selenium `KBA-01`–`05`.

---

## 11. Đánh giá công cụ tự động & Phân tích phạm vi Tự động hoá (103 Auto / 61 Manual)

- **Kiểm thử hộp trắng (`Jest + Supertest`, B7):** Chạy nhanh, ổn định, đo phủ nhánh đạt **`99,69%`** trên 5 hàm (`WB-F01`–`05`), phát hiện sớm các lỗ hổng logic cốt lõi (``, ``, ``, ``, ``, ``, ``).
- **Kiểm thử E2E (`Selenium WebDriver Python + pytest + POM`, B12):** Tuân thủ `10/10` quy tắc Page Object Model (`B12d`), bao phủ trọn vẹn **`103 / 164` ca (`62,80%`)** gồm 5 KBA cốt lõi (`OMNI-758`–`762`, 14 ca chạy lặp 5/5 lần đạt ổn định 100%) và 7 KBA mở rộng (`OMNI-814`–`820`, 89 ca; lượt quét full 103 ca đạt `83/103` Passed trong `13m 08s`, bắt đúng 9 lỗi sản phẩm thật).

### Bảng phân tích phạm vi tự động hoá theo cụm (164 TC trên Jira `OMNI`)

| Cụm | Tổng TC | Tự động hoá được (`Có` – Selenium) | Thủ công / dịch vụ hệ thống (`Không`) | Bộ KBA tương ứng trên Jira |
|---|---:|---:|---:|---|
| **C1** | 39 | **23** | 16 | `KBA-01` (`OMNI-758`), `KBA-06` (`OMNI-814`) |
| **C2** | 18 | **15** | 3 | `KBA-02` (`OMNI-759`), `KBA-07` (`OMNI-815`) |
| **C3** | 25 | **14** | 11 | `KBA-03` (`OMNI-760`), `KBA-08` (`OMNI-816`) |
| **C4** | 20 | **15** | 5 | `KBA-04` (`OMNI-761`), `KBA-09` (`OMNI-817`) |
| **C5** | 31 | **17** | 14 | `KBA-05` (`OMNI-762`), `KBA-10` (`OMNI-818`) |
| **C6** | 15 | **12** | 3 | `KBA-11` (`OMNI-819`) |
| **C7** | 15 | **7** | 8 | `KBA-12` (`OMNI-820`) |
| **CHUNG** | 1 (`TC-000`) | **0** | 1 | — |
| **Tổng cộng** | **164** | **103 (`62,80%`)** | **61 (`37,20%`)** | **12 KBA (`OMNI-758`–`762`, `814`–`820`) · Cycle `OMNI-CY-5`** |

- **Lý do 61 ca (`37,20%`) giữ ở nhóm thủ công / dịch vụ hệ thống:** Gồm `TC-000` (smoke môi trường) và 60 ca gọi dịch vụ hệ thống trực tiếp bằng PowerShell, giả mạo payload/IDOR, kiểm tra phản hồi dữ liệu phản hồi thô (như lộ `password` hash), upload tệp hoặc đo hiệu năng — không phù hợp chạy qua Selenium UI.
- **Chiến lược phân tầng L1 (Baseline) và L2+ (Hồi quy):**
 - **Lượt L1 (`OMNI-CY-4`):** Chạy thủ công đầy đủ **`164 / 164` ca** để thiết lập mốc cơ sở (*baseline*), quan sát trực quan UI/UX/toast ngoài kịch bản, thu thập đầy đủ ảnh bằng chứng cho `26` Bug và làm chuẩn đối chiếu (*test oracle*) cho bộ Selenium.
 - **Từ lượt hồi quy L2 trở đi (sau khi dev sửa lỗi):** Áp dụng tách phạm vi — chạy tự động **`103` ca UI bằng Selenium (`OMNI-CY-5`)** và chỉ chạy tay **`61` ca dịch vụ hệ thống/đặc thù** (cùng xác minh lại các Bug đã sửa), giúp **giảm `62,80%` công sức kiểm thử hồi quy** mà vẫn giữ nguyên độ phủ `100%`.

---

## 12. Điều sẽ làm khác ở dự án sau

- **Bật và dùng AIO Tests làm trung tâm quản lý thực thi ngay từ đầu (G0.6)** để tránh mất công chuyển đổi song song ở `G0.8` và bấm *Create Defect* trực tiếp từ Cycle cho báo cáo thời gian thực.
- **Mỗi thành viên dùng 1 CSDL cơ sở dữ liệu độc lập hoàn toàn** thay vì dùng chung ở giai đoạn cuối (tránh tình trạng đơn `completed` đã bị đánh giá sẵn gây chặn `TC-701`, `702` và tránh đổi trạng thái đơn chéo nhau).
- **Chốt giờ làm ngoài ngay từ tuần đầu** để chỉ số `Bug/giờ` phản ánh đầy đủ cả công sức thiết kế và quản trị.

---

## 13. Phụ lục

- **Jira Space:** `https:/ chức năng tương ứng.atlassian.net` (Project `OMNI`, Scrum board 37).
- **AIO Tests Cycles:** `OMNI-CY-4` (*L1 - Thực thi toàn hệ thống OmniMart*, 164 ca thủ công) · `OMNI-CY-5` (*B12 - Selenium Automation*, 14 ca tự động).
- **Bộ lọc JQL chuẩn:**
 - Lỗi đang mở: `project = OMNI AND type = "Bug" AND status NOT IN ("DUPLICATE", "NOT A BUG", "REJECTED")`
 - Lỗi Nghiêm trọng: `project = OMNI AND type = "Bug" AND "Severity" = "Nghiêm trọng"`
 - Ca Không đạt L1: `project = OMNI AND type = "Lần chạy" AND "Kết quả chạy" = "Không đạt"`
- **Đường dẫn mã tự động & công cụ:**
 - Selenium POM: `HoSo_N07/kichban_tu_dong/selenium/`
 - Hộp trắng Jest: `OmniMart_BTL-main/
 - Công cụ Jira/AIO: 

---

## Bảng đối chiếu số liệu cuối tệp

| Mục | Số liệu | Nguồn trên Jira `OMNI` |
|---|---|---|
| Tổng work item | `753` (trước `DOC-07`) | Snapshot `HoSo_N07/jira/snapshot/latest/` |
| Story / AC / Phủ AC | `29 US` · `126/126 AC (100%)` | `[DOC-06]` (`OMNI-812`) |
| Yêu cầu / Kịch bản / Ca kiểm thử | `94 YC` · `71 KB` · `164 TC` | `[DOC-05]` (`OMNI-811`), `[DOC-06]` (`OMNI-812`) |
| Thực thi L1 | `164/164` (`127 Đạt`, `37 Không đạt`, `0 Bị chặn` · `77,44%`) | `Lần chạy` (`OMNI-615`–`800`), `[DOC-05]` (`OMNI-811`) |
| Bug hợp lệ | `26/26 CONFIRMED` (`5 Nghiêm trọng`, `11 Cao`, `7 Trung bình`, `3 Thấp`, `DSI = 2,69`) | `Bug` (`OMNI-710`–`810`) |
| Hộp trắng (B7) | `5` hàm `WB-F01`–`05`, phủ nhánh TB `99,69%` | `OMNI-605`–`609` |
| Selenium (B12) | `12` KBA (`103/164` = `62,80%`: 5 KBA core 5/5 ổn định + 7 KBA mở rộng `83/103` Passed) | `OMNI-758`–`762`, AIO `OMNI-CY-5` |
| Rủi ro | `8` RR (`RR-01`–`08`) đã giảm điểm sau L1 (`3–5` điểm) | `OMNI-242`–`249` |