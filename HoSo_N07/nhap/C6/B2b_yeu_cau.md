---
buoc: B2b
cum: C6
nguoi_viet: Nguyễn Phan Anh
trang_thai: DA_DAY_JIRA
nguoi_ra_soat: Tự duyệt (bỏ qua rà soát theo yêu cầu)
---

# B2b – Yêu cầu, Luật nghiệp vụ, Nghi vấn & Phiên khám phá – Cụm C6 (VIP)

> Parent chung: Epic `[C6] VIP`. Assignee: `Phan Anh Nguyễn` (Nguyễn Phan Anh). Labels: `c6`.
> Giá trị chọn tuân thủ bảng D6 của `testing-deliverables-workflow-v2.md`; mức tin cậy tuân thủ `HoSo_N07/cau_hinh_nhom.md` mục 4.

---

## 1. Yêu cầu (9 YC: `YC-601` → `YC-609`)

### YC-601
- **Work type:** Yêu cầu
- **Summary:** `[YC-601] Customer xem trạng thái gói thành viên và nâng cấp lên VIP 30 ngày tại /profile`
- **Trường = giá trị:** `Loại YC = Chức năng`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Phát biểu:** Customer đang ở gói Standard mở `/profile` → tab "Gói thành viên VIP" thấy trạng thái miễn phí và nút `"Nâng cấp ngay"`, bấm nâng cấp (`POST /user/upgrade-vip`) thì tài khoản chuyển sang `membership_type = 'vip'` với thời hạn 30 ngày và lưu bền vững sau khi tải lại trang.
  - **Luật nghiệp vụ kèm theo:** Hạn sử dụng VIP bằng ngày nâng cấp cộng 30 ngày (`LN-601`); tạo bản ghi `subscriptions` (`amount: 99000`, `status: 'active'`).
  - **Cách nhóm biết:** README mục Tính năng nổi bật; CNPM mục 1.2 (tr. 5), mục 2.1a (tr. 7), mục 4.3 (tr. 20); Quan sát `P-C6-1` dòng 7 (`19:02`); `Profile.jsx:117-132, 207-255`, `user.js:100-141`.
  - **Điểm còn nghi vấn:** `NV-601` (nâng cấp không có bước thanh toán/xác nhận và nâng cấp lại bị ghi đè mất ngày còn lại – `H-11`).

### YC-602
- **Work type:** Yêu cầu
- **Summary:** `[YC-602] API POST /user/upgrade-vip chặn khách chưa đăng nhập (HTTP 401) và không lộ thông tin nhạy cảm`
- **Trường = giá trị:** `Loại YC = Bảo mật và phân quyền`; `Mức tin cậy = Suy ra từ hành vi`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Phát biểu:** Khách chưa đăng nhập (không có JWT hợp lệ) gọi `POST /user/upgrade-vip` bị từ chối với HTTP `401`. Phản hồi API chỉ trả thông tin người dùng an toàn, không trả trường mật khẩu (`password`) và chỉ cho phép vai `customer` sử dụng.
  - **Luật nghiệp vụ kèm theo:** Endpoint đi qua `authMiddleware()` (`user.js:100`).
  - **Cách nhóm biết:** CNPM mục 2.2 (tr. 8), mục 4.3 (tr. 20 – phân quyền `Customer`); Quan sát `P-C6-1` dòng 8–9 (`19:04`, gọi không token trả `401`, gọi bằng `shipper@gmail.com` vẫn trả `200` kèm `password` hash); `user.js:100-120`.
  - **Điểm còn nghi vấn:** `NV-602` (`POST /user/upgrade-vip` trả kèm `password` hash và không chặn vai `shipper`).

### YC-603
- **Work type:** Yêu cầu
- **Summary:** `[YC-603] Thành viên VIP còn hạn mở khoá khu vực ưu đãi /special-offers; khách thường và khách chưa đăng nhập bị khoá`
- **Trường = giá trị:** `Loại YC = Bảo mật và phân quyền`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Phát biểu:** Thành viên VIP còn hạn mở `/special-offers` xem được khu vực "Thế Giới Ưu Đãi VIP" và danh sách sản phẩm ưu đãi; khách chưa đăng nhập thấy màn hình khoá kèm nút chuyển `/login`, còn customer thường thấy màn hình khoá kèm nút chuyển `/profile`.
  - **Luật nghiệp vụ kèm theo:** Chỉ tài khoản có trạng thái VIP còn hiệu lực được mở khoá `/special-offers` (`LN-602`).
  - **Cách nhóm biết:** CNPM mục 2.1a (tr. 7), mục 3.3 (tr. 12); Quan sát `P-C6-1` dòng 1, 3, 4, 7 (`18:49–19:02`); `SpecialOffers.jsx:12-183`.
  - **Điểm còn nghi vấn:** `NV-603` (`vipexpired@gmail.com` đã hết hạn vẫn mở khoá được `/special-offers`); `NV-604` (banner quảng cáo giảm 50% nhưng sản phẩm thực tế chỉ giảm 10%).

