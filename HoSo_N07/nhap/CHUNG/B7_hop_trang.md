---
buoc: B7
cum: CHUNG
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Bỏ qua theo yêu cầu chủ nhóm
---

# B7 – Kiểm thử hộp trắng bằng Jest (`WB-F01` – `WB-F05`)

- **Công cụ:** Jest `30.5.2` (`npx jest --version` → `30.5.2`), `supertest ^7.3.2`, Node.js.
- **Lệnh chạy (tại `OmniMart_BTL-main/MobileApp/backend`):**
  ```powershell
  npx jest --coverage --coverageReporters=text --coverageReporters=lcov --coverageReporters=json
  ```
- **Tệp nén báo cáo phủ mã nguồn đính kèm:** `HoSo_N07/bang_chung/coverage_lcov.zip` (nén từ `coverage/lcov-report`).
- **Tệp test đã viết (KHÔNG sửa mã sản phẩm):**
  - `OmniMart_BTL-main/MobileApp/backend/tests/vouchers.wb.test.js` (`WB-F01`, 15 ca)
  - `OmniMart_BTL-main/MobileApp/backend/tests/checkout.wb.test.js` (`WB-F02`, 15 ca)
  - `OmniMart_BTL-main/MobileApp/backend/tests/shipper.wb.test.js` (`WB-F03`: 9 ca, `WB-F04`: 11 ca)
  - `OmniMart_BTL-main/MobileApp/backend/tests/orders.wb.test.js` (`WB-F05`, 10 ca)
  - *(Giữ nguyên tệp có sẵn `tests/vouchers.apply.test.js`: 14 ca)*

## Bảng đầu ra Coverage (nguyên văn Jest `--coverageReporters=text`)

```text
---------------|---------|----------|---------|---------|----------------------------------
File           | % Stmts | % Branch | % Funcs | % Lines | Uncovered Line #s                
---------------|---------|----------|---------|---------|----------------------------------
All files      |   55.24 |    56.01 |   51.61 |   57.53 |                                  
 config        |     100 |      100 |     100 |     100 |                                  
  constants.js |     100 |      100 |     100 |     100 |                                  
 middlewares   |   93.75 |      100 |     100 |   92.85 |                                  
  auth.js      |   93.75 |      100 |     100 |   92.85 | 22                               
 routes        |   52.31 |     54.1 |   48.27 |   54.77 |                                  
  checkout.js  |   98.46 |    98.46 |     100 |    98.3 | 71                               
  orders.js    |   28.71 |    19.67 |    12.5 |   30.43 | 9-73,79-144,149-238              
  shipper.js   |   72.54 |    81.81 |      50 |   74.46 | 14-37,46-69                      
  vouchers.js  |   32.94 |     30.5 |   14.28 |   37.83 | 10-23,31-41,47-84,90-111,117-124 
---------------|---------|----------|---------|---------|----------------------------------
Test Suites: 4 failed, 1 passed, 5 total
Tests:       13 failed, 61 passed, 74 total
```

### Tóm tắt số đo phủ theo từng hàm (đọc từ `coverage/lcov-report/*.html` & `coverage/coverage-final.json`)

> **Cách tính theo từng hàm:** Vì mỗi tệp route (`vouchers.js`, `shipper.js`, `orders.js`) chứa nhiều route handler khác ngoài bộ 5 hàm mục tiêu, chỉ số toàn tệp bị kéo xuống bởi các handler không thuộc phạm vi B7. Số liệu từng hàm được đếm trực tiếp số câu lệnh (`statementMap`) và nhánh (`branchMap`) nằm trong khoảng dòng của handler đó (trùng khớp 100% với phần bôi màu xanh/đỏ trong `coverage/lcov-report/routes/<tệp>.js.html`).

