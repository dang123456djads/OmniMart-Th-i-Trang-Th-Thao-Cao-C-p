---
buoc: B5
cum: C4
nguoi_viet: Hà Doãn Quân
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Hà Doãn Quân (tự rà theo quyết định nhóm)
---

# B5 – Phân tích đầu vào, Bảng quyết định & Chuyển trạng thái – Cụm C4

> Đã đối chiếu với `DOC-03` (B3, `DA_DAY_JIRA`, duyệt ngày 19/12/2026). Mục "Ca tương ứng" đã điền khớp 100% với `B6_ca_kiem_thu.md`.

## 1. Phân tích đầu vào (Work type: Phân tích đầu vào)

### [PT-401] Giá trị tạm tính `subtotal` khi áp voucher (`min_order`, `max_discount`, VIP)
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Liên kết:** `PT-401 relates to YC-403, YC-404, YC-405`
- **Description:**
  - **Điều kiện:** Tổng tiền hàng `subtotal` (đơn vị VND, bước nhảy `1`) gửi tới `POST /vouchers/apply` (với tài khoản VIP là tạm tính **sau giảm VIP**).
  - **Miền hợp lệ:** Số dương `subtotal > 0`; với voucher có `min_order` (VD `MIN300` = `300,000₫`) phải thoả `subtotal >= min_order`.
  - **Lớp hợp lệ:**
    - `EP1`: `subtotal >= min_order` và `discount <= max_discount` (VD `MIN300` với `300,000₫`; `CAP50` với `200,000₫` giảm `40,000₫`)
    - `EP2`: `subtotal` cho mức giảm vượt `max_discount` → chặn ở trần (VD `CAP50` 20% trên `500,000₫` = `100,000₫` → chặn còn `50,000₫`)
    - `EP3`: `PCT100` giảm `100%` tiền hàng nhưng không giảm phí ship (`300,000₫` → giảm `300,000₫`, tổng `30,000₫` phí ship)
    - `EP4`: Khách VIP áp `VALID10` trên `[QA] Biên VIP 500.000` (giá gốc `600,000₫`, giá VIP `500,000₫` → giảm `50,000₫`)
  - **Lớp không hợp lệ:**
    - `EP5`: `0 < subtotal < min_order` (VD `MIN300` với `200,000₫`)
    - `EP6`: `subtotal <= 0` (VD `-100000`) — giả thuyết H-16
    - `EP7`: `subtotal` không phải số (VD `"abc"`) — giả thuyết H-16
  - **Giá trị biên:**
    - Biên `min_order` (`300,000₫` của `MIN300`): dưới `200,000₫` (`[QA] Không có giá VIP`), tại `300,000₫` (`[QA] Tồn kho & biến thể` size L), trên `500,000₫` (`[QA] Biên ship 500.000`).
    - Biên trần `max_discount` (`50,000₫` của `CAP50` 20% tương ứng `subtotal = 250,000₫`): dưới `200,000₫` (giảm `40,000₫`), trên `500,000₫` (chặn `50,000₫`).
  - **Giá trị đại diện:** `200000`, `300000`, `500000`, `-100000`, `"abc"`.
  - **Ca tương ứng:** `TC-403`, `TC-404`, `TC-405`, `TC-406`, `TC-407`, `TC-408`, `TC-412`, `TC-413`.

### [PT-402] Mã voucher `code` khi áp dụng ở `/checkout` và `POST /vouchers/apply`
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Liên kết:** `PT-402 relates to YC-403, YC-404, YC-405`
- **Description:**
  - **Điều kiện:** Chuỗi mã voucher `code` nhập ở `/checkout` hoặc gửi tới `POST /vouchers/apply`.
  - **Miền hợp lệ:** Chuỗi mã tồn tại trong bảng `vouchers` và `expired_at >= hiện tại` (không phân biệt hoa/thường).
  - **Lớp hợp lệ:**
    - `EP1`: Mã hợp lệ viết hoa (`VALID10`, `TODAY`)
    - `EP2`: Mã hợp lệ viết thường (`valid10`)
  - **Lớp không hợp lệ:**
    - `EP3`: Mã đã hết hạn (`EXPIRED`)
    - `EP4`: Mã không tồn tại (`KHONGTONTAI`)
    - `EP5`: `code` sai kiểu dữ liệu — kiểu số (`12345`) — giả thuyết H-16
  - **Giá trị biên:** Voucher `TODAY` (hết hạn 23:59:59 hôm nay giờ VN) vs `EXPIRED` (hết hạn hôm qua).
  - **Giá trị đại diện:** `valid10`, `TODAY`, `EXPIRED`, `KHONGTONTAI`, `12345`.
  - **Ca tương ứng:** `TC-401`, `TC-403`, `TC-409`, `TC-410`, `TC-414`.