### YC-604
- **Work type:** Yêu cầu
- **Summary:** `[YC-604] Trang chi tiết sản phẩm /product/:id hiển thị nổi bật "Giá VIP của bạn" cho VIP và ẩn badge VIP khi sản phẩm không có vip_price`
- **Trường = giá trị:** `Loại YC = Giao diện`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Trung bình`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Phát biểu:** Thành viên VIP xem `/product/:id` của sản phẩm có `vip_price` thấy giá gốc gạch ngang và giá VIP nổi bật kèm nhãn `"Giá VIP của bạn"`; khách thường/chưa đăng nhập thấy giá gốc nổi bật kèm nhãn `"Giá VIP"` mờ; sản phẩm có `vip_price = null` không hiển thị badge VIP.
  - **Luật nghiệp vụ kèm theo:** Badge VIP chỉ hiển thị khi `product.vip_price` có giá trị (`ProductDetail.jsx:221`).
  - **Cách nhóm biết:** CNPM mục 2.1a (tr. 7), mục 5.1 (tr. 22); Quan sát `P-C6-1` dòng 2, 5, 7 (`18:50–19:02`); `ProductDetail.jsx:213-242`.
  - **Điểm còn nghi vấn:** `NV-603` (VIP hết hạn vẫn thấy `"Giá VIP của bạn"`); `NV-606` (chọn biến thể XL giá `350,000₫` nhưng giá VIP hiển thị vẫn giữ cứng `270,000₫`).

### YC-605
- **Work type:** Yêu cầu
- **Summary:** `[YC-605] Tài khoản VIP đã hết hạn (vip_expire_at < hiện tại) không được hưởng ưu đãi VIP trên giao diện và cho phép gia hạn lại`
- **Trường = giá trị:** `Loại YC = Luật nghiệp vụ`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Phát biểu:** Tài khoản VIP đã quá `vip_expire_at` phải mất đặc quyền VIP trên toàn bộ WebClient (`/profile`, `/special-offers`, `/product/:id`, `/checkout`), tính đúng giá gốc khi thanh toán và được phép gia hạn lại gói VIP 30 ngày.
  - **Luật nghiệp vụ kèm theo:** Hiệu lực VIP yêu cầu `membership_type === 'vip'` **và** `vip_expire_at > thời điểm hiện tại` (`LN-602`, `checkout.js:29-31`).
  - **Cách nhóm biết:** README mục Tính năng nổi bật (gói VIP 30 ngày); CNPM mục 1.2 (tr. 5), mục 4.2 (tr. 16 – cột `vip_expire_at`); Quan sát `P-C6-1` dòng 6 (`19:00`) và `P-C6-2` dòng 7 (`19:00` – đơn `#11` lệch `+100,000₫`); `Profile.jsx:208`, `SpecialOffers.jsx:12`, `ProductDetail.jsx:216`, `Checkout.jsx:46`, `checkout.js:29-31`.
  - **Điểm còn nghi vấn:** `NV-603` (toàn bộ giao diện WebClient bỏ qua `vip_expire_at`).