| Mã | Hàm | Dòng mã | N | E | V(G) | Đường cơ bản | Câu lệnh (hàm) | Nhánh (hàm) | Toàn tệp (Stmts / Branch) |
|---|---|---|---|---|---|---|---|---|---|
| WB-F01 | `POST /vouchers/apply` | `vouchers.js:130-170` | 16 | 21 | 7 | 7 | 18/18 (100%) | 18/18 (100%) | 32.94% / 30.50% |
| WB-F02 | `POST /checkout` | `checkout.js:7-185` | 29 | 39 | 12 | 12 | 59/60 (98.33%) | 64/65 (98.46%) | 98.46% / 98.46% |
| WB-F03 | `PUT /shipper/orders/:id/claim` | `shipper.js:77-117` | 11 | 14 | 5 | 5 | 14/14 (100%) | 8/8 (100%) | 72.54% / 81.81% |
| WB-F04 | `PUT /shipper/orders/:id/complete` | `shipper.js:123-169` | 12 | 15 | 5 | 5 | 15/15 (100%) | 10/10 (100%) | 72.54% / 81.81% |
| WB-F05 | `PUT /orders/:id/status` | `orders.js:243-286` | 15 | 20 | 7 | 7 | 20/20 (100%) | 12/12 (100%) | 28.71% / 19.67% |

- **Phủ nhánh trung bình 5 hàm:** `(100 + 98.46 + 100 + 100 + 100) / 5 = 99.69%` (có trọng số `112/113 = 99.12%`) — **Đạt** tiêu chuẩn `≥ 80%` (mục 5 `cau_hinh_nhom.md`).

---

## 1. `[WB-F01] POST /vouchers/apply`

- **Work type:** Hàm hộp trắng · **Assignee:** Phan Anh Nguyễn · **Labels:** `c4`
- **Trường số:** `N = 16`, `E = 21`, `V(G) = 7`, `Số đường cơ bản = 7`, `% câu lệnh = 100`, `% nhánh = 100`
- **Liên kết (`relates to`):** `YC-402` (`OMNI-92`), `YC-403` (`OMNI-93`), `YC-404` (`OMNI-94`), `YC-405` (`OMNI-95`)
- **Vị trí mã:** `MobileApp/backend/src/routes/vouchers.js` dòng 130–170.
- **Đồ thị luồng điều khiển (CFG):**
```mermaid
flowchart TD
  N1["1 (L130-132): Entry, đọc code, subtotal"] --> N2{"2 (L133): !code || subtotal == null"}
  N2 -- T --> N3["3 (L134): return 400"] --> N16(("16: END"))
  N2 -- F --> N4["4 (L137-141): Query vouchers.single()"]
  N4 -- throw --> N15["15 (L166-169): catch -> 500"] --> N16
  N4 -- ok --> N5{"5 (L143): error || !voucher"}
  N5 -- T --> N6["6 (L144): return 404"] --> N16
  N5 -- F --> N7{"7 (L147): expired_at < now"}
  N7 -- T --> N8["8 (L148): return 400"] --> N16
  N7 -- F --> N9{"9 (L151): min_order && subtotal < min_order"}
  N9 -- T --> N10["10 (L152): return 400"] --> N16
  N9 -- F --> N11["11 (L157): discount = subtotal * % / 100"] --> N12{"12 (L158): max_discount && discount > max_discount"}
  N12 -- T --> N13["13 (L159): discount = max_discount"] --> N14["14 (L162-165): return 200"]
  N12 -- F --> N14 --> N16
```
- **Tính V(G):**
  - Đếm mỗi nút quyết định ghép (`if`) là 1 nút quyết định + 1 cạnh ngoại lệ DB (`try/catch`): `N = 16`, `E = 21`, `P = 6` (D1, D2, D3, D4, D5, nhánh ném lỗi ở nút 4).
  - `V(G) = E − N + 2 = 21 − 16 + 2 = 7`; `V(G) = P + 1 = 6 + 1 = 7` (hai cách khớp nhau).
  - *(Nếu tách điều kiện nguyên tử trong 4 quyết định ghép D1, D2, D4, D5 thì cộng thêm 4 điều kiện = 11 → bổ sung đủ ca MC/DC bên dưới).*
