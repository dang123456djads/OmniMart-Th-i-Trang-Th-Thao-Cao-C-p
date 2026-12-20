# 📘 HƯỚNG DẪN HIỂU TOÀN BỘ DỰ ÁN KIỂM THỬ OMNIMART – NHÓM 07 (TỪ 0% ĐẾN 100%)

> **Dành cho ai?** Người chưa từng học hoặc chưa rành môn Kiểm thử phần mềm và đang ở mức **0%** về dự án này.  
> **Mục tiêu:** Đọc xong trong 10–15 phút là hiểu trọn vẹn **dự án này là gì, hoạt động ra sao, từng công cụ dùng để làm gì, số liệu từ đâu ra**, và tự tin trả lời mọi câu hỏi khi thuyết trình/bảo vệ.

---

## PHẦN 1. TÓM TẮT TRONG 60 GIÂY (BỨC TRANH TOÀN CẢNH)

Hãy tưởng tượng một công ty vừa lập trình xong một trang web bán đồ thể thao tên là **OmniMart** (giống Shopee/Tiki thu nhỏ). Trước khi cho khách hàng thật vào mua sắm, công ty thuê **Nhóm 07 (5 người)** làm **đội kiểm thử độc lập (QA/QC)** để "soi lỗi" toàn bộ hệ thống.

- **Nhiệm vụ của nhóm:** Không lập trình tính năng mới, **không sửa code** — chỉ kiểm tra kỹ lưỡng mọi ngóc ngách của trang web, ghi nhận toàn bộ bằng chứng lỗi lên hệ thống quản lý **Jira**, đo đạc chất lượng và đưa ra kết luận: **Hệ thống đã đủ an toàn để ra mắt hay chưa?**
- **Kết quả đạt được:**
  - Thiết kế và chạy thử **164 ca kiểm thử** phủ **100%** toàn bộ tính năng.
  - Tự động hoá **103/164 ca (62,8%)** bằng robot **Selenium** và kiểm tra sâu mã nguồn tính tiền bằng **Jest** (độ phủ nhánh **99,69%**).
  - Phát hiện và xác nhận **26 lỗi thật (Bug)** — trong đó có **5 lỗi cực kỳ nguy hiểm** (như: khách có thể gian lận mua hàng **0 đồng**, lộ mật khẩu đã mã hoá, shipper hoàn tất được cả đơn đã huỷ…).
- **Kết luận cuối cùng:** Đợt kiểm thử đã **hoàn thành 100% (`13/13` tiêu chí)**, nhưng **HỆ THỐNG CHƯA ĐỦ ĐIỀU KIỆN PHÁT HÀNH NGAY** cho đến khi đội lập trình vá xong ít nhất 5 lỗi Nghiêm trọng này.

---

## PHẦN 2. HỆ THỐNG ĐƯỢC KIỂM THỬ (OMNIMART) LÀ GÌ?

**OmniMart** gồm **3 phần** chạy phối hợp với nhau:
1. **WebClient (Trang cho khách mua hàng — cổng `:5174`):** Xem sản phẩm, tìm kiếm, bỏ vào giỏ hàng, chọn địa chỉ, áp mã giảm giá (voucher), đặt hàng, nâng cấp thành viên VIP, đánh giá sản phẩm, nhắn tin hỗ trợ CSKH.
2. **WebAdmin (Trang cho nhân viên quản trị — cổng `:5173`):** Dành cho 4 vai trò nội bộ: **Admin** (toàn quyền), **Thủ kho** (quản lý sản phẩm/tồn kho/đơn), **CSKH** (chat hỗ trợ & xử lý đơn), **Shipper** (nhận đơn và giao hàng).
3. **Backend API + Cơ sở dữ liệu Supabase (cổng `:3000`):** "Bộ não" phía sau xử lý tính tiền, kiểm tra đăng nhập, phân quyền và lưu toàn bộ dữ liệu đơn hàng/tài khoản.