### YC-606
- **Work type:** Yêu cầu
- **Summary:** `[YC-606] Thành viên VIP còn hạn được tự động áp giá VIP khi thanh toán và áp voucher trên tạm tính sau giảm VIP`
- **Trường = giá trị:** `Loại YC = Chức năng`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Phát biểu:** Thành viên VIP còn hạn mở `/checkout` được tự động trừ dòng `Đặc quyền VIP` theo giá VIP của sản phẩm, áp mã giảm giá voucher trên tạm tính sau giảm VIP, và tổng tiền lưu đơn hàng trên server khớp số tiền hiển thị trên `/checkout`.
  - **Luật nghiệp vụ kèm theo:** `LN-603` (giá VIP, ngưỡng phí ship `≥ 500.000₫` tính trên tạm tính sau giảm VIP, voucher tính trên tạm tính sau giảm VIP).
  - **Cách nhóm biết:** README mục Tính năng nổi bật; CNPM mục 1.2 (tr. 5), mục 2.1a (tr. 7); Quan sát `P-C6-2` dòng 3–4 (`18:55–18:56`, đơn `#7` = `500,000₫`, đơn `#8` + `VALID10` = `450,000₫`); `Checkout.jsx:76-96`, `checkout.js:73-137`.
  - **Điểm còn nghi vấn:** `NV-604` (đơn VIP `< 500,000₫` vẫn tính phí ship `30,000₫`, trái với mô tả miễn phí ship toàn quốc); `NV-605`, `NV-606` (lệch FE–BE khi `vip_price = null` hoặc biến thể có giá khác giá gốc).

### YC-607
- **Work type:** Yêu cầu
- **Summary:** `[YC-607] Giá VIP tính giữa giao diện /checkout và backend POST /checkout phải nhất quán cho mọi sản phẩm và biến thể`
- **Trường = giá trị:** `Loại YC = Luật nghiệp vụ`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Phát biểu:** Tổng tiền thanh toán hiển thị cho khách VIP trên `/checkout` phải khớp chính xác với `total_price` do backend `POST /checkout` tính và lưu vào CSDL, kể cả với sản phẩm không có `vip_price` và biến thể có giá khác giá gốc.
  - **Luật nghiệp vụ kèm theo:** `LN-603`. Không được để giao diện tự giảm 10% khi `vip_price = null` hoặc bỏ qua chênh lệch giá biến thể trong khi backend tính khác.
  - **Cách nhóm biết:** CNPM mục 2.2 (tr. 8 – *Tính nhất quán giá cả*); Quan sát `P-C6-2` dòng 5–6 (`18:57–18:59`, đơn `#9` lệch `+20,000₫`, đơn `#10` lệch `+45,000₫`); `Checkout.jsx:76-81`, `checkout.js:97-125`.
  - **Điểm còn nghi vấn:** `NV-605` (lệch `+20,000₫` với `[QA] Không có giá VIP`), `NV-606` (lệch `+45,000₫` với biến thể XL `350,000₫`).

### YC-608
- **Work type:** Yêu cầu
- **Summary:** `[YC-608] Backend POST /checkout bảo toàn giá sản phẩm và giá VIP phía server, bỏ qua giá giả mạo từ client`
- **Trường = giá trị:** `Loại YC = Bảo mật và phân quyền`; `Mức tin cậy = Có tài liệu`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Phát biểu:** Khi nhận yêu cầu `POST /checkout`, backend luôn truy vấn giá sản phẩm, giá biến thể và trạng thái VIP từ CSDL (bỏ qua giá `item.price` gửi từ client); khách thường không được hưởng giá VIP; khách chưa đăng nhập bị chặn với HTTP `401` (UI chuyển `/login`).
  - **Luật nghiệp vụ kèm theo:** `checkout.js:7` (`authMiddleware()`), `checkout.js:23-31, 73-125`.
  - **Cách nhóm biết:** README mục Kiến trúc (1. Backend API); CNPM mục 1.2 (tr. 5), mục 2.2 (tr. 8); Quan sát `P-C6-2` dòng 1, 2, 8 (`18:50–19:04`: không token → `401`; customer thường đơn `#6` = `600,000₫`; gửi giả mạo `price: 100000` tạo đơn `#12` vẫn lưu đúng `500,000₫`).
  - **Điểm còn nghi vấn:** Không có trong phạm vi giá sản phẩm/VIP (riêng `shipping_fee`/`discount_amount` đã được cụm C3 ghi nhận tại `NV-306`).