- **Bảng đường cơ bản & MC/DC → Ca Jest (`tests/vouchers.wb.test.js`):**
  | Đường / MC/DC | Ca Jest | Đầu vào & Mock Supabase | Kết quả mong đợi theo YC | Thực tế |
  |---|---|---|---|---|
  | Auth | `WB-F01-01` | Không kèm token | `401` (`YC-402`) | Đạt |
  | P1: 1→2→3→16 | `WB-F01-02` | `{ subtotal: 100000 }` (thiếu `code`) | `400` (`YC-404`) | Đạt |
  | MC/DC D1(F,T) | `WB-F01-03` | `{ code: 'VALID10' }` (thiếu `subtotal`) | `400` (`YC-404`) | Đạt |
  | P2: 1→2→4→5→6→16 | `WB-F01-04` | `code='KHONGCO'`, mock `error={code:'PGRST116'}` | `404` (`YC-404`) | Đạt |
  | MC/DC D2(F,T) | `WB-F01-05` | `code='KHONGCO2'`, mock `data=null, error=null` | `404` (`YC-404`) | Đạt |
  | P3: 1→2→4→5→7→8→16 | `WB-F01-06` | `EXPIRED` (`expired_at` quá khứ) | `400` (`YC-404`) | Đạt |
  | P4: 1→2→4→5→7→9→10→16 | `WB-F01-07` | `MIN300`, `subtotal=299999` | `400` (`YC-404`) | Đạt |
  | MC/DC D4(T,F) | `WB-F01-08` | `MIN300`, `subtotal=300000` | `200`, `discount_amount=30000` (`YC-403`) | Đạt |
  | P5: …→11→12→13→14→16 | `WB-F01-09` | `CAP50`, `subtotal=1000000` | `200`, `discount_amount=50000` (`YC-403`) | Đạt |
  | MC/DC D5(T,F) | `WB-F01-10` | `CAP50`, `subtotal=200000` | `200`, `discount_amount=40000` (`YC-403`) | Đạt |
  | P6: …→11→12→14→16 | `WB-F01-11` | `valid10`, `subtotal=200000` | `200`, `discount_amount=20000` (`YC-403`) | Đạt |
  | P7: 1→2→4→15→16 | `WB-F01-12` | Mock `supabase.from` throw `Error('db down')` | `500` | Đạt |
  | Đặc tả YC-405 | `WB-F01-13` | `code=123` (kiểu số) | `400` (`YC-405`) | **Không đạt** (trả `500`) |
  | Đặc tả YC-405 | `WB-F01-14` | `subtotal=-100000` (số âm) | `400` (`YC-405`) | **Không đạt** (trả `200`) |
  | Đặc tả YC-405 | `WB-F01-15` | `subtotal="abc"` (chuỗi) | `400` (`YC-405`) | **Không đạt** (trả `200`) |
- **Đường chưa phủ và lý do:** Không có (18/18 câu lệnh = 100%, 18/18 nhánh = 100%).

---

## 2. `[WB-F02] POST /checkout`