> **Lưu ý phạm vi:** Trong mã nguồn gốc có thêm một thư mục *Mobile App*, nhưng phạm vi bài tập của nhóm **chỉ kiểm thử WebClient, WebAdmin và Backend API phục vụ Web** (không kiểm thử Mobile App, không sửa code).

---

## PHẦN 3. TỪ ĐIỂN "GIẢI NGỐ" 15 THUẬT NGỮ CHUYÊN NGÀNH

Đừng sợ các từ tiếng Anh — bản chất chúng cực kỳ đơn giản nếu ví von với việc **kiểm tra một chiếc ô tô trước khi bán**:

| # | Thuật ngữ | Hiểu nôm na bằng đời thường | Trong dự án OmniMart N07 |
|---|---|---|---|
| 1 | **Jira** | Cuốn sổ cái điện tử khổng lồ để ghi chép mọi đầu việc, không ai làm mất hay sửa lén được. | Space `OMNI` tại `nhom6dacntt.atlassian.net` chứa **762 phiếu** (`work items`). |
| 2 | **Work Item (Phiếu)** | Một tờ phiếu công việc trên Jira. Có nhiều loại phiếu khác nhau: phiếu Yêu cầu, phiếu Ca kiểm thử, phiếu Lỗi, phiếu Tài liệu… | Tổng **762 phiếu** thuộc 16 loại phiếu khác nhau. |
| 3 | **Epic** | **Chương lớn** / phân hệ chính của hệ thống (ví dụ: Hệ thống phanh, Động cơ, Nội thất). | **7 Epic (`C1`–`C7`)**: Tài khoản, Sản phẩm, Giỏ & Đặt hàng, Voucher, Đơn hàng, VIP, Đánh giá & Chat. |
| 4 | **User Story & AC** | **Câu chuyện người dùng** (*"Là khách hàng, tôi muốn áp mã giảm giá để mua rẻ hơn"*) kèm **AC** (*Tiêu chí chấp nhận* — danh sách điều kiện cụ thể để coi là đạt). | **29 Story** và **126 AC** (đã phủ **126/126 = 100%**). |
| 5 | **Yêu cầu (`YC` / Req)** | Bản đặc tả kỹ thuật chi tiết từng quy tắc nhỏ (mịn hơn Story), có ghi rõ nguồn gốc (*Có tài liệu / Đã kiểm chứng / Phỏng đoán*). | **94 YC** (gồm 91 YC chức năng + 3 YC phi chức năng về tốc độ/bảo mật). |
| 6 | **Ca kiểm thử (`TC`)** | **Một bài kiểm tra cụ thể** gồm 3 phần: *Chuẩn bị gì → Bấm các bước nào → Kỳ vọng hệ thống phải làm gì*. | **164 TC** (`TC-000` khởi động + `163` TC nghiệp vụ). |
| 7 | **Lần chạy (`Lần chạy` / Test Run)** | **Biên bản 1 lần mang bài `TC` đi chạy thật**, ghi rõ kết quả: **Đạt (Passed)**, **Không đạt (Failed)** hay **Bị chặn (Blocked)** kèm ảnh chụp màn hình. | **165 Lần chạy L1** (chạy đủ 164/164 TC; riêng `TC-000` chạy trên 2 máy). |
| 8 | **Bug (Lỗi)** | Khi chạy `TC` mà kết quả thực tế **sai khác** với kỳ vọng → mở 1 phiếu Bug kèm ảnh chụp, các bước tái hiện và độ nghiêm trọng. | **26 Bug** hợp lệ (nhiều TC lỗi cùng 1 nguyên nhân được gom về 1 Bug). |
| 9 | **Severity vs Priority** | **Severity** = lỗi nguy hiểm cỡ nào (*Nghiêm trọng, Cao, Trung bình, Thấp*). **Priority** = cần sửa gấp cỡ nào (*Highest → Low*). | 26 Bug gồm: **5 Nghiêm trọng, 11 Cao, 7 Trung bình, 3 Thấp**. |
| 10 | **Triage & `CONFIRMED`** | Sau khi Tester báo lỗi (`NEW`), **Test Lead** sẽ kiểm tra lại xem có đúng là lỗi thật không. Nếu đúng → bấm duyệt thành **`CONFIRMED`**. | **26/26 Bug đều `CONFIRMED`** (`0` lỗi bị từ chối/nhầm lẫn). |
| 11 | **Kiểm thử Hộp đen (Black-box)** | Kiểm tra từ **bên ngoài** như người dùng thật (bấm nút trên web, gửi dữ liệu vào API), không cần quan tâm bên trong viết code kiểu gì. | Toàn bộ **164 TC** lượt L1. |
| 12 | **Kiểm thử Hộp trắng (White-box)** | **Mở nắp ca-pô soi thẳng vào từng dòng code** `if / else` bên trong để đảm bảo mọi nhánh tính toán đều được test. | **5 hàm Backend (`WB-F01`–`05`)** viết bằng **Jest**, đạt **99,69%** độ phủ nhánh. |
| 13 | **Kiểm thử tự động (Automation / Selenium)** | Viết **robot (code Python)** tự mở trình duyệt Chrome, tự bấm nút, tự gõ chữ và tự chấm Đạt/Không đạt thay cho người. | **12 kịch bản (`KBA-01`–`12`)** tự động hoá **103/164 TC (62,8%)**. |
| 14 | **AIO Tests** | Ứng dụng cài thêm vào Jira chuyên để gom Test Case thành **Cycle** (đợt chạy) và vẽ biểu đồ tiến độ đẹp mắt. | **2 Cycle**: `OMNI-CY-4` (164 ca L1) và `OMNI-CY-5` (103 ca Selenium). |
| 15 | **Reporter vs Assignee** | **`Reporter`** = tài khoản bấm nút tạo phiếu trên Jira. **`Assignee`** = người thực sự chịu trách nhiệm làm phiếu đó. | Luôn xem đóng góp theo **`Assignee`** (và `User Assignment` / `Owner` trên AIO). |