### YC-609
- **Work type:** Yêu cầu
- **Summary:** `[YC-609] Ngưỡng miễn phí vận chuyển cho đơn VIP trên /checkout áp dụng khi tạm tính sau giảm VIP ≥ 500.000₫`
- **Trường = giá trị:** `Loại YC = Luật nghiệp vụ`; `Mức tin cậy = Đã kiểm chứng`; `Ưu tiên kiểm thử = Cao`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Phát biểu:** Trên `/checkout`, đơn hàng của thành viên VIP được miễn phí vận chuyển (`0₫`) khi tạm tính sau giảm VIP đạt từ `500.000₫` trở lên, và chịu phí vận chuyển `30.000₫` khi tạm tính sau giảm VIP nhỏ hơn `500.000₫`.
  - **Luật nghiệp vụ kèm theo:** Biên `499.999₫` → `30.000₫`; biên `500.000₫` và `500.001₫` → `0₫` (`LN-603`).
  - **Cách nhóm biết:** Quan sát `P-C6-2` dòng 3 (`18:55`, thử lặp có chủ đích 3 ca biên VIP `499.999 / 500.000 / 500.001` cùng 2 đơn VIP dưới 500k là `#9` và `#10`); `Checkout.jsx:84-85`.
  - **Điểm còn nghi vấn:** `NV-604` (mâu thuẫn giữa quy tắc `≥ 500.000₫` trên `/checkout` với mô tả `"Miễn phí vận chuyển toàn quốc không yêu cầu giá trị đơn hàng"` trên `/special-offers` và `/profile`).

---

## 2. Luật nghiệp vụ (3 LN: `LN-601` → `LN-603`)

### LN-601
- **Work type:** Luật nghiệp vụ
- **Summary:** `[LN-601] Thời hạn gói VIP bằng 30 ngày kể từ thời điểm nâng cấp`
- **Trường = giá trị:** `Số lần thử lại = 3`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Luật:** Khi gọi `POST /user/upgrade-vip`, backend đặt `membership_type = 'vip'` và `vip_expire_at = now + 30 ngày` (`user.js:107-115`), đồng thời ghi đè `vip_expire_at` cũ nếu tài khoản đã là VIP.
  - **Phép thử đã làm:** Thử 3 lần ở `P-C6-1` dòng 7 (`customer@gmail.com` nâng VIP → `18/1/2027`), dòng 8 (`vip@gmail.com` gọi lại API bị ghi đè thành `now + 30 ngày`), dòng 9 (`shipper@gmail.com` gọi API → `18/1/2027`).
  - **Số lần thử lại:** 3
  - **YC liên quan:** `YC-601`, `YC-602`

### LN-602
- **Work type:** Luật nghiệp vụ
- **Summary:** `[LN-602] Điều kiện hiệu lực thành viên VIP (membership_type = vip và chưa hết hạn)`
- **Trường = giá trị:** `Số lần thử lại = 1`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Luật:** Backend xác định VIP hợp lệ khi `membership_type === 'vip'` và `vip_expire_at > now` (`checkout.js:29-31`). Giao diện hiện tại chỉ kiểm `membership_type === 'vip'` (`Profile.jsx:208`, `SpecialOffers.jsx:12`, `ProductDetail.jsx:216`, `Checkout.jsx:46`).
  - **Phép thử đã làm:** Thử với `vipexpired@gmail.com` (hết hạn 1 ngày) ở `P-C6-1` dòng 6 và `P-C6-2` dòng 7 (đơn `#11`: FE tính VIP `500,000₫`, BE tính giá gốc `600,000₫`).
  - **Số lần thử lại:** 1
  - **YC liên quan:** `YC-603`, `YC-605`

### LN-603
- **Work type:** Luật nghiệp vụ
- **Summary:** `[LN-603] Quy tắc tính giá VIP, phí ship sau VIP và voucher khi thanh toán`
- **Trường = giá trị:** `Số lần thử lại = 3`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Luật:** Trên `/checkout`: `subtotalAfterVip = cartTotal - vipDiscount`; `shippingFee = subtotalAfterVip >= 500000 ? 0 : 30000`; voucher giảm theo `subtotalAfterVip`. Trên backend (`checkout.js:97-125`): biến thể giảm theo tỷ lệ `product.vip_price / product.price`; nếu `product.vip_price = null` thì giữ giá gốc.
  - **Phép thử đã làm:** Thử 3 biên VIP `499.999 / 500.000 / 500.001` (`P-C6-2` dòng 3), VIP + `VALID10` (dòng 4), `vip_price = null` (dòng 5), biến thể XL `350.000₫` (dòng 6).
  - **Số lần thử lại:** 3
  - **YC liên quan:** `YC-606`, `YC-607`, `YC-609`

---

## 3. Nghi vấn (7 NV: `NV-601` → `NV-607`)