- **Work type:** Hàm hộp trắng · **Assignee:** Phan Anh Nguyễn · **Labels:** `c3`
- **Trường số:** `N = 29`, `E = 39`, `V(G) = 12`, `Số đường cơ bản = 12`, `% câu lệnh = 98.33`, `% nhánh = 98.46`
- **Liên kết (`relates to`):** `YC-308` (`OMNI-165`), `YC-309` (`OMNI-166`), `YC-310` (`OMNI-167`), `YC-311` (`OMNI-168`), `YC-312` (`OMNI-169`), `YC-313` (`OMNI-170`)
- **Vị trí mã:** `MobileApp/backend/src/routes/checkout.js` dòng 7–185.
- **Đồ thị luồng điều khiển (CFG):**
```mermaid
flowchart TD
  N1["1 (L7-16): Entry, đọc req.body"] --> N2{"2 (L18): !address_id"}
  N2 -- T --> N3["3 (L19): return 400"] --> N29(("29: END"))
  N2 -- F --> N4["4 (L23-31): Query users, tính isVIP"]
  N4 -- throw --> N28["28 (L180-183): catch -> 500"] --> N29
  N4 -- ok --> N5{"5 (L36): items && isArray && length>0"}
  N5 -- T --> N6["6 (L37-42): Map items từ body"] --> N10{"10 (L70): cartItemsToCheckout.length === 0"}
  N5 -- F --> N7["7 (L45-56): Query DB cart"] --> N8{"8 (L58): !dbCartItems || length===0"}
  N8 -- T --> N9["9 (L59): return 400 Cart is empty"] --> N29
  N8 -- F --> N9b["11 (L62-67): Map dbCartItems"] --> N10
  N10 -- "T (unreachable)" --> N12["12 (L71): return 400 No items"] --> N29
  N10 -- F --> N13["13 (L75-83): Query products"] --> N14{"14 (L85): dbProducts?"}
  N14 -- T --> N15["15 (L86-88): Build productMap"] --> N16{"16 (L93): variantIds.length > 0"}
  N14 -- F --> N16
  N16 -- T --> N17["17 (L94-98): Query product_variants"] --> N18{"18 (L99): dbVariants?"}
  N16 -- F --> N22["22 (L114-128): Map securePrice (variant/product/VIP)"]
  N18 -- T --> N19{"19 (L103): isVIP && product?.vip_price"}
  N18 -- F --> N22
  N19 -- T --> N20["20 (L105-106): Áp ratio giảm VIP"] --> N21["21 (L108): Set variantPriceMap"] --> N22
  N19 -- F --> N21
  N22 --> N23["23 (L131-137): Tính items_total & total_price"] --> N24["24 (L140-153): Insert orders"]
  N24 --> N25{"25 (L155): orderErr?"}
  N25 -- T --> N28
  N25 -- F --> N26["26 (L158-174): Insert order_items, payments, delete cart"] --> N27["27 (L176-179): return 200"] --> N29
```
- **Tính V(G):**
  - `N = 29`, `E = 39`, `P = 11` (D1 L18, ngoại lệ DB tại nút 4, D3 L36, D4 L58, D5 L70, D6 L85, D7 L93, D8 L99, D9 L103, D11 L155, và nhánh rẽ chọn giá variant/product tại L116–121).
  - `V(G) = E − N + 2 = 39 − 29 + 2 = 12`; `V(G) = P + 1 = 11 + 1 = 12` (hai cách khớp nhau).
  - *(Các điều kiện ghép như `isVIP` 3 mệnh đề, `items && Array.isArray(items) && items.length > 0`, `!dbCartItems || dbCartItems.length === 0`, `isVIP && product?.vip_price` được bổ sung ca MC/DC riêng).*
- **Bảng đường cơ bản & MC/DC → Ca Jest (`tests/checkout.wb.test.js`):**
  | Đường / MC/DC | Ca Jest | Đầu vào & Mock Supabase | Kết quả mong đợi theo YC | Thực tế |
  |---|---|---|---|---|
  | Auth | `WB-F02-01` | Không kèm token | `401` (`YC-313`) | Đạt |
  | P1: thiếu `address_id` | `WB-F02-02` | Không gửi `address_id` | `400 Missing address` (`YC-311`) | Đạt |
  | P2: DB cart rỗng | `WB-F02-03` | Không gửi `items`, `dbCartItems=[]` | `400 Cart is empty` (`YC-311`) | Đạt |
  | MC/DC D3 & D4 | `WB-F02-04` | `items=[]`, `dbCartItems=null` | `400 Cart is empty` (`YC-311`) | Đạt |
  | P3: Thường + variant | `WB-F02-05` | `normal`, `items` gửi giá giả `1đ`, DB variant `220k` | `200`, lưu giá DB `220k`, tổng `450k` (`YC-308`, `YC-310`) | Đạt |
  | P4: VIP còn hạn + variant | `WB-F02-06` | `vip` hạn tương lai, `price=200k`, `vip_price=160k`, variant `250k` | `200`, áp ratio `0.8` → `200k` (`YC-309`, `YC-310`) | Đạt |
  | MC/DC isVIP (hết hạn) | `WB-F02-07` | `vip` nhưng `vip_expire_at` quá khứ | `200`, tính giá thường `200k` (`YC-309`) | Đạt |
  | MC/DC isVIP (expire null) | `WB-F02-08` | `vip` nhưng `vip_expire_at=null` | `200`, tính giá thường `200k` (`YC-309`) | Đạt |
  | P5: VIP không variant | `WB-F02-09` | `vip` còn hạn, không có `variant_id` | `200`, lấy `product.vip_price` `150k × 2 = 300k` (`YC-309`) | Đạt |
  | P6: VIP `product.price=0` | `WB-F02-10` | `vip` còn hạn, `product.price=0`, variant `100k` | `200`, áp ratio fallback `0.9` → `90k` | Đạt |
  | P7: DB cart + null maps | `WB-F02-11` | Không gửi `items`, `dbCartItems` 2 dòng (1 null variant), `dbProducts=null` | `200`, tổng `200k` | Đạt |
  | P8: `orderErr != null` | `WB-F02-12` | Mock `orders.insert` trả `error` | `500 Checkout failed` | Đạt |
  | P9: DB throw | `WB-F02-13` | Mock `users` ném lỗi | `500 Checkout failed` | Đạt |
  | Đặc tả YC-309 (H-01/H-02) | `WB-F02-14` | Client gửi `voucher_code='EXPIRED'`, `discount_amount=999999`, `shipping_fee=0` | `400` hoặc tổng server = `330000` (`YC-309`) | **Không đạt** (`200`, `total_price=0`) |
  | Đặc tả YC-312 (H-03) | `WB-F02-15` | Đặt `quantity=999` vượt `stock=5` | `400` (`YC-312`) | **Không đạt** (`200`) |