---

## PHẦN 4. DÒNG CHẢY TỪ A → Z: DỰ ÁN VẬN HÀNH NHƯ THẾ NÀO?

Toàn bộ dự án đi theo một đường ống cực kỳ logic gồm **6 tầng từ trên xuống dưới** (không bỏ bước, mọi thứ đều móc nối truy vết được với nhau):

```mermaid
flowchart TD
    E["Tầng 1: 7 Epic (7 phân hệ C1–C7)"] --> S["Tầng 2: 29 User Story (126 AC) & 94 Yêu cầu (YC)"]
    S --> K["Tầng 3: Phân tích đầu vào (EP, BVA, Bảng QĐ, Trạng thái) & 71 Kịch bản (KB)"]
    K --> TC["Tầng 4: 164 Ca kiểm thử (TC) — phủ 100% AC"]
    TC --> L1["Tầng 5a: Chạy tay L1 (165 Lần chạy) -> 127 Đạt / 37 Không đạt"]
    TC --> AUTO["Tầng 5b: Robot Selenium (12 KBA = 103 ca tự động)"]
    S --> WB["Tầng 5c: Hộp trắng Backend Jest (5 hàm = 99,69% phủ nhánh)"]
    L1 --> BUG["Tầng 6: 26 Bug CONFIRMED + 9 Tài liệu DOC + Dashboard"]
    AUTO --> BUG
    WB --> BUG
```