### NV-601
- **Work type:** Nghi vấn
- **Summary:** `[NV-601] Nâng cấp VIP miễn phí không qua thanh toán và nâng lại làm mất số ngày VIP còn lại (H-11)`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Điểm chưa rõ:** Bấm `"Nâng cấp ngay"` kích hoạt VIP tức thì không qua thanh toán dù giao diện ghi `99K/Tháng` (`P-C6-1` dòng 7); gọi lại `POST /user/upgrade-vip` cho `vip@gmail.com` ghi đè `vip_expire_at` thành `now + 30 ngày`, mất gần 30 ngày còn lại (`P-C6-1` dòng 8).
  - **Vì sao:** `user.js:105-115` bỏ qua bước thanh toán (giả lập) và luôn tính từ `new Date()` thay vì cộng dồn từ `vip_expire_at` hiện tại.
  - **Cách xử lý:** Đưa vào TC ở B6; hỏi nhóm chốt phần thanh toán giả lập có báo lỗi không, riêng phần ghi đè mất ngày còn lại đủ căn cứ theo dõi ở B11.
  - **Ảnh hưởng:** Khách gia hạn sớm bị mất ngày đã mua; người dùng tự nâng VIP miễn phí không tốn phí.
  - **YC liên quan:** `YC-601`

### NV-602
- **Work type:** Nghi vấn
- **Summary:** `[NV-602] POST /user/upgrade-vip trả kèm trường password hash và cho phép vai shipper nâng cấp VIP`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Điểm chưa rõ:** Phản hồi `POST /user/upgrade-vip` trả nguyên đối tượng `user` chứa trường `"password": "$2a$10$..."` (`P-C6-1` dòng 8–9), đồng thời tài khoản `shipper@gmail.com` gọi endpoint này vẫn nhận HTTP `200` và chuyển sang `membership_type = "vip"` (`P-C6-1` dòng 9).
  - **Vì sao:** `user.js:100` dùng `authMiddleware()` không giới hạn `["customer"]`, và `user.js:116` dùng `.select()` không loại trừ cột `password`.
  - **Cách xử lý:** Thiết kế TC bảo mật API ưu tiên Cao ở B6 để làm căn cứ báo lỗi bảo mật ở B11.
  - **Ảnh hưởng:** Lộ hash mật khẩu qua API và sai phạm vi phân quyền vai trò.
  - **YC liên quan:** `YC-602`

### NV-603
- **Work type:** Nghi vấn
- **Summary:** `[NV-603] Tài khoản VIP hết hạn vẫn mở khoá /special-offers, thấy "Giá VIP của bạn", không có nút gia hạn và lệch +100.000₫ khi đặt hàng`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Điểm chưa rõ:** `vipexpired@gmail.com` (hết hạn `18/12/2026`) vẫn mở khoá `/special-offers`, thấy `"Giá VIP của bạn"` trên `/product/26`, không có nút gia hạn trên `/profile` (`P-C6-1` dòng 6), và trên `/checkout` hiện `500,000₫` nhưng **Đơn #11** lưu server lại là `600,000₫` (`P-C6-2` dòng 7).
  - **Vì sao:** `Profile.jsx:208`, `SpecialOffers.jsx:12`, `ProductDetail.jsx:216`, `Checkout.jsx:46` chỉ kiểm `membership_type === 'vip'`, bỏ qua `vip_expire_at`; trong khi `checkout.js:29-31` có kiểm `vip_expire_at > now`.
  - **Cách xử lý:** Thiết kế TC ưu tiên Cao ở B6 (phối hợp với `NV-304` cụm C3 để tránh báo trùng Bug ở B11).
  - **Ảnh hưởng:** Khách bị tính cao hơn `100.000₫` so với giá xác nhận và không có cách gia hạn gói VIP trên web.
  - **YC liên quan:** `YC-603`, `YC-604`, `YC-605`