- **Đường chưa phủ và lý do:** 1 câu lệnh (dòng 71) và 1 nhánh (`70:0`, nhánh đúng của `if (cartItemsToCheckout.length === 0)` tại `checkout.js:70`) **không thể đạt tới (dead code)** về mặt toán học: nếu `D3` đúng thì `items.length > 0` nên `cartItemsToCheckout.length > 0`; nếu `D3` sai thì nhánh `else` đã `return 400` ở dòng 59 khi `!dbCartItems || dbCartItems.length === 0`, nên đi qua dòng 62 luôn có `cartItemsToCheckout.length > 0`.

---

## 3. `[WB-F03] PUT /shipper/orders/:id/claim`

- **Work type:** Hàm hộp trắng · **Assignee:** Phan Anh Nguyễn · **Labels:** `c5`
- **Trường số:** `N = 11`, `E = 14`, `V(G) = 5`, `Số đường cơ bản = 5`, `% câu lệnh = 100`, `% nhánh = 100`
- **Liên kết (`relates to`):** `YC-511` (`OMNI-128`), `YC-512` (`OMNI-129`), `YC-515` (`OMNI-132`)
- **Vị trí mã:** `MobileApp/backend/src/routes/shipper.js` dòng 77–117 (middleware `shipperAuth` dòng 7).
- **Đồ thị luồng điều khiển (CFG):**
```mermaid
flowchart TD
  N1["1 (L77-79): Entry, đọc req.params.id"] --> N2["2 (L82-86): Query orders.single()"]
  N2 -- throw --> N10["10 (L113-116): catch -> 500"] --> N11(("11: END"))
  N2 -- ok --> N3{"3 (L88): checkErr || !currentOrder"}
  N3 -- T --> N4["4 (L89): return 442"] --> N11
  N3 -- F --> N5{"5 (L92): currentOrder.shipper_id?"}
  N5 -- T --> N6["6 (L93): return 400"] --> N11
  N5 -- F --> N7["7 (L97-105): Update orders shipper_id & shipped"] --> N8{"8 (L107): updateErr?"}
  N8 -- T --> N10
  N8 -- F --> N9["9 (L109-112): return 200"] --> N11
```
- **Tính V(G):** `N = 11`, `E = 14`, `P = 4` (nhánh throw nút 2, D1 L88, D2 L92, D3 L107) → `V(G) = 14 − 11 + 2 = 5`, `P + 1 = 5` (khớp). Bổ sung MC/DC cho D1 (`checkErr || !currentOrder`).
- **Bảng đường cơ bản & MC/DC → Ca Jest (`tests/shipper.wb.test.js`):**
  | Đường / MC/DC | Ca Jest | Đầu vào & Mock Supabase | Kết quả mong đợi theo YC | Thực tế |
  |---|---|---|---|---|
  | Auth | `WB-F03-01` | Vai `cskh` | `403` (`YC-515`) | Đạt |
  | P1: D1(T,T) | `WB-F03-02` | `checkErr={code:'PGRST116'}` | Kiểm nhánh D1 (hiện trả `442`) | Đạt |
  | MC/DC D1(F,T) | `WB-F03-03` | `checkErr=null`, `currentOrder=null` | Kiểm nhánh D1 (hiện trả `442`) | Đạt |
  | P2: D2(T) | `WB-F03-04` | `shipper_id='sh2'` | `400` (`YC-511`) | Đạt |
  | P3: Luồng chính | `WB-F03-05` | `status='pending'`, `shipper_id=null` | `200`, `status='shipped'` (`YC-511`) | Đạt |
  | P4: D3(T) | `WB-F03-06` | `updateErr={message:'update failed'}` | `500` | Đạt |
  | P5: DB throw | `WB-F03-07` | Query `orders` ném lỗi | `500` | Đạt |
  | Đặc tả YC-512 (H-08) | `WB-F03-08` | Đơn không tồn tại `id=9999` | `404` chuẩn (`YC-512`) | **Không đạt** (trả `442`) |
  | Đặc tả YC-512 (H-05) | `WB-F03-09` | Đơn `status='cancelled'`, `shipper_id=null` | `400` (`YC-512`) | **Không đạt** (trả `200`) |