### Tại sao lại có song song cả `User Story` lẫn `Yêu cầu (YC)`?
- **`User Story` (`29` Story, `126` AC):** Nhìn từ góc độ **người dùng & quản lý Agile** (*"Khách muốn đặt hàng"*), mỗi Story gom 3–6 tiêu chí chấp nhận lớn.
- **`Yêu cầu (YC)` (`94` YC):** Tách **mịn hơn** ở góc độ **kỹ thuật & kiểm thử** (mỗi quy tắc nhỏ 1 phiếu riêng, có cả 3 yêu cầu phi chức năng về tốc độ/bảo mật và đánh dấu nguồn gốc kiểm chứng).
- Hai loại này **bổ trợ nhau**: `Story` để quản lý bức tranh nghiệp vụ, `YC` để gắn liên kết chính xác tới từng `TC` và `Bug`.

### Nhóm dùng kỹ thuật gì để nghĩ ra 164 Ca kiểm thử (chứ không đoán mò)?
Nhóm áp dụng **5 kỹ thuật thiết kế hộp đen kinh điển**:
1. **Phân vùng tương đương (EP):** Thay vì thử 1.000 email sai, chỉ cần chia thành nhóm hợp lệ / sai định dạng / trùng email rồi chọn đại diện mỗi nhóm.
2. **Phân tích giá trị biên (BVA):** Lỗi hay trốn ở "mép ranh giới" — ví dụ đơn hàng **miễn phí ship từ 500.000₫** → nhóm thử đúng `499.999₫`, `500.000₫`, `500.001₫`; đánh giá sao `1–5` → thử `0`, `1`, `5`, `6`.
3. **Bảng quyết định (Decision Table):** Kết hợp nhiều điều kiện cùng lúc — ví dụ: *Khách VIP còn hạn / hết hạn × Có áp Voucher / Không × Đơn trên / dưới 500k*.
4. **Chuyển trạng thái (State Transition):** Kiểm tra vòng đời đơn hàng (`Chờ xử lý → Đang giao → Hoàn tất` hoặc `Đã huỷ`) — thử nhảy cóc hoặc hoàn tất đơn đã huỷ → **bắt sống lỗi `BUG-504`!**
5. **Đoán lỗi (Error Guessing):** Dùng kinh nghiệm giả lập hành vi gian lận — ví dụ sửa gói tin API đặt hàng thành `shipping_fee = 0`, `discount_amount = 999999` → **bắt sống lỗi `BUG-304` mua hàng 0 đồng!** *(Đây là kỹ thuật tìm ra nhiều lỗi nhất: 19 lượt).*

---

## PHẦN 5. BA "MŨI GIÁP CÔNG" KIỂM THỬ CỦA NHÓM

Tại sao dự án lại làm cùng lúc **Chạy tay**, **Jest** và **Selenium**? Vì mỗi phương pháp bắt được một kiểu lỗi khác nhau:

| Mũi kiểm thử | Công cụ | Phạm vi | Kết quả thực tế | Điểm mạnh riêng |
|---|---|---|---|---|
| **1. Kiểm thử thủ công (Manual – L1)** | Trình duyệt Chrome + gọi API trực tiếp | **164 / 164 TC** (`100%`) | `127` Đạt (`77,44%`), `37` Không đạt (`22,56%`), `0` Bị chặn → **26 Bug `CONFIRMED`** | Linh hoạt, phát hiện được lỗi giao diện, lỗi logic phức tạp và các lỗ hổng bảo mật/API tinh vi. |
| **2. Kiểm thử hộp trắng (White-box)** | **Jest + Supertest** (Node.js) | **5 hàm cốt lõi** (`WB-F01`–`05`: áp voucher, đặt hàng, shipper nhận/hoàn tất đơn, đổi trạng thái đơn) | Phủ nhánh trung bình **`99,69%`** (`4/5` hàm đạt **100%**), có báo cáo `coverage_lcov.zip` | Soi tận từng nhánh `if/else` trong code Backend, chứng minh không bỏ sót nhánh xử lý tiền/tồn kho nào. |
| **3. Kiểm thử tự động (Automation)** | **Python + pytest + Selenium** (mô hình Page Object – POM) | **103 / 164 TC (`62,8%`)** chia thành 12 `KBA`:<br>• Bộ cốt lõi `KBA-01`–`05` (`14` ca)<br>• Bộ mở rộng `KBA-06`–`12` (`89` ca) | • Bộ cốt lõi: **5/5 lần chạy đạt 100% (`Ổn định`)**, cài mới từ `.venv` sạch chạy `14/14 passed`<br>• Toàn bộ 103 ca: `83 Passed / 20 Failed` (`4 Defects`) | Chạy lặp lại siêu nhanh mỗi khi Dev sửa code sau này (**kiểm thử hồi quy**). 61 ca còn lại giữ chạy tay vì thuộc loại đo hiệu năng, tải file hoặc thao tác đặc thù không nên tự động hoá. |