### NV-604
- **Work type:** Nghi vấn
- **Summary:** `[NV-604] Mô tả đặc quyền VIP ("miễn phí vận chuyển toàn quốc", "giảm 50%") mâu thuẫn với thực tế tính phí và hiển thị`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Điểm chưa rõ:** `/special-offers` và `/profile` ghi `"Miễn phí vận chuyển toàn quốc không yêu cầu giá trị đơn hàng"` và `"giảm nửa giá (50%)"`, nhưng thực tế 3 sản phẩm trên `/special-offers` chỉ giảm 10% (`P-C6-1` dòng 4) và đơn VIP `< 500,000₫` (`Biên VIP 499.999`, đơn `#9`, `#10`) vẫn bị thu `30,000₫` phí ship (`P-C6-2` dòng 3, 5, 6).
  - **Vì sao:** Văn bản trên `Profile.jsx:247` và `SpecialOffers.jsx:70, 159-163` ghi cứng không khớp với công thức `Checkout.jsx:85` (`≥ 500.000₫`) và giá `vip_price` trong CSDL.
  - **Cách xử lý:** Đưa vào TC giao diện/nội dung ở B6; chốt mức Severity (Trung bình/Thấp) ở B11.
  - **Ảnh hưởng:** Gây hiểu nhầm cho khách hàng về quyền lợi khi nâng cấp VIP.
  - **YC liên quan:** `YC-603`, `YC-606`, `YC-609`

### NV-605
- **Work type:** Nghi vấn
- **Summary:** `[NV-605] Lệch +20.000₫ giữa /checkout và đơn lưu server cho khách VIP mua sản phẩm không có vip_price`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Điểm chưa rõ:** `vip@gmail.com` mua `[QA] Không có giá VIP` (`200,000₫`, `vip_price = null`): `/checkout` tự giảm 10% (`-20,000₫`) báo tổng `210,000₫`, nhưng **Đơn #9** lưu server lại là `230,000₫` (`P-C6-2` dòng 5). Ngoài ra `SpecialOffers.jsx:25` lại fallback giảm 50% khi `vip_price = null`.
  - **Vì sao:** `Checkout.jsx:78` fallback `Math.round(item.price * 0.9)`, còn `checkout.js:121` giữ nguyên `product.price` khi `product.vip_price` là `null`.
  - **Cách xử lý:** Thiết kế TC biên `vip_price = null` ở B6 để báo lỗi căn cứ `YC-607` (`Có tài liệu`).
  - **Ảnh hưởng:** Sai lệch trực tiếp số tiền phải thanh toán của khách VIP.
  - **YC liên quan:** `YC-606`, `YC-607`

### NV-606
- **Work type:** Nghi vấn
- **Summary:** `[NV-606] Lệch +45.000₫ giữa /checkout và đơn lưu server cho khách VIP mua biến thể có giá khác giá gốc`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Điểm chưa rõ:** `vip@gmail.com` mua `[QA] Tồn kho & biến thể` size `XL` (`350,000₫`, giá gốc `300,000₫`, `vip_price = 270,000₫`): `/product/28` và `/checkout` dùng cứng `270,000₫` nên báo tổng `300,000₫`, nhưng **Đơn #10** lưu server lại là `345,000₫` (`350,000 × 0.9 + 30,000`, `P-C6-1` dòng 5, `P-C6-2` dòng 6).
  - **Vì sao:** `ProductDetail.jsx:233` và `Checkout.jsx:78` dùng thẳng `product.vip_price` mà không nhân tỷ lệ theo `selectedVariant.price` như `checkout.js:103-105`.
  - **Cách xử lý:** Thiết kế TC biến thể lệch giá ở B6 để báo lỗi căn cứ `YC-607` (`Có tài liệu`).
  - **Ảnh hưởng:** Khách VIP bị tính cao hơn `45.000₫` so với tổng tiền xác nhận trên màn hình thanh toán.
  - **YC liên quan:** `YC-604`, `YC-606`, `YC-607`