- **Đường chưa phủ và lý do:** Không có (14/14 câu lệnh = 100%, 8/8 nhánh = 100%).

---

## 4. `[WB-F04] PUT /shipper/orders/:id/complete`

- **Work type:** Hàm hộp trắng · **Assignee:** Phan Anh Nguyễn · **Labels:** `c5`
- **Trường số:** `N = 12`, `E = 15`, `V(G) = 5`, `Số đường cơ bản = 5`, `% câu lệnh = 100`, `% nhánh = 100`
- **Liên kết (`relates to`):** `YC-513` (`OMNI-130`), `YC-514` (`OMNI-131`), `YC-515` (`OMNI-132`)
- **Vị trí mã:** `MobileApp/backend/src/routes/shipper.js` dòng 123–169 (middleware `shipperAuth` dòng 7).
- **Đồ thị luồng điều khiển (CFG):**
```mermaid
flowchart TD
  N1["1 (L123-125): Entry, đọc req.params.id"] --> N2["2 (L128-132): Query orders.single()"]
  N2 -- throw --> N11["11 (L165-168): catch -> 500"] --> N12(("12: END"))
  N2 -- ok --> N3{"3 (L134): checkErr || !currentOrder"}
  N3 -- T --> N4["4 (L135): return 442"] --> N12
  N3 -- F --> N5{"5 (L138): shipper_id !== user.id && role !== 'admin'"}
  N5 -- T --> N6["6 (L139): return 403"] --> N12
  N5 -- F --> N7["7 (L143-151): Update orders completed"] --> N8{"8 (L153): updateErr?"}
  N8 -- T --> N11
  N8 -- F --> N9["9 (L156-159): Update payments completed"] --> N10["10 (L161-164): return 200"] --> N12
```
- **Tính V(G):** `N = 12`, `E = 15`, `P = 4` (nhánh throw nút 2, D1 L134, D2 L138, D3 L153) → `V(G) = 15 − 12 + 2 = 5`, `P + 1 = 5` (khớp). Bổ sung MC/DC cho D1 (`checkErr || !currentOrder`) và D2 (`shipper_id !== req.user.id && req.user.role !== "admin"`).
- **Bảng đường cơ bản & MC/DC → Ca Jest (`tests/shipper.wb.test.js`):**
  | Đường / MC/DC | Ca Jest | Đầu vào & Mock Supabase | Kết quả mong đợi theo YC | Thực tế |
  |---|---|---|---|---|
  | Auth | `WB-F04-01` | Vai `cskh` | `403` (`YC-515`) | Đạt |
  | P1: D1(T,T) | `WB-F04-02` | `checkErr={code:'PGRST116'}` | Kiểm nhánh D1 (hiện trả `442`) | Đạt |
  | MC/DC D1(F,T) | `WB-F04-03` | `checkErr=null`, `currentOrder=null` | Kiểm nhánh D1 (hiện trả `442`) | Đạt |
  | P2: D2(T,T) | `WB-F04-04` | `sh2` hoàn tất đơn của `sh1` | `403` (`YC-515`) | Đạt |
  | MC/DC D2(T,F) | `WB-F04-05` | `admin` hoàn tất hộ đơn của `sh1` | `200` (`YC-515`) | Đạt |
  | P3: D2(F,T) | `WB-F04-06` | `sh1` hoàn tất đơn đang `shipped` của mình | `200`, `status='completed'` (`YC-513`) | Đạt |
  | P4: D3(T) | `WB-F04-07` | `updateErr={message:'update failed'}` | `500` | Đạt |
  | P5: DB throw | `WB-F04-08` | Query `orders` ném lỗi | `500` | Đạt |
  | Đặc tả H-08 | `WB-F04-09` | Đơn không tồn tại `id=9999` | `404` chuẩn | **Không đạt** (trả `442`) |
  | Đặc tả YC-514 (H-06) | `WB-F04-10` | Đơn `status='cancelled'` của `sh1` | `400` (`YC-514`) | **Không đạt** (trả `200`) |
  | Đặc tả YC-514 (H-06) | `WB-F04-11` | Đơn `status='pending'` của `sh1` | `400` (`YC-514`) | **Không đạt** (trả `200`) |