### [PT-403] Phần trăm giảm `discount_percent` và mã `code` khi Admin tạo voucher (`/admin/vouchers`)
- **Parent:** `[C4] Voucher` (`OMNI-63`) · **Assignee:** Hà Doãn Quân · **Labels:** `c4`
- **Liên kết:** `PT-403 relates to YC-406, YC-407`
- **Description:**
  - **Điều kiện:** `discount_percent` (số nguyên, bước nhảy `1`, ràng buộc `1 <= discount_percent <= 100` tại `init_schema.sql:246` và `vouchers.js:54`) và `code` duy nhất (`init_schema.sql:247`).
  - **Miền hợp lệ:** `1 <= discount_percent <= 100`; `code` chưa tồn tại (tiền tố `TEST_`).
  - **Lớp hợp lệ:**
    - `EP1`: `1 <= discount_percent <= 100` và mã mới (`TEST_V15`, `15%`)
  - **Lớp không hợp lệ:**
    - `EP2`: `discount_percent < 1` (biên dưới `0`) — H-10
    - `EP3`: `discount_percent > 100` (biên trên `150`) — H-10
    - `EP4`: `code` đã tồn tại (`VALID10`) — H-10
  - **Giá trị biên (2 biên `1` và `100`):** `0`, `1`, `15` (đại diện), `100` (`PCT100`), `101` / `150`.
  - **Giá trị đại diện:** `15` (`TEST_V15`), `0` (`TEST_V0`), `150` (`TEST_V150`), mã trùng `VALID10`.
  - **Ca tương ứng:** `TC-415`, `TC-416`, `TC-417`, `TC-418`.

---

## 2. Bảng quyết định (gắn vào Description của `KB-402` và `KB-405` khi đẩy Jira)

### A. Bảng quyết định áp dụng voucher `POST /vouchers/apply` (`KB-402`)
- **Trước gộp:** 4 điều kiện nhị phân (Tồn tại × Còn hạn × Đủ `min_order` × Vượt trần `max_discount`) = `2^4 = 16` luật.
- **Sau gộp (5 luật):** Kiểm tra theo thứ tự tuần tự trong `vouchers.js:143-160`: không tồn tại → bỏ qua 3 điều kiện sau (gộp 8 luật thành R1); hết hạn → bỏ qua 2 điều kiện sau (gộp 4 luật thành R2); chưa đủ `min_order` → bỏ qua trần (gộp 2 luật thành R3); còn lại 2 luật hợp lệ R4 và R5.

| Điều kiện / Kết quả | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| C1: Mã tồn tại trong CSDL | Sai | Đúng | Đúng | Đúng | Đúng |
| C2: Còn hạn (`expired_at >= now`) | — | Sai | Đúng | Đúng | Đúng |
| C3: Đủ đơn tối thiểu (`subtotal >= min_order`) | — | — | Sai | Đúng | Đúng |
| C4: `subtotal * % > max_discount` | — | — | — | Sai | Đúng |
| **Kết quả mong đợi** | 404 `"Voucher không tồn tại"` | 400 `"Voucher đã hết hạn"` | 400 `"Đơn hàng cần tối thiểu ..."` | 200 giảm `Math.floor(subtotal * %)` | 200 giảm đúng `max_discount` |
| **Ca tương ứng** | `TC-410` | `TC-409` | `TC-404` | `TC-403`, `TC-405`, `TC-407`, `TC-408` | `TC-406` |

### B. Bảng quyết định phân quyền `/admin/vouchers*` (`KB-405`)
- **Trước gộp:** 5 vai + chưa đăng nhập = 6 luật.
- **Sau gộp (3 luật):** `admin` (cho phép); `thukho`/`cskh`/`shipper`/`customer` (API trả `403`, không thấy menu); chưa đăng nhập (API trả `401`).

| Điều kiện / Kết quả | R1 (`admin`) | R2 (`thukho`, `cskh`, `shipper`, `customer`) | R3 (Chưa đăng nhập) |
|---|---|---|---|
| Thấy menu `"Mã giảm giá"` trên WebAdmin | Có | Không | Không |
| API `GET/POST/DELETE /admin/vouchers*` | `200`/`201` (Cho phép) | `403` (Từ chối) | `401` (Từ chối) |
| **Ca tương ứng** | `TC-415` | `TC-419`, `TC-420` | `TC-411` (tương đương auth) |

---

## 3. Chuyển trạng thái (gắn vào Description của `KB-401` khi đẩy Jira)

### Vòng đời hiển thị của Voucher trên WebClient (`/vouchers`) & WebAdmin (`/admin/vouchers`)
| Trạng thái voucher | Sự kiện | Trạng thái đích | Hiển thị WebClient `/vouchers` | Hiển thị WebAdmin `/admin/vouchers` |
|---|---|---|---|---|
| `Chưa tồn tại` | Admin tạo mới (`expired_at` tương lai) | `Còn hạn` (`VALID10`, `TODAY`) | Hiển thị | Hiển thị (`Đang áp dụng`) |
| `Còn hạn` | Qua thời điểm `expired_at` | `Hết hạn` (`EXPIRED`) | **Ẩn** | Hiển thị (`Hết hạn`) |
| `Còn hạn` / `Hết hạn` | Admin xoá và xác nhận | `Đã xoá` | Không hiển thị | Không hiển thị |

- **Ca tương ứng:** `TC-401`, `TC-415`.

---

## 4. Tự kiểm
- Đủ `PT-401`..`PT-403` phủ mọi biên `min_order`, `max_discount`, `discount_percent` (`0`, `1`, `100`, `150`), và kiểu dữ liệu `H-16`.
- Bảng quyết định có đầy đủ số luật trước/sau và lý do gộp; Chuyển trạng thái phủ vòng đời voucher.
