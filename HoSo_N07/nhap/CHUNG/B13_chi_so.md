---
buoc: B13
cum: CHUNG
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat:
---

# B13 – Chỉ số kiểm thử và cập nhật rủi ro (`[DOC-05]`)

- **Work type:** `Tài liệu`
- **Summary:** `[DOC-05] Chỉ số kiểm thử`
- **Assignee:** `Phan Anh Nguyễn` (`712020:baa94501-6da2-4ec1-ab11-20e6481a5056`)
- **Labels:** *(trống)*
- **Nguồn tính toán:** Script [chi_so.py](../../jira/tools/chi_so.py) đọc trực tiếp snapshot Jira `OMNI` mới nhất (751 work items, kéo ngày 20/12/2026).

---

## 1. Bảng tổng hợp chỉ số kiểm thử & đối chiếu `DOC-03` mục 12

| Chỉ số | Công thức / JQL trên space `OMNI` | Giá trị | So với `DOC-03` mục 12 | Nhận xét |
|---|---|---|---|---|
| Số User Story (`US`) | `project = OMNI AND type = "Story"` | `29` | — | Phủ đủ 7 cụm C1–C7 theo backlog 9.2 (tăng 1 Story so với 28 ban đầu sau rà soát B2c). |
| Số Tiêu chí chấp nhận (`AC`) | Tổng mã `US-xxx-ACn` trong 29 Story | `126` | — | Trung bình 4,34 AC/Story (nằm trong chuẩn 3–6 AC). |
| Tỷ lệ phủ AC | `AC có ≥ 1 TC ÷ tổng AC` (`126 ÷ 126`) | **`100%`** (`126/126`) | Đạt đầy đủ | Mọi AC đều có ít nhất 1 ca kiểm thử gắn mã rõ ràng ở B6. |
| Số US có ≥ 1 TC Không đạt | Tập US chứa TC có Lần chạy L1 `Không đạt` | `19 / 29` (`65,52%`) | — | Lỗi phân bố rộng trên hầu hết các phân hệ cốt lõi (đặc biệt thanh toán, VIP, phân quyền, review). |
| Số Yêu cầu (`YC`) | `project = OMNI AND type = "Yêu cầu"` | `94` | — | Gồm đủ Chức năng, Luật nghiệp vụ, Giao diện, Bảo mật & phân quyền, Phi chức năng. |
| Số Kịch bản (`KB`) | `project = OMNI AND type = "Kịch bản"` | `71` | — | Áp dụng đủ 5 kỹ thuật kiểm thử hộp đen. |
| Số Ca kiểm thử (`TC`) | `project = OMNI AND type = "Ca kiểm thử"` | `164` | Vượt mốc `≥ 60 TC` | Trung bình 1,74 TC/YC và 1,30 TC/AC. |
| Tỷ lệ TC đã chạy L1 | `TC đã chạy (Đạt+Không đạt+Bị chặn) ÷ 164` (`164 ÷ 164`) | **`100%`** (`164/164`) | **Đạt** (ngưỡng `≥ 95%`) | Hoàn tất toàn bộ 164 ca theo đúng lịch phân công `DOC-04`. |
| Ca ưu tiên Cao đã chạy | `project = OMNI AND type = "Ca kiểm thử" AND "Ưu tiên kiểm thử" = "Cao"` (`128 ÷ 128`) | **`100%`** (`128/128`) | **Đạt** (ngưỡng `100%`) | 100% ca trọng yếu đều đã có Lần chạy L1 trên Jira. |
| Kết quả thực thi L1 | `Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua` | `127 / 37 / 0 / 0 / 0` | — | 0 ca Bị chặn (đã gỡ chặn và chạy lại thành công `TC-701`, `TC-702` trên đơn hoàn thành `#29`). |
| Tỷ lệ Đạt (`Pass Rate`) | `Đạt ÷ đã chạy` (`127 ÷ 164`) | **`77,44%`** | — | Tỷ lệ không đạt `22,56%` (37/164) phản ánh nhiều lỗ hổng nghiệp vụ & bảo mật còn tồn tại trong mã nguồn OmniMart. |
| Tổng Bug & Bug hợp lệ còn mở | `project = OMNI AND type = "Bug" AND status NOT IN ("DUPLICATE", "NOT A BUG", "REJECTED")` | **`26`** (`26/26 CONFIRMED`) | **Đạt** (`100%` ca Không đạt có Bug; `100%` Bug Nghiêm trọng đã `CONFIRMED`) | 37 ca Không đạt được gộp thành 26 Bug hợp lệ (0 trùng lặp, 0 từ chối); Test Lead đã duyệt `CONFIRMED` và đặt `Priority` cho cả 26/26 Bug. |
| Bug theo `Severity` | `Nghiêm trọng / Cao / Trung bình / Thấp` | `5 / 11 / 7 / 3` | — | `61,5%` Bug nằm ở mức `Nghiêm trọng` và `Cao` (16/26), tập trung vào phân quyền, IDOR, lộ password hash, bán vượt tồn kho và sai lệch tiền thanh toán. |
| Mật độ lỗi (`Defect Density`) | `Bug hợp lệ ÷ tổng YC` (`26 ÷ 94`) | **`0,277` Bug/YC** | — | Cao nhất ở cụm C3 (`0,500`) và C6 (`0,444`) — 2 khu vực xử lý tính tiền/VIP phức tạp nhất. |
| Tốc độ phát hiện lỗi (`Bug/giờ`) | `Bug hợp lệ ÷ tổng giờ` (`26 ÷ 5,51`) | **`4,72` Bug/giờ** | — | Tính trên `5,51` giờ ghi nhận trên Jira (`159,34` phút chạy L1 + `171` phút khám phá; mục 8 `cau_hinh_nhom.md` chưa chốt giờ làm ngoài nên tính = `0`). |
| Chỉ số mức nghiêm trọng (`DSI`) | `(4×5 + 3×11 + 2×7 + 1×3) ÷ 26` (`70 ÷ 26`) | **`2,69` / 4,00** | — | Mức rủi ro chất lượng cao (trên trung bình `2,0`), hệ thống chưa đủ điều kiện phát hành nếu chưa khắc phục 5 Bug Nghiêm trọng. |
| Tỷ lệ tự động hoá (Selenium B12) | `TC có KBA ÷ tổng TC` (`103 ÷ 164`) | **`62,80%`** (`103/164`) | Đạt phạm vi B12 | 12 KBA (`KBA-01`–`05` cốt lõi 14 ca chạy lặp 5/5 ổn định 100% + `KBA-06`–`12` mở rộng 89 ca; lượt quét full 103 ca đạt `83/103` Passed, bắt đúng 9 lỗi sản phẩm thật). |
| Phủ nhánh trung bình hộp trắng | Trung bình `Phủ nhánh %` của `WB-F01`–`WB-F05` | **`99,69%`** | **Đạt** (ngưỡng `≥ 80%`) | 4/5 hàm đạt 100% nhánh, `WB-F02` đạt `98,46%` (Jest + Supertest). |
| Thời gian sửa / DRE / Tỷ lệ mở lại | — | `Không áp dụng` | — | Nhóm chỉ thực hiện kiểm thử, không sửa mã nguồn sản phẩm. |