- **Đường chưa phủ và lý do:** Không có (15/15 câu lệnh = 100%, 10/10 nhánh = 100%).

---

## 5. `[WB-F05] PUT /orders/:id/status`

- **Work type:** Hàm hộp trắng · **Assignee:** Phan Anh Nguyễn · **Labels:** `c5`
- **Trường số:** `N = 15`, `E = 20`, `V(G) = 7`, `Số đường cơ bản = 7`, `% câu lệnh = 100`, `% nhánh = 100`
- **Liên kết (`relates to`):** `YC-504` (`OMNI-121`), `YC-505` (`OMNI-122`)
- **Vị trí mã:** `MobileApp/backend/src/routes/orders.js` dòng 243–286.
- **Đồ thị luồng điều khiển (CFG):**
```mermaid
flowchart TD
  N1["1 (L243-246): Entry, đọc id & status"] --> N2{"2 (L247): status !== 'cancelled'"}
  N2 -- T --> N3["3 (L248): return 400"] --> N15(("15: END"))
  N2 -- F --> N4["4 (L251-255): Query orders.single()"]
  N4 -- throw --> N14["14 (L282-285): catch -> 500"] --> N15
  N4 -- ok --> N5{"5 (L257): orderError || !order"}
  N5 -- T --> N6["6 (L258): return 404"] --> N15
  N5 -- F --> N7{"7 (L261): order.user_id !== req.user.id"}
  N7 -- T --> N8["8 (L262): return 403"] --> N15
  N7 -- F --> N9{"9 (L265): !['pending','paid'].includes(order.status)"}
  N9 -- T --> N10["10 (L266): return 400"] --> N15
  N9 -- F --> N11["11 (L269-272): Update orders cancelled"] --> N12{"12 (L274): updateError?"}
  N12 -- T --> N14
  N12 -- F --> N13["13 (L276-281): Update payments cancelled & return 200"] --> N15
```
- **Tính V(G):** `N = 15`, `E = 20`, `P = 6` (D1 L247, nhánh throw nút 4, D2 L257, D3 L261, D4 L265, D5 L274) → `V(G) = 20 − 15 + 2 = 7`, `P + 1 = 7` (khớp). Bổ sung MC/DC cho D2 (`orderError || !order`) và cả 2 giá trị hợp lệ của D4 (`pending`, `paid`).
- **Bảng đường cơ bản & MC/DC → Ca Jest (`tests/orders.wb.test.js`):**
  | Đường / MC/DC | Ca Jest | Đầu vào & Mock Supabase | Kết quả mong đợi theo YC | Thực tế |
  |---|---|---|---|---|
  | Auth | `WB-F05-01` | Không kèm token | `401` (`YC-505`) | Đạt |
  | P1: D1(T) | `WB-F05-02` | `status='completed'` | `400` (`YC-505`) | Đạt |
  | P2: D2(T,T) | `WB-F05-03` | `orderError={code:'PGRST116'}` | `404` (`YC-504`) | Đạt |
  | MC/DC D2(F,T) | `WB-F05-04` | `orderError=null`, `order=null` | `404` (`YC-504`) | Đạt |
  | P3: D3(T) | `WB-F05-05` | `u2` hủy đơn của `u1` | `403` (`YC-505`) | Đạt |
  | P4: D4(T) | `WB-F05-06` | Đơn đang `shipped` | `400` (`YC-504`) | Đạt |
  | P5: D4(F) pending | `WB-F05-07` | Chủ đơn hủy đơn `pending` | `200`, `status='cancelled'` (`YC-504`) | Đạt |
  | MC/DC D4(F) paid | `WB-F05-08` | Chủ đơn hủy đơn `paid` | `200`, `status='cancelled'` (`YC-504`) | Đạt |
  | P6: D5(T) | `WB-F05-09` | `updateError={message:'update failed'}` | `500` | Đạt |
  | P7: DB throw | `WB-F05-10` | Query `orders` ném lỗi | `500` | Đạt |