---

## PHẦN 6. BẢN ĐỒ CÔNG CỤ: MỖI MỤC TRÊN JIRA & AIO TESTS DÙNG ĐỂ LÀM GÌ?

Khi mở trang Jira `https://nhom6dacntt.atlassian.net` của nhóm, bạn sẽ thấy **5 khu vực chính**:

### 1. Mục `List` & `Backlog` (Kho hồ sơ chính thức — `762` phiếu)
- Chứa toàn bộ **762 work items** đã được đánh mã quy chuẩn `[YC-...]`, `[US-...]`, `[TC-...]`, `[BUG-...]`, `[DOC-...]`.
- **Trạng thái hiện tại:**
  - **`736 / 736` phiếu không phải Bug** (Yêu cầu, Story, TC, Lần chạy, KBA, Tài liệu…) đã ở trạng thái **`Done`** vì nhóm đã làm xong hoàn toàn.
  - **`26 / 26` phiếu Bug** giữ nguyên trạng thái **`CONFIRMED`** (chưa đóng `Done`) vì đây là **26 lỗi thật đang mở chờ Dev sửa**!

### 2. Mục `Board` (`Sprint 1 – Kiểm thử L1 OmniMart`)
- Hiển thị gọn **35 phiếu quan trọng nhất** để theo dõi nhanh: **26 Bug** nằm ở cột **`Confirmed`** (việc cần Dev xử lý) và **9 Tài liệu `DOC`** nằm ở cột **`Done`** (sản phẩm đã bàn giao). Không đổ cả 700 phiếu cũ lên Board để tránh rối bảng.

### 3. Mục `Filters` (4 bộ lọc 1 chạm)
- **`Lỗi đang mở` (`26`):** Toàn bộ 26 Bug đang mở.
- **`Lỗi Nghiêm trọng` (`5`):** Chỉ lọc 5 lỗi nguy hiểm nhất.
- **`Lỗi không hợp lệ` (`0`):** Chứng minh nhóm lọc lỗi chuẩn, không có Bug rác/trùng.
- **`Ca Không đạt L1` (`37`):** Toàn bộ 37 Lần chạy bị Failed (phiếu đã `Done` vì việc *chạy test* đã xong, còn kết quả chạy của nó là `Không đạt`).

### 4. Mục `AIO Tests` (Quản lý đợt chạy trực quan)
- **Tab `Cases` (`267` ca):** Gồm **`164` ca Manual** (`[TC-...]`, đã gán `Owner` đúng 5 thành viên) + **`103` ca Selenium** (`test_TC_...`, `Automation Owner = Hà Doãn Quân`). Hai bộ này phục vụ 2 mục đích khác nhau (chạy tay vs chạy tự động) nên nằm tách biệt, không phải trùng lặp nhầm lẫn.
- **Tab `Cycles` (2 đợt chạy):**
  - **`OMNI-CY-4`** (*L1 – Thực thi toàn hệ thống*): `164/164` (`127 Passed`, `37 Failed`, `0 Blocked`, **`26 Defects`**), gán đủ 5 thành viên.
  - **`OMNI-CY-5`** (*B12 – Selenium Automation*): `103/103` (`83 Passed`, `20 Failed`, **`4 Defects`**, chạy trong `14m 21s`).