### NV-607
- **Work type:** Nghi vấn
- **Summary:** `[NV-607] Chưa có ảnh chụp màn hình tĩnh tách riêng cho phiên P-C6-1 và P-C6-2 trong HoSo_N07/bang_chung/`
- **Trường = giá trị:** `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Điểm chưa rõ:** Hai phiên `P-C6-1`, `P-C6-2` có video ghi hình quá trình chạy thật trên Chrome nhưng chưa trích ảnh `.png` vào `HoSo_N07/bang_chung/`.
  - **Vì sao:** Phiên chạy khám phá dùng ghi hình trình duyệt; ở bước B10/B11 sẽ chụp ảnh tĩnh riêng cho từng ca kiểm thử/Bug theo đúng quy ước tên `TC-xxx-L1.png`.
  - **Cách xử lý:** Chụp đầy đủ ảnh bằng chứng tĩnh khi thực thi L1 (B10) và báo lỗi (B11).
  - **Ảnh hưởng:** Không ảnh hưởng độ tin cậy quan sát ở B2b, cần lưu ý đảm bảo đủ ảnh khi đến B10–B11.
  - **YC liên quan:** `YC-601`, `YC-607`

---

## 4. Phiên khám phá (2 phiên: `P-C6-1`, `P-C6-2`)

### P-C6-1
- **Work type:** Phiên khám phá
- **Summary:** `[P-C6-1] Khám phá Nâng cấp VIP (US-601) và Hiển thị ưu đãi/giá VIP (US-602)`
- **Trường = giá trị:** `Ngày = 2026-12-19`; `Thời lượng phút = 15`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Hiến chương:** `HoSo_N07/nhap/C6/B2a_hien_chuong.md` mục 2. Phủ `US-601` và `US-602` trên WebClient (`/profile`, `/special-offers`, `/product/:id`) và API `POST /user/upgrade-vip`.
  - **Thời lượng thực tế:** 15 phút (`18:49 – 19:04`, ngày 19/12/2026).
  - **Phát hiện chính:** (1) Nâng cấp VIP miễn phí lập tức không qua thanh toán và gọi lại API ghi đè mất ngày còn lại (`H-11`); (2) `POST /user/upgrade-vip` lộ trường `password` hash và cho phép `shipper` tự nâng VIP; (3) `vipexpired@gmail.com` vẫn mở khoá `/special-offers`, thấy `"Giá VIP của bạn"` và không có nút gia hạn; (4) Banner quảng cáo giảm 50% / freeship toàn quốc mâu thuẫn với thực tế; (5) Biến thể XL `350,000₫` vẫn hiển thị cứng giá VIP `270,000₫`.
  - **YC / NV sinh ra:** `YC-601`–`YC-605`; `LN-601`, `LN-602`; `NV-601`–`NV-604`, `NV-606`, `NV-607`.

### P-C6-2
- **Work type:** Phiên khám phá
- **Summary:** `[P-C6-2] Khám phá Giá VIP khi thanh toán & Bảo toàn giá phía server (US-602, US-603)`
- **Trường = giá trị:** `Ngày = 2026-12-19`; `Thời lượng phút = 14`; `Assignee = Phan Anh Nguyễn`
- **Parent:** `[C6] VIP`
- **Labels:** `c6`
- **Description:**
  - **Hiến chương:** `HoSo_N07/nhap/C6/B2a_hien_chuong.md` mục 3. Phủ `US-602` và `US-603` trên WebClient (`/checkout`, `/orders`) và API `POST /checkout`.
  - **Thời lượng thực tế:** 14 phút (`18:50 – 19:04`, ngày 19/12/2026; chạy xen kẽ hợp lý với `P-C6-1` để thử `customer@gmail.com` trước khi nâng VIP).
  - **Phát hiện chính:** (1) Biên phí ship VIP `499.999 / 500.000 / 500.001` tính đúng sau giảm VIP; (2) Voucher `VALID10` tính trên tạm tính sau VIP (đơn `#8` = `450,000₫`); (3) Phát hiện 3 lỗi lệch tiền FE–BE: VIP hết hạn lệch `+100,000₫` (đơn `#11`), biến thể XL lệch `+45,000₫` (đơn `#10`), SP không có `vip_price` lệch `+20,000₫` (đơn `#9`); (4) Server bỏ qua giá `100,000₫` giả mạo từ client (đơn `#12` lưu đúng `500,000₫`) và chặn không token bằng `401`.
  - **YC / NV sinh ra:** `YC-605`–`YC-609`; `LN-602`, `LN-603`; `NV-603`–`NV-607`.

---

## 5. Liên kết cần tạo trên Jira

| Nguồn | Loại liên kết | Đích |
|---|---|---|
| `YC-601`, `YC-602`, `YC-603`, `YC-604`, `YC-605` | `relates to` | `P-C6-1` |
| `YC-605`, `YC-606`, `YC-607`, `YC-608`, `YC-609` | `relates to` | `P-C6-2` |
| `LN-601` | `relates to` | `YC-601`, `YC-602` |
| `LN-602` | `relates to` | `YC-603`, `YC-605` |
| `LN-603` | `relates to` | `YC-606`, `YC-607`, `YC-609` |
| `NV-601` | `relates to` | `YC-601` |
| `NV-602` | `relates to` | `YC-602` |
| `NV-603` | `relates to` | `YC-603`, `YC-604`, `YC-605` |
| `NV-604` | `relates to` | `YC-603`, `YC-606`, `YC-609` |
| `NV-605` | `relates to` | `YC-606`, `YC-607` |
| `NV-606` | `relates to` | `YC-604`, `YC-606`, `YC-607` |
| `NV-607` | `relates to` | `YC-601`, `YC-607` |