- **Đường chưa phủ và lý do:** Không có (20/20 câu lệnh = 100%, 12/12 nhánh = 100%).

---

## 6. Đề xuất báo lỗi cho B11 (từ các ca hộp trắng thất bại vì mã khác đặc tả)

| STT | Hàm | Ca Jest thất bại | YC vi phạm / Giả thuyết | Thông báo lỗi Jest (tóm tắt) | Ghi chú chuyển cụm báo lỗi B11 |
|---|---|---|---|---|---|
| 1 | `WB-F01` | `WB-F01-13`, `WB-F01-14`, `WB-F01-15` (cùng `WB_12`–`WB_14`) | `YC-405` (`OMNI-95`) / H-16 | `code=123` → Expected `400`, Received `500`; `subtotal=-100000` và `"abc"` → Expected `400`, Received `200` | Cụm C4 (Hà Doãn Quân) — `vouchers.js:132-165` thiếu kiểm tra kiểu `code` và `subtotal > 0` |
| 2 | `WB-F02` | `WB-F02-14` | `YC-309` (`OMNI-166`) / H-01, H-02 | Expected `true` (status 400 hoặc `total_price=330000`), Received `false` (trả `200` với `total_price=0`) | Cụm C3 (Trương Nguyễn Chí Nguyên) — `checkout.js:13-14, 137` tin thẳng `discount_amount` và `shipping_fee` từ client |
| 3 | `WB-F02` | `WB-F02-15` | `YC-312` (`OMNI-169`) / H-03 | Expected `400`, Received `200` | Cụm C3 (Trương Nguyễn Chí Nguyên) — `checkout.js` không kiểm tra/trừ `product_variants.stock` |
| 4 | `WB-F03` | `WB-F03-08` | `YC-512` (`OMNI-129`) / H-08 | Expected `404`, Received `442` | Cụm C5 (Đặng Hải Đăng) — `shipper.js:89` trả mã HTTP không chuẩn `442` |
| 5 | `WB-F03` | `WB-F03-09` | `YC-512` (`OMNI-129`) / H-05 | Expected `400`, Received `200` | Cụm C5 (Đặng Hải Đăng) — `shipper.js:88-96` không kiểm `currentOrder.status === 'pending'` trước khi nhận đơn |
| 6 | `WB-F04` | `WB-F04-09` | H-08 (`shipper.js:135`) | Expected `404`, Received `442` | Cụm C5 (Đặng Hải Đăng) — `shipper.js:135` trả mã HTTP không chuẩn `442` |
| 7 | `WB-F04` | `WB-F04-10`, `WB-F04-11` | `YC-514` (`OMNI-131`) / H-06 | Expected `400`, Received `200` | Cụm C5 (Đặng Hải Đăng) — `shipper.js:134-142` không kiểm `currentOrder.status === 'shipped'` trước khi hoàn tất |