### 5. Mục `Dashboard` (`OmniMart N07 – Tổng quan kiểm thử`)
Mở 1 trang duy nhất là nhìn thấy **toàn bộ sức khỏe dự án** qua 6 bảng biểu (mô hình kết hợp AIO Tests + Jira thuần):
- **Tầng trên (Tiến độ chạy test từ AIO Tests):** Biểu đồ `OMNI-CY-4` chia theo **5 thành viên** + Biểu đồ `OMNI-CY-5` Selenium (`103` ca).
- **Tầng giữa (Phân tích rủi ro Bug từ Jira):** Bảng 2 chiều `Severity × Status` (`5 Nghiêm trọng, 11 Cao, 7 Trung bình, 3 Thấp`) + Biểu đồ tròn phân bổ lỗi theo phân hệ/loại lỗi (`Labels`).
- **Tầng dưới (Danh sách bấm xem ngay):** Bảng ghim riêng **`5` Lỗi Nghiêm trọng** + Bảng **`26` Lỗi đang mở**.

### 6. Bảng tra cứu 9 Tài liệu chính thức (`DOC-00` → `DOC-08`)
Muốn xem chi tiết nội dung nào trên Jira, chỉ cần mở đúng phiếu `DOC` tương ứng:

| Mã | Key Jira | Tên tài liệu | Bên trong có gì? |
|---|---|---|---|
| **DOC-00** | `OMNI-68` | Chốt cấu hình dự án | Quy ước làm việc, cấu hình Jira và AIO Tests của nhóm. |
| **DOC-01** | `OMNI-67` | Câu hỏi làm rõ phạm vi | Chốt ranh giới (không test Mobile App, không sửa code…). |
| **DOC-02** | `OMNI-334` | Đặc tả yêu cầu tổng hợp | Tập hợp bức tranh 94 yêu cầu của hệ thống. |
| **DOC-03** | `OMNI-250` | Kế hoạch kiểm thử (Test Plan) | Chiến lược, phân công, 8 rủi ro, tiêu chuẩn dừng kiểm thử *(tạo sớm hơn TC đầu tiên 54 phút theo đúng quy trình)*. |
| **DOC-04** | `OMNI-614` | Thủ tục thực thi L1 | Hướng dẫn chuẩn cách chạy test, chụp ảnh bằng chứng, ghi log. |
| **DOC-05** | `OMNI-811` | Chỉ số kiểm thử (Test Metrics) | Toàn bộ công thức & con số đo lường (`Pass rate`, `DSI`, mật độ lỗi, độ phủ hộp trắng & tự động hoá). |
| **DOC-06** | `OMNI-812` | Ma trận truy vết (RTM) | Chứng minh **126/126 AC (100%)** và **29/29 Story** đều có TC kiểm tra. |
| **DOC-07** | `OMNI-813` | Báo cáo tổng kết kiểm thử | Bản báo cáo toàn diện nhất gửi lãnh đạo/giảng viên (kết luận Go/No-Go). |
| **DOC-08** | `OMNI-821` | Danh mục kiểm tra hồ sơ | Bảng tự chấm cổng nộp bài D9: đạt **13/13 tiêu chí (100%)**. |

---

## PHẦN 7. 5 LỖI NGHIÊM TRỌNG NHẤT (ĐIỂM NHẤN KHI THUYẾT TRÌNH)

Nếu chỉ có 2 phút để chứng minh nhóm đã kiểm thử **rất sâu chứ không chỉ bấm giao diện qua loa**, hãy kể 5 lỗi này (đều là lỗi **Nghiêm trọng**, đã `CONFIRMED` kèm ảnh/bằng chứng):