---

## 2. Phân bố Bug hợp lệ theo Cụm × Severity

| Cụm | Số YC | Nghiêm trọng | Cao | Trung bình | Thấp | Tổng Bug | Mật độ (Bug/YC) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **C1** (Tài khoản & phân quyền) | 25 | 0 | 2 | 1 | 0 | **3** | 0,120 |
| **C2** (Sản phẩm, danh mục) | 11 | 0 | 2 | 1 | 0 | **3** | 0,273 |
| **C3** (Giỏ hàng & đặt hàng) | 14 | 2 | 2 | 3 | 0 | **7** | **0,500** |
| **C4** (Voucher) | 8 | 0 | 1 | 1 | 0 | **2** | 0,250 |
| **C5** (Vòng đời đơn hàng) | 18 | 1 | 2 | 0 | 1 | **4** | 0,222 |
| **C6** (VIP & ưu đãi) | 9 | 1 | 2 | 1 | 0 | **4** | **0,444** |
| **C7** (Đánh giá & chat CSKH) | 9 | 1 | 0 | 0 | 2 | **3** | 0,333 |
| **Tổng cộng** | **94** | **5** | **11** | **7** | **3** | **26** | **0,277** |

---

## 3. Phân bố Bug theo Kỹ thuật thiết kế Kịch bản (`KB`)

| Kỹ thuật thiết kế (`customfield_10087`) | Số lượt Bug phát hiện* | Nhận xét |
|---|---:|---|
| **Đoán lỗi (Error Guessing)** | **19** | Hiệu quả nhất — phát hiện hầu hết lỗ hổng bảo mật (IDOR, giả mạo giá/phí ship, lộ password hash) và bỏ sót kiểm tra đầu vào. |
| **Chuyển trạng thái (State Transition)** | **11** | Phát hiện triệt để các lỗi nhảy cóc trạng thái đơn hàng (`BUG-501`, `502`, `504`), hết hạn VIP (`BUG-303`, `603`), đánh giá đơn chưa hoàn tất (`BUG-702`). |
| **Bảng quyết định (Decision Table)** | **6** | Phát hiện các sai lệch tổ hợp điều kiện giá VIP, biến thể, phân quyền vai trò. |
| **Lớp tương đương (EP)** | **5** | Phát hiện lỗi thiếu validate đầu vào khoảng trắng, số điện thoại, số âm. |
| **Lớp tương đương và giá trị biên** | **4** | Phát hiện lỗi biên tồn kho `stock = 0/1`, biên phần trăm voucher `0/150`. |
| **Giá trị biên (BVA)** | **3** | Phát hiện lỗi biên thời hạn VIP và ngưỡng hiệu năng `POST /checkout`. |