---

## 6. Thống kê, tự kiểm & câu hỏi cần chốt

### Thống kê cụm C6 (9 YC, 3 LN, 7 NV, 2 Phiên)
- **Theo Loại YC:** Chức năng: `2` (`YC-601`, `YC-606`) · Luật nghiệp vụ: `3` (`YC-605`, `YC-607`, `YC-609`) · Bảo mật và phân quyền: `3` (`YC-602`, `YC-603`, `YC-608`) · Giao diện: `1` (`YC-604`) · Phi chức năng: `0`.
- **Theo Mức tin cậy:** Có tài liệu: `7` (`YC-601`, `YC-603`, `YC-604`, `YC-605`, `YC-606`, `YC-607`, `YC-608`) · Đã kiểm chứng: `1` (`YC-609`) · Suy ra từ hành vi: `1` (`YC-602`) · Phỏng đoán: `0`.
- **Theo Ưu tiên kiểm thử:** Cao: `8` · Trung bình: `1` (`YC-604`) · Thấp: `0`.

### Bảng tự kiểm

| # | Tiêu chí kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đúng hệ mã cụm C6 (`YC-601…`, `LN-601…`, `NV-601…`, `P-C6-1/2`) và giá trị chọn D6 | Đạt | Đã đối chiếu A3, D3, D6 |
| 2 | Mọi YC có đủ 4 phần Description và mức tin cậy đúng `cau_hinh_nhom.md` mục 4 | Đạt | Không nâng mức khống |
| 3 | Cả 3 Story cụm C6 (`US-601`–`US-603`) đều có ≥ 1 YC `Bảo mật và phân quyền` | Đạt | `YC-602` (US-601), `YC-603` (US-602), `YC-608` (US-603) |
| 4 | Không có nội dung Mobile App và mục 9.3 | Đạt | Đã loại hoàn toàn |
| 5 | Phiên khám phá có `Ngày` (ISO), `Thời lượng phút`, phát hiện chính & YC/NV sinh ra | Đạt | `2026-12-19`, 15 phút & 14 phút |
| 6 | Có đầy đủ bảng liên kết mục 5 | Đạt | Khớp toàn bộ mã |

### Nguồn đã đọc
- `HoSo_N07/cau_hinh_nhom.md`, `HoSo_N07/jira/jira_config.md`, `testing-deliverables-workflow-v2.md` (A3, B2b, D2, D5, D6, D7)
- `HoSo_N07/nhap/C6/B2a_hien_chuong.md`, `B2a_ghi_chep_P-C6-1.md`, `B2a_ghi_chep_P-C6-2.md`
- `OmniMart_BTL-main/README.md`, `OmniMart_BTL-main/BaoCao_OmniMart_CNPM.docx`
- `user.js`, `checkout.js`, `Profile.jsx`, `SpecialOffers.jsx`, `ProductDetail.jsx`, `Checkout.jsx`, `seed_qa.sql`

### Câu hỏi cần chốt
1. **YC Phi chức năng cho cụm C6:** Cụm C6 chưa có căn cứ chọn ngưỡng hiệu năng cụ thể trong tài liệu; có cần gộp ngưỡng thời gian phản hồi chung ở B2d không?
2. **Trùng lặp với cụm C3 (`NV-304` vs `NV-603`):** Lỗi lệch `+100.000₫` với `vipexpired@gmail.com` xuất hiện ở cả C3 (`NV-304`) và C6 (`NV-603`). Nhóm chốt báo 1 Bug chung ở cụm nào tại B11 để tránh trùng?
3. **Nâng VIP không qua thanh toán (`NV-601` / `H-11`):** Phần thanh toán `99K/Tháng` hiện được ghi chú trong mã là giả lập (`user.js:105-106`); nhóm chốt chỉ báo lỗi phần **ghi đè mất ngày còn lại** hay báo cả phần bỏ qua thanh toán?