1. **`BUG-304` (`OMNI-765`) – Mua hàng giá 0 đồng:** API `POST /checkout` tin thẳng số tiền `shipping_fee` và `discount_amount` do trình duyệt gửi lên. Kẻ gian sửa gói tin là đặt được đơn 0₫ lưu thẳng vào cơ sở dữ liệu.
2. **`BUG-307` (`OMNI-809`) – Bán vượt tồn kho & không trừ kho:** Hệ thống không kiểm tra/trừ tồn kho chặt khi đặt hàng, có thể bán âm hàng tồn.
3. **`BUG-504` (`OMNI-716`) – Shipper hoàn tất được cả đơn đã huỷ / chưa nhận:** Sai luồng trạng thái đơn hàng, làm sai lệch doanh thu thực tế trên Dashboard Admin.
4. **`BUG-602` (`OMNI-802`) – Lộ hash mật khẩu & nâng VIP trái quyền:** API nâng cấp VIP trả về luôn chuỗi `password` (hash bcrypt) trong phản hồi JSON và không chặn tài khoản vai `shipper`.
5. **`BUG-702` (`OMNI-806`) – Đánh giá sản phẩm hộ đơn của người khác (IDOR):** Giao diện ẩn nút đánh giá nhưng API `POST /reviews` không kiểm tra đơn hàng có thuộc về người đang đăng nhập hay đã hoàn tất chưa → ai cũng có thể tạo đánh giá giả cho đơn người khác.

---

## PHẦN 8. PHÂN CÔNG 5 THÀNH VIÊN NHÓM 07

| Thành viên | Cụm phụ trách | Vai trò & Đóng góp chính |
|---|---|---|
| **Trương Nguyễn Chí Nguyên** | **C3** (Giỏ hàng & Đặt hàng) | Chủ biên 5 tài liệu lớn (`DOC-00, 01, 02, 06, 07`), thiết lập & đồng bộ **AIO Tests** + **Dashboard**, viết bộ script tự động hoá Jira/AIO (`sync_aio_l1.py`, `chi_so.py`, `truy_vet.py`), chạy L1 (31 ca C2/C3/C5 + hỗ trợ chạy 30 ca C6/C7) và mở rộng bộ Selenium lên 103 ca. |
| **Đặng Hải Đăng** | **C5** (Đơn hàng & Shipper) | **Trưởng nhóm**, chủ space Jira `OMNI`, lập Kế hoạch kiểm thử & quản trị 8 Rủi ro (`DOC-03`), chạy 27 ca C5 + 4 Bug, rà soát hồ sơ nộp cuối (`DOC-08`). |
| **Hà Doãn Quân** | **C2** (Sản phẩm), **C4** (Voucher) | Chạy 36 ca L1 + 5 Bug; xây dựng kiến trúc **Selenium WebDriver + Page Object Model (POM)** đạt 10/10 quy tắc chuẩn (`KBA-01`–`05` ổn định 5/5 lần, `Automation Owner` của bộ 103 ca trên AIO). |
| **Nguyễn Phan Anh** | **C6** (VIP), **C7** (Đánh giá & Chat) | Phụ trách **Kiểm thử hộp trắng Backend bằng Jest** (5 hàm `WB-F01`–`05` đạt **99,69%** phủ nhánh), thiết kế đặc tả & 30 ca kiểm thử C6–C7, lập chỉ số `DOC-05`. |
| **Lê Quang Trường** | **C1** (Tài khoản & Phân quyền) | **Test Lead**, lập Thủ tục kiểm thử L1 (`DOC-04`), chạy 40 ca C1 + 3 Bug, thực hiện **Triage & duyệt `CONFIRMED`** toàn bộ 26 Bug. |

---

## PHẦN 9. BỘ 8 CÂU HỎI "HAY BỊ HỎI NHẤT" KHI BẢO VỆ & CÁCH TRẢ LỜI 30 GIÂY