*(Lưu ý: Một Kịch bản có thể kết hợp nhiều kỹ thuật nên tổng số lượt lớn hơn 26 Bug.)*

---

## 4. Cập nhật 8 Rủi ro (`RR-01` – `RR-08`) sau lượt chạy L1

| Mã RR | Khoá Jira | Tên rủi ro | Điểm cũ (XS×TĐ) | Điểm mới (XS×TĐ) | Đề xuất trạng thái & căn cứ |
|---|---|---|---|---|---|
| `RR-01` | `OMNI-242` | Supabase gói Free tạm dừng dự án | `10` (`2×5`) | **`5`** (`1×5`) | **Đã giảm nhẹ / Đóng** — Hệ thống vận hành xuyên suốt 164/164 ca L1 không bị pause. |
| `RR-02` | `OMNI-243` | Lỡ chạy `seed_qa.sql` lên CSDL thật | `10` (`2×5`) | **`5`** (`1×5`) | **Đã kiểm soát** — Cả nhóm tuân thủ không reset trên DB dùng chung, dùng tiền tố `TEST_` (0 ca Bị chặn sau khi chạy lại `TC-701`, `702` trên đơn mới `#29`). |
| `RR-03` | `OMNI-244` | Người viết mã tự kiểm phần mình | `12` (`4×3`) | **`3`** (`1×3`) | **Đã đóng** — Toàn bộ 164 ca đã phân công chạy chéo theo `DOC-04`. |
| `RR-04` | `OMNI-245` | Kịch bản Selenium dễ vỡ vì giao diện ít `id` | `12` (`4×3`) | **`3`** (`1×3`) | **Đã đóng** — Áp dụng đủ 10/10 quy tắc POM (`B12d`), 5/5 KBA chạy lặp 5 lần đạt ổn định 100%. |
| `RR-05` | `OMNI-246` | Hình thức nộp bài chỉ bằng Jira | `8` (`2×4`) | **`4`** (`1×4`) | **Đã giảm nhẹ** — Toàn bộ sản phẩm (`DOC-00`–`05`, 751 work items) và AIO Tests (`OMNI-CY-4`, `OMNI-CY-5`) đã đồng bộ trên Jira `OMNI`. |
| `RR-06` | `OMNI-247` | Thiếu thời gian | `16` (`4×4`) | **`4`** (`1×4`) | **Đã đóng** — Hoàn tất 100% B10 (164/164 ca), B11 (26/26 Bug `CONFIRMED`), B12 trước hạn nộp 20/12. |
| `RR-07` | `OMNI-248` | Giới hạn của gói Jira Free | `9` (`3×3`) | **`3`** (`1×3`) | **Đã đóng** — Đã bổ sung dùng song song AIO Tests (`G0.8`) và script đồng bộ API để có đủ báo cáo. |
| `RR-08` | `OMNI-249` | Đặc tả chưa đủ trước khi viết ca | `12` (`4×3`) | **`3`** (`1×3`) | **Đã đóng** — 94 YC & 126 AC đã được rà soát, phủ 100% bởi 164 TC; 3 YC `Phỏng đoán` cuối cùng đã nâng lên `Đã kiểm chứng`. |

---

## 5. Đánh giá 5 điều kiện hoàn thành (`DOC-03` mục 12)
1. **100% ca ưu tiên Cao đã chạy:** `128 / 128` (`100%`) → **Đạt** ✅
2. **Từ 95% tổng ca đã chạy:** `164 / 164` (`100%`) → **Đạt** ✅
3. **100% ca Không đạt có Bug hoặc ghi lý do:** `37 / 37` ca Không đạt đều đã liên kết Bug chính thức (`26` Bug) → **Đạt** ✅
4. **Mọi Bug Nghiêm trọng có bằng chứng và được Test Lead xác nhận:** `5 / 5` Bug Nghiêm trọng (`OMNI-716`, `765`, `802`, `806`, `809`) đều có ảnh đính kèm và trạng thái `CONFIRMED` → **Đạt** ✅
5. **Phủ nhánh trung bình bộ hàm hộp trắng ≥ 80%:** `99,69%` (`WB-F01`–`WB-F05`) → **Đạt** ✅