1. **Hỏi: Dự án có 164 Test Case, sao trên Jira có tới 762 phiếu?**  
   *Đáp:* Vì 762 là tổng tất cả **16 loại phiếu** tạo nên quy trình kiểm thử đầy đủ: 7 Epic, 29 Story, 94 Yêu cầu, 71 Kịch bản, 164 Ca kiểm thử, 165 Lần chạy L1, 26 Bug, 12 Kịch bản tự động, 5 Hàm hộp trắng, 9 Tài liệu `DOC`, 8 Rủi ro, 14 Phiên khám phá…

2. **Hỏi: Sao trong AIO Tests tab `Cases` lại hiện 267 ca?**  
   *Đáp:* Gồm **164 ca Manual** (chạy ở `OMNI-CY-4`) + **103 ca Selenium Automation** được import từ báo cáo `pytest` JUnit XML (chạy ở `OMNI-CY-5`). Đây là 2 tầng kiểm thử khác nhau (Manual vs Automation), không bị tính trùng vào tỷ lệ L1.

3. **Hỏi: Có 37 ca Không đạt nhưng sao chỉ có 26 Bug?**  
   *Đáp:* Đúng chuẩn thực tế! Khi nhiều Test Case thất bại do **cùng một lỗi gốc** ở code, nhóm gom chúng về chung **1 Bug** và gắn liên kết tới tất cả các TC liên quan để tránh tạo Bug trùng lặp (`0` lỗi không hợp lệ).

4. **Hỏi: Sao trên Jira các phiếu `Ca Không đạt L1` lại ở trạng thái `Done`?**  
   *Đáp:* Trạng thái **`Done`** của phiếu `Lần chạy` nghĩa là **công việc thực thi ca test đó đã làm xong**, còn kết quả kiểm thử của nó được lưu ở trường **Kết quả L1 = `Không đạt`**. Riêng **26 Bug** mới giữ trạng thái **`CONFIRMED`** (đang mở) vì lỗi chưa được Dev sửa.

5. **Hỏi: Nhóm tìm ra lỗi bằng cách nào mà giao diện bình thường không thấy?**  
   *Đáp:* Nhờ kết hợp **3 lớp**: kiểm thử giao diện (UI), kiểm thử trực tiếp **API Backend** (giả mạo payload/token để bắt `BUG-304`, `BUG-602`, `BUG-702`) và **kiểm thử hộp trắng bằng Jest** (đạt `99,69%` phủ nhánh).

6. **Hỏi: Nhóm hoàn thành 100% kế hoạch rồi, vậy hệ thống OmniMart có ra mắt được chưa?**  
   *Đáp:* **Chưa.** Hoàn thành 100% kế hoạch nghĩa là *đội kiểm thử đã hoàn tất nhiệm vụ đánh giá*. Nhưng vì vẫn còn **5 Bug Nghiêm trọng** (mua hàng 0₫, lộ hash mật khẩu, bán vượt tồn kho…), nhóm khuyến nghị **No-Go (chưa phát hành)** cho đến khi Dev vá xong và chạy kiểm thử hồi quy (L2).

7. **Hỏi: Dashboard của nhóm dùng để làm gì?**  
   *Đáp:* Là bảng điều khiển theo thời gian thực gồm 6 ô kết hợp **AIO Tests** (theo dõi tiến độ thực thi 164 ca theo 5 thành viên & 103 ca Selenium) và **Jira thuần** (theo dõi 26 Bug theo mức độ nghiêm trọng, phân hệ và danh sách 5 lỗi Nghiêm trọng cần xử lý ngay).

8. **Hỏi: Tài liệu nào chứng minh nhóm không bỏ sót tính năng nào?**  
   *Đáp:* **`DOC-06` Ma trận truy vết (`OMNI-812`)** — chứng minh **29/29 User Story** và **126/126 Tiêu chí chấp nhận (AC)** đều có Test Case bao phủ (**100%**), và **`DOC-08` (`OMNI-821`)** chứng minh đạt **13/13** tiêu chí nộp hồ sơ.
