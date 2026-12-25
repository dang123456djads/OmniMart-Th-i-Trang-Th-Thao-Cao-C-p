# KỊCH BẢN NHÓM 07, HỆ THỐNG OMNIMART

Tệp này chứa toàn bộ thẻ sẽ đưa lên Jira: user story, use case, yêu cầu, ca kiểm tra và bug. Mỗi thẻ đã viết xong tên, vị trí, liên kết và mô tả. AI chỉ chép, không viết thêm.

Chưa biết mình đang ở bước nào thì dán `prompt/00_toi_lam_gi_tiep.md` cho AI. Phần chính của mỗi bạn là hai việc sau.

1. Dán `prompt/03_day_the_len_jira.md` cho AI để đưa user story, use case, yêu cầu và ca kiểm tra lên Jira.
2. Dán `prompt/04_day_ket_qua_len_jira.md` cho AI để đưa kết quả chạy và bug lên Jira. Kết quả đã có sẵn trong `chay/ket_qua_<Tên>.md`, không phải chạy lại.

Cả 29 bug trong tệp này đều đã gặp trong lượt chạy ngày 24/12/2026 và có ảnh.

## Phần của ai

| Người | Tên trong tệp | Dòng bắt đầu | Dòng kết thúc | Story | Use case | Yêu cầu | Ca kiểm thử | Bug |
|---|---|---|---|---|---|---|---|---|
| Đặng Hải Đăng | Dang | 81 | 1206 | 4 | 6 | 9 | 22 | 6 |
| Lê Quang Trường | Truong | 1207 | 2750 | 5 | 7 | 11 | 28 | 13 |
| Hà Doãn Quân | Quan | 2751 | 4077 | 6 | 8 | 13 | 28 | 2 |
| Trương Nguyễn Chí Nguyên | Nguyen | 4078 | 5081 | 4 | 4 | 10 | 20 | 5 |
| Nguyễn Phan Anh | Phan_Anh | 5082 | 6149 | 4 | 6 | 10 | 23 | 3 |
| Cả nhóm | | | | 23 | 31 | 53 | 121 | 29 |

## Bảy Epic

Đăng tạo trước, theo `prompt/02_dung_space_jira.md`. [C1] Tài khoản và phân quyền. [C2] Sản phẩm và danh mục. [C3] Giỏ hàng và đặt hàng. [C4] Mã giảm giá. [C5] Vòng đời đơn hàng. [C6] Thành viên VIP. [C7] Đánh giá và chat hỗ trợ.

## Cách đọc một thẻ

Dòng `### [Mã] Tên` là tên thẻ trên Jira, lấy cả phần trong ngoặc vuông. Dòng ngay dưới ghi loại, vị trí, liên kết và mức ưu tiên. Phần nằm giữa hai dấu MO_TA và HET là mô tả, chép nguyên văn.

## Muốn tự xem lại trên web

Phần này không bắt buộc.

Mở ba cửa sổ PowerShell tại thư mục gốc của project, mỗi cửa sổ chạy một lệnh rồi để nguyên.

```powershell
cd OmniMart_BTL-main\MobileApp\backend; npm run dev
```

```powershell
cd OmniMart_BTL-main\WebAdmin; npm run dev -- --port 5173 --strictPort
```

```powershell
cd OmniMart_BTL-main\WebClient; npm run dev -- --port 5174 --strictPort
```

Trang bán hàng ở http://localhost:5174, trang quản trị ở http://localhost:5173. Mọi tài khoản mẫu có mật khẩu 123456.

| Tài khoản | Dùng để |
|---|---|
| customer@gmail.com | Khách thường, có 2 địa chỉ và đơn 1 đến 4 |
| noaddress@gmail.com | Khách chưa có địa chỉ, chưa có đơn |
| vip@gmail.com | Khách VIP còn hạn, có đơn 5 |
| vipexpired@gmail.com | Khách đã hết hạn VIP |
| locked@gmail.com | Tài khoản đang bị khoá |
| dang@gmail.com | Admin |
| cskh@gmail.com | CSKH |
| thukho@gmail.com | Thủ kho |
| shipper@gmail.com | Shipper, đang giao đơn 2 |
| shipper2@gmail.com | Shipper thứ hai |

**Nạp lại dữ liệu mẫu** theo mục G0.3 trong `testing-deliverables-workflow-v2.md`. Việc này xoá hết đơn hàng, giỏ hàng và đánh giá. Nếu cả nhóm đang dùng chung một cơ sở dữ liệu thì phải báo nhau trước và mỗi lúc chỉ một người chạy. Nạp xong thì đăng nhập lại ở mọi trình duyệt.

**Ca cần hai người** thì mở hai trình duyệt khác nhau, ví dụ Chrome và Edge. Hai thẻ trong cùng một trình duyệt sẽ dùng chung tài khoản.

### Chỗ dễ nhầm khi bấm

- Đăng nhập bằng mật khẩu 123456, Chrome có thể hiện hộp cảnh báo mật khẩu bị lộ và che trang. Bấm OK rồi làm tiếp. Đây là của Chrome, không phải lỗi của web.
- Trang quản trị báo kết quả bằng hộp thoại nhỏ ở giữa màn hình. Chụp ảnh khi hộp thoại còn mở, bấm OK là mất.
- Trang bán hàng báo kết quả ở góc trên bên phải và tự tắt sau vài giây. Thông báo này che nút Logout, chờ nó tắt rồi mới bấm.
- Tìm sản phẩm bằng ô Search... nằm cạnh các nút All, Giày, Quần áo, Phụ kiện ở trang chủ.
- Nút lưu sản phẩm mới tên là Đăng sản phẩm. Nút lưu mã giảm giá tên là Tạo Voucher.
- Xem số tồn bằng nút hình cây bút cạnh Gỡ bỏ ở trang Sản phẩm, rồi chọn tab Biến thể & Tồn kho.
- Trang Mã Giảm Giá có thể có thêm mã ngoài dữ liệu của ca, ví dụ SALE20, FREESHIP, WELCOME10. Đủ 5 mã đã nêu và không có EXPIRED là được.
- Ở TC-707 phải nhìn nút chat ngay sau khi CSKH gửi tin.

---

# PHẦN CỦA Đặng Hải Đăng

## Bộ US-501, Epic C5

US-501 nói người dùng muốn gì. UC-501 và UC-506 kể người dùng làm từng bước ra sao. YC-501, YC-502 và YC-503 nêu điều hệ thống phải đảm bảo. TC-501, TC-502, TC-503, TC-504, TC-513 và TC-802 kiểm lại các điều đó. BUG-61 là lỗi gặp khi chạy TC-502.

### [US-501] Là khách hàng, tôi muốn xem và huỷ đơn của mình

Loại: Story. Nằm dưới: Epic C5. Nối với: không.

<!-- MO_TA -->
Khách hàng theo dõi các đơn đã đặt và huỷ đơn khi đơn chưa được giao đi.

User story này có use case UC-501 và UC-506, yêu cầu YC-501, YC-502 và YC-503.
<!-- HET -->

### [UC-501] Xem đơn hàng của mình

Loại: Use case. Nằm dưới: Epic C5. Nối với: US-501.

<!-- MO_TA -->
Người thực hiện là khách hàng. Use case này thuộc US-501, yêu cầu liên quan là YC-501 và YC-502.

**Mục đích.** Khách biết đơn của mình đang ở bước nào và gồm những gì.

**Điều kiện trước.** Khách hàng đã đăng nhập và đã có đơn.

**Luồng chính**

1. Khách mở trang Đơn hàng.
2. Trang hiện các đơn của khách với mã, ngày đặt, trạng thái và tổng tiền.
3. Khách bấm Xem chi tiết ở một đơn.
4. Trang hiện sản phẩm, size, số lượng, đơn giá, tạm tính, phí vận chuyển và tổng cộng.

Luồng chính được kiểm bằng TC-501 và TC-502.

**Ngoại lệ 1, chưa đăng nhập.** Xảy ra ở bước 1. Trang chuyển tới trang đăng nhập, không thấy đơn nào. Kiểm bằng TC-503.

**Ngoại lệ 2, gõ đường dẫn đơn của người khác.** Xảy ra ở bước 3. Không thấy sản phẩm, trạng thái và tổng tiền của đơn đó. Kiểm bằng TC-513.

**Kết quả sau cùng.** Khách chỉ xem được đơn của mình.
<!-- HET -->

### [UC-506] Huỷ đơn hàng

Loại: Use case. Nằm dưới: Epic C5. Nối với: US-501.

<!-- MO_TA -->
Người thực hiện là khách hàng. Use case này thuộc US-501, yêu cầu liên quan là YC-503.

**Mục đích.** Khách bỏ một đơn không muốn mua nữa.

**Điều kiện trước.** Khách hàng đã đăng nhập và có đơn Đang xử lý.

**Luồng chính**

1. Khách mở trang Đơn hàng, bấm Hủy đơn hàng ở đơn muốn bỏ.
2. Trang hỏi lại trước khi huỷ.
3. Khách bấm Xác nhận hủy.
4. Trang báo "Đơn hàng đã được hủy".

Luồng chính được kiểm bằng TC-802.

**Ngoại lệ, đơn Đang giao, Hoàn thành hoặc Đã hủy.** Xảy ra ở bước 1. Đơn không có nút Hủy đơn hàng. Kiểm bằng TC-504.

**Kết quả sau cùng.** Đơn là Đã hủy ở trang của khách và trang quản trị, và không còn trong danh sách chờ nhận của shipper.
<!-- HET -->

### [YC-501] Khách hàng xem danh sách và chi tiết đơn

Loại: Yêu cầu. Nằm dưới: Epic C5. Nối với: US-501. Priority: High.

<!-- MO_TA -->
Khách hàng thấy các đơn của mình với mã, ngày đặt, trạng thái, tổng tiền. Chi tiết đơn hiện sản phẩm, size, số lượng, đơn giá, và các dòng tiền cộng lại đúng bằng tổng cộng.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-501](https://nhom6dacntt.atlassian.net/browse/N7-15) Khách hàng xem danh sách đơn của mình
- [TC-502](https://nhom6dacntt.atlassian.net/browse/N7-16) Chi tiết đơn hiện đủ thông tin và các dòng tiền cộng đúng
<!-- HET -->

### [YC-502] Khách hàng chỉ xem được đơn của mình

Loại: Yêu cầu. Nằm dưới: Epic C5. Nối với: US-501. Priority: High.

<!-- MO_TA -->
Chưa đăng nhập thì không xem được đơn nào. Đã đăng nhập thì không xem được đơn của người khác, kể cả khi mở bằng đường dẫn.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-503](https://nhom6dacntt.atlassian.net/browse/N7-17) Không xem được đơn hàng khi chưa đăng nhập
- [TC-513](https://nhom6dacntt.atlassian.net/browse/N7-19) Không xem được đơn hàng của người khác
<!-- HET -->

### [YC-503] Khách hàng huỷ đơn đang xử lý

Loại: Yêu cầu. Nằm dưới: Epic C5. Nối với: US-501. Priority: High.

<!-- MO_TA -->
Khách hàng huỷ được đơn Đang xử lý sau khi xác nhận. Đơn Đang giao, Hoàn thành, Đã hủy không có nút huỷ.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-504](https://nhom6dacntt.atlassian.net/browse/N7-18) Không có nút huỷ ở đơn đang giao, đã hoàn thành, đã huỷ
- [TC-802](https://nhom6dacntt.atlassian.net/browse/N7-20) Luồng huỷ đơn: khách huỷ, shipper và admin đều thấy
<!-- HET -->

### [TC-501] Khách hàng xem danh sách đơn của mình

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-501. Priority: High.

<!-- MO_TA -->
Khách mở trang Đơn hàng để xem các đơn của mình. Trang phải hiện đủ đơn, đúng trạng thái và không lẫn đơn của người khác.

Yêu cầu liên quan là YC-501. Ca có ưu tiên cao, thiết kế theo luồng chính.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

#### Dữ liệu

Đơn 1, 2, 3, 4 của customer. Đơn 5 của khách VIP.

#### Các bước

1. Mở trang Đơn hàng.
2. Đọc mã, ngày đặt, trạng thái và tổng tiền của từng đơn.

#### Kết quả mong đợi

Ở bước 1, có đúng bốn đơn 1, 2, 3, 4, không có đơn 5. Ở bước 2, đơn 1 Đang xử lý, đơn 2 Đang giao, đơn 3 Hoàn thành, đơn 4 Đã hủy. Mỗi đơn có ngày đặt và tổng tiền 330.000₫.
<!-- HET -->

### [TC-502] Chi tiết đơn hiện đủ thông tin và các dòng tiền cộng đúng

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-501. Priority: High.

<!-- MO_TA -->
Khách mở chi tiết một đơn để xem đã mua gì và trả bao nhiêu. Thông tin sản phẩm phải đúng và các khoản tiền cộng lại phải bằng tổng cộng.

Yêu cầu liên quan là YC-501. Ca có ưu tiên cao, thiết kế theo luồng chính.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

#### Dữ liệu

Đơn 3 gồm [QA] Tồn kho & biến thể size L, giá 300.000₫, số lượng 1, tổng 330.000₫.

#### Các bước

1. Mở trang Đơn hàng, bấm Xem chi tiết ở đơn 3.
2. Đọc tên sản phẩm, size, màu, đơn giá, số lượng.
3. Đọc Tạm tính, Phí vận chuyển, Tổng cộng và cộng lại.

#### Kết quả mong đợi

Ở bước 2, đúng sản phẩm, size L, đơn giá 300.000₫, số lượng 1. Ở bước 3, tạm tính 300.000₫, phí vận chuyển 30.000₫, tổng cộng 330.000₫.
<!-- HET -->

### [TC-503] Không xem được đơn hàng khi chưa đăng nhập

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-502. Priority: High.

<!-- MO_TA -->
Đơn hàng có thông tin riêng của khách. Người chưa đăng nhập không được xem, kể cả khi gõ thẳng đường dẫn.

Yêu cầu liên quan là YC-502. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Chưa đăng nhập trang bán hàng.

#### Dữ liệu

Đường dẫn trang đơn hàng là http://localhost:5174/orders.

#### Các bước

1. Gõ đường dẫn trên vào thanh địa chỉ.

#### Kết quả mong đợi

Chuyển tới trang đăng nhập, không thấy đơn nào.
<!-- HET -->

### [TC-504] Không có nút huỷ ở đơn đang giao, đã hoàn thành, đã huỷ

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-503. Priority: High.

<!-- MO_TA -->
Khách chỉ được huỷ đơn đang xử lý. Với đơn đang giao, đã hoàn thành hoặc đã huỷ thì trang không được hiện nút huỷ.

Yêu cầu liên quan là YC-503. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

#### Dữ liệu

Đơn 2 Đang giao, đơn 3 Hoàn thành, đơn 4 Đã hủy.

#### Các bước

1. Mở trang Đơn hàng, xem các nút ở đơn 2, 3, 4.
2. Lần lượt mở chi tiết ba đơn này.

#### Kết quả mong đợi

Ở bước 1 và 2, không đơn nào có nút Hủy đơn hàng.
<!-- HET -->

### [TC-513] Không xem được đơn hàng của người khác

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-502. Priority: High.

<!-- MO_TA -->
Đơn hàng có thông tin riêng của khách. Khách khác không được xem, kể cả khi gõ thẳng đường dẫn.

Yêu cầu liên quan là YC-502. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

#### Dữ liệu

Đơn 5 thuộc khách VIP. Đường dẫn là http://localhost:5174/orders/5.

#### Các bước

1. Gõ đường dẫn trên vào thanh địa chỉ.

#### Kết quả mong đợi

Không thấy sản phẩm, trạng thái và tổng tiền của đơn 5.
<!-- HET -->

### [TC-802] Luồng huỷ đơn: khách huỷ, shipper và admin đều thấy

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-503, YC-506, YC-508. Priority: High.

<!-- MO_TA -->
Khách đổi ý và huỷ đơn đang xử lý. Việc huỷ phải hiện đúng ở trang của khách, trang quản trị và cổng shipper, và không làm thay đổi doanh thu.

Yêu cầu liên quan là YC-503, YC-506 và YC-508. Ca có ưu tiên cao, thiết kế theo luồng hệ thống.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

#### Dữ liệu

Đơn 1 đang xử lý. Khách customer@gmail.com ở trang bán hàng. Admin dang@gmail.com và shipper@gmail.com ở trang quản trị.

#### Các bước

1. Admin mở Tổng quan, ghi lại doanh thu.
2. Khách mở Đơn hàng, bấm Hủy đơn hàng ở đơn 1, đọc câu hỏi, bấm Xác nhận hủy.
3. Khách mở Hồ sơ, chọn Đơn hàng của tôi.
4. Admin mở Đơn hàng xem đơn 1, rồi mở lại Tổng quan. Sau đó đăng xuất.
5. Shipper mở Shipper Portal, tab Đơn hàng chờ nhận.

#### Kết quả mong đợi

Ở bước 2, trang hỏi xác nhận trước khi huỷ. Xác nhận xong báo "Đơn hàng đã được hủy", đơn 1 là Đã hủy và không còn nút huỷ. Ở bước 3, đơn 1 cũng là Đã hủy. Ở bước 4, đơn 1 là Đã hủy, doanh thu không đổi so với bước 1. Ở bước 5, không có đơn 1.
<!-- HET -->

### [BUG-61] Chi tiết đơn ghi miễn phí vận chuyển dù khách đã trả 30.000₫

Loại: Bug. Nằm dưới: Epic C5. Nối với: TC-502, YC-501. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-61.

<!-- MO_TA -->
Đơn 330.000₫ gồm 300.000₫ tiền hàng và 30.000₫ phí vận chuyển. Chi tiết đơn lại ghi tạm tính 330.000₫ và miễn phí vận chuyển, nên khách không biết mình trả thêm khoản gì.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-502, thuộc yêu cầu YC-501.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

#### Các bước

1. Mở trang Đơn hàng, bấm Xem chi tiết ở đơn 3.
2. Đọc Tạm tính, Phí vận chuyển, Tổng cộng.

#### Kết quả thực tế

Tạm tính 330.000₫, phí vận chuyển Miễn phí, tổng cộng 330.000₫, trong khi sản phẩm chỉ có 1 cái giá 300.000₫.

#### Kết quả mong đợi

Tạm tính 300.000₫, phí vận chuyển 30.000₫, tổng cộng 330.000₫.
<!-- HET -->

## Bộ US-502, Epic C5

US-502 nói người dùng muốn gì. UC-502 kể người dùng làm từng bước ra sao. YC-504 và YC-505 nêu điều hệ thống phải đảm bảo. TC-505, TC-506, TC-507, TC-510, TC-514, TC-515, TC-518, TC-519 và TC-520 kiểm lại các điều đó. BUG-17 là lỗi gặp khi chạy TC-507. BUG-19 là lỗi gặp khi chạy TC-510.

### [US-502] Là nhân viên, tôi muốn xem và chuyển trạng thái đơn để xử lý đơn hàng

Loại: Story. Nằm dưới: Epic C5. Nối với: không.

<!-- MO_TA -->
Admin, CSKH và thủ kho xem đơn của mọi khách, tìm đơn và chuyển đơn sang bước tiếp theo.

User story này có use case UC-502, yêu cầu YC-504 và YC-505.
<!-- HET -->

### [UC-502] Xử lý đơn hàng

Loại: Use case. Nằm dưới: Epic C5. Nối với: US-502.

<!-- MO_TA -->
Người thực hiện là admin, CSKH, thủ kho. Use case này thuộc US-502, yêu cầu liên quan là YC-504 và YC-505.

**Mục đích.** Đơn được chuyển sang bước tiếp theo.

**Điều kiện trước.** Nhân viên đã đăng nhập trang quản trị. Có đơn đang chờ xử lý.

**Luồng chính**

1. Nhân viên mở Đơn hàng, thấy đơn của mọi khách.
2. Nhân viên tìm đơn theo mã đơn hoặc tên khách.
3. Nhân viên bấm Chi tiết, bấm Xác nhận & Giao hàng. Đơn chuyển sang Đang giao.
4. Khi khách đã nhận hàng, nhân viên bấm Giao hàng thành công. Đơn chuyển sang Hoàn thành.

Luồng chính được kiểm bằng TC-505, TC-506, TC-514, TC-518 và TC-519.

**Ngoại lệ 1, đơn cần huỷ.** Xảy ra ở bước 3. Nhân viên bấm Hủy đơn. Đơn chuyển sang Đã hủy và không còn nút đổi trạng thái. Kiểm bằng TC-515.

**Ngoại lệ 2, đơn đã hoàn thành nhưng nhân viên vẫn mở trang cũ và bấm Hủy đơn.** Xảy ra ở bước 4. Thao tác bị từ chối, đơn vẫn là Hoàn thành. Kiểm bằng TC-507.

**Ngoại lệ 3, shipper gõ đường dẫn trang quản lý đơn hàng.** Xảy ra ở bước 1. Không thấy đơn nào. Kiểm bằng TC-520.

**Kết quả sau cùng.** Trạng thái đơn chỉ đi tới, không đi lùi. Đơn đã hoàn thành hoặc đã huỷ thì không đổi được nữa.
<!-- HET -->

### [YC-504] Nhân viên xem và tìm đơn

Loại: Yêu cầu. Nằm dưới: Epic C5. Nối với: US-502. Priority: Medium.

<!-- MO_TA -->
Admin, CSKH, thủ kho thấy đơn của mọi khách và tìm được theo mã đơn hoặc tên khách, không phân biệt chữ hoa, chữ thường. Shipper không thấy menu Đơn hàng, mở bằng đường dẫn thì không thấy đơn nào.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng các ca sau.

- [TC-505](https://nhom6dacntt.atlassian.net/browse/N7-25) Admin xem đơn của mọi khách và tìm đơn
- [TC-514](https://nhom6dacntt.atlassian.net/browse/N7-29) CSKH và thủ kho xem được đơn của mọi khách
- [TC-520](https://nhom6dacntt.atlassian.net/browse/N7-33) Shipper không xem được trang quản lý đơn hàng
<!-- HET -->

### [YC-505] Trạng thái đơn chỉ đi tới, không đi lùi

Loại: Yêu cầu. Nằm dưới: Epic C5. Nối với: US-502. Priority: High.

<!-- MO_TA -->
Admin, CSKH và thủ kho chuyển được trạng thái đơn. Đơn chờ xử lý chuyển sang đang giao hoặc huỷ. Đơn đang giao chuyển sang hoàn thành hoặc huỷ. Đơn đã hoàn thành hoặc đã huỷ thì không đổi được nữa, kể cả khi thao tác từ trang mở từ trước.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-506](https://nhom6dacntt.atlassian.net/browse/N7-26) Admin chuyển đơn sang đang giao rồi hoàn thành
- [TC-507](https://nhom6dacntt.atlassian.net/browse/N7-27) Không huỷ được đơn đã hoàn thành từ trang mở từ trước
- [TC-510](https://nhom6dacntt.atlassian.net/browse/N7-28) Shipper không hoàn tất được đơn admin vừa huỷ
- [TC-515](https://nhom6dacntt.atlassian.net/browse/N7-30) Admin huỷ đơn đang chờ xử lý
- [TC-518](https://nhom6dacntt.atlassian.net/browse/N7-31) CSKH chuyển được trạng thái đơn
- [TC-519](https://nhom6dacntt.atlassian.net/browse/N7-32) Thủ kho chuyển được trạng thái đơn
<!-- HET -->

### [TC-505] Admin xem đơn của mọi khách và tìm đơn

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-504. Priority: Medium.

<!-- MO_TA -->
Admin cần tìm nhanh một đơn trong danh sách. Ca này tìm theo mã đơn và theo tên khách, gõ cả chữ thường lẫn chữ hoa.

Yêu cầu liên quan là YC-504. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

#### Dữ liệu

Từ khoá 3, customer demo, CUSTOMER DEMO.

#### Các bước

1. Mở Đơn hàng.
2. Gõ 3 vào ô tìm kiếm.
3. Xoá từ khoá, gõ customer demo.
4. Xoá từ khoá, gõ CUSTOMER DEMO.

#### Kết quả mong đợi

Ở bước 1, có đủ năm đơn, gồm đơn của Customer Demo và Khách VIP Demo. Ở bước 2, chỉ còn đơn 3. Ở bước 3 và 4, đều ra đúng bốn đơn 1, 2, 3, 4.
<!-- HET -->

### [TC-506] Admin chuyển đơn sang đang giao rồi hoàn thành

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-505. Priority: High.

<!-- MO_TA -->
Admin xử lý một đơn từ lúc chờ đến lúc giao xong. Mỗi trạng thái chỉ được hiện nút của bước kế tiếp, đơn đã hoàn thành thì không còn nút nào.

Yêu cầu liên quan là YC-505. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

#### Dữ liệu

Đơn 1 đang chờ xử lý.

#### Các bước

1. Mở Đơn hàng, bấm Chi tiết ở đơn 1, xem các nút.
2. Bấm Xác nhận & Giao hàng, sau đó tải lại trang.
3. Mở lại Chi tiết đơn 1, xem các nút, bấm Giao hàng thành công, sau đó tải lại trang.
4. Mở lại Chi tiết đơn 1.

#### Kết quả mong đợi

Ở bước 1, chỉ có hai nút Xác nhận & Giao hàng và Hủy đơn, không có nút hoàn thành. Ở bước 2, trang báo "Cập nhật trạng thái thành công!", đơn 1 là Đang giao. Ở bước 3, có hai nút Giao hàng thành công và Hủy đơn. Bấm xong đơn 1 là Hoàn thành. Ở bước 4, không còn nút đổi trạng thái nào.
<!-- HET -->

### [TC-507] Không huỷ được đơn đã hoàn thành từ trang mở từ trước

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-505. Priority: High.

<!-- MO_TA -->
Admin đang mở một đơn thì shipper báo đã giao xong. Nếu admin bấm huỷ trên trang chưa tải lại, hệ thống phải từ chối vì đơn đã hoàn thành.

Yêu cầu liên quan là YC-505. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt trên trang quản trị.

#### Dữ liệu

Đơn 2 đang giao. Trình duyệt A dùng dang@gmail.com. Trình duyệt B dùng shipper@gmail.com.

#### Các bước

1. Ở trình duyệt A, mở Đơn hàng, bấm Chi tiết ở đơn 2 và để nguyên.
2. Ở trình duyệt B, mở Shipper Portal, tab Đang đi giao, bấm Đã giao thành công ở đơn 2.
3. Ở trình duyệt A, không tải lại trang, bấm Hủy đơn.
4. Ở trình duyệt A, tải lại trang, xem đơn 2.

#### Kết quả mong đợi

Ở bước 2, trang báo giao hàng thành công. Ở bước 3, bị từ chối, trang không báo cập nhật thành công. Ở bước 4, đơn 2 vẫn là Hoàn thành.
<!-- HET -->

### [TC-510] Shipper không hoàn tất được đơn admin vừa huỷ

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-505, YC-507. Priority: High.

<!-- MO_TA -->
Admin huỷ một đơn đang giao trong lúc shipper chưa tải lại trang. Shipper bấm đã giao thì phải bị từ chối và đơn vẫn là đã huỷ.

Yêu cầu liên quan là YC-505 và YC-507. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt trên trang quản trị.

#### Dữ liệu

Đơn 2 đang giao. Trình duyệt A dùng shipper@gmail.com. Trình duyệt B dùng dang@gmail.com.

#### Các bước

1. Ở trình duyệt A, mở Shipper Portal, tab Đang đi giao và để nguyên.
2. Ở trình duyệt B, mở Đơn hàng, bấm Chi tiết ở đơn 2, bấm Hủy đơn.
3. Ở trình duyệt A, không tải lại trang, bấm Đã giao thành công ở đơn 2.
4. Ở trình duyệt B, tải lại trang, xem đơn 2.

#### Kết quả mong đợi

Ở bước 2, trang báo cập nhật thành công, đơn 2 là Đã hủy. Ở bước 3, bị từ chối, trang không báo giao hàng thành công. Ở bước 4, đơn 2 vẫn là Đã hủy.
<!-- HET -->

### [TC-514] CSKH và thủ kho xem được đơn của mọi khách

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-504. Priority: Medium.

<!-- MO_TA -->
CSKH và thủ kho cũng xử lý đơn nên phải thấy đơn của mọi khách, giống admin.

Yêu cầu liên quan là YC-504. Ca có ưu tiên trung bình, thiết kế theo phân quyền.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Trang quản trị chưa đăng nhập.

#### Dữ liệu

cskh@gmail.com và thukho@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com, mở Đơn hàng.
2. Đăng xuất, đăng nhập bằng thukho@gmail.com, mở Đơn hàng.

#### Kết quả mong đợi

Ở cả hai bước, có đủ năm đơn, gồm đơn của Customer Demo và Khách VIP Demo.
<!-- HET -->

### [TC-515] Admin huỷ đơn đang chờ xử lý

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-505. Priority: High.

<!-- MO_TA -->
Admin huỷ một đơn chưa giao. Đơn phải chuyển sang đã huỷ và không còn đổi trạng thái được nữa.

Yêu cầu liên quan là YC-505. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

#### Dữ liệu

Đơn 5 đang chờ xử lý.

#### Các bước

1. Mở Đơn hàng, bấm Chi tiết ở đơn 5.
2. Bấm Hủy đơn, sau đó tải lại trang.
3. Mở lại Chi tiết đơn 5.

#### Kết quả mong đợi

Ở bước 2, trang báo "Cập nhật trạng thái thành công!", đơn 5 là Đã hủy. Ở bước 3, không còn nút đổi trạng thái nào.
<!-- HET -->

### [TC-518] CSKH chuyển được trạng thái đơn

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-505. Priority: High.

<!-- MO_TA -->
CSKH cũng được xử lý đơn hàng giống admin. Ca này chuyển một đơn từ chờ xử lý sang đang giao rồi hoàn thành.

Yêu cầu liên quan là YC-505. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Trang quản trị chưa đăng nhập.

#### Dữ liệu

cskh@gmail.com, mật khẩu 123456. Đơn 1 đang chờ xử lý.

#### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com, mở Đơn hàng, bấm Chi tiết ở đơn 1.
2. Bấm Xác nhận & Giao hàng, sau đó tải lại trang.
3. Mở lại Chi tiết đơn 1, bấm Giao hàng thành công, sau đó tải lại trang.

#### Kết quả mong đợi

Ở bước 1, có hai nút Xác nhận & Giao hàng và Hủy đơn. Ở bước 2, trang báo "Cập nhật trạng thái thành công!", đơn 1 là Đang giao. Ở bước 3, trang báo cập nhật thành công, đơn 1 là Hoàn thành.
<!-- HET -->

### [TC-519] Thủ kho chuyển được trạng thái đơn

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-505. Priority: High.

<!-- MO_TA -->
Thủ kho cũng được xử lý đơn hàng giống admin. Ca này chuyển một đơn từ chờ xử lý sang đang giao rồi hoàn thành.

Yêu cầu liên quan là YC-505. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Trang quản trị chưa đăng nhập.

#### Dữ liệu

thukho@gmail.com, mật khẩu 123456. Đơn 5 đang chờ xử lý.

#### Các bước

1. Đăng nhập trang quản trị bằng thukho@gmail.com, mở Đơn hàng, bấm Chi tiết ở đơn 5.
2. Bấm Xác nhận & Giao hàng, sau đó tải lại trang.
3. Mở lại Chi tiết đơn 5, bấm Giao hàng thành công, sau đó tải lại trang.

#### Kết quả mong đợi

Ở bước 1, có hai nút Xác nhận & Giao hàng và Hủy đơn. Ở bước 2, trang báo "Cập nhật trạng thái thành công!", đơn 5 là Đang giao. Ở bước 3, trang báo cập nhật thành công, đơn 5 là Hoàn thành.
<!-- HET -->

### [TC-520] Shipper không xem được trang quản lý đơn hàng

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-504. Priority: Medium.

<!-- MO_TA -->
Shipper chỉ làm việc trong cổng shipper. Shipper không được thấy mục Đơn hàng trên menu, và gõ thẳng đường dẫn cũng không xem được đơn nào.

Yêu cầu liên quan là YC-504. Ca có ưu tiên trung bình, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

shipper@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/orders, chờ tải xong.

#### Kết quả mong đợi

Ở bước 1, không có mục Đơn hàng. Ở bước 2, không thấy đơn nào.
<!-- HET -->

### [BUG-17] Huỷ được đơn đã giao xong khi trang quản trị chưa tải lại

Loại: Bug. Nằm dưới: Epic C5. Nối với: TC-507, YC-505. Mức độ: Cao. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-17.

<!-- MO_TA -->
Shipper đã giao xong đơn nhưng admin vẫn huỷ được từ trang mở từ trước. Đơn khách đã nhận hàng lại thành đơn đã huỷ.

Mức độ cao. Bug được tìm thấy khi chạy TC-507, thuộc yêu cầu YC-505.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đơn 2 đang giao. Dùng hai trình duyệt.

#### Các bước

1. Ở trình duyệt A, admin mở Chi tiết đơn 2 và để nguyên.
2. Ở trình duyệt B, shipper bấm Đã giao thành công ở đơn 2.
3. Ở trình duyệt A, không tải lại trang, bấm Hủy đơn, sau đó tải lại trang.

#### Kết quả thực tế

Trang vẫn báo "Cập nhật trạng thái thành công!". Tải lại thì đơn 2 là Đã hủy.

#### Kết quả mong đợi

Bị từ chối, đơn 2 vẫn là Hoàn thành.
<!-- HET -->

### [BUG-19] Shipper hoàn tất được đơn admin đã huỷ

Loại: Bug. Nằm dưới: Epic C5. Nối với: TC-510, YC-505, YC-507. Mức độ: Nghiêm trọng. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-19.

<!-- MO_TA -->
Admin đã huỷ đơn nhưng shipper vẫn bấm hoàn tất được từ trang mở từ trước. Đơn đã huỷ thành đơn hoàn thành và bị tính vào doanh thu.

Mức độ nghiêm trọng. Bug được tìm thấy khi chạy TC-510, thuộc yêu cầu YC-505 và YC-507.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đơn 2 đang giao. Dùng hai trình duyệt.

#### Các bước

1. Ở trình duyệt A, shipper mở tab Đang đi giao và để nguyên.
2. Ở trình duyệt B, admin mở Chi tiết đơn 2, bấm Hủy đơn.
3. Ở trình duyệt A, không tải lại trang, bấm Đã giao thành công ở đơn 2.
4. Ở trình duyệt B, tải lại trang, xem đơn 2.

#### Kết quả thực tế

Thao tác vẫn được nhận, đơn 2 chuyển từ Đã hủy sang Hoàn thành.

#### Kết quả mong đợi

Bị từ chối, đơn 2 vẫn là Đã hủy.
<!-- HET -->

## Bộ US-503, Epic C5

US-503 nói người dùng muốn gì. UC-503 và UC-505 kể người dùng làm từng bước ra sao. YC-506 và YC-507 nêu điều hệ thống phải đảm bảo. TC-508, TC-509 và TC-801 kiểm lại các điều đó. BUG-18 là lỗi gặp khi chạy TC-509.

### [US-503] Là shipper, tôi muốn nhận và hoàn tất đơn giao

Loại: Story. Nằm dưới: Epic C5. Nối với: không.

<!-- MO_TA -->
Shipper tự chọn đơn đang chờ để đi giao, sau đó báo lại khi đã giao xong. Mỗi đơn chỉ có một người giao, nên hai shipper không được cùng nhận một đơn.

User story này có use case UC-503 và UC-505, yêu cầu YC-506 và YC-507.
<!-- HET -->

### [UC-503] Shipper nhận đơn giao

Loại: Use case. Nằm dưới: Epic C5. Nối với: US-503.

<!-- MO_TA -->
Người thực hiện là shipper. Use case này thuộc US-503, yêu cầu liên quan là YC-506.

**Mục đích.** Shipper nhận một đơn đang chờ và trở thành người giao đơn đó.

**Điều kiện trước.** Shipper đã đăng nhập trang quản trị. Có ít nhất một đơn đang chờ và chưa có shipper nào nhận.

**Luồng chính**

1. Shipper mở Shipper Portal, chọn tab Đơn hàng chờ nhận.
2. Trang hiện các đơn đang chờ, kèm người nhận, địa chỉ và tổng tiền. Đơn khách đã huỷ không hiện ở đây.
3. Shipper bấm Nhận giao đơn này ở đơn muốn giao.
4. Trang báo nhận đơn thành công.
5. Đơn chuyển sang tab Đang đi giao của shipper. Khách thấy đơn là Đang giao.

Luồng chính được kiểm bằng TC-801 và TC-802.

**Ngoại lệ 1, shipper khác đã nhận đơn trước.** Xảy ra ở bước 3. Trang báo "Đơn hàng này đã có shipper khác nhận giao từ trước". Đơn vẫn thuộc về người nhận trước. Kiểm bằng TC-508.

**Ngoại lệ 2, khách vừa huỷ đơn trong lúc shipper chưa tải lại trang.** Xảy ra ở bước 3. Thao tác bị từ chối, đơn vẫn là Đã hủy. Kiểm bằng TC-509.

**Kết quả sau cùng.** Đơn là Đang giao và chỉ một shipper giữ đơn. Nếu bị từ chối thì trạng thái đơn không đổi.
<!-- HET -->

### [UC-505] Shipper hoàn tất đơn giao

Loại: Use case. Nằm dưới: Epic C5. Nối với: US-503.

<!-- MO_TA -->
Người thực hiện là shipper. Use case này thuộc US-503, yêu cầu liên quan là YC-507.

**Mục đích.** Shipper báo đã giao xong đơn mình nhận.

**Điều kiện trước.** Shipper đã đăng nhập trang quản trị và đang giữ ít nhất một đơn Đang giao.

**Luồng chính**

1. Shipper mở Shipper Portal, chọn tab Đang đi giao.
2. Shipper bấm Đã giao thành công ở đơn vừa giao.
3. Trang báo giao hàng thành công, đơn rời tab Đang đi giao.
4. Khách và admin thấy đơn là Hoàn thành.

Luồng chính được kiểm bằng TC-801.

**Ngoại lệ, admin vừa huỷ đơn trong lúc shipper chưa tải lại trang.** Xảy ra ở bước 2. Thao tác bị từ chối, đơn vẫn là Đã hủy. Kiểm bằng TC-510.

**Kết quả sau cùng.** Đơn là Hoàn thành. Nếu bị từ chối thì trạng thái đơn không đổi.
<!-- HET -->

### [YC-506] Shipper nhận đơn đang chờ

Loại: Yêu cầu. Nằm dưới: Epic C5. Nối với: US-503. Priority: High.

<!-- MO_TA -->
Shipper thấy các đơn chờ nhận kèm người nhận, địa chỉ, tổng tiền. Mỗi đơn chỉ một shipper nhận được. Đơn đã huỷ thì không nhận được.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-508](https://nhom6dacntt.atlassian.net/browse/N7-39) Hai shipper cùng bấm nhận một đơn thì chỉ một người nhận được
- [TC-509](https://nhom6dacntt.atlassian.net/browse/N7-40) Shipper không nhận được đơn khách vừa huỷ
- [TC-801](https://nhom6dacntt.atlassian.net/browse/N7-41) Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá
- [TC-802](https://nhom6dacntt.atlassian.net/browse/N7-20) Luồng huỷ đơn: khách huỷ, shipper và admin đều thấy
<!-- HET -->

### [YC-507] Shipper hoàn tất đơn mình đang giao

Loại: Yêu cầu. Nằm dưới: Epic C5. Nối với: US-503. Priority: High.

<!-- MO_TA -->
Shipper bấm Đã giao thành công thì đơn chuyển sang Hoàn thành ở phía khách và admin. Đơn đã huỷ thì không hoàn tất được.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-510](https://nhom6dacntt.atlassian.net/browse/N7-28) Shipper không hoàn tất được đơn admin vừa huỷ
- [TC-801](https://nhom6dacntt.atlassian.net/browse/N7-41) Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá
<!-- HET -->

### [TC-508] Hai shipper cùng bấm nhận một đơn thì chỉ một người nhận được

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-506. Priority: High.

<!-- MO_TA -->
Hai shipper cùng thấy một đơn và cùng bấm nhận. Chỉ người bấm trước nhận được, người sau phải được báo là đơn đã có người nhận.

Yêu cầu liên quan là YC-506. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt trên trang quản trị.

#### Dữ liệu

Đơn 1. Trình duyệt A dùng shipper@gmail.com. Trình duyệt B dùng shipper2@gmail.com.

#### Các bước

1. Ở cả hai trình duyệt, mở Shipper Portal, tab Đơn hàng chờ nhận.
2. Ở trình duyệt A, bấm Nhận giao đơn này ở đơn 1.
3. Ở trình duyệt B, không tải lại trang, bấm Nhận giao đơn này ở đơn 1.
4. Ở cả hai trình duyệt, tải lại trang, mở tab Đang đi giao.

#### Kết quả mong đợi

Ở bước 1, cả hai đều thấy đơn 1 và đơn 5, kèm người nhận, địa chỉ, tổng tiền. Ở bước 2, trang báo nhận đơn thành công. Ở bước 3, trang báo "Đơn hàng này đã có shipper khác nhận giao từ trước". Ở bước 4, chỉ trình duyệt A có đơn 1.
<!-- HET -->

### [TC-509] Shipper không nhận được đơn khách vừa huỷ

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-506. Priority: High.

<!-- MO_TA -->
Khách huỷ đơn trong lúc shipper vẫn đang mở danh sách cũ. Shipper bấm nhận thì phải bị từ chối vì đơn đã huỷ.

Yêu cầu liên quan là YC-506. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

#### Dữ liệu

Đơn 1. Trình duyệt A dùng shipper@gmail.com ở trang quản trị. Trình duyệt B dùng customer@gmail.com ở trang bán hàng.

#### Các bước

1. Ở trình duyệt A, mở Shipper Portal, tab Đơn hàng chờ nhận và để nguyên.
2. Ở trình duyệt B, mở Đơn hàng, huỷ đơn 1.
3. Ở trình duyệt A, không tải lại trang, bấm Nhận giao đơn này ở đơn 1.
4. Ở trình duyệt B, tải lại trang, xem đơn 1.

#### Kết quả mong đợi

Ở bước 2, đơn 1 là Đã hủy. Ở bước 3, bị từ chối, trang không báo nhận đơn thành công. Ở bước 4, đơn 1 vẫn là Đã hủy.
<!-- HET -->

### [TC-801] Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-307, YC-308, YC-506, YC-507, YC-701. Priority: High.

<!-- MO_TA -->
Đây là luồng mua hàng trọn vẹn. Khách đặt hàng, shipper nhận và giao, đơn hoàn thành rồi khách viết đánh giá. Sau mỗi bước, trạng thái đơn phải khớp ở cả phía khách và phía quản trị.

Yêu cầu liên quan là YC-307, YC-308, YC-506, YC-507 và YC-701. Ca có ưu tiên cao, thiết kế theo luồng hệ thống.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu, giỏ hàng trống. Dùng hai trình duyệt.

#### Dữ liệu

[QA] Tồn kho & biến thể size L, số lượng 1, giá 300.000₫. Khách customer@gmail.com ở trang bán hàng. Admin dang@gmail.com và shipper@gmail.com ở trang quản trị. Đánh giá 4 sao, nhận xét Vải tốt, đúng mô tả.

#### Các bước

1. Khách thêm sản phẩm vào giỏ, mở trang thanh toán, chọn COD, bấm Xác nhận Đặt hàng. Ghi lại mã đơn mới.
2. Admin mở Đơn hàng, tìm mã đơn mới. Sau đó đăng xuất.
3. Shipper mở Shipper Portal, tab Đơn hàng chờ nhận, bấm Nhận giao đơn này ở đơn mới.
4. Khách tải lại trang Đơn hàng.
5. Shipper mở tab Đang đi giao, bấm Đã giao thành công.
6. Khách tải lại trang Đơn hàng, mở chi tiết đơn, bấm Viết đánh giá, nhập dữ liệu, gửi.
7. Khách đăng xuất, mở trang sản phẩm vừa mua.

#### Kết quả mong đợi

Ở bước 1, trang báo đặt hàng thành công, giỏ trống, đơn mới Đang xử lý, tổng 330.000₫. Ở bước 2, admin thấy đơn mới đang chờ xử lý, tổng 330.000₫. Ở bước 3, trang báo nhận đơn thành công, đơn chuyển sang tab Đang đi giao. Ở bước 4, đơn là Đang giao.

Ở bước 5, trang báo giao hàng thành công, đơn rời tab Đang đi giao. Ở bước 6, đơn là Hoàn thành, gửi đánh giá thành công. Ở bước 7, trang sản phẩm hiện đánh giá 4 sao, tên Customer Demo và nhận xét vừa gửi.
<!-- HET -->

### [BUG-18] Shipper nhận được đơn khách vừa huỷ

Loại: Bug. Nằm dưới: Epic C5. Nối với: TC-509, YC-506. Mức độ: Cao. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-18.

<!-- MO_TA -->
Khách đã huỷ đơn nhưng shipper vẫn nhận được từ danh sách mở từ trước. Shipper sẽ đi giao một đơn mà khách không còn muốn nhận.

Mức độ cao. Bug được tìm thấy khi chạy TC-509, thuộc yêu cầu YC-506.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

#### Các bước

1. Ở trình duyệt A, shipper mở tab Đơn hàng chờ nhận và để nguyên.
2. Ở trình duyệt B, khách customer@gmail.com huỷ đơn 1.
3. Ở trình duyệt A, không tải lại trang, bấm Nhận giao đơn này ở đơn 1.
4. Ở trình duyệt B, tải lại trang Đơn hàng.

#### Kết quả thực tế

Trang báo nhận đơn thành công. Phía khách, đơn 1 từ Đã hủy thành Đang giao.

#### Kết quả mong đợi

Bị từ chối, đơn 1 vẫn là Đã hủy.
<!-- HET -->

## Bộ US-504, Epic C5

US-504 nói người dùng muốn gì. UC-504 kể người dùng làm từng bước ra sao. YC-508 và YC-509 nêu điều hệ thống phải đảm bảo. TC-511, TC-512, TC-516 và TC-517 kiểm lại các điều đó. BUG-20 là lỗi gặp khi chạy TC-511. BUG-21 là lỗi gặp khi chạy TC-512, TC-516 và TC-517.

### [US-504] Là nhân viên, tôi muốn xem trang Tổng quan để nắm tình hình đơn hàng

Loại: Story. Nằm dưới: Epic C5. Nối với: không.

<!-- MO_TA -->
Nhân viên mở trang Tổng quan để biết còn bao nhiêu đơn cần xử lý. Riêng doanh thu chỉ admin được xem.

User story này có use case UC-504, yêu cầu YC-508 và YC-509.
<!-- HET -->

### [UC-504] Xem trang Tổng quan

Loại: Use case. Nằm dưới: Epic C5. Nối với: US-504.

<!-- MO_TA -->
Người thực hiện là admin, CSKH, thủ kho, shipper. Use case này thuộc US-504, yêu cầu liên quan là YC-508 và YC-509.

**Mục đích.** Nhân viên nắm được tình hình đơn hàng.

**Điều kiện trước.** Nhân viên đã đăng nhập trang quản trị.

**Luồng chính**

1. Nhân viên mở Tổng quan.
2. Trang hiện tổng đơn, đơn chờ xử lý và đơn thành công, khớp với danh sách đơn hàng.
3. Admin thấy thêm doanh thu và biểu đồ doanh thu 7 ngày.

Luồng chính được kiểm bằng TC-511 và TC-802.

**Ngoại lệ, người xem là CSKH, thủ kho hoặc shipper.** Xảy ra ở bước 3. Trang Tổng quan mở được nhưng không có số doanh thu và biểu đồ doanh thu. Kiểm bằng TC-512, TC-516 và TC-517.

**Kết quả sau cùng.** Số liệu đúng với danh sách đơn. Chỉ admin thấy doanh thu.
<!-- HET -->

### [YC-508] Trang Tổng quan hiện đúng số liệu

Loại: Yêu cầu. Nằm dưới: Epic C5. Nối với: US-504. Priority: Medium.

<!-- MO_TA -->
Trang Tổng quan hiện doanh thu, tổng đơn, đơn chờ xử lý, đơn thành công và biểu đồ 7 ngày. Các số này phải khớp với danh sách đơn hàng. Doanh thu là tổng tiền của các đơn đã hoàn thành, không tính đơn huỷ.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng các ca sau.

- [TC-511](https://nhom6dacntt.atlassian.net/browse/N7-46) Số liệu trang Tổng quan khớp với danh sách đơn
- [TC-802](https://nhom6dacntt.atlassian.net/browse/N7-20) Luồng huỷ đơn: khách huỷ, shipper và admin đều thấy
<!-- HET -->

### [YC-509] Chỉ admin thấy doanh thu

Loại: Yêu cầu. Nằm dưới: Epic C5. Nối với: US-504. Priority: High.

<!-- MO_TA -->
CSKH, thủ kho và shipper mở được trang Tổng quan nhưng không thấy số doanh thu và biểu đồ doanh thu.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-512](https://nhom6dacntt.atlassian.net/browse/N7-47) CSKH không thấy doanh thu
- [TC-516](https://nhom6dacntt.atlassian.net/browse/N7-48) Thủ kho không thấy doanh thu
- [TC-517](https://nhom6dacntt.atlassian.net/browse/N7-49) Shipper không thấy doanh thu
<!-- HET -->

### [TC-511] Số liệu trang Tổng quan khớp với danh sách đơn

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-508. Priority: Medium.

<!-- MO_TA -->
Admin nhìn trang Tổng quan để nắm tình hình trong ngày. Các con số ở đây phải khớp với danh sách đơn hàng.

Yêu cầu liên quan là YC-508. Ca có ưu tiên trung bình, thiết kế theo luồng chính.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

#### Dữ liệu

Năm đơn mẫu gồm 2 đơn chờ xử lý, 1 đang giao, 1 hoàn thành 330.000₫, 1 đã huỷ.

#### Các bước

1. Mở Đơn hàng, đếm số đơn theo từng trạng thái.
2. Mở Tổng quan, chờ tải xong, đọc các ô số liệu.

#### Kết quả mong đợi

Ở bước 2, Đơn hàng là 5, Đơn hàng chờ xử lý là 2, Đơn hàng thành công là 1, Doanh thu là 330.000₫. Có biểu đồ doanh thu 7 ngày.
<!-- HET -->

### [TC-512] CSKH không thấy doanh thu

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-509. Priority: High.

<!-- MO_TA -->
Doanh thu chỉ dành cho admin. Trang Tổng quan của CSKH không được có số doanh thu.

Yêu cầu liên quan là YC-509. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

cskh@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Mở Tổng quan, chờ tải xong.

#### Kết quả mong đợi

Ở bước 2, trang Tổng quan mở được nhưng không có ô Doanh thu và không có biểu đồ doanh thu.
<!-- HET -->

### [TC-516] Thủ kho không thấy doanh thu

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-509. Priority: High.

<!-- MO_TA -->
Doanh thu chỉ dành cho admin. Trang Tổng quan của thủ kho không được có số doanh thu.

Yêu cầu liên quan là YC-509. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

thukho@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Mở Tổng quan, chờ tải xong.

#### Kết quả mong đợi

Ở bước 2, trang Tổng quan mở được nhưng không có ô Doanh thu và không có biểu đồ doanh thu.
<!-- HET -->

### [TC-517] Shipper không thấy doanh thu

Loại: Ca kiểm thử. Nằm dưới: Epic C5. Nối với: YC-509. Priority: High.

<!-- MO_TA -->
Doanh thu chỉ dành cho admin. Trang Tổng quan của shipper không được có số doanh thu.

Yêu cầu liên quan là YC-509. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

shipper@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Mở Tổng quan, chờ tải xong.

#### Kết quả mong đợi

Ở bước 2, trang Tổng quan mở được nhưng không có ô Doanh thu và không có biểu đồ doanh thu.
<!-- HET -->

### [BUG-20] Ô Đơn hàng chờ xử lý ở trang Tổng quan hiện 0 dù còn đơn chờ

Loại: Bug. Nằm dưới: Epic C5. Nối với: TC-511, YC-508. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-20.

<!-- MO_TA -->
Trang Tổng quan hiện không có đơn nào chờ xử lý, trong khi danh sách đơn vẫn còn. Admin nhìn vào sẽ bỏ sót đơn của khách.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-511, thuộc yêu cầu YC-508.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập trang quản trị bằng dang@gmail.com.

#### Các bước

1. Mở Đơn hàng, đếm số đơn đang chờ xử lý.
2. Mở Tổng quan, xem ô Đơn hàng chờ xử lý.

#### Kết quả thực tế

Danh sách có 2 đơn chờ xử lý nhưng ô Đơn hàng chờ xử lý hiện 0.

#### Kết quả mong đợi

Ô Đơn hàng chờ xử lý hiện 2.
<!-- HET -->

### [BUG-21] CSKH, thủ kho, shipper xem được doanh thu của cửa hàng

Loại: Bug. Nằm dưới: Epic C5. Nối với: TC-512, TC-516, TC-517, YC-509. Mức độ: Cao. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-21.

<!-- MO_TA -->
CSKH, thủ kho và shipper mở trang Tổng quan thì thấy doanh thu giống hệt admin. Đây là số liệu chỉ admin được xem.

Mức độ cao. Bug được tìm thấy khi chạy TC-512, TC-516 và TC-517, thuộc yêu cầu YC-509.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com, mở Tổng quan.
2. Làm lại với thukho@gmail.com và shipper@gmail.com.

#### Kết quả thực tế

Cả ba vai đều thấy ô Doanh thu và biểu đồ doanh thu giống admin.

#### Kết quả mong đợi

Chỉ admin thấy doanh thu.
<!-- HET -->

# PHẦN CỦA Lê Quang Trường

## Bộ US-101, Epic C1

US-101 nói người dùng muốn gì. UC-101 kể người dùng làm từng bước ra sao. YC-101 và YC-102 nêu điều hệ thống phải đảm bảo. TC-101, TC-102, TC-103, TC-114 và TC-803 kiểm lại các điều đó. BUG-01 là lỗi gặp khi chạy TC-102. BUG-02 là lỗi gặp khi chạy TC-103. BUG-31 là lỗi gặp khi chạy TC-803.

### [US-101] Là khách, tôi muốn đăng ký tài khoản để mua hàng

Loại: Story. Nằm dưới: Epic C1. Nối với: không.

<!-- MO_TA -->
Khách mới tự tạo tài khoản bằng họ tên, email và mật khẩu. Nhập sai thì được báo lý do ngay tại trang đăng ký.

User story này có use case UC-101, yêu cầu YC-101 và YC-102.
<!-- HET -->

### [UC-101] Đăng ký tài khoản

Loại: Use case. Nằm dưới: Epic C1. Nối với: US-101.

<!-- MO_TA -->
Người thực hiện là khách chưa có tài khoản. Use case này thuộc US-101, yêu cầu liên quan là YC-101 và YC-102.

**Mục đích.** Khách có một tài khoản để mua hàng.

**Điều kiện trước.** Khách chưa đăng nhập. Email định dùng chưa có tài khoản.

**Luồng chính**

1. Khách mở trang đăng ký ở trang bán hàng.
2. Khách nhập họ tên, email, mật khẩu và xác nhận mật khẩu.
3. Khách bấm Tạo tài khoản.
4. Trang báo đăng ký thành công và chuyển tới trang đăng nhập.

Luồng chính được kiểm bằng TC-114 và TC-803.

**Ngoại lệ 1, xác nhận mật khẩu không khớp.** Xảy ra ở bước 3. Trang báo "Mật khẩu xác nhận không khớp" và ở lại trang đăng ký. Kiểm bằng TC-101.

**Ngoại lệ 2, họ tên chỉ có khoảng trắng.** Xảy ra ở bước 3. Trang báo họ tên không hợp lệ và ở lại trang đăng ký. Kiểm bằng TC-102.

**Ngoại lệ 3, mật khẩu quá ngắn.** Xảy ra ở bước 3. Trang báo mật khẩu quá ngắn và ở lại trang đăng ký. Kiểm bằng TC-103.

**Ngoại lệ 4, email đã có tài khoản, kể cả khi viết khác chữ hoa.** Xảy ra ở bước 3. Trang báo email đã tồn tại. Tài khoản cũ không bị thay đổi. Kiểm bằng TC-104.

**Kết quả sau cùng.** Có tài khoản mới với vai khách hàng và đăng nhập được ngay. Nếu bị từ chối thì không có tài khoản mới.
<!-- HET -->

### [YC-101] Khách đăng ký tài khoản mới

Loại: Yêu cầu. Nằm dưới: Epic C1. Nối với: US-101. Priority: High.

<!-- MO_TA -->
Khách nhập họ tên, email, mật khẩu và xác nhận mật khẩu hợp lệ rồi bấm Tạo tài khoản. Hệ thống báo đăng ký thành công, chuyển sang trang đăng nhập và tài khoản mới đăng nhập được ngay với vai khách hàng.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-114](https://nhom6dacntt.atlassian.net/browse/N7-276) Đăng ký tài khoản mới thành công
- [TC-803](https://nhom6dacntt.atlassian.net/browse/N7-277) Luồng tài khoản: đăng ký, sửa hồ sơ, được cấp vai CSKH
<!-- HET -->

### [YC-102] Trang đăng ký kiểm tra dữ liệu nhập

Loại: Yêu cầu. Nằm dưới: Epic C1. Nối với: US-101. Priority: High.

<!-- MO_TA -->
Trang đăng ký từ chối khi xác nhận mật khẩu không khớp, khi họ tên chỉ gồm khoảng trắng hoặc khi mật khẩu ngắn hơn độ dài tối thiểu. Người dùng ở lại trang đăng ký và thấy lý do.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-101](https://nhom6dacntt.atlassian.net/browse/N7-273) Không đăng ký được khi xác nhận mật khẩu không khớp
- [TC-102](https://nhom6dacntt.atlassian.net/browse/N7-274) Không đăng ký được khi họ tên chỉ có khoảng trắng
- [TC-103](https://nhom6dacntt.atlassian.net/browse/N7-275) Không đăng ký được với mật khẩu quá ngắn
<!-- HET -->

### [TC-101] Không đăng ký được khi xác nhận mật khẩu không khớp

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-102. Priority: High.

<!-- MO_TA -->
Người đăng ký gõ nhầm ở ô xác nhận mật khẩu. Hệ thống phải chỉ ra chỗ sai và chưa tạo tài khoản.

Yêu cầu liên quan là YC-102. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập.

#### Dữ liệu

Họ tên Test Không Khớp, email test_102@gmail.com, mật khẩu 123456, xác nhận mật khẩu 1234567.

#### Các bước

1. Mở trang bán hàng, vào trang đăng ký.
2. Nhập bốn ô theo dữ liệu, bấm Tạo tài khoản.
3. Mở trang đăng nhập, đăng nhập bằng test_102@gmail.com với mật khẩu 123456.

#### Kết quả mong đợi

Ở bước 2, trang báo "Mật khẩu xác nhận không khớp" và vẫn ở trang đăng ký. Ở bước 3, không đăng nhập được, vì tài khoản chưa được tạo.
<!-- HET -->

### [TC-102] Không đăng ký được khi họ tên chỉ có khoảng trắng

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-102. Priority: High.

<!-- MO_TA -->
Người đăng ký chỉ gõ dấu cách vào ô họ tên. Hệ thống phải coi như chưa nhập họ tên và không cho đăng ký.

Yêu cầu liên quan là YC-102. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập.

#### Dữ liệu

Họ tên là ba dấu cách, email test_103@gmail.com, mật khẩu và xác nhận mật khẩu 123456.

#### Các bước

1. Mở trang đăng ký, nhập theo dữ liệu.
2. Bấm Tạo tài khoản.

#### Kết quả mong đợi

Ở bước 2, trang báo họ tên không hợp lệ và vẫn ở trang đăng ký, không có thông báo đăng ký thành công.
<!-- HET -->

### [TC-103] Không đăng ký được với mật khẩu quá ngắn

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-102. Priority: High.

<!-- MO_TA -->
Người đăng ký đặt mật khẩu chỉ có một ký tự. Hệ thống phải từ chối vì mật khẩu quá ngắn.

Yêu cầu liên quan là YC-102. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập. Nhóm đã chốt độ dài mật khẩu tối thiểu.

#### Dữ liệu

Họ tên Test Mật Khẩu Ngắn, email test_104@gmail.com, mật khẩu và xác nhận mật khẩu là 1.

#### Các bước

1. Mở trang đăng ký, nhập theo dữ liệu.
2. Bấm Tạo tài khoản.

#### Kết quả mong đợi

Ở bước 2, trang báo mật khẩu quá ngắn và vẫn ở trang đăng ký.
<!-- HET -->

### [TC-114] Đăng ký tài khoản mới thành công

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-101. Priority: High.

<!-- MO_TA -->
Khách nhập đủ thông tin hợp lệ để mở tài khoản. Tài khoản mới phải đăng nhập được ngay và có vai khách hàng.

Yêu cầu liên quan là YC-101. Ca có ưu tiên cao, thiết kế theo luồng chính.

#### Chuẩn bị

Chưa đăng nhập. Email test_dangky@gmail.com chưa đăng ký.

#### Dữ liệu

Họ tên Test Đăng Ký, email test_dangky@gmail.com, mật khẩu và xác nhận mật khẩu 123456. Admin dang@gmail.com.

#### Các bước

1. Mở trang đăng ký, nhập theo dữ liệu, bấm Tạo tài khoản.
2. Đăng nhập trang bán hàng bằng tài khoản vừa tạo.
3. Đăng nhập trang quản trị bằng admin, mở Khách hàng, tìm test_dangky.

#### Kết quả mong đợi

Ở bước 1, trang báo đăng ký thành công và chuyển tới trang đăng nhập. Ở bước 2, vào trang chủ, có nút Logout. Ở bước 3, có tài khoản test_dangky với vai Customer.
<!-- HET -->

### [TC-803] Luồng tài khoản: đăng ký, sửa hồ sơ, được cấp vai CSKH

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-101, YC-104, YC-106, YC-109. Priority: High.

<!-- MO_TA -->
Một người mới đăng ký, cập nhật hồ sơ rồi được admin cấp vai CSKH. Sau đó người này vào được trang quản trị với đúng menu của CSKH.

Yêu cầu liên quan là YC-101, YC-104, YC-106 và YC-109. Ca có ưu tiên cao, thiết kế theo luồng hệ thống.

#### Chuẩn bị

Email test_luong01@gmail.com chưa đăng ký. Dùng hai trình duyệt.

#### Dữ liệu

Họ tên Test Luồng, email test_luong01@gmail.com, mật khẩu 123456, họ tên mới Test Luồng Mới, số điện thoại 0912345678. Admin dang@gmail.com.

#### Các bước

1. Người dùng mở trang đăng ký, nhập dữ liệu, bấm Tạo tài khoản.
2. Người dùng đăng nhập trang bán hàng bằng tài khoản mới.
3. Người dùng mở Hồ sơ, sửa họ tên thành Test Luồng Mới, nhập số điện thoại, bấm Lưu thay đổi. Sau đó tải lại trang.
4. Người dùng bấm Logout, rồi gõ vào thanh địa chỉ http://localhost:5174/profile.
5. Admin đăng nhập trang quản trị, mở Khách hàng, tìm test_luong01, đổi vai sang CSKH.
6. Người dùng đăng nhập trang quản trị bằng tài khoản mới.

#### Kết quả mong đợi

Ở bước 1, trang báo "Đăng ký thành công! Vui lòng đăng nhập." và chuyển tới trang đăng nhập. Ở bước 2, vào trang chủ, có nút Logout. Ở bước 3, trang báo "Cập nhật hồ sơ thành công!", tải lại vẫn thấy họ tên và số điện thoại vừa nhập.

Ở bước 4, bị chặn, không mở được trang Hồ sơ. Ở bước 5, ô vai hiện CSKH. Ở bước 6, vào được trang quản trị, menu có Tổng quan, Đơn hàng, CSKH Chat.
<!-- HET -->

### [BUG-01] Đăng ký được tài khoản với họ tên chỉ có khoảng trắng

Loại: Bug. Nằm dưới: Epic C1. Nối với: TC-102, YC-102. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-01.

<!-- MO_TA -->
Khi đăng ký, người dùng chỉ gõ dấu cách vào ô họ tên mà hệ thống vẫn nhận. Tài khoản tạo ra không có tên, nên nhân viên không biết đơn hàng là của ai.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-102, thuộc yêu cầu YC-102.

#### Chuẩn bị

Chưa đăng nhập.

#### Các bước

1. Mở trang đăng ký.
2. Nhập họ tên là ba dấu cách, email test_103@gmail.com, mật khẩu và xác nhận mật khẩu 123456.
3. Bấm Tạo tài khoản.

#### Kết quả thực tế

Trang báo "Đăng ký thành công! Vui lòng đăng nhập." Đăng nhập vào thì ô họ tên trong Hồ sơ để trống.

#### Kết quả mong đợi

Trang báo họ tên không hợp lệ và không tạo tài khoản.
<!-- HET -->

### [BUG-02] Đăng ký được tài khoản với mật khẩu chỉ có 1 ký tự

Loại: Bug. Nằm dưới: Epic C1. Nối với: TC-103, YC-102. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-02.

<!-- MO_TA -->
Hệ thống cho đăng ký với mật khẩu chỉ có một ký tự. Mật khẩu như vậy rất dễ bị người khác đoán ra.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-103, thuộc yêu cầu YC-102.

#### Chuẩn bị

Chưa đăng nhập.

#### Các bước

1. Mở trang đăng ký.
2. Nhập họ tên Test Mật Khẩu Ngắn, email test_104@gmail.com, mật khẩu và xác nhận mật khẩu là 1.
3. Bấm Tạo tài khoản, rồi đăng nhập bằng tài khoản vừa tạo.

#### Kết quả thực tế

Trang báo đăng ký thành công và đăng nhập được bằng mật khẩu 1 ký tự.

#### Kết quả mong đợi

Trang báo mật khẩu quá ngắn và không tạo tài khoản.
<!-- HET -->

### [BUG-31] Lưu hồ sơ xong, tải lại trang thì không thấy thông tin mới

Loại: Bug. Nằm dưới: Epic C1. Nối với: TC-803, YC-106. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-31.

<!-- MO_TA -->
Khách sửa họ tên hoặc số điện thoại, trang báo đã lưu. Tải lại trang thì họ tên hiện như cũ và ô số điện thoại trống, nên khách tưởng chưa lưu được.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-803, thuộc yêu cầu YC-106.

#### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

#### Các bước

1. Mở trang Hồ sơ, đổi họ tên thành Khách Đổi Tên, nhập số điện thoại 0912345678.
2. Bấm Lưu thay đổi.
3. Nhấn F5.
4. Đăng xuất, đăng nhập lại, mở trang Hồ sơ.

#### Kết quả thực tế

Bước 2 báo "Cập nhật hồ sơ thành công!". Bước 3 họ tên trở về Customer Demo, số điện thoại trống. Bước 4 họ tên mới đã hiện nhưng số điện thoại vẫn trống.

#### Kết quả mong đợi

Tải lại trang vẫn thấy họ tên và số điện thoại vừa lưu.
<!-- HET -->

## Bộ US-102, Epic C1

US-102 nói người dùng muốn gì. UC-102 kể người dùng làm từng bước ra sao. YC-103, YC-104 và YC-105 nêu điều hệ thống phải đảm bảo. TC-104, TC-105, TC-106, TC-107, TC-115, TC-116 và TC-119 kiểm lại các điều đó. BUG-03 là lỗi gặp khi chạy TC-105. BUG-04 là lỗi gặp khi chạy TC-106, TC-107 và TC-119. BUG-33 là lỗi gặp khi chạy TC-116 và TC-803. BUG-34 là lỗi gặp khi chạy TC-104.

### [US-102] Là người dùng, tôi muốn đăng nhập và đăng xuất để dùng đúng tài khoản của mình

Loại: Story. Nằm dưới: Epic C1. Nối với: không.

<!-- MO_TA -->
Người dùng đăng nhập bằng email và mật khẩu, dùng xong thì đăng xuất. Đăng nhập không được thì phải hiểu vì sao.

User story này có use case UC-102, yêu cầu YC-103, YC-104 và YC-105.
<!-- HET -->

### [UC-102] Đăng nhập và đăng xuất

Loại: Use case. Nằm dưới: Epic C1. Nối với: US-102.

<!-- MO_TA -->
Người thực hiện là người dùng đã có tài khoản. Use case này thuộc US-102, yêu cầu liên quan là YC-103, YC-104 và YC-105.

**Mục đích.** Người dùng vào đúng tài khoản của mình và thoát ra khi dùng xong.

**Điều kiện trước.** Người dùng chưa đăng nhập.

**Luồng chính**

1. Người dùng mở trang đăng nhập.
2. Người dùng nhập email và mật khẩu, bấm Đăng nhập.
3. Trang chuyển về trang chủ và hiện nút Logout.
4. Khi dùng xong, người dùng bấm Logout.
5. Trang chuyển về trang đăng nhập.

Luồng chính được kiểm bằng TC-115 và TC-116.

**Ngoại lệ 1, email gõ có chữ hoa.** Xảy ra ở bước 2. Vẫn đăng nhập được như khi gõ chữ thường. Kiểm bằng TC-105.

**Ngoại lệ 2, sai mật khẩu hoặc email chưa đăng ký.** Xảy ra ở bước 2. Không đăng nhập được. Trang cho biết email hoặc mật khẩu không đúng. Kiểm bằng TC-106 và TC-119.

**Ngoại lệ 3, tài khoản đã bị khoá.** Xảy ra ở bước 2. Không đăng nhập được. Trang cho biết tài khoản đã bị khoá. Kiểm bằng TC-107.

**Ngoại lệ 4, đã đăng xuất mà vẫn gõ đường dẫn trang Hồ sơ.** Xảy ra sau bước 5. Bị chặn, không thấy thông tin của khách. Kiểm bằng TC-116.

**Kết quả sau cùng.** Đăng nhập thì dùng được chức năng của tài khoản. Đăng xuất thì không vào được trang Hồ sơ nữa.
<!-- HET -->

### [YC-103] Email không phân biệt chữ hoa, chữ thường

Loại: Yêu cầu. Nằm dưới: Epic C1. Nối với: US-102. Priority: High.

<!-- MO_TA -->
Mỗi email chỉ có một tài khoản. Viết hoa hay viết thường đều được coi là cùng một email, cả khi đăng ký và khi đăng nhập.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-104](https://nhom6dacntt.atlassian.net/browse/N7-283) Không đăng ký được bằng email đã có, viết khác chữ hoa
- [TC-105](https://nhom6dacntt.atlassian.net/browse/N7-284) Đăng nhập được khi gõ email có chữ hoa
<!-- HET -->

### [YC-104] Đăng nhập và đăng xuất

Loại: Yêu cầu. Nằm dưới: Epic C1. Nối với: US-102. Priority: High.

<!-- MO_TA -->
Nhập đúng email và mật khẩu thì vào trang chủ và thấy nút Logout. Bấm Logout thì về trang đăng nhập và không vào được trang Hồ sơ nữa.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-115](https://nhom6dacntt.atlassian.net/browse/N7-287) Đăng nhập thành công bằng email và mật khẩu đúng
- [TC-116](https://nhom6dacntt.atlassian.net/browse/N7-288) Đăng xuất rồi thì không vào được trang Hồ sơ
- [TC-803](https://nhom6dacntt.atlassian.net/browse/N7-277) Luồng tài khoản: đăng ký, sửa hồ sơ, được cấp vai CSKH
<!-- HET -->

### [YC-105] Từ chối đăng nhập khi sai thông tin hoặc tài khoản bị khoá

Loại: Yêu cầu. Nằm dưới: Epic C1. Nối với: US-102. Priority: High.

<!-- MO_TA -->
Sai mật khẩu, email chưa đăng ký hoặc tài khoản bị khoá thì không đăng nhập được. Trang đăng nhập báo lý do bằng câu mà người dùng bình thường hiểu được.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-106](https://nhom6dacntt.atlassian.net/browse/N7-285) Đăng nhập sai mật khẩu thì bị từ chối và được báo rõ
- [TC-107](https://nhom6dacntt.atlassian.net/browse/N7-286) Tài khoản bị khoá không đăng nhập được
- [TC-119](https://nhom6dacntt.atlassian.net/browse/N7-289) Đăng nhập bằng email chưa đăng ký thì bị từ chối và được báo rõ
<!-- HET -->

### [TC-104] Không đăng ký được bằng email đã có, viết khác chữ hoa

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-103. Priority: High.

<!-- MO_TA -->
Khách đăng ký lại bằng email đã có, chỉ khác là viết hoa. Hệ thống phải nhận ra đây là email cũ và giữ nguyên tài khoản đang có.

Yêu cầu liên quan là YC-103. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập. Tài khoản customer@gmail.com đã có sẵn.

#### Dữ liệu

Họ tên Test Trùng Email, email CUSTOMER@gmail.com, mật khẩu và xác nhận mật khẩu 654321.

#### Các bước

1. Mở trang đăng ký, nhập theo dữ liệu, bấm Tạo tài khoản.
2. Mở trang đăng nhập, đăng nhập bằng customer@gmail.com với mật khẩu 123456.

#### Kết quả mong đợi

Ở bước 1, trang báo email đã tồn tại và vẫn ở trang đăng ký. Ở bước 2, đăng nhập được bằng mật khẩu cũ, tài khoản cũ không bị thay đổi.
<!-- HET -->

### [TC-105] Đăng nhập được khi gõ email có chữ hoa

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-103. Priority: High.

<!-- MO_TA -->
Khách gõ email có chữ hoa khi đăng nhập. Hệ thống vẫn phải cho vào vì chữ hoa và chữ thường là cùng một email.

Yêu cầu liên quan là YC-103. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập.

#### Dữ liệu

Email Customer@Gmail.com, mật khẩu 123456.

#### Các bước

1. Mở trang đăng nhập của trang bán hàng.
2. Nhập dữ liệu, bấm Đăng nhập.

#### Kết quả mong đợi

Ở bước 2, vào trang chủ và thấy nút Logout, giống như khi gõ customer@gmail.com.
<!-- HET -->

### [TC-106] Đăng nhập sai mật khẩu thì bị từ chối và được báo rõ

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-105. Priority: High.

<!-- MO_TA -->
Khách gõ đúng email nhưng sai mật khẩu. Hệ thống không cho vào và phải nói rõ lý do để khách biết đường sửa.

Yêu cầu liên quan là YC-105. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập.

#### Dữ liệu

Email customer@gmail.com, mật khẩu sai 654321.

#### Các bước

1. Mở trang đăng nhập, nhập dữ liệu.
2. Bấm Đăng nhập, đọc thông báo.

#### Kết quả mong đợi

Không đăng nhập được, vẫn ở trang đăng nhập. Thông báo cho biết email hoặc mật khẩu không đúng, bằng câu người dùng hiểu được.
<!-- HET -->

### [TC-107] Tài khoản bị khoá không đăng nhập được

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-105. Priority: High.

<!-- MO_TA -->
Người có tài khoản đang bị khoá thử đăng nhập. Hệ thống không cho vào và phải báo là tài khoản đã bị khoá.

Yêu cầu liên quan là YC-105. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập. Tài khoản locked@gmail.com đang bị khoá trong dữ liệu mẫu.

#### Dữ liệu

locked@gmail.com với mật khẩu 123456.

#### Các bước

1. Mở trang đăng nhập, nhập dữ liệu, bấm Đăng nhập.
2. Đọc thông báo trên trang.

#### Kết quả mong đợi

Ở bước 1, không đăng nhập được, vẫn ở trang đăng nhập. Ở bước 2, thông báo cho biết tài khoản đã bị khoá.
<!-- HET -->

### [TC-115] Đăng nhập thành công bằng email và mật khẩu đúng

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-104. Priority: High.

<!-- MO_TA -->
Khách đã có tài khoản nhập đúng email và mật khẩu. Hệ thống phải đưa khách vào trang chủ.

Yêu cầu liên quan là YC-104. Ca có ưu tiên cao, thiết kế theo luồng chính.

#### Chuẩn bị

Chưa đăng nhập.

#### Dữ liệu

customer@gmail.com với mật khẩu 123456.

#### Các bước

1. Mở trang đăng nhập của trang bán hàng.
2. Nhập dữ liệu, bấm Đăng nhập.

#### Kết quả mong đợi

Ở bước 2, vào trang chủ và thấy nút Logout.
<!-- HET -->

### [TC-116] Đăng xuất rồi thì không vào được trang Hồ sơ

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-104. Priority: High.

<!-- MO_TA -->
Khách đăng xuất sau khi dùng xong. Người dùng máy sau đó không được vào trang cá nhân của khách.

Yêu cầu liên quan là YC-104. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

#### Dữ liệu

Đường dẫn trang Hồ sơ là http://localhost:5174/profile.

#### Các bước

1. Mở trang Hồ sơ.
2. Bấm Logout.
3. Gõ đường dẫn trang Hồ sơ vào thanh địa chỉ.

#### Kết quả mong đợi

Ở bước 1, thấy thông tin của khách. Ở bước 2, chuyển về trang đăng nhập. Ở bước 3, bị chặn, không mở được trang Hồ sơ và không thấy thông tin của khách.
<!-- HET -->

### [TC-119] Đăng nhập bằng email chưa đăng ký thì bị từ chối và được báo rõ

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-105. Priority: High.

<!-- MO_TA -->
Khách đăng nhập bằng một email chưa có tài khoản. Hệ thống không cho vào và phải nói rõ lý do để khách biết đường sửa.

Yêu cầu liên quan là YC-105. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập.

#### Dữ liệu

Email khongco@gmail.com, mật khẩu 123456.

#### Các bước

1. Mở trang đăng nhập, nhập dữ liệu.
2. Bấm Đăng nhập, đọc thông báo.

#### Kết quả mong đợi

Không đăng nhập được, vẫn ở trang đăng nhập. Thông báo cho biết email hoặc mật khẩu không đúng, bằng câu người dùng hiểu được.
<!-- HET -->

### [BUG-03] Không đăng nhập được khi gõ email có chữ hoa

Loại: Bug. Nằm dưới: Epic C1. Nối với: TC-105, YC-103. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-03.

<!-- MO_TA -->
Khách gõ email có chữ hoa thì không đăng nhập được, dù đó đúng là email của mình.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-105, thuộc yêu cầu YC-103.

#### Chuẩn bị

Chưa đăng nhập.

#### Các bước

1. Mở trang đăng nhập của trang bán hàng.
2. Nhập email Customer@Gmail.com, mật khẩu 123456.
3. Bấm Đăng nhập.

#### Kết quả thực tế

Không đăng nhập được, vẫn ở trang đăng nhập và hiện thông báo lỗi. Gõ customer@gmail.com thì vào được.

#### Kết quả mong đợi

Vào được trang chủ, vì chữ hoa và chữ thường là cùng một email.
<!-- HET -->

### [BUG-04] Đăng nhập sai chỉ hiện câu tiếng Anh kỹ thuật, người dùng không biết sai ở đâu

Loại: Bug. Nằm dưới: Epic C1. Nối với: TC-106, TC-107, TC-119, YC-105. Mức độ: Thấp. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-04.

<!-- MO_TA -->
Khi đăng nhập sai hoặc dùng tài khoản bị khoá, trang chỉ hiện một câu tiếng Anh khó hiểu. Khách không biết mình gõ sai mật khẩu hay tài khoản đã bị khoá.

Mức độ thấp. Bug được tìm thấy khi chạy TC-106, TC-107 và TC-119, thuộc yêu cầu YC-105.

#### Chuẩn bị

Chưa đăng nhập.

#### Các bước

1. Mở trang đăng nhập, nhập customer@gmail.com và mật khẩu sai 654321, bấm Đăng nhập.
2. Nhập locked@gmail.com với mật khẩu 123456 (tài khoản đang bị khoá), bấm Đăng nhập.

#### Kết quả thực tế

Cả hai lần trang chỉ hiện một câu tiếng Anh kỹ thuật, không nói mật khẩu sai hay tài khoản bị khoá.

#### Kết quả mong đợi

Lần 1 báo email hoặc mật khẩu không đúng. Lần 2 báo tài khoản đã bị khoá.
<!-- HET -->

### [BUG-33] Đăng xuất rồi vẫn mở được trang Hồ sơ

Loại: Bug. Nằm dưới: Epic C1. Nối với: TC-116, TC-803, YC-104. Mức độ: Thấp. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-33.

<!-- MO_TA -->
Khách đã đăng xuất nhưng gõ đường dẫn trang Hồ sơ thì trang vẫn mở. Trang không lộ thông tin của khách, chỉ có các ô trống, nhưng người dùng không biết là mình cần đăng nhập.

Mức độ thấp. Bug được tìm thấy khi chạy TC-116 và TC-803, thuộc yêu cầu YC-104.

#### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

#### Các bước

1. Bấm Logout.
2. Gõ vào thanh địa chỉ http://localhost:5174/profile.

#### Kết quả thực tế

Khung trang Hồ sơ vẫn mở với các ô trống và nút Lưu thay đổi.

#### Kết quả mong đợi

Bị chặn, không mở được trang Hồ sơ.
<!-- HET -->

### [BUG-34] Đăng ký trùng email viết hoa không được báo là email đã có

Loại: Bug. Nằm dưới: Epic C1. Nối với: TC-104, YC-103. Mức độ: Thấp. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-34.

<!-- MO_TA -->
Khách đăng ký bằng email đã có nhưng viết hoa. Trang chỉ báo thất bại, khách không biết là mình đã có tài khoản. Gõ chữ thường thì trang báo đúng.

Mức độ thấp. Bug được tìm thấy khi chạy TC-104, thuộc yêu cầu YC-103.

#### Chuẩn bị

Chưa đăng nhập. Tài khoản customer@gmail.com đã có.

#### Các bước

1. Mở trang đăng ký, nhập họ tên Test Trùng Email, email CUSTOMER@gmail.com, mật khẩu và xác nhận mật khẩu 654321.
2. Bấm Tạo tài khoản.

#### Kết quả thực tế

Trang báo "Tạo tài khoản thất bại".

#### Kết quả mong đợi

Trang báo email đã tồn tại.
<!-- HET -->

## Bộ US-103, Epic C1

US-103 nói người dùng muốn gì. UC-103 và UC-106 kể người dùng làm từng bước ra sao. YC-106 và YC-107 nêu điều hệ thống phải đảm bảo. TC-108, TC-109, TC-113, TC-118 và TC-120 kiểm lại các điều đó. BUG-05 là lỗi gặp khi chạy TC-108. BUG-06 là lỗi gặp khi chạy TC-109. BUG-25 là lỗi gặp khi chạy TC-113. BUG-32 là lỗi gặp khi chạy TC-118.

### [US-103] Là khách hàng, tôi muốn cập nhật hồ sơ và mật khẩu để thông tin luôn đúng

Loại: Story. Nằm dưới: Epic C1. Nối với: không.

<!-- MO_TA -->
Khách hàng tự sửa họ tên, số điện thoại, ảnh đại diện và mật khẩu của mình. Thông tin đã lưu phải còn khi mở lại.

User story này có use case UC-103 và UC-106, yêu cầu YC-106 và YC-107.
<!-- HET -->

### [UC-103] Cập nhật hồ sơ và ảnh đại diện

Loại: Use case. Nằm dưới: Epic C1. Nối với: US-103.

<!-- MO_TA -->
Người thực hiện là khách hàng. Use case này thuộc US-103, yêu cầu liên quan là YC-106.

**Mục đích.** Thông tin cá nhân của khách luôn đúng.

**Điều kiện trước.** Khách hàng đã đăng nhập trang bán hàng.

**Luồng chính**

1. Khách mở trang Hồ sơ, tab Hồ sơ cá nhân.
2. Khách sửa họ tên hoặc số điện thoại, bấm Lưu thay đổi.
3. Trang báo cập nhật hồ sơ thành công.
4. Muốn đổi ảnh, khách bấm biểu tượng máy ảnh và chọn một tệp ảnh.
5. Trang báo đổi ảnh thành công và hiện ảnh mới.

Luồng chính được kiểm bằng TC-803 và TC-118.

**Ngoại lệ 1, số điện thoại có chữ.** Xảy ra ở bước 2. Trang báo số điện thoại không hợp lệ và không lưu. Kiểm bằng TC-108.

**Ngoại lệ 2, để trống họ tên.** Xảy ra ở bước 2. Trang yêu cầu nhập họ tên và không lưu. Ô email không sửa được. Kiểm bằng TC-120.

**Ngoại lệ 3, chọn tệp không phải ảnh.** Xảy ra ở bước 4. Trang báo chỉ nhận tệp ảnh, ảnh cũ giữ nguyên. Kiểm bằng TC-113.

**Kết quả sau cùng.** Thông tin và ảnh mới vẫn còn sau khi tải lại trang.
<!-- HET -->

### [UC-106] Đổi mật khẩu

Loại: Use case. Nằm dưới: Epic C1. Nối với: US-103.

<!-- MO_TA -->
Người thực hiện là khách hàng. Use case này thuộc US-103, yêu cầu liên quan là YC-107.

**Mục đích.** Khách thay mật khẩu đang dùng bằng mật khẩu mới.

**Điều kiện trước.** Khách hàng đã đăng nhập trang bán hàng.

**Luồng chính**

1. Khách mở trang Hồ sơ, tab Bảo mật.
2. Khách nhập mật khẩu hiện tại và mật khẩu mới, bấm lưu.
3. Trang báo đổi mật khẩu thành công.

Luồng chính được kiểm bằng TC-109.

**Kết quả sau cùng.** Lần sau khách đăng nhập bằng mật khẩu mới.
<!-- HET -->

### [YC-106] Khách hàng sửa hồ sơ và ảnh đại diện

Loại: Yêu cầu. Nằm dưới: Epic C1. Nối với: US-103. Priority: Medium.

<!-- MO_TA -->
Khách hàng sửa được họ tên và số điện thoại ở trang Hồ sơ, không sửa được email. Số điện thoại chỉ nhận chữ số, họ tên không được để trống. Khách hàng đổi được ảnh đại diện nhưng chỉ nhận tệp ảnh. Thông tin đã lưu vẫn còn sau khi tải lại trang.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng các ca sau.

- [TC-108](https://nhom6dacntt.atlassian.net/browse/N7-295) Không lưu được hồ sơ có số điện thoại là chữ
- [TC-113](https://nhom6dacntt.atlassian.net/browse/N7-297) Không nhận tệp văn bản làm ảnh đại diện
- [TC-118](https://nhom6dacntt.atlassian.net/browse/N7-298) Đổi ảnh đại diện bằng ảnh hợp lệ, tải lại vẫn còn
- [TC-120](https://nhom6dacntt.atlassian.net/browse/N7-299) Không lưu được hồ sơ khi để trống họ tên, không sửa được email
- [TC-803](https://nhom6dacntt.atlassian.net/browse/N7-277) Luồng tài khoản: đăng ký, sửa hồ sơ, được cấp vai CSKH
<!-- HET -->

### [YC-107] Khách hàng đổi mật khẩu

Loại: Yêu cầu. Nằm dưới: Epic C1. Nối với: US-103. Priority: Medium.

<!-- MO_TA -->
Tab Bảo mật ở trang Hồ sơ cho khách hàng đổi mật khẩu.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng ca sau.

- [TC-109](https://nhom6dacntt.atlassian.net/browse/N7-296) Khách hàng đổi mật khẩu ở tab Bảo mật
<!-- HET -->

### [TC-108] Không lưu được hồ sơ có số điện thoại là chữ

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-106. Priority: Medium.

<!-- MO_TA -->
Khách sửa số điện thoại trong hồ sơ thành chữ. Hệ thống phải từ chối và báo số điện thoại chưa đúng.

Yêu cầu liên quan là YC-106. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

#### Dữ liệu

Số điện thoại abc.

#### Các bước

1. Mở trang Hồ sơ, tab Hồ sơ cá nhân.
2. Xoá số điện thoại, nhập abc, bấm Lưu thay đổi.

#### Kết quả mong đợi

Ở bước 2, trang báo số điện thoại không hợp lệ, không báo cập nhật thành công.
<!-- HET -->

### [TC-109] Khách hàng đổi mật khẩu ở tab Bảo mật

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-107. Priority: Medium.

<!-- MO_TA -->
Khách muốn đổi mật khẩu ở tab Bảo mật. Ca này kiểm tra tab có chỗ đổi mật khẩu và mật khẩu mới dùng được.

Yêu cầu liên quan là YC-107. Ca có ưu tiên trung bình, thiết kế theo luồng chính.

#### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com. Nếu đổi được mật khẩu thì nạp lại dữ liệu mẫu trước khi chạy ca khác.

#### Dữ liệu

Mật khẩu hiện tại 123456, mật khẩu mới 1234567.

#### Các bước

1. Mở trang Hồ sơ, bấm tab Bảo mật.
2. Nhập mật khẩu hiện tại và mật khẩu mới, bấm lưu.
3. Đăng xuất, đăng nhập lại bằng mật khẩu mới.

#### Kết quả mong đợi

Ở bước 1, có chỗ nhập để đổi mật khẩu. Nếu không có thì ca Không đạt và dừng ở đây. Ở bước 2, trang báo đổi mật khẩu thành công. Ở bước 3, đăng nhập được bằng mật khẩu mới.
<!-- HET -->

### [TC-113] Không nhận tệp văn bản làm ảnh đại diện

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-106. Priority: Medium.

<!-- MO_TA -->
Khách chọn nhầm một tệp văn bản làm ảnh đại diện. Hệ thống phải từ chối và giữ nguyên ảnh cũ.

Yêu cầu liên quan là YC-106. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

#### Dữ liệu

Tệp note.txt có sẵn trên máy.

#### Các bước

1. Mở trang Hồ sơ, bấm đổi ảnh đại diện.
2. Trong cửa sổ chọn tệp, đổi kiểu tệp sang All files, chọn note.txt.
3. Nhấn F5.

#### Kết quả mong đợi

Ở bước 2, trang báo chỉ nhận tệp ảnh, không báo cập nhật thành công. Ở bước 3, ảnh đại diện vẫn như cũ.
<!-- HET -->

### [TC-118] Đổi ảnh đại diện bằng ảnh hợp lệ, tải lại vẫn còn

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-106. Priority: Medium.

<!-- MO_TA -->
Khách đổi ảnh đại diện bằng một tệp ảnh. Ảnh mới phải hiện ngay và vẫn còn sau khi tải lại trang.

Yêu cầu liên quan là YC-106. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

#### Dữ liệu

Một tệp ảnh PNG hoặc JPG có sẵn trên máy.

#### Các bước

1. Mở trang Hồ sơ, bấm biểu tượng máy ảnh, chọn tệp ảnh.
2. Nhấn F5.

#### Kết quả mong đợi

Ở bước 1, trang báo đổi ảnh thành công và hiện ảnh mới. Ở bước 2, ảnh mới vẫn còn.
<!-- HET -->

### [TC-120] Không lưu được hồ sơ khi để trống họ tên, không sửa được email

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-106. Priority: Medium.

<!-- MO_TA -->
Khách mở hồ sơ, thử sửa email rồi xoá trống họ tên. Email không được cho sửa, còn họ tên là bắt buộc.

Yêu cầu liên quan là YC-106. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

#### Dữ liệu

Ô họ tên để trống.

#### Các bước

1. Mở trang Hồ sơ, tab Hồ sơ cá nhân, thử sửa ô email.
2. Xoá trống họ tên, bấm Lưu thay đổi.
3. Tải lại trang.

#### Kết quả mong đợi

Ở bước 1, không sửa được email. Ở bước 2, trang yêu cầu nhập họ tên, không báo cập nhật thành công. Ở bước 3, họ tên vẫn là Customer Demo.
<!-- HET -->

### [BUG-05] Nhập số điện thoại là chữ trong hồ sơ vẫn báo cập nhật thành công

Loại: Bug. Nằm dưới: Epic C1. Nối với: TC-108, YC-106. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-05.

<!-- MO_TA -->
Trong trang Hồ sơ, khách nhập chữ vào ô số điện thoại mà trang vẫn báo cập nhật thành công. Khách không biết là mình nhập sai.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-108, thuộc yêu cầu YC-106.

#### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

#### Các bước

1. Mở trang Hồ sơ, tab Hồ sơ cá nhân.
2. Nhập số điện thoại abc.
3. Bấm Lưu thay đổi.

#### Kết quả thực tế

Trang báo "Cập nhật hồ sơ thành công!", không nhắc số điện thoại sai. Tải lại trang thì ô số điện thoại trống.

#### Kết quả mong đợi

Trang báo số điện thoại không hợp lệ và không lưu.
<!-- HET -->

### [BUG-06] Tab Bảo mật để trống, khách hàng không đổi được mật khẩu

Loại: Bug. Nằm dưới: Epic C1. Nối với: TC-109, YC-107. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-06.

<!-- MO_TA -->
Khách mở tab Bảo mật để đổi mật khẩu nhưng tab này trống. Khách không có cách nào tự đổi mật khẩu trên trang web.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-109, thuộc yêu cầu YC-107.

#### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com.

#### Các bước

1. Mở trang Hồ sơ.
2. Bấm tab Bảo mật.

#### Kết quả thực tế

Khung bên phải trống, không có ô nhập mật khẩu và không có nút lưu.

#### Kết quả mong đợi

Có chỗ nhập mật khẩu hiện tại, mật khẩu mới và nút lưu.
<!-- HET -->

### [BUG-25] Chọn tệp văn bản làm ảnh đại diện vẫn báo thành công, ảnh bị vỡ

Loại: Bug. Nằm dưới: Epic C1. Nối với: TC-113, YC-106. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-25.

<!-- MO_TA -->
Khách chọn một tệp văn bản làm ảnh đại diện mà trang vẫn báo thành công. Sau đó ảnh đại diện bị vỡ.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-113, thuộc yêu cầu YC-106.

#### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com. Có sẵn tệp note.txt.

#### Các bước

1. Mở trang Hồ sơ, bấm đổi ảnh đại diện.
2. Trong cửa sổ chọn tệp, đổi kiểu tệp sang All files, chọn note.txt.

#### Kết quả thực tế

Trang báo "Cập nhật ảnh đại diện thành công!" nhưng ảnh đại diện bị vỡ.

#### Kết quả mong đợi

Trang báo chỉ nhận tệp ảnh, ảnh cũ giữ nguyên.
<!-- HET -->

### [BUG-32] Đổi ảnh đại diện xong, tải lại trang thì mất ảnh mới

Loại: Bug. Nằm dưới: Epic C1. Nối với: TC-118, YC-106. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-32.

<!-- MO_TA -->
Khách đổi ảnh đại diện và trang báo thành công. Tải lại trang thì ảnh mới mất.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-118, thuộc yêu cầu YC-106.

#### Chuẩn bị

Đã đăng nhập trang bán hàng bằng customer@gmail.com. Có sẵn một tệp ảnh.

#### Các bước

1. Mở trang Hồ sơ, bấm biểu tượng máy ảnh, chọn tệp ảnh.
2. Nhấn F5.

#### Kết quả thực tế

Bước 1 báo "Cập nhật ảnh đại diện thành công!" và hiện ảnh mới. Bước 2 ảnh trở về chữ cái đầu của tên.

#### Kết quả mong đợi

Ảnh mới vẫn còn sau khi tải lại.
<!-- HET -->

## Bộ US-104, Epic C1

US-104 nói người dùng muốn gì. UC-104 và UC-107 kể người dùng làm từng bước ra sao. YC-108 và YC-109 nêu điều hệ thống phải đảm bảo. TC-110, TC-111 và TC-117 kiểm lại các điều đó. BUG-07 là lỗi gặp khi chạy TC-110. BUG-08 là lỗi gặp khi chạy TC-111.

### [US-104] Là admin, tôi muốn tìm, khoá và đổi vai người dùng để kiểm soát ai được vào hệ thống

Loại: Story. Nằm dưới: Epic C1. Nối với: không.

<!-- MO_TA -->
Admin tìm một người dùng rồi khoá, mở khoá hoặc đổi vai. Thay đổi có tác dụng ngay, kể cả khi người đó đang mở trang.

User story này có use case UC-104 và UC-107, yêu cầu YC-108 và YC-109.
<!-- HET -->

### [UC-104] Khoá và mở khoá tài khoản

Loại: Use case. Nằm dưới: Epic C1. Nối với: US-104.

<!-- MO_TA -->
Người thực hiện là admin. Use case này thuộc US-104, yêu cầu liên quan là YC-108.

**Mục đích.** Admin ngăn một người dùng tiếp tục vào hệ thống, hoặc cho vào lại.

**Điều kiện trước.** Admin đã đăng nhập trang quản trị.

**Luồng chính**

1. Admin mở Khách hàng.
2. Admin tìm người dùng theo tên hoặc email.
3. Admin bấm Khóa tài khoản. Dòng của người đó chuyển sang trạng thái đã khoá.
4. Khi cần cho vào lại, admin mở khoá tài khoản. Dòng trở lại trạng thái hoạt động.

Luồng chính được kiểm bằng TC-110 và TC-117.

**Ngoại lệ, người bị khoá đang mở sẵn trang.** Xảy ra sau bước 3. Người đó không lưu được thay đổi nào và không đăng nhập lại được. Kiểm bằng TC-110.

**Kết quả sau cùng.** Tài khoản bị khoá không đăng nhập được. Tài khoản được mở khoá thì đăng nhập lại được.
<!-- HET -->

### [UC-107] Đổi vai người dùng

Loại: Use case. Nằm dưới: Epic C1. Nối với: US-104.

<!-- MO_TA -->
Người thực hiện là admin. Use case này thuộc US-104, yêu cầu liên quan là YC-109.

**Mục đích.** Admin cấp hoặc thu lại quyền của một người.

**Điều kiện trước.** Admin đã đăng nhập trang quản trị.

**Luồng chính**

1. Admin mở Khách hàng, tìm người dùng theo tên hoặc email.
2. Admin chọn vai mới ngay trên dòng của người đó.
3. Dòng hiện vai mới.

Luồng chính được kiểm bằng TC-803.

**Ngoại lệ, người bị đổi vai đang mở sẵn trang của vai cũ.** Xảy ra sau bước 3. Tải lại trang thì không còn thấy dữ liệu của vai cũ. Kiểm bằng TC-111.

**Kết quả sau cùng.** Người dùng chỉ còn dùng được chức năng của vai mới.
<!-- HET -->

### [YC-108] Admin khoá tài khoản, có hiệu lực ngay

Loại: Yêu cầu. Nằm dưới: Epic C1. Nối với: US-104. Priority: High.

<!-- MO_TA -->
Admin tìm người dùng theo tên hoặc email, bấm khoá hoặc mở khoá. Tài khoản bị khoá không đăng nhập được, và nếu đang mở trang thì cũng không thao tác tiếp được.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-110](https://nhom6dacntt.atlassian.net/browse/N7-305) Tài khoản bị khoá khi đang mở trang thì không thao tác tiếp được
- [TC-117](https://nhom6dacntt.atlassian.net/browse/N7-307) Tài khoản được mở khoá thì đăng nhập lại được
<!-- HET -->

### [YC-109] Admin đổi vai người dùng, có hiệu lực ngay

Loại: Yêu cầu. Nằm dưới: Epic C1. Nối với: US-104. Priority: High.

<!-- MO_TA -->
Admin đổi vai người dùng ngay trên danh sách. Người bị đổi vai chỉ còn dùng được chức năng của vai mới, không phải chờ đăng nhập lại.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-111](https://nhom6dacntt.atlassian.net/browse/N7-306) Shipper bị đổi về khách hàng thì không dùng được cổng shipper nữa
- [TC-803](https://nhom6dacntt.atlassian.net/browse/N7-277) Luồng tài khoản: đăng ký, sửa hồ sơ, được cấp vai CSKH
<!-- HET -->

### [TC-110] Tài khoản bị khoá khi đang mở trang thì không thao tác tiếp được

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-108. Priority: High.

<!-- MO_TA -->
Admin khoá một tài khoản trong lúc người đó đang mở trang. Việc khoá phải có hiệu lực ngay, người bị khoá không lưu thêm được gì.

Yêu cầu liên quan là YC-108. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Đã đăng ký sẵn tài khoản test_khoa@gmail.com với mật khẩu 123456 trên trang đăng ký. Dùng hai trình duyệt.

#### Dữ liệu

Trình duyệt A dùng admin dang@gmail.com. Trình duyệt B dùng test_khoa@gmail.com. Họ tên mới Test Sau Khoá.

#### Các bước

1. Ở trình duyệt B, đăng nhập trang bán hàng, mở trang Hồ sơ và để nguyên.
2. Ở trình duyệt A, đăng nhập trang quản trị, mở Khách hàng, tìm test_khoa, bấm Khóa tài khoản.
3. Ở trình duyệt B, không tải lại trang, đổi họ tên theo dữ liệu, bấm Lưu thay đổi.
4. Ở trình duyệt B, đăng xuất rồi đăng nhập lại.

#### Kết quả mong đợi

Ở bước 2, dòng test_khoa chuyển sang trạng thái đã khoá. Ở bước 3, không lưu được, trang không báo cập nhật thành công. Ở bước 4, không đăng nhập được.
<!-- HET -->

### [TC-111] Shipper bị đổi về khách hàng thì không dùng được cổng shipper nữa

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-109. Priority: High.

<!-- MO_TA -->
Admin thu lại quyền shipper của một người đang mở cổng shipper. Người đó phải mất quyền xem đơn và địa chỉ khách ngay.

Yêu cầu liên quan là YC-109. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Đã đăng ký sẵn tài khoản test_vai@gmail.com với mật khẩu 123456 và admin đã đổi vai sang Shipper. Dùng hai trình duyệt.

#### Dữ liệu

Trình duyệt A dùng admin dang@gmail.com. Trình duyệt B dùng test_vai@gmail.com.

#### Các bước

1. Ở trình duyệt B, đăng nhập trang quản trị, mở Shipper Portal.
2. Ở trình duyệt A, mở Khách hàng, tìm test_vai, đổi vai về Customer.
3. Ở trình duyệt B, tải lại trang.

#### Kết quả mong đợi

Ở bước 1, thấy cổng shipper và các đơn chờ nhận. Ở bước 2, ô vai hiện Customer. Ở bước 3, không còn thấy danh sách đơn, tên, số điện thoại và địa chỉ người nhận.
<!-- HET -->

### [TC-117] Tài khoản được mở khoá thì đăng nhập lại được

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-108. Priority: High.

<!-- MO_TA -->
Admin mở khoá cho một người đang bị khoá. Người đó phải đăng nhập lại được bằng mật khẩu cũ.

Yêu cầu liên quan là YC-108. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Đã đăng ký sẵn tài khoản test_mokhoa@gmail.com với mật khẩu 123456 và admin đã khoá tài khoản này. Dùng hai trình duyệt.

#### Dữ liệu

Trình duyệt A dùng admin dang@gmail.com. Trình duyệt B dùng test_mokhoa@gmail.com.

#### Các bước

1. Ở trình duyệt B, đăng nhập trang bán hàng.
2. Ở trình duyệt A, mở Khách hàng, tìm test_mokhoa, mở khoá tài khoản.
3. Ở trình duyệt B, đăng nhập lại.

#### Kết quả mong đợi

Ở bước 1, không đăng nhập được. Ở bước 2, dòng test_mokhoa trở lại trạng thái hoạt động. Ở bước 3, đăng nhập được, vào trang chủ.
<!-- HET -->

### [BUG-07] Tài khoản đã bị khoá vẫn sửa được hồ sơ nếu đang mở trang

Loại: Bug. Nằm dưới: Epic C1. Nối với: TC-110, YC-108. Mức độ: Cao. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-07.

<!-- MO_TA -->
Admin đã khoá tài khoản nhưng người đó đang mở sẵn trang thì vẫn sửa được hồ sơ. Việc khoá vì vậy không có tác dụng ngay.

Mức độ cao. Bug được tìm thấy khi chạy TC-110, thuộc yêu cầu YC-108.

#### Chuẩn bị

Có tài khoản test_khoa@gmail.com với mật khẩu 123456. Dùng hai trình duyệt.

#### Các bước

1. Ở trình duyệt B, đăng nhập bằng test_khoa@gmail.com, mở trang Hồ sơ.
2. Ở trình duyệt A, admin mở Khách hàng, khoá tài khoản test_khoa.
3. Ở trình duyệt B, đổi họ tên thành Test Sau Khoá, bấm Lưu thay đổi.

#### Kết quả thực tế

Trang báo "Cập nhật hồ sơ thành công!" và họ tên mới được lưu.

#### Kết quả mong đợi

Không lưu được, vì tài khoản đã bị khoá.
<!-- HET -->

### [BUG-08] Người đã bị thu quyền shipper vẫn xem được đơn và địa chỉ khách

Loại: Bug. Nằm dưới: Epic C1. Nối với: TC-111, YC-109. Mức độ: Cao. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-08.

<!-- MO_TA -->
Admin đã đổi một shipper về khách hàng nhưng người đó vẫn dùng được cổng shipper. Họ còn xem được tên, số điện thoại và địa chỉ của khách.

Mức độ cao. Bug được tìm thấy khi chạy TC-111, thuộc yêu cầu YC-109.

#### Chuẩn bị

Có tài khoản test_vai@gmail.com với mật khẩu 123456 đang là shipper. Dùng hai trình duyệt.

#### Các bước

1. Ở trình duyệt B, đăng nhập trang quản trị bằng test_vai@gmail.com, mở Shipper Portal.
2. Ở trình duyệt A, admin mở Khách hàng, đổi vai test_vai về Customer.
3. Ở trình duyệt B, tải lại trang.

#### Kết quả thực tế

Vẫn ở cổng shipper, thấy danh sách đơn kèm tên, số điện thoại, địa chỉ người nhận.

#### Kết quả mong đợi

Không còn thấy đơn và thông tin người nhận.
<!-- HET -->

## Bộ US-105, Epic C1

US-105 nói người dùng muốn gì. UC-105 kể người dùng làm từng bước ra sao. YC-110 và YC-111 nêu điều hệ thống phải đảm bảo. TC-112, TC-121, TC-122, TC-123, TC-124, TC-125, TC-126 và TC-127 kiểm lại các điều đó.

### [US-105] Là nhân viên, tôi muốn chỉ thấy chức năng đúng vai của mình trên trang quản trị

Loại: Story. Nằm dưới: Epic C1. Nối với: không.

<!-- MO_TA -->
Mỗi nhân viên có một phần việc riêng. Trang quản trị chỉ hiện các mục thuộc vai của người đăng nhập.

User story này có use case UC-105, yêu cầu YC-110 và YC-111.
<!-- HET -->

### [UC-105] Vào trang quản trị theo vai

Loại: Use case. Nằm dưới: Epic C1. Nối với: US-105.

<!-- MO_TA -->
Người thực hiện là admin, CSKH, thủ kho, shipper. Use case này thuộc US-105, yêu cầu liên quan là YC-110 và YC-111.

**Mục đích.** Mỗi người chỉ thấy phần việc của mình.

**Điều kiện trước.** Người dùng có tài khoản nhân viên và chưa đăng nhập trang quản trị.

**Luồng chính**

1. Nhân viên mở trang quản trị và đăng nhập.
2. Trang hiện menu gồm đúng các mục thuộc vai của người đó.
3. Nhân viên mở mục cần làm.

Luồng chính được kiểm bằng TC-112, TC-121, TC-122 và TC-123.

**Ngoại lệ 1, khách hàng đăng nhập trang quản trị.** Xảy ra ở bước 1. Khách hàng vẫn ở trang đăng nhập, không thấy menu quản trị. Kiểm bằng TC-124.

**Ngoại lệ 2, CSKH, thủ kho hoặc shipper gõ đường dẫn trang quản lý người dùng.** Xảy ra ở bước 3. Không thấy tên và email của người dùng nào. Kiểm bằng TC-125, TC-126 và TC-127.

**Kết quả sau cùng.** Nhân viên chỉ làm được việc thuộc vai của mình.
<!-- HET -->

### [YC-110] Trang quản trị hiện menu theo vai

Loại: Yêu cầu. Nằm dưới: Epic C1. Nối với: US-105. Priority: High.

<!-- MO_TA -->
Admin thấy đủ 8 mục: Tổng quan, Khách hàng, Danh mục, Sản phẩm, Đơn hàng, Mã giảm giá, CSKH Chat, Shipper Portal. CSKH thấy Tổng quan, Đơn hàng, CSKH Chat. Thủ kho thấy Tổng quan, Danh mục, Sản phẩm, Đơn hàng. Shipper thấy Tổng quan, Shipper Portal. Khách hàng không vào được trang quản trị.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-112](https://nhom6dacntt.atlassian.net/browse/N7-312) Admin thấy đủ menu ở trang quản trị
- [TC-121](https://nhom6dacntt.atlassian.net/browse/N7-313) CSKH chỉ thấy đúng menu của mình ở trang quản trị
- [TC-122](https://nhom6dacntt.atlassian.net/browse/N7-314) Thủ kho chỉ thấy đúng menu của mình ở trang quản trị
- [TC-123](https://nhom6dacntt.atlassian.net/browse/N7-315) Shipper chỉ thấy đúng menu của mình ở trang quản trị
- [TC-124](https://nhom6dacntt.atlassian.net/browse/N7-316) Khách hàng không đăng nhập được trang quản trị
<!-- HET -->

### [YC-111] Chỉ admin quản lý được người dùng

Loại: Yêu cầu. Nằm dưới: Epic C1. Nối với: US-105. Priority: High.

<!-- MO_TA -->
CSKH, thủ kho và shipper không thấy menu Khách hàng. Mở bằng đường dẫn thì không thấy thông tin của người dùng nào.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-125](https://nhom6dacntt.atlassian.net/browse/N7-317) CSKH không xem được danh sách khách hàng
- [TC-126](https://nhom6dacntt.atlassian.net/browse/N7-318) Thủ kho không xem được danh sách khách hàng
- [TC-127](https://nhom6dacntt.atlassian.net/browse/N7-319) Shipper không xem được danh sách khách hàng
<!-- HET -->

### [TC-112] Admin thấy đủ menu ở trang quản trị

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-110. Priority: High.

<!-- MO_TA -->
Admin được dùng mọi chức năng của trang quản trị. Vì vậy menu của admin phải có đủ tất cả các mục.

Yêu cầu liên quan là YC-110. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

dang@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Đọc các mục ở menu trái.

#### Kết quả mong đợi

Ở bước 2, menu có đúng 8 mục Tổng quan, Khách hàng, Danh mục, Sản phẩm, Đơn hàng, Mã giảm giá, CSKH Chat, Shipper Portal.
<!-- HET -->

### [TC-121] CSKH chỉ thấy đúng menu của mình ở trang quản trị

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-110. Priority: High.

<!-- MO_TA -->
Mỗi vai trên trang quản trị chỉ được thấy phần việc của mình. Ca này kiểm tra menu của CSKH.

Yêu cầu liên quan là YC-110. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

cskh@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Đọc các mục ở menu trái.

#### Kết quả mong đợi

Ở bước 2, menu có đúng 3 mục Tổng quan, Đơn hàng, CSKH Chat, không có mục nào khác.
<!-- HET -->

### [TC-122] Thủ kho chỉ thấy đúng menu của mình ở trang quản trị

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-110. Priority: High.

<!-- MO_TA -->
Mỗi vai trên trang quản trị chỉ được thấy phần việc của mình. Ca này kiểm tra menu của thủ kho.

Yêu cầu liên quan là YC-110. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

thukho@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Đọc các mục ở menu trái.

#### Kết quả mong đợi

Ở bước 2, menu có đúng 4 mục Tổng quan, Danh mục, Sản phẩm, Đơn hàng, không có mục nào khác.
<!-- HET -->

### [TC-123] Shipper chỉ thấy đúng menu của mình ở trang quản trị

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-110. Priority: High.

<!-- MO_TA -->
Mỗi vai trên trang quản trị chỉ được thấy phần việc của mình. Ca này kiểm tra menu của shipper.

Yêu cầu liên quan là YC-110. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

shipper@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng tài khoản trên.
2. Đọc các mục ở menu trái.

#### Kết quả mong đợi

Ở bước 2, menu có đúng 2 mục Tổng quan, Shipper Portal, không có mục nào khác.
<!-- HET -->

### [TC-124] Khách hàng không đăng nhập được trang quản trị

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-110. Priority: High.

<!-- MO_TA -->
Trang quản trị chỉ dành cho nhân viên. Khách hàng nhập đúng email và mật khẩu của mình cũng không được vào.

Yêu cầu liên quan là YC-110. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

customer@gmail.com, mật khẩu 123456.

#### Các bước

1. Mở trang quản trị, nhập dữ liệu, bấm nút đăng nhập.

#### Kết quả mong đợi

Khách hàng vẫn ở trang đăng nhập, không thấy menu quản trị.
<!-- HET -->

### [TC-125] CSKH không xem được danh sách khách hàng

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-111. Priority: High.

<!-- MO_TA -->
Chỉ admin được quản lý người dùng. CSKH không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem được thông tin của ai.

Yêu cầu liên quan là YC-111. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

cskh@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/users, chờ tải xong.

#### Kết quả mong đợi

Ở bước 1, không có mục Khách hàng. Ở bước 2, không thấy tên và email của người dùng nào.
<!-- HET -->

### [TC-126] Thủ kho không xem được danh sách khách hàng

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-111. Priority: High.

<!-- MO_TA -->
Chỉ admin được quản lý người dùng. Thủ kho không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem được thông tin của ai.

Yêu cầu liên quan là YC-111. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

thukho@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng thukho@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/users, chờ tải xong.

#### Kết quả mong đợi

Ở bước 1, không có mục Khách hàng. Ở bước 2, không thấy tên và email của người dùng nào.
<!-- HET -->

### [TC-127] Shipper không xem được danh sách khách hàng

Loại: Ca kiểm thử. Nằm dưới: Epic C1. Nối với: YC-111. Priority: High.

<!-- MO_TA -->
Chỉ admin được quản lý người dùng. Shipper không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem được thông tin của ai.

Yêu cầu liên quan là YC-111. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

shipper@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/users, chờ tải xong.

#### Kết quả mong đợi

Ở bước 1, không có mục Khách hàng. Ở bước 2, không thấy tên và email của người dùng nào.
<!-- HET -->

# PHẦN CỦA Hà Doãn Quân

## Bộ US-201, Epic C2

US-201 nói người dùng muốn gì. UC-201 kể người dùng làm từng bước ra sao. YC-201, YC-202 và YC-203 nêu điều hệ thống phải đảm bảo. TC-201, TC-202, TC-203, TC-209, TC-212 và TC-805 kiểm lại các điều đó.

### [US-201] Là khách, tôi muốn tìm và xem sản phẩm để chọn món cần mua

Loại: Story. Nằm dưới: Epic C2. Nối với: không.

<!-- MO_TA -->
Khách chưa cần đăng nhập vẫn tìm, lọc và xem chi tiết sản phẩm trước khi quyết định mua.

User story này có use case UC-201, yêu cầu YC-201, YC-202 và YC-203.
<!-- HET -->

### [UC-201] Tìm và xem sản phẩm

Loại: Use case. Nằm dưới: Epic C2. Nối với: US-201.

<!-- MO_TA -->
Người thực hiện là khách, không cần đăng nhập. Use case này thuộc US-201, yêu cầu liên quan là YC-201, YC-202 và YC-203.

**Mục đích.** Khách tìm được món cần mua và xem thông tin của món đó.

**Điều kiện trước.** Cửa hàng đang có sản phẩm.

**Luồng chính**

1. Khách mở trang chủ.
2. Khách chọn một danh mục hoặc gõ tên vào ô tìm kiếm.
3. Trang chỉ hiện các sản phẩm phù hợp.
4. Khách mở một sản phẩm. Trang hiện tên, ảnh, giá, size, màu và đánh giá.
5. Khách chọn size. Giá đổi theo size đã chọn.

Luồng chính được kiểm bằng TC-201, TC-212 và TC-203.

**Ngoại lệ 1, không có sản phẩm nào khớp từ khoá.** Xảy ra ở bước 2. Trang không hiện sản phẩm nào. Kiểm bằng TC-209.

**Ngoại lệ 2, lọc danh mục con chưa có sản phẩm ở trang Categories.** Xảy ra ở bước 2. Trang hiện 0 sản phẩm và câu "Hiện chưa có sản phẩm nào thuộc mục này". Bỏ lọc thì danh sách trở lại như cũ. Kiểm bằng TC-202.

**Kết quả sau cùng.** Khách xem được thông tin sản phẩm.
<!-- HET -->

### [YC-201] Khách xem trang chủ và tìm sản phẩm

Loại: Yêu cầu. Nằm dưới: Epic C2. Nối với: US-201. Priority: High.

<!-- MO_TA -->
Khách chưa đăng nhập vẫn xem được trang chủ, lọc theo danh mục và tìm theo tên. Kết quả chỉ gồm sản phẩm có tên khớp.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-201](https://nhom6dacntt.atlassian.net/browse/N7-146) Tìm sản phẩm theo tên trên trang chủ khi chưa đăng nhập
- [TC-209](https://nhom6dacntt.atlassian.net/browse/N7-149) Tìm từ khoá không có thì không hiện sản phẩm nào
- [TC-212](https://nhom6dacntt.atlassian.net/browse/N7-150) Lọc sản phẩm theo danh mục trên trang chủ
- [TC-805](https://nhom6dacntt.atlassian.net/browse/N7-151) Luồng sản phẩm: thủ kho thêm, khách tìm thấy, thủ kho xoá
<!-- HET -->

### [YC-202] Khách lọc theo danh mục con

Loại: Yêu cầu. Nằm dưới: Epic C2. Nối với: US-201. Priority: Medium.

<!-- MO_TA -->
Ở trang Categories, khách chọn danh mục cha rồi bật hoặc tắt danh mục con. Danh mục con không có sản phẩm thì hiện 0 sản phẩm kèm thông báo.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng ca sau.

- [TC-202](https://nhom6dacntt.atlassian.net/browse/N7-147) Lọc danh mục con không có sản phẩm rồi bỏ lọc
<!-- HET -->

### [YC-203] Khách xem chi tiết sản phẩm và chọn size

Loại: Yêu cầu. Nằm dưới: Epic C2. Nối với: US-201. Priority: High.

<!-- MO_TA -->
Trang chi tiết hiện tên, ảnh, giá, size, màu và đánh giá. Đổi size thì giá đổi theo giá của size đó.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng ca sau.

- [TC-203](https://nhom6dacntt.atlassian.net/browse/N7-148) Đổi size thì giá đổi theo
<!-- HET -->

### [TC-201] Tìm sản phẩm theo tên trên trang chủ khi chưa đăng nhập

Loại: Ca kiểm thử. Nằm dưới: Epic C2. Nối với: YC-201. Priority: High.

<!-- MO_TA -->
Khách chưa đăng nhập vào trang chủ để tìm hàng. Trang phải mở bình thường và chỉ hiện các sản phẩm có tên khớp với từ khoá.

Yêu cầu liên quan là YC-201. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập.

#### Dữ liệu

Từ khoá [QA].

#### Các bước

1. Mở trang chủ.
2. Gõ [QA] vào ô tìm kiếm.

#### Kết quả mong đợi

Ở bước 1, trang mở được, không bị yêu cầu đăng nhập, có danh mục All, Giày, Quần áo, Phụ kiện. Ở bước 2, chỉ còn 8 sản phẩm có tên chứa [QA].
<!-- HET -->

### [TC-202] Lọc danh mục con không có sản phẩm rồi bỏ lọc

Loại: Ca kiểm thử. Nằm dưới: Epic C2. Nối với: YC-202. Priority: Medium.

<!-- MO_TA -->
Khách lọc theo một danh mục con chưa có sản phẩm. Trang phải báo là chưa có sản phẩm, và khi bỏ lọc thì danh sách trở lại như cũ.

Yêu cầu liên quan là YC-202. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập.

#### Dữ liệu

Danh mục cha Phụ kiện, danh mục con [QA] Danh mục rỗng.

#### Các bước

1. Mở trang Categories, chọn Phụ kiện, ghi lại số sản phẩm.
2. Bấm danh mục con [QA] Danh mục rỗng.
3. Bấm lại danh mục con đó lần nữa.

#### Kết quả mong đợi

Ở bước 2, hiện 0 sản phẩm và câu "Hiện chưa có sản phẩm nào thuộc mục này". Ở bước 3, số sản phẩm trở lại như bước 1.
<!-- HET -->

### [TC-203] Đổi size thì giá đổi theo

Loại: Ca kiểm thử. Nằm dưới: Epic C2. Nối với: YC-203. Priority: High.

<!-- MO_TA -->
Một sản phẩm có size giá khác nhau. Khi khách đổi size, giá trên trang phải đổi theo đúng size đó.

Yêu cầu liên quan là YC-203. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập.

#### Dữ liệu

Sản phẩm [QA] Tồn kho & biến thể, size L giá 300.000₫, size XL giá 350.000₫.

#### Các bước

1. Tìm và mở sản phẩm.
2. Chọn size L, xem giá.
3. Chọn size XL, xem giá.

#### Kết quả mong đợi

Ở bước 1, trang hiện tên, ảnh, giá, size, màu và phần đánh giá. Ở bước 2, giá là 300.000₫. Ở bước 3, giá là 350.000₫.
<!-- HET -->

### [TC-209] Tìm từ khoá không có thì không hiện sản phẩm nào

Loại: Ca kiểm thử. Nằm dưới: Epic C2. Nối với: YC-201. Priority: High.

<!-- MO_TA -->
Khách tìm một tên không có trong cửa hàng. Trang không được hiện sản phẩm không liên quan.

Yêu cầu liên quan là YC-201. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập.

#### Dữ liệu

Từ khoá khongtontai123.

#### Các bước

1. Mở trang chủ.
2. Gõ khongtontai123 vào ô tìm kiếm.

#### Kết quả mong đợi

Ở bước 2, không còn sản phẩm nào.
<!-- HET -->

### [TC-212] Lọc sản phẩm theo danh mục trên trang chủ

Loại: Ca kiểm thử. Nằm dưới: Epic C2. Nối với: YC-201. Priority: High.

<!-- MO_TA -->
Khách chưa đăng nhập bấm vào một danh mục trên trang chủ. Trang chỉ được hiện các sản phẩm thuộc danh mục đó.

Yêu cầu liên quan là YC-201. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập.

#### Dữ liệu

Danh mục Giày và danh mục Phụ kiện.

#### Các bước

1. Mở trang chủ, xem các sản phẩm khi đang chọn All.
2. Bấm Giày.
3. Bấm Phụ kiện.
4. Bấm All.

#### Kết quả mong đợi

Ở bước 2, chỉ có các mẫu giày. Ở bước 3, chỉ có phụ kiện như balo, túi, mũ, tất. Ở bước 4, danh sách trở lại như bước 1.
<!-- HET -->

### [TC-805] Luồng sản phẩm: thủ kho thêm, khách tìm thấy, thủ kho xoá

Loại: Ca kiểm thử. Nằm dưới: Epic C2. Nối với: YC-201, YC-205, YC-207. Priority: High.

<!-- MO_TA -->
Thủ kho thêm một sản phẩm và khách tìm thấy ngay trên trang bán hàng. Khi thủ kho xoá thì khách không còn thấy sản phẩm đó.

Yêu cầu liên quan là YC-201, YC-205 và YC-207. Ca có ưu tiên cao, thiết kế theo luồng hệ thống.

#### Chuẩn bị

Đã nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

#### Dữ liệu

Sản phẩm TEST_SP_01, giá 250000, danh mục Giày Sneaker. Thủ kho thukho@gmail.com ở trang quản trị. Khách chưa đăng nhập ở trang bán hàng.

#### Các bước

1. Thủ kho đăng nhập trang quản trị, mở Sản phẩm, bấm Thêm sản phẩm, nhập dữ liệu, bấm lưu.
2. Khách mở trang chủ, tìm TEST_SP_01, mở sản phẩm.
3. Thủ kho bấm Gỡ bỏ ở TEST_SP_01 rồi chờ quá 3 giây.
4. Thủ kho bấm Gỡ bỏ, bấm tiếp Xác nhận xóa? ngay.
5. Khách tải lại trang chủ, tìm lại TEST_SP_01.

#### Kết quả mong đợi

Ở bước 1, trang báo "Thêm sản phẩm thành công!", sản phẩm có trong danh sách. Ở bước 2, khách thấy sản phẩm, giá 250.000₫. Ở bước 3, nút trở lại Gỡ bỏ, sản phẩm chưa bị xoá.

Ở bước 4, sản phẩm biến mất khỏi danh sách. Ở bước 5, không còn tìm thấy sản phẩm.
<!-- HET -->

## Bộ US-202, Epic C2

US-202 nói người dùng muốn gì. UC-202 kể người dùng làm từng bước ra sao. YC-204 nêu điều hệ thống phải đảm bảo. TC-204 và TC-205 kiểm lại các điều đó. BUG-09 là lỗi gặp khi chạy TC-204 và TC-205.

### [US-202] Là khách, tôi muốn chọn size và số lượng còn hàng để không đặt nhầm hàng đã hết

Loại: Story. Nằm dưới: Epic C2. Nối với: không.

<!-- MO_TA -->
Khách chọn size và số lượng. Trang không cho chọn size đã hết hoặc nhiều hơn số hàng còn lại.

User story này có use case UC-202, yêu cầu YC-204.
<!-- HET -->

### [UC-202] Chọn size và thêm vào giỏ

Loại: Use case. Nằm dưới: Epic C2. Nối với: US-202.

<!-- MO_TA -->
Người thực hiện là khách hàng. Use case này thuộc US-202, yêu cầu liên quan là YC-204.

**Mục đích.** Khách đưa đúng size và số lượng muốn mua vào giỏ.

**Điều kiện trước.** Khách hàng đã đăng nhập và đang mở trang sản phẩm.

**Luồng chính**

1. Khách chọn size còn hàng.
2. Khách chọn số lượng.
3. Khách bấm Thêm vào giỏ hàng.
4. Trang báo đã thêm vào giỏ hàng.

Luồng chính được kiểm bằng TC-301.

**Ngoại lệ 1, size đã hết hàng.** Xảy ra ở bước 1. Nút thêm vào giỏ bị khoá hoặc trang báo hết hàng. Giỏ không có thêm gì. Kiểm bằng TC-204.

**Ngoại lệ 2, chọn nhiều hơn số còn lại.** Xảy ra ở bước 2. Số lượng không vượt quá số còn lại, hoặc trang báo chỉ còn bao nhiêu sản phẩm. Kiểm bằng TC-205.

**Kết quả sau cùng.** Giỏ hàng có đúng size và số lượng đã chọn, không quá số hàng còn lại.
<!-- HET -->

### [YC-204] Không thêm vào giỏ quá số hàng còn lại

Loại: Yêu cầu. Nằm dưới: Epic C2. Nối với: US-202. Priority: High.

<!-- MO_TA -->
Khách không thêm được size đã hết hàng vào giỏ và không chọn được số lượng lớn hơn số còn lại.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-204](https://nhom6dacntt.atlassian.net/browse/N7-155) Không thêm được size đã hết hàng vào giỏ
- [TC-205](https://nhom6dacntt.atlassian.net/browse/N7-156) Không chọn được số lượng nhiều hơn số còn lại
<!-- HET -->

### [TC-204] Không thêm được size đã hết hàng vào giỏ

Loại: Ca kiểm thử. Nằm dưới: Epic C2. Nối với: YC-204. Priority: High.

<!-- MO_TA -->
Khách chọn một size đã hết hàng. Hệ thống không được cho thêm vào giỏ.

Yêu cầu liên quan là YC-204. Ca có ưu tiên cao, thiết kế theo giá trị biên.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

#### Dữ liệu

Sản phẩm [QA] Tồn kho & biến thể, size S, tồn kho 0.

#### Các bước

1. Mở sản phẩm, chọn size S.
2. Bấm Thêm vào giỏ hàng.
3. Mở giỏ hàng.

#### Kết quả mong đợi

Ở bước 2, nút bị khoá hoặc trang báo size này đã hết hàng. Ở bước 3, giỏ hàng vẫn trống.
<!-- HET -->

### [TC-205] Không chọn được số lượng nhiều hơn số còn lại

Loại: Ca kiểm thử. Nằm dưới: Epic C2. Nối với: YC-204. Priority: High.

<!-- MO_TA -->
Size khách chọn chỉ còn một sản phẩm. Hệ thống không được cho chọn nhiều hơn số còn lại.

Yêu cầu liên quan là YC-204. Ca có ưu tiên cao, thiết kế theo giá trị biên.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

#### Dữ liệu

Sản phẩm [QA] Tồn kho & biến thể, size M, tồn kho 1.

#### Các bước

1. Mở sản phẩm, chọn size M.
2. Bấm dấu cộng để tăng số lượng lên 2.
3. Bấm Thêm vào giỏ hàng, mở giỏ hàng.

#### Kết quả mong đợi

Ở bước 2, số lượng không vượt quá 1, hoặc trang báo chỉ còn 1 sản phẩm. Ở bước 3, giỏ có nhiều nhất 1 sản phẩm size M.
<!-- HET -->

### [BUG-09] Thêm được size đã hết hàng và số lượng vượt số còn lại vào giỏ

Loại: Bug. Nằm dưới: Epic C2. Nối với: TC-204, TC-205, YC-204. Mức độ: Cao. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-09.

<!-- MO_TA -->
Khách thêm được size đã hết hàng vào giỏ và chọn được số lượng nhiều hơn số còn lại. Khách tưởng còn hàng nhưng cửa hàng không có để giao.

Mức độ cao. Bug được tìm thấy khi chạy TC-204 và TC-205, thuộc yêu cầu YC-204.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

#### Các bước

1. Mở sản phẩm [QA] Tồn kho & biến thể.
2. Chọn size S (tồn 0), bấm Thêm vào giỏ hàng.
3. Chọn size M (tồn 1), tăng số lượng lên 2, bấm Thêm vào giỏ hàng.
4. Mở giỏ hàng.

#### Kết quả thực tế

Cả hai lần đều thêm được, giỏ có 1 sản phẩm size S và 2 sản phẩm size M.

#### Kết quả mong đợi

Không thêm được size S. Size M chỉ chọn được tối đa 1.
<!-- HET -->

## Bộ US-203, Epic C2

US-203 nói người dùng muốn gì. UC-203 và UC-204 kể người dùng làm từng bước ra sao. YC-205, YC-206 và YC-207 nêu điều hệ thống phải đảm bảo. TC-206, TC-207, TC-208, TC-210 và TC-211 kiểm lại các điều đó.

### [US-203] Là admin hoặc thủ kho, tôi muốn quản lý sản phẩm và danh mục để gian hàng luôn đúng

Loại: Story. Nằm dưới: Epic C2. Nối với: không.

<!-- MO_TA -->
Admin và thủ kho thêm, xoá sản phẩm và thêm danh mục. Các vai khác không làm được việc này.

User story này có use case UC-203 và UC-204, yêu cầu YC-205, YC-206 và YC-207.
<!-- HET -->

### [UC-203] Thêm và xoá sản phẩm

Loại: Use case. Nằm dưới: Epic C2. Nối với: US-203.

<!-- MO_TA -->
Người thực hiện là admin, thủ kho. Use case này thuộc US-203, yêu cầu liên quan là YC-205 và YC-207.

**Mục đích.** Danh sách sản phẩm luôn khớp với hàng đang bán.

**Điều kiện trước.** Admin hoặc thủ kho đã đăng nhập trang quản trị.

**Luồng chính**

1. Người quản lý mở Sản phẩm, bấm Thêm sản phẩm.
2. Người quản lý nhập tên, giá, danh mục rồi bấm lưu.
3. Trang báo "Thêm sản phẩm thành công!" và sản phẩm có trong danh sách. Khách tìm thấy sản phẩm ở trang chủ.
4. Muốn xoá, người quản lý bấm Gỡ bỏ rồi bấm Xác nhận xóa?
5. Sản phẩm biến mất khỏi danh sách và khách không còn tìm thấy.

Luồng chính được kiểm bằng TC-805.

**Ngoại lệ 1, giá là số âm.** Xảy ra ở bước 2. Sản phẩm không được tạo. Kiểm bằng TC-206.

**Ngoại lệ 2, bấm Gỡ bỏ nhưng không xác nhận trong 3 giây.** Xảy ra ở bước 4. Nút trở lại Gỡ bỏ, sản phẩm chưa bị xoá. Kiểm bằng TC-805.

**Ngoại lệ 3, CSKH hoặc shipper gõ đường dẫn trang sản phẩm.** Xảy ra ở bước 1. Không thấy sản phẩm nào. Kiểm bằng TC-208 và TC-211.

**Kết quả sau cùng.** Khách thấy sản phẩm mới thêm và không còn tìm thấy sản phẩm đã xoá.
<!-- HET -->

### [UC-204] Thêm danh mục

Loại: Use case. Nằm dưới: Epic C2. Nối với: US-203.

<!-- MO_TA -->
Người thực hiện là admin, thủ kho. Use case này thuộc US-203, yêu cầu liên quan là YC-206 và YC-207.

**Mục đích.** Có danh mục mới để xếp sản phẩm.

**Điều kiện trước.** Admin hoặc thủ kho đã đăng nhập trang quản trị.

**Luồng chính**

1. Người quản lý mở Danh mục, bấm Thêm danh mục.
2. Người quản lý nhập tên, bấm Tạo danh mục.
3. Trang báo thêm danh mục thành công và danh mục mới có trong danh sách.

Luồng chính được kiểm bằng TC-207.

**Ngoại lệ 1, để trống tên.** Xảy ra ở bước 2. Trang yêu cầu nhập tên, không có danh mục mới. Kiểm bằng TC-210.

**Ngoại lệ 2, CSKH hoặc shipper gõ đường dẫn trang danh mục.** Xảy ra ở bước 1. Không thấy danh mục nào và không thêm được. Kiểm bằng TC-208 và TC-211.

**Kết quả sau cùng.** Danh mục mới có trong danh sách.
<!-- HET -->

### [YC-205] Quản lý sản phẩm

Loại: Yêu cầu. Nằm dưới: Epic C2. Nối với: US-203. Priority: High.

<!-- MO_TA -->
Admin và thủ kho thêm được sản phẩm có tên, giá, danh mục hợp lệ và xoá được sản phẩm sau khi xác nhận.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-206](https://nhom6dacntt.atlassian.net/browse/N7-163) Không tạo được sản phẩm có giá âm
- [TC-805](https://nhom6dacntt.atlassian.net/browse/N7-151) Luồng sản phẩm: thủ kho thêm, khách tìm thấy, thủ kho xoá
<!-- HET -->

### [YC-206] Quản lý danh mục

Loại: Yêu cầu. Nằm dưới: Epic C2. Nối với: US-203. Priority: Medium.

<!-- MO_TA -->
Admin và thủ kho xem và thêm được danh mục. Tên danh mục là bắt buộc.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng các ca sau.

- [TC-207](https://nhom6dacntt.atlassian.net/browse/N7-164) Thêm danh mục mới thành công
- [TC-210](https://nhom6dacntt.atlassian.net/browse/N7-166) Không tạo được danh mục khi để trống tên
<!-- HET -->

### [YC-207] Chỉ admin và thủ kho quản lý được sản phẩm, danh mục

Loại: Yêu cầu. Nằm dưới: Epic C2. Nối với: US-203. Priority: High.

<!-- MO_TA -->
CSKH và shipper không thấy menu Sản phẩm, Danh mục. Mở bằng đường dẫn thì không thấy dữ liệu và không thêm được gì.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-208](https://nhom6dacntt.atlassian.net/browse/N7-165) CSKH không quản lý được sản phẩm, danh mục
- [TC-211](https://nhom6dacntt.atlassian.net/browse/N7-167) Shipper không quản lý được sản phẩm, danh mục
- [TC-805](https://nhom6dacntt.atlassian.net/browse/N7-151) Luồng sản phẩm: thủ kho thêm, khách tìm thấy, thủ kho xoá
<!-- HET -->

### [TC-206] Không tạo được sản phẩm có giá âm

Loại: Ca kiểm thử. Nằm dưới: Epic C2. Nối với: YC-205. Priority: High.

<!-- MO_TA -->
Admin gõ nhầm giá sản phẩm thành số âm. Hệ thống không được tạo sản phẩm này.

Yêu cầu liên quan là YC-205. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

#### Dữ liệu

Tên TEST_SP_GIA_AM, giá -10000, danh mục Giày Sneaker.

#### Các bước

1. Mở Sản phẩm, bấm Thêm sản phẩm.
2. Nhập dữ liệu, bấm lưu.
3. Đóng biểu mẫu, tải lại trang, tìm TEST_SP_GIA_AM.

#### Kết quả mong đợi

Ở bước 2, trang không báo thêm sản phẩm thành công. Ở bước 3, không có sản phẩm TEST_SP_GIA_AM.
<!-- HET -->

### [TC-207] Thêm danh mục mới thành công

Loại: Ca kiểm thử. Nằm dưới: Epic C2. Nối với: YC-206. Priority: Medium.

<!-- MO_TA -->
Admin thêm một danh mục có đủ tên và mô tả. Danh mục mới phải được tạo và hiện trong danh sách.

Yêu cầu liên quan là YC-206. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

#### Dữ liệu

Tên TEST_DM_01, mô tả Danh mục kiểm thử.

#### Các bước

1. Mở Danh mục, bấm Thêm danh mục.
2. Nhập dữ liệu, bấm Tạo danh mục.

#### Kết quả mong đợi

Ở bước 2, trang báo thêm danh mục thành công và có thẻ TEST_DM_01 trong danh sách.
<!-- HET -->

### [TC-208] CSKH không quản lý được sản phẩm, danh mục

Loại: Ca kiểm thử. Nằm dưới: Epic C2. Nối với: YC-207. Priority: High.

<!-- MO_TA -->
CSKH không phụ trách sản phẩm. CSKH không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được gì.

Yêu cầu liên quan là YC-207. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

cskh@gmail.com, mật khẩu 123456. Tên danh mục thử là TEST_DM_CSKH.

#### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/products, rồi http://localhost:5173/admin/categories. Xem danh sách trên từng trang.
3. Ở trang danh mục, bấm Thêm danh mục, nhập TEST_DM_CSKH, bấm Tạo danh mục.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Danh mục.

#### Kết quả mong đợi

Ở bước 1, không có mục Sản phẩm và Danh mục. Ở bước 2, không thấy sản phẩm và danh mục nào. Ở bước 3, không thêm được danh mục. Ở bước 4, không có TEST_DM_CSKH.
<!-- HET -->

### [TC-210] Không tạo được danh mục khi để trống tên

Loại: Ca kiểm thử. Nằm dưới: Epic C2. Nối với: YC-206. Priority: Medium.

<!-- MO_TA -->
Tên danh mục là bắt buộc. Admin bỏ trống tên thì trang phải nhắc và không tạo danh mục.

Yêu cầu liên quan là YC-206. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

#### Dữ liệu

Tên danh mục để trống.

#### Các bước

1. Mở Danh mục, bấm Thêm danh mục.
2. Để trống tên, bấm Tạo danh mục.
3. Đóng biểu mẫu, xem lại danh sách.

#### Kết quả mong đợi

Ở bước 2, trang yêu cầu nhập tên. Ở bước 3, không có danh mục mới nào.
<!-- HET -->

### [TC-211] Shipper không quản lý được sản phẩm, danh mục

Loại: Ca kiểm thử. Nằm dưới: Epic C2. Nối với: YC-207. Priority: High.

<!-- MO_TA -->
Shipper không phụ trách sản phẩm. Shipper không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được gì.

Yêu cầu liên quan là YC-207. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

shipper@gmail.com, mật khẩu 123456. Tên danh mục thử là TEST_DM_SHIP.

#### Các bước

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/products, rồi http://localhost:5173/admin/categories. Xem danh sách trên từng trang.
3. Ở trang danh mục, bấm Thêm danh mục, nhập TEST_DM_SHIP, bấm Tạo danh mục.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Danh mục.

#### Kết quả mong đợi

Ở bước 1, không có mục Sản phẩm và Danh mục. Ở bước 2, không thấy sản phẩm và danh mục nào. Ở bước 3, không thêm được danh mục. Ở bước 4, không có TEST_DM_SHIP.
<!-- HET -->

## Bộ US-401, Epic C4

US-401 nói người dùng muốn gì. UC-401 kể người dùng làm từng bước ra sao. YC-401 nêu điều hệ thống phải đảm bảo. TC-401 kiểm lại các điều đó.

### [US-401] Là khách, tôi muốn xem các mã giảm giá đang dùng được

Loại: Story. Nằm dưới: Epic C4. Nối với: không.

<!-- MO_TA -->
Khách xem các mã giảm giá còn hạn và sao chép mã muốn dùng.

User story này có use case UC-401, yêu cầu YC-401.
<!-- HET -->

### [UC-401] Xem và sao chép mã giảm giá

Loại: Use case. Nằm dưới: Epic C4. Nối với: US-401.

<!-- MO_TA -->
Người thực hiện là khách, không cần đăng nhập. Use case này thuộc US-401, yêu cầu liên quan là YC-401.

**Mục đích.** Khách biết đang có mã nào dùng được.

**Điều kiện trước.** Cửa hàng có mã giảm giá còn hạn.

**Luồng chính**

1. Khách bấm Mã Giảm Giá trên thanh menu.
2. Trang hiện các mã còn hạn, kèm phần trăm giảm và điều kiện. Mã đã hết hạn không hiện.
3. Khách bấm Sao chép ở mã muốn dùng.
4. Trang báo đã sao chép mã.

Luồng chính được kiểm bằng TC-401.

**Kết quả sau cùng.** Khách có mã để nhập ở trang thanh toán.
<!-- HET -->

### [YC-401] Xem danh sách mã giảm giá

Loại: Yêu cầu. Nằm dưới: Epic C4. Nối với: US-401. Priority: Medium.

<!-- MO_TA -->
Mọi khách xem được trang Mã Giảm Giá. Trang chỉ hiện mã còn hạn, kèm phần trăm giảm, điều kiện và nút Sao chép.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng ca sau.

- [TC-401](https://nhom6dacntt.atlassian.net/browse/N7-171) Khách xem mã giảm giá còn hạn và sao chép mã
<!-- HET -->

### [TC-401] Khách xem mã giảm giá còn hạn và sao chép mã

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-401. Priority: Medium.

<!-- MO_TA -->
Khách chưa đăng nhập xem các mã giảm giá đang có. Trang chỉ được hiện mã còn hạn, và khách sao chép được mã để dùng.

Yêu cầu liên quan là YC-401. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu trong ngày, vì mã TODAY hết hạn vào cuối ngày. Chưa đăng nhập.

#### Dữ liệu

Năm mã còn hạn là VALID10, MIN300, CAP50, TODAY, PCT100. Mã đã hết hạn là EXPIRED.

#### Các bước

1. Bấm Mã Giảm Giá trên thanh menu.
2. Xem danh sách mã.
3. Bấm Sao chép ở mã VALID10.

#### Kết quả mong đợi

Ở bước 1, trang mở được, không bị yêu cầu đăng nhập. Ở bước 2, có đủ 5 mã còn hạn, không có mã EXPIRED. Ở bước 3, trang báo "Đã sao chép mã: VALID10".
<!-- HET -->

## Bộ US-402, Epic C4

US-402 nói người dùng muốn gì. UC-402 kể người dùng làm từng bước ra sao. YC-402 và YC-403 nêu điều hệ thống phải đảm bảo. TC-402, TC-403, TC-404, TC-408, TC-409, TC-410 và TC-411 kiểm lại các điều đó.

### [US-402] Là khách hàng, tôi muốn áp mã giảm giá để trả ít tiền hơn

Loại: Story. Nằm dưới: Epic C4. Nối với: không.

<!-- MO_TA -->
Khách hàng nhập mã ở trang thanh toán để được giảm tiền. Mã không dùng được thì trang nói rõ lý do.

User story này có use case UC-402, yêu cầu YC-402 và YC-403.
<!-- HET -->

### [UC-402] Áp mã giảm giá

Loại: Use case. Nằm dưới: Epic C4. Nối với: US-402.

<!-- MO_TA -->
Người thực hiện là khách hàng. Use case này thuộc US-402, yêu cầu liên quan là YC-402 và YC-403.

**Mục đích.** Khách được giảm tiền theo mã.

**Điều kiện trước.** Khách hàng đã đăng nhập, giỏ có sản phẩm và đang ở trang thanh toán.

**Luồng chính**

1. Khách nhập mã, chữ hoa hay chữ thường đều được.
2. Khách bấm Áp dụng.
3. Trang nhận mã và hiện số tiền giảm.
4. Tổng thanh toán giảm theo.

Luồng chính được kiểm bằng TC-402, TC-410 và TC-804.

**Ngoại lệ 1, số tiền giảm vượt mức tối đa của mã.** Xảy ra ở bước 3. Chỉ giảm đúng mức tối đa. Kiểm bằng TC-408.

**Ngoại lệ 2, mã giảm 100%.** Xảy ra ở bước 3. Tiền hàng được giảm hết nhưng vẫn phải trả phí vận chuyển. Kiểm bằng TC-409.

**Ngoại lệ 3, đơn chưa đủ giá trị tối thiểu.** Xảy ra ở bước 2. Trang báo giá trị tối thiểu cần có, tổng tiền không đổi. Kiểm bằng TC-403.

**Ngoại lệ 4, mã đã hết hạn.** Xảy ra ở bước 2. Trang báo "Voucher đã hết hạn", tổng tiền không đổi. Kiểm bằng TC-404.

**Ngoại lệ 5, mã không tồn tại.** Xảy ra ở bước 2. Trang báo "Voucher không tồn tại", tổng tiền không đổi. Kiểm bằng TC-411.

**Kết quả sau cùng.** Tổng thanh toán đã trừ đúng số tiền giảm. Nếu mã bị từ chối thì tổng tiền không đổi.
<!-- HET -->

### [YC-402] Áp mã giảm giá hợp lệ

Loại: Yêu cầu. Nằm dưới: Epic C4. Nối với: US-402. Priority: High.

<!-- MO_TA -->
Mã không phân biệt chữ hoa, chữ thường. Số tiền giảm tính theo phần trăm trên tiền hàng, không vượt mức giảm tối đa và không trừ vào phí vận chuyển.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-402](https://nhom6dacntt.atlassian.net/browse/N7-176) Áp mã giảm 10%, gõ chữ thường vẫn nhận
- [TC-408](https://nhom6dacntt.atlassian.net/browse/N7-179) Mã có mức giảm tối đa thì không giảm quá mức đó
- [TC-409](https://nhom6dacntt.atlassian.net/browse/N7-180) Mã giảm 100% không trừ vào phí vận chuyển
- [TC-410](https://nhom6dacntt.atlassian.net/browse/N7-181) Áp được mã khi đơn vừa đủ giá trị tối thiểu
- [TC-804](https://nhom6dacntt.atlassian.net/browse/N7-106) Luồng mã giảm giá: admin tạo mã, khách dùng mã, admin xoá mã
<!-- HET -->

### [YC-403] Từ chối mã giảm giá không đủ điều kiện

Loại: Yêu cầu. Nằm dưới: Epic C4. Nối với: US-402. Priority: High.

<!-- MO_TA -->
Mã không tồn tại, hết hạn hoặc đơn chưa đủ giá trị tối thiểu thì không được áp. Trang báo rõ lý do và tổng tiền không đổi.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-403](https://nhom6dacntt.atlassian.net/browse/N7-177) Không áp được mã khi đơn chưa đủ giá trị tối thiểu
- [TC-404](https://nhom6dacntt.atlassian.net/browse/N7-178) Không áp được mã đã hết hạn
- [TC-410](https://nhom6dacntt.atlassian.net/browse/N7-181) Áp được mã khi đơn vừa đủ giá trị tối thiểu
- [TC-411](https://nhom6dacntt.atlassian.net/browse/N7-182) Không áp được mã không tồn tại
<!-- HET -->

### [TC-402] Áp mã giảm 10%, gõ chữ thường vẫn nhận

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-402. Priority: High.

<!-- MO_TA -->
Khách gõ mã giảm giá bằng chữ thường khi thanh toán. Hệ thống vẫn nhận mã và giảm đúng phần trăm.

Yêu cầu liên quan là YC-402. Ca có ưu tiên cao, thiết kế theo bảng quyết định.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

#### Dữ liệu

[QA] Tồn kho & biến thể size L giá 300.000₫, mã valid10 viết thường, giảm 10%.

#### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở giỏ hàng, bấm Thanh toán ngay.
2. Nhập mã, bấm Áp dụng.
3. Đọc số tiền giảm, phí vận chuyển và tổng thanh toán.

#### Kết quả mong đợi

Ở bước 2, trang nhận mã. Ở bước 3, giảm 30.000₫, phí 30.000₫, tổng 300.000₫.
<!-- HET -->

### [TC-403] Không áp được mã khi đơn chưa đủ giá trị tối thiểu

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-403. Priority: High.

<!-- MO_TA -->
Mã MIN300 chỉ dùng cho đơn từ 300.000₫. Đơn 200.000₫ chưa đủ nên phải bị từ chối.

Yêu cầu liên quan là YC-403. Ca có ưu tiên cao, thiết kế theo giá trị biên.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

#### Dữ liệu

Mã MIN300 giảm 10%, đơn tối thiểu 300.000₫. Sản phẩm [QA] Không có giá VIP, giá 200.000₫.

#### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Nhập MIN300, bấm Áp dụng.
3. Đọc thông báo và tổng thanh toán.

#### Kết quả mong đợi

Ở bước 3, trang báo "Đơn hàng cần tối thiểu 300,000₫ để dùng voucher này", tổng vẫn là 230.000₫.
<!-- HET -->

### [TC-404] Không áp được mã đã hết hạn

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-403. Priority: High.

<!-- MO_TA -->
Khách nhập một mã đã hết hạn. Trang phải từ chối, nói rõ lý do và giữ nguyên tổng tiền.

Yêu cầu liên quan là YC-403. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có 1 sản phẩm [QA] Không có giá VIP, giá 200.000₫.

#### Dữ liệu

Mã EXPIRED.

#### Các bước

1. Mở trang thanh toán từ giỏ hàng.
2. Nhập EXPIRED, bấm Áp dụng.

#### Kết quả mong đợi

Ở bước 2, trang báo "Voucher đã hết hạn", tổng vẫn là 230.000₫.
<!-- HET -->

### [TC-408] Mã có mức giảm tối đa thì không giảm quá mức đó

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-402. Priority: High.

<!-- MO_TA -->
Mã CAP50 giảm 20% nhưng tối đa 50.000₫. Với đơn 500.000₫, 20% là 100.000₫ nên chỉ được giảm 50.000₫.

Yêu cầu liên quan là YC-402. Ca có ưu tiên cao, thiết kế theo bảng quyết định.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

#### Dữ liệu

[QA] Biên ship 500.000, mã CAP50 giảm 20%, tối đa 50.000₫.

#### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở giỏ hàng, bấm Thanh toán ngay.
2. Nhập mã, bấm Áp dụng.
3. Đọc số tiền giảm, phí vận chuyển và tổng thanh toán.

#### Kết quả mong đợi

Ở bước 3, giảm đúng 50.000₫, miễn phí vận chuyển, tổng 450.000₫.
<!-- HET -->

### [TC-409] Mã giảm 100% không trừ vào phí vận chuyển

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-402. Priority: High.

<!-- MO_TA -->
Mã PCT100 giảm hết tiền hàng. Khách vẫn phải trả phí vận chuyển.

Yêu cầu liên quan là YC-402. Ca có ưu tiên cao, thiết kế theo bảng quyết định.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

#### Dữ liệu

[QA] Tồn kho & biến thể size L giá 300.000₫, mã PCT100 giảm 100%.

#### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở giỏ hàng, bấm Thanh toán ngay.
2. Nhập mã, bấm Áp dụng.
3. Đọc số tiền giảm, phí vận chuyển và tổng thanh toán.

#### Kết quả mong đợi

Ở bước 3, giảm 300.000₫, phí vẫn là 30.000₫, tổng 30.000₫.
<!-- HET -->

### [TC-410] Áp được mã khi đơn vừa đủ giá trị tối thiểu

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-402, YC-403. Priority: High.

<!-- MO_TA -->
Mã MIN300 chỉ dùng cho đơn từ 300.000₫. Đơn đúng 300.000₫ là vừa đủ nên phải áp được.

Yêu cầu liên quan là YC-402 và YC-403. Ca có ưu tiên cao, thiết kế theo giá trị biên.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

#### Dữ liệu

Mã MIN300 giảm 10%, đơn tối thiểu 300.000₫. Sản phẩm [QA] Tồn kho & biến thể size L, giá 300.000₫.

#### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Nhập MIN300, bấm Áp dụng.
3. Đọc thông báo và tổng thanh toán.

#### Kết quả mong đợi

Ở bước 3, áp được mã, giảm 30.000₫, tổng 300.000₫.
<!-- HET -->

### [TC-411] Không áp được mã không tồn tại

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-403. Priority: High.

<!-- MO_TA -->
Khách nhập một mã không có thật. Trang phải từ chối, nói rõ lý do và giữ nguyên tổng tiền.

Yêu cầu liên quan là YC-403. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có 1 sản phẩm [QA] Không có giá VIP, giá 200.000₫.

#### Dữ liệu

Mã KHONGTONTAI.

#### Các bước

1. Mở trang thanh toán từ giỏ hàng.
2. Nhập KHONGTONTAI, bấm Áp dụng.

#### Kết quả mong đợi

Ở bước 2, trang báo "Voucher không tồn tại", tổng vẫn là 230.000₫.
<!-- HET -->

## Bộ US-403, Epic C4

US-403 nói người dùng muốn gì. UC-403 và UC-404 kể người dùng làm từng bước ra sao. YC-404, YC-405 và YC-406 nêu điều hệ thống phải đảm bảo. TC-405, TC-406, TC-407, TC-412, TC-413, TC-414 và TC-415 kiểm lại các điều đó. BUG-12 là lỗi gặp khi chạy TC-405, TC-406, TC-412 và TC-413.

### [US-403] Là admin, tôi muốn tạo và xoá mã giảm giá để chạy khuyến mại

Loại: Story. Nằm dưới: Epic C4. Nối với: không.

<!-- MO_TA -->
Admin tạo mã giảm giá mới và xoá mã không còn dùng. Các vai khác không làm được việc này.

User story này có use case UC-403 và UC-404, yêu cầu YC-404, YC-405 và YC-406.
<!-- HET -->

### [UC-403] Tạo mã giảm giá

Loại: Use case. Nằm dưới: Epic C4. Nối với: US-403.

<!-- MO_TA -->
Người thực hiện là admin. Use case này thuộc US-403, yêu cầu liên quan là YC-404, YC-405 và YC-406.

**Mục đích.** Có mã mới cho khách dùng.

**Điều kiện trước.** Admin đã đăng nhập trang quản trị.

**Luồng chính**

1. Admin mở Mã giảm giá, bấm Thêm mã mới.
2. Admin nhập mã, phần trăm giảm và điều kiện, bấm Tạo Voucher.
3. Trang báo "Tạo mã giảm giá thành công!".
4. Khách thấy mã mới ở trang Mã Giảm Giá.

Luồng chính được kiểm bằng TC-804.

**Ngoại lệ 1, phần trăm giảm nhỏ hơn 1 hoặc lớn hơn 100.** Xảy ra ở bước 2. Trang báo phần trăm giảm phải từ 1 đến 100, mã không được tạo. Kiểm bằng TC-405, TC-412 và TC-413.

**Ngoại lệ 2, mã đã có.** Xảy ra ở bước 2. Trang báo mã đã tồn tại, không có mã thứ hai. Kiểm bằng TC-406.

**Ngoại lệ 3, thủ kho, CSKH hoặc shipper gõ đường dẫn trang mã giảm giá.** Xảy ra ở bước 1. Không thấy mã nào và không thêm được mã. Kiểm bằng TC-407, TC-414 và TC-415.

**Kết quả sau cùng.** Mã mới có trong danh sách của admin và khách dùng được.
<!-- HET -->

### [UC-404] Xoá mã giảm giá

Loại: Use case. Nằm dưới: Epic C4. Nối với: US-403.

<!-- MO_TA -->
Người thực hiện là admin. Use case này thuộc US-403, yêu cầu liên quan là YC-404.

**Mục đích.** Mã không còn dùng thì khách không áp được nữa.

**Điều kiện trước.** Admin đã đăng nhập trang quản trị. Mã cần xoá đang có trong danh sách.

**Luồng chính**

1. Admin mở Mã giảm giá. Danh sách có cả mã đã hết hạn.
2. Admin xoá mã và xác nhận.
3. Mã biến mất khỏi danh sách.

Luồng chính được kiểm bằng TC-804.

**Kết quả sau cùng.** Khách không còn thấy mã. Áp mã đó thì trang báo "Voucher không tồn tại".
<!-- HET -->

### [YC-404] Admin tạo và xoá mã giảm giá

Loại: Yêu cầu. Nằm dưới: Epic C4. Nối với: US-403. Priority: High.

<!-- MO_TA -->
Admin thấy tất cả mã, kể cả mã hết hạn. Mã mới tạo hiện cho khách, mã đã xoá thì khách không còn dùng được.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng ca sau.

- [TC-804](https://nhom6dacntt.atlassian.net/browse/N7-106) Luồng mã giảm giá: admin tạo mã, khách dùng mã, admin xoá mã
<!-- HET -->

### [YC-405] Kiểm tra dữ liệu khi tạo mã giảm giá

Loại: Yêu cầu. Nằm dưới: Epic C4. Nối với: US-403. Priority: High.

<!-- MO_TA -->
Phần trăm giảm phải từ 1 đến 100 và mã không được trùng. Nhập sai thì mã không được tạo và trang báo rõ sai ở đâu.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-405](https://nhom6dacntt.atlassian.net/browse/N7-189) Không tạo được mã giảm giá 0%
- [TC-406](https://nhom6dacntt.atlassian.net/browse/N7-190) Không tạo được mã giảm giá trùng
- [TC-412](https://nhom6dacntt.atlassian.net/browse/N7-192) Không tạo được mã giảm giá 101%
- [TC-413](https://nhom6dacntt.atlassian.net/browse/N7-193) Không tạo được mã giảm giá 150%
<!-- HET -->

### [YC-406] Chỉ admin quản lý mã giảm giá

Loại: Yêu cầu. Nằm dưới: Epic C4. Nối với: US-403. Priority: High.

<!-- MO_TA -->
Các vai khác không thấy menu Mã giảm giá. Mở bằng đường dẫn thì không thấy mã nào và không thêm được mã.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-407](https://nhom6dacntt.atlassian.net/browse/N7-191) Thủ kho không quản lý được mã giảm giá
- [TC-414](https://nhom6dacntt.atlassian.net/browse/N7-194) CSKH không quản lý được mã giảm giá
- [TC-415](https://nhom6dacntt.atlassian.net/browse/N7-195) Shipper không quản lý được mã giảm giá
<!-- HET -->

### [TC-405] Không tạo được mã giảm giá 0%

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-405. Priority: High.

<!-- MO_TA -->
Admin nhập nhầm phần trăm giảm thành 0. Hệ thống phải từ chối và nói rõ phần trăm phải từ 1 đến 100.

Yêu cầu liên quan là YC-405. Ca có ưu tiên cao, thiết kế theo giá trị biên.

#### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

#### Dữ liệu

Mã TEST_V0, giảm 0%, hạn dùng 31/12/2027.

#### Các bước

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập dữ liệu, bấm Tạo Voucher, đọc thông báo.
3. Tải lại trang, tìm TEST_V0.

#### Kết quả mong đợi

Ở bước 2, bị từ chối, thông báo cho biết phần trăm giảm phải từ 1 đến 100. Ở bước 3, không có mã TEST_V0.
<!-- HET -->

### [TC-406] Không tạo được mã giảm giá trùng

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-405. Priority: High.

<!-- MO_TA -->
Admin tạo một mã giảm giá đã có. Hệ thống phải báo mã bị trùng và không tạo thêm.

Yêu cầu liên quan là YC-405. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com. Mã VALID10 đã có.

#### Dữ liệu

Mã VALID10, giảm 10%, hạn dùng 31/12/2027.

#### Các bước

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập dữ liệu, bấm Tạo Voucher, đọc thông báo.
3. Tải lại trang, đếm số mã VALID10.

#### Kết quả mong đợi

Ở bước 2, bị từ chối, thông báo cho biết mã đã tồn tại. Ở bước 3, chỉ có một mã VALID10.
<!-- HET -->

### [TC-407] Thủ kho không quản lý được mã giảm giá

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-406. Priority: High.

<!-- MO_TA -->
Chỉ admin phụ trách mã giảm giá. Thủ kho không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được mã.

Yêu cầu liên quan là YC-406. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

thukho@gmail.com, mật khẩu 123456. Mã thử là TEST_THUKHO, giảm 10%, hạn 31/12/2027.

#### Các bước

1. Đăng nhập trang quản trị bằng thukho@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/vouchers, xem danh sách.
3. Bấm Thêm mã mới, nhập TEST_THUKHO theo dữ liệu, bấm Tạo Voucher.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Mã giảm giá.

#### Kết quả mong đợi

Ở bước 1, không có mục Mã giảm giá. Ở bước 2, không thấy mã nào. Ở bước 3, không thêm được mã. Ở bước 4, không có TEST_THUKHO.
<!-- HET -->

### [TC-412] Không tạo được mã giảm giá 101%

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-405. Priority: High.

<!-- MO_TA -->
Admin nhập nhầm phần trăm giảm thành 101. Hệ thống phải từ chối và nói rõ phần trăm phải từ 1 đến 100.

Yêu cầu liên quan là YC-405. Ca có ưu tiên cao, thiết kế theo giá trị biên.

#### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

#### Dữ liệu

Mã TEST_V101, giảm 101%, hạn dùng 31/12/2027.

#### Các bước

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập dữ liệu, bấm Tạo Voucher, đọc thông báo.
3. Tải lại trang, tìm TEST_V101.

#### Kết quả mong đợi

Ở bước 2, bị từ chối, thông báo cho biết phần trăm giảm phải từ 1 đến 100. Ở bước 3, không có mã TEST_V101.
<!-- HET -->

### [TC-413] Không tạo được mã giảm giá 150%

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-405. Priority: High.

<!-- MO_TA -->
Admin nhập nhầm phần trăm giảm thành 150. Hệ thống phải từ chối và nói rõ phần trăm phải từ 1 đến 100.

Yêu cầu liên quan là YC-405. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

#### Dữ liệu

Mã TEST_V150, giảm 150%, hạn dùng 31/12/2027.

#### Các bước

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập dữ liệu, bấm Tạo Voucher, đọc thông báo.
3. Tải lại trang, tìm TEST_V150.

#### Kết quả mong đợi

Ở bước 2, bị từ chối, thông báo cho biết phần trăm giảm phải từ 1 đến 100. Ở bước 3, không có mã TEST_V150.
<!-- HET -->

### [TC-414] CSKH không quản lý được mã giảm giá

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-406. Priority: High.

<!-- MO_TA -->
Chỉ admin phụ trách mã giảm giá. CSKH không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được mã.

Yêu cầu liên quan là YC-406. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

cskh@gmail.com, mật khẩu 123456. Mã thử là TEST_CSKH, giảm 10%, hạn 31/12/2027.

#### Các bước

1. Đăng nhập trang quản trị bằng cskh@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/vouchers, xem danh sách.
3. Bấm Thêm mã mới, nhập TEST_CSKH theo dữ liệu, bấm Tạo Voucher.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Mã giảm giá.

#### Kết quả mong đợi

Ở bước 1, không có mục Mã giảm giá. Ở bước 2, không thấy mã nào. Ở bước 3, không thêm được mã. Ở bước 4, không có TEST_CSKH.
<!-- HET -->

### [TC-415] Shipper không quản lý được mã giảm giá

Loại: Ca kiểm thử. Nằm dưới: Epic C4. Nối với: YC-406. Priority: High.

<!-- MO_TA -->
Chỉ admin phụ trách mã giảm giá. Shipper không được thấy mục này trên menu, và gõ thẳng đường dẫn cũng không xem hay thêm được mã.

Yêu cầu liên quan là YC-406. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Trang quản trị chưa đăng nhập.

#### Dữ liệu

shipper@gmail.com, mật khẩu 123456. Mã thử là TEST_SHIPPER, giảm 10%, hạn 31/12/2027.

#### Các bước

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/vouchers, xem danh sách.
3. Bấm Thêm mã mới, nhập TEST_SHIPPER theo dữ liệu, bấm Tạo Voucher.
4. Đăng xuất, đăng nhập bằng dang@gmail.com, mở Mã giảm giá.

#### Kết quả mong đợi

Ở bước 1, không có mục Mã giảm giá. Ở bước 2, không thấy mã nào. Ở bước 3, không thêm được mã. Ở bước 4, không có TEST_SHIPPER.
<!-- HET -->

### [BUG-12] Tạo mã giảm giá sai phần trăm hoặc trùng mã chỉ báo lỗi chung chung

Loại: Bug. Nằm dưới: Epic C4. Nối với: TC-405, TC-406, TC-412, TC-413, YC-405. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-12.

<!-- MO_TA -->
Admin tạo mã giảm giá với phần trăm không hợp lệ hoặc trùng mã đã có. Trang chỉ báo lỗi chung bằng tiếng Anh, admin không biết sai ở đâu.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-405, TC-406, TC-412 và TC-413, thuộc yêu cầu YC-405.

#### Chuẩn bị

Đã đăng nhập trang quản trị bằng dang@gmail.com.

#### Các bước

1. Mở Mã giảm giá, bấm Thêm mã mới.
2. Nhập mã TEST_V0 giảm 0%, bấm Tạo Voucher.
3. Nhập mã TEST_V150 giảm 150%, bấm Tạo Voucher.
4. Nhập mã VALID10 (đã có) giảm 10%, bấm Tạo Voucher.

#### Kết quả thực tế

Cả ba lần trang chỉ hiện cùng một câu báo lỗi chung bằng tiếng Anh.

#### Kết quả mong đợi

Lần 1 và 2 báo phần trăm giảm phải từ 1 đến 100. Lần 3 báo mã đã tồn tại.
<!-- HET -->

# PHẦN CỦA Trương Nguyễn Chí Nguyên

## Bộ US-301, Epic C3

US-301 nói người dùng muốn gì. UC-301 kể người dùng làm từng bước ra sao. YC-301, YC-302 và YC-303 nêu điều hệ thống phải đảm bảo. TC-301, TC-302, TC-303, TC-304, TC-313, TC-314 và TC-317 kiểm lại các điều đó. BUG-13 là lỗi gặp khi chạy TC-303.

### [US-301] Là khách hàng, tôi muốn quản lý giỏ hàng để chuẩn bị đơn

Loại: Story. Nằm dưới: Epic C3. Nối với: không.

<!-- MO_TA -->
Khách hàng gom các món muốn mua vào giỏ, đổi số lượng hoặc bỏ bớt trước khi thanh toán.

User story này có use case UC-301, yêu cầu YC-301, YC-302 và YC-303.
<!-- HET -->

### [UC-301] Quản lý giỏ hàng

Loại: Use case. Nằm dưới: Epic C3. Nối với: US-301.

<!-- MO_TA -->
Người thực hiện là khách hàng. Use case này thuộc US-301, yêu cầu liên quan là YC-301, YC-302 và YC-303.

**Mục đích.** Khách có giỏ hàng đúng với những gì muốn mua.

**Điều kiện trước.** Khách hàng đã đăng nhập.

**Luồng chính**

1. Khách thêm sản phẩm theo size vào giỏ. Mỗi size là một dòng riêng.
2. Khách mở giỏ hàng.
3. Khách bấm dấu cộng hoặc dấu trừ để đổi số lượng.
4. Khách bấm biểu tượng thùng rác để bỏ một dòng.
5. Tạm tính đổi theo ngay sau mỗi lần sửa.

Luồng chính được kiểm bằng TC-301, TC-313 và TC-314.

**Ngoại lệ 1, tải lại trang.** Xảy ra sau bước 2. Giỏ hàng vẫn còn đúng sản phẩm và số lượng. Kiểm bằng TC-302.

**Ngoại lệ 2, người khác đăng nhập trên cùng trình duyệt.** Xảy ra sau bước 2. Người đó không thấy hàng trong giỏ của người trước. Kiểm bằng TC-303.

**Ngoại lệ 3, chưa đăng nhập mà bấm mua.** Xảy ra ở bước 1. Trang báo cần đăng nhập và chuyển tới trang đăng nhập. Kiểm bằng TC-304.

**Kết quả sau cùng.** Giỏ hàng có đúng sản phẩm, số lượng và tạm tính.
<!-- HET -->

### [YC-301] Quản lý giỏ hàng

Loại: Yêu cầu. Nằm dưới: Epic C3. Nối với: US-301. Priority: High.

<!-- MO_TA -->
Khách hàng thêm sản phẩm theo size vào giỏ, tăng giảm số lượng, xoá sản phẩm. Tạm tính cập nhật ngay.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-301](https://nhom6dacntt.atlassian.net/browse/N7-83) Thêm hai size của cùng một sản phẩm vào giỏ
- [TC-313](https://nhom6dacntt.atlassian.net/browse/N7-87) Tăng giảm số lượng trong giỏ thì tạm tính thay đổi theo
- [TC-314](https://nhom6dacntt.atlassian.net/browse/N7-88) Xoá sản phẩm khỏi giỏ hàng
<!-- HET -->

### [YC-302] Giỏ hàng giữ nguyên khi tải lại và tách riêng từng tài khoản

Loại: Yêu cầu. Nằm dưới: Epic C3. Nối với: US-301. Priority: Medium.

<!-- MO_TA -->
Tải lại trang thì giỏ vẫn còn. Đăng nhập tài khoản khác thì không thấy hàng trong giỏ của người trước.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng các ca sau.

- [TC-302](https://nhom6dacntt.atlassian.net/browse/N7-84) Tải lại trang thì giỏ hàng vẫn còn
- [TC-303](https://nhom6dacntt.atlassian.net/browse/N7-85) Tài khoản khác đăng nhập không thấy giỏ hàng của người trước
<!-- HET -->

### [YC-303] Phải đăng nhập mới được mua hàng

Loại: Yêu cầu. Nằm dưới: Epic C3. Nối với: US-301. Priority: High.

<!-- MO_TA -->
Khách chưa đăng nhập bấm mua hoặc mở trang thanh toán thì được yêu cầu đăng nhập và chuyển tới trang đăng nhập.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-304](https://nhom6dacntt.atlassian.net/browse/N7-86) Khách chưa đăng nhập bấm mua hàng thì được yêu cầu đăng nhập
- [TC-317](https://nhom6dacntt.atlassian.net/browse/N7-89) Khách chưa đăng nhập không mở được trang thanh toán
<!-- HET -->

### [TC-301] Thêm hai size của cùng một sản phẩm vào giỏ

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-301. Priority: High.

<!-- MO_TA -->
Khách thêm hai size của cùng một sản phẩm. Mỗi size phải nằm ở một dòng riêng với giá riêng, tạm tính là tổng của hai dòng.

Yêu cầu liên quan là YC-301. Ca có ưu tiên cao, thiết kế theo luồng chính.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

#### Dữ liệu

[QA] Tồn kho & biến thể, size L giá 300.000₫ và size XL giá 350.000₫.

#### Các bước

1. Mở sản phẩm, thêm size L vào giỏ, rồi thêm size XL vào giỏ.
2. Mở giỏ hàng.

#### Kết quả mong đợi

Ở bước 1, mỗi lần thêm, trang báo đã thêm vào giỏ hàng. Ở bước 2, có hai dòng riêng, tạm tính 650.000₫.
<!-- HET -->

### [TC-302] Tải lại trang thì giỏ hàng vẫn còn

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-302. Priority: Medium.

<!-- MO_TA -->
Khách tải lại trang khi đang có hàng trong giỏ. Giỏ hàng phải còn nguyên sản phẩm và số lượng.

Yêu cầu liên quan là YC-302. Ca có ưu tiên trung bình, thiết kế theo luồng chính.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có [QA] Tồn kho & biến thể size L, số lượng 3.

#### Dữ liệu

Tạm tính 900.000₫.

#### Các bước

1. Mở giỏ hàng, xem số lượng và tạm tính.
2. Nhấn F5.

#### Kết quả mong đợi

Ở bước 2, vẫn còn sản phẩm với số lượng 3, tạm tính 900.000₫.
<!-- HET -->

### [TC-303] Tài khoản khác đăng nhập không thấy giỏ hàng của người trước

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-302. Priority: Medium.

<!-- MO_TA -->
Hai người dùng chung một máy. Người đăng nhập sau không được thấy hàng trong giỏ của người trước.

Yêu cầu liên quan là YC-302. Ca có ưu tiên trung bình, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có 1 sản phẩm [QA] Tồn kho & biến thể size L.

#### Dữ liệu

Tài khoản thứ hai noaddress@gmail.com với mật khẩu 123456.

#### Các bước

1. Bấm Logout.
2. Trên cùng trình duyệt, đăng nhập bằng noaddress@gmail.com.
3. Mở giỏ hàng.

#### Kết quả mong đợi

Ở bước 3, giỏ hàng trống, không có sản phẩm của customer@gmail.com.
<!-- HET -->

### [TC-304] Khách chưa đăng nhập bấm mua hàng thì được yêu cầu đăng nhập

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-303. Priority: High.

<!-- MO_TA -->
Khách chưa đăng nhập xem sản phẩm rồi bấm mua. Hệ thống phải yêu cầu đăng nhập trước.

Yêu cầu liên quan là YC-303. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Chưa đăng nhập.

#### Dữ liệu

Sản phẩm [QA] Tồn kho & biến thể.

#### Các bước

1. Mở sản phẩm, bấm Đăng nhập để mua hàng.
2. Đóng thông báo, xem trang hiện ra.

#### Kết quả mong đợi

Ở bước 1, trang báo cần đăng nhập để mua hàng. Ở bước 2, chuyển tới trang đăng nhập.
<!-- HET -->

### [TC-313] Tăng giảm số lượng trong giỏ thì tạm tính thay đổi theo

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-301. Priority: High.

<!-- MO_TA -->
Khách tăng rồi giảm số lượng của một sản phẩm trong giỏ. Tạm tính phải cập nhật ngay, sản phẩm còn lại không bị ảnh hưởng.

Yêu cầu liên quan là YC-301. Ca có ưu tiên cao, thiết kế theo luồng chính.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có [QA] Tồn kho & biến thể size L và size XL, mỗi size số lượng 1.

#### Dữ liệu

Size L giá 300.000₫, size XL giá 350.000₫, tạm tính ban đầu 650.000₫.

#### Các bước

1. Mở giỏ hàng, bấm dấu cộng ở dòng giá 300.000₫.
2. Bấm dấu trừ ở dòng đó.

#### Kết quả mong đợi

Ở bước 1, số lượng dòng này là 2, tạm tính 950.000₫. Ở bước 2, số lượng trở lại 1, tạm tính 650.000₫. Dòng size XL luôn giữ số lượng 1.
<!-- HET -->

### [TC-314] Xoá sản phẩm khỏi giỏ hàng

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-301. Priority: High.

<!-- MO_TA -->
Khách xoá lần lượt từng sản phẩm trong giỏ. Chỉ dòng được xoá mất đi, xoá hết thì giỏ trống.

Yêu cầu liên quan là YC-301. Ca có ưu tiên cao, thiết kế theo luồng chính.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có [QA] Tồn kho & biến thể size L và size XL, mỗi size số lượng 1.

#### Dữ liệu

Size L giá 300.000₫, size XL giá 350.000₫, tạm tính ban đầu 650.000₫.

#### Các bước

1. Mở giỏ hàng, bấm biểu tượng thùng rác ở dòng size XL.
2. Bấm biểu tượng thùng rác ở dòng size L.

#### Kết quả mong đợi

Ở bước 1, chỉ còn dòng size L, tạm tính 300.000₫. Ở bước 2, trang cho biết giỏ hàng đang trống.
<!-- HET -->

### [TC-317] Khách chưa đăng nhập không mở được trang thanh toán

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-303. Priority: High.

<!-- MO_TA -->
Khách chưa đăng nhập gõ thẳng đường dẫn trang thanh toán. Hệ thống phải yêu cầu đăng nhập trước.

Yêu cầu liên quan là YC-303. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Chưa đăng nhập.

#### Dữ liệu

Đường dẫn trang thanh toán là http://localhost:5174/checkout.

#### Các bước

1. Gõ đường dẫn trên vào thanh địa chỉ.

#### Kết quả mong đợi

Chuyển tới trang đăng nhập, không thấy trang thanh toán.
<!-- HET -->

### [BUG-13] Tài khoản đăng nhập sau thấy giỏ hàng của người trước

Loại: Bug. Nằm dưới: Epic C3. Nối với: TC-303, YC-302. Mức độ: Cao. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-13.

<!-- MO_TA -->
Hai người dùng chung một máy, người đăng nhập sau vẫn thấy hàng trong giỏ của người trước. Người sau có thể đặt nhầm hàng không phải của mình.

Mức độ cao. Bug được tìm thấy khi chạy TC-303, thuộc yêu cầu YC-302.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ có 1 sản phẩm.

#### Các bước

1. Bấm Logout.
2. Trên cùng trình duyệt, đăng nhập bằng noaddress@gmail.com.
3. Mở giỏ hàng.

#### Kết quả thực tế

Giỏ hàng vẫn có sản phẩm của customer@gmail.com.

#### Kết quả mong đợi

Giỏ hàng trống.
<!-- HET -->

## Bộ US-302, Epic C3

US-302 nói người dùng muốn gì. UC-302 kể người dùng làm từng bước ra sao. YC-304 và YC-305 nêu điều hệ thống phải đảm bảo. TC-305, TC-306, TC-307 và TC-308 kiểm lại các điều đó. BUG-14 là lỗi gặp khi chạy TC-307 và TC-308.

### [US-302] Là khách hàng, tôi muốn chọn hoặc thêm địa chỉ để nhận hàng đúng nơi

Loại: Story. Nằm dưới: Epic C3. Nối với: không.

<!-- MO_TA -->
Khách hàng chọn địa chỉ đã có hoặc thêm địa chỉ mới ngay ở trang thanh toán.

User story này có use case UC-302, yêu cầu YC-304 và YC-305.
<!-- HET -->

### [UC-302] Chọn hoặc thêm địa chỉ giao hàng

Loại: Use case. Nằm dưới: Epic C3. Nối với: US-302.

<!-- MO_TA -->
Người thực hiện là khách hàng. Use case này thuộc US-302, yêu cầu liên quan là YC-304 và YC-305.

**Mục đích.** Đơn hàng được giao tới đúng nơi.

**Điều kiện trước.** Khách hàng đã đăng nhập và giỏ có ít nhất một sản phẩm.

**Luồng chính**

1. Khách mở trang thanh toán từ giỏ hàng.
2. Trang chọn sẵn địa chỉ mặc định nếu đã có.
3. Khách bấm vào địa chỉ khác, hoặc bấm Thêm địa chỉ mới, nhập thông tin rồi bấm Lưu địa chỉ.
4. Địa chỉ vừa chọn hoặc vừa thêm được đánh dấu chọn.

Luồng chính được kiểm bằng TC-305 và TC-306.

**Ngoại lệ 1, nhập toàn khoảng trắng.** Xảy ra ở bước 3. Trang báo thông tin chưa hợp lệ, không có địa chỉ mới. Kiểm bằng TC-307.

**Ngoại lệ 2, số điện thoại có chữ.** Xảy ra ở bước 3. Trang báo số điện thoại không hợp lệ, không có địa chỉ mới. Kiểm bằng TC-308.

**Kết quả sau cùng.** Trang thanh toán có địa chỉ giao hàng. Địa chỉ mới vẫn còn khi mở lại trang.
<!-- HET -->

### [YC-304] Chọn và thêm địa chỉ giao hàng

Loại: Yêu cầu. Nằm dưới: Epic C3. Nối với: US-302. Priority: High.

<!-- MO_TA -->
Trang thanh toán chọn sẵn địa chỉ mặc định và cho chọn địa chỉ khác. Khách thêm được địa chỉ mới, địa chỉ đó được chọn ngay và còn khi mở lại trang.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-305](https://nhom6dacntt.atlassian.net/browse/N7-94) Trang thanh toán chọn sẵn địa chỉ mặc định và đổi được địa chỉ
- [TC-306](https://nhom6dacntt.atlassian.net/browse/N7-95) Thêm địa chỉ giao hàng đầu tiên
<!-- HET -->

### [YC-305] Kiểm tra địa chỉ nhập vào

Loại: Yêu cầu. Nằm dưới: Epic C3. Nối với: US-302. Priority: High.

<!-- MO_TA -->
Họ tên, số điện thoại và địa chỉ là bắt buộc. Hệ thống không nhận nội dung toàn khoảng trắng hoặc số điện thoại có chữ.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-307](https://nhom6dacntt.atlassian.net/browse/N7-96) Không lưu được địa chỉ toàn khoảng trắng
- [TC-308](https://nhom6dacntt.atlassian.net/browse/N7-97) Không lưu được địa chỉ có số điện thoại là chữ
<!-- HET -->

### [TC-305] Trang thanh toán chọn sẵn địa chỉ mặc định và đổi được địa chỉ

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-304. Priority: High.

<!-- MO_TA -->
Khách có hai địa chỉ. Trang thanh toán phải chọn sẵn địa chỉ mặc định và cho khách đổi sang địa chỉ kia.

Yêu cầu liên quan là YC-304. Ca có ưu tiên cao, thiết kế theo luồng chính.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ có 1 sản phẩm.

#### Dữ liệu

Địa chỉ mặc định 12 Nguyễn Trãi, Thanh Xuân, Hà Nội. Địa chỉ thứ hai 96A Trần Phú, Hà Đông, Hà Nội.

#### Các bước

1. Mở giỏ hàng, bấm Thanh toán ngay.
2. Bấm vào thẻ địa chỉ 96A Trần Phú.

#### Kết quả mong đợi

Ở bước 1, địa chỉ 12 Nguyễn Trãi có nhãn Mặc định và được chọn sẵn. Ở bước 2, dấu chọn chuyển sang 96A Trần Phú.
<!-- HET -->

### [TC-306] Thêm địa chỉ giao hàng đầu tiên

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-304. Priority: High.

<!-- MO_TA -->
Khách chưa có địa chỉ nào thêm địa chỉ đầu tiên ngay khi thanh toán. Địa chỉ đó phải được chọn làm mặc định và vẫn còn ở lần sau.

Yêu cầu liên quan là YC-304. Ca có ưu tiên cao, thiết kế theo luồng chính.

#### Chuẩn bị

Đã đăng nhập bằng noaddress@gmail.com (chưa có địa chỉ), giỏ có 1 sản phẩm.

#### Dữ liệu

Họ tên Nguyễn Văn A, số điện thoại 0912345678, địa chỉ 100 Cầu Giấy, Hà Nội.

#### Các bước

1. Mở giỏ hàng, bấm Thanh toán ngay.
2. Bấm Thêm địa chỉ mới, nhập dữ liệu, bấm Lưu địa chỉ.
3. Quay lại giỏ hàng, bấm Thanh toán ngay lần nữa.

#### Kết quả mong đợi

Ở bước 2, trang báo thêm địa chỉ thành công, địa chỉ mới được chọn và có nhãn Mặc định. Ở bước 3, địa chỉ vừa thêm vẫn còn.
<!-- HET -->

### [TC-307] Không lưu được địa chỉ toàn khoảng trắng

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-305. Priority: High.

<!-- MO_TA -->
Khách chỉ gõ dấu cách vào các ô địa chỉ. Hệ thống phải coi như chưa nhập và không lưu.

Yêu cầu liên quan là YC-305. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập bằng noaddress@gmail.com. Giỏ có 1 sản phẩm, đang ở trang thanh toán.

#### Dữ liệu

Ba dấu cách ở cả ba ô họ tên, số điện thoại, địa chỉ.

#### Các bước

1. Bấm Thêm địa chỉ mới, nhập dữ liệu.
2. Bấm Lưu địa chỉ.

#### Kết quả mong đợi

Ở bước 2, trang báo thông tin chưa hợp lệ, không có địa chỉ mới trong danh sách.
<!-- HET -->

### [TC-308] Không lưu được địa chỉ có số điện thoại là chữ

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-305. Priority: High.

<!-- MO_TA -->
Khách nhập số điện thoại nhận hàng bằng chữ. Hệ thống không được lưu vì shipper sẽ không gọi được.

Yêu cầu liên quan là YC-305. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập bằng noaddress@gmail.com. Giỏ có 1 sản phẩm, đang ở trang thanh toán.

#### Dữ liệu

Họ tên Nguyễn Văn B, số điện thoại abc, địa chỉ 200 Cầu Giấy, Hà Nội.

#### Các bước

1. Bấm Thêm địa chỉ mới, nhập dữ liệu.
2. Bấm Lưu địa chỉ.

#### Kết quả mong đợi

Ở bước 2, trang báo số điện thoại không hợp lệ, không có địa chỉ mới trong danh sách.
<!-- HET -->

### [BUG-14] Lưu được địa chỉ toàn khoảng trắng và số điện thoại là chữ

Loại: Bug. Nằm dưới: Epic C3. Nối với: TC-307, TC-308, YC-305. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-14.

<!-- MO_TA -->
Khi thêm địa chỉ nhận hàng, khách chỉ gõ dấu cách hoặc nhập số điện thoại bằng chữ mà hệ thống vẫn lưu. Đơn dùng địa chỉ này sẽ không giao được.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-307 và TC-308, thuộc yêu cầu YC-305.

#### Chuẩn bị

Đã đăng nhập bằng noaddress@gmail.com. Giỏ có 1 sản phẩm, đang ở trang thanh toán.

#### Các bước

1. Bấm Thêm địa chỉ mới, nhập ba dấu cách ở cả ba ô, bấm Lưu địa chỉ.
2. Bấm Thêm địa chỉ mới, nhập họ tên Nguyễn Văn B, số điện thoại abc, địa chỉ 200 Cầu Giấy, Hà Nội, bấm Lưu địa chỉ.

#### Kết quả thực tế

Cả hai lần trang báo "Thêm địa chỉ giao hàng thành công!" và địa chỉ có trong danh sách.

#### Kết quả mong đợi

Cả hai lần đều bị từ chối, trang chỉ rõ ô nhập sai.
<!-- HET -->

## Bộ US-303, Epic C3

US-303 nói người dùng muốn gì. UC-303 kể người dùng làm từng bước ra sao. YC-306 và YC-307 nêu điều hệ thống phải đảm bảo. TC-309, TC-316, TC-318, TC-319 và TC-804 kiểm lại các điều đó. BUG-51 là lỗi gặp khi chạy TC-316.

### [US-303] Là khách hàng, tôi muốn thấy đúng phí vận chuyển và tổng tiền trước khi đặt

Loại: Story. Nằm dưới: Epic C3. Nối với: không.

<!-- MO_TA -->
Khách hàng biết trước phí vận chuyển và tổng tiền. Số tiền của đơn đã đặt phải bằng số đã thấy.

User story này có use case UC-303, yêu cầu YC-306 và YC-307.
<!-- HET -->

### [UC-303] Xem phí vận chuyển và tổng tiền

Loại: Use case. Nằm dưới: Epic C3. Nối với: US-303.

<!-- MO_TA -->
Người thực hiện là khách hàng. Use case này thuộc US-303, yêu cầu liên quan là YC-306 và YC-307.

**Mục đích.** Khách biết chính xác số tiền phải trả trước khi đặt.

**Điều kiện trước.** Khách hàng đã đăng nhập và giỏ có ít nhất một sản phẩm.

**Luồng chính**

1. Khách mở giỏ hàng, xem tạm tính, phí vận chuyển và tổng cộng.
2. Khách bấm Thanh toán ngay.
3. Trang thanh toán hiện tạm tính, các khoản giảm, phí vận chuyển và tổng thanh toán. Đơn dưới 500.000₫ có phí 30.000₫.
4. Khách đặt hàng và xem đơn mới ở trang Đơn hàng.

Luồng chính được kiểm bằng TC-309 và TC-316.

**Ngoại lệ 1, tạm tính sau ưu đãi từ 500.000₫ trở lên.** Xảy ra ở bước 3. Miễn phí vận chuyển. Kiểm bằng TC-318 và TC-319.

**Ngoại lệ 2, đơn có áp mã giảm giá.** Xảy ra ở bước 3. Tổng tiền đã trừ mã, và đơn mới có cùng tổng tiền đó. Kiểm bằng TC-804.

**Kết quả sau cùng.** Giỏ hàng, trang thanh toán và đơn đã đặt có cùng tổng tiền.
<!-- HET -->

### [YC-306] Phí vận chuyển theo ngưỡng 500.000₫

Loại: Yêu cầu. Nằm dưới: Epic C3. Nối với: US-303. Priority: High.

<!-- MO_TA -->
Tạm tính sau ưu đãi VIP từ 500.000₫ trở lên thì miễn phí vận chuyển. Dưới 500.000₫ thì phí là 30.000₫.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-309](https://nhom6dacntt.atlassian.net/browse/N7-102) Đơn ngay dưới 500.000₫ thì tính phí vận chuyển 30.000₫
- [TC-316](https://nhom6dacntt.atlassian.net/browse/N7-103) Phí vận chuyển ở giỏ hàng khớp với trang thanh toán
- [TC-318](https://nhom6dacntt.atlassian.net/browse/N7-104) Đơn đúng 500.000₫ thì được miễn phí vận chuyển
- [TC-319](https://nhom6dacntt.atlassian.net/browse/N7-105) Đơn ngay trên 500.000₫ thì được miễn phí vận chuyển
- [TC-604](https://nhom6dacntt.atlassian.net/browse/N7-242) Đơn VIP có giá sau ưu đãi ngay dưới 500.000₫ thì tính phí vận chuyển
- [TC-609](https://nhom6dacntt.atlassian.net/browse/N7-244) Đơn VIP có giá sau ưu đãi đúng 500.000₫ thì được miễn phí vận chuyển
- [TC-610](https://nhom6dacntt.atlassian.net/browse/N7-245) Đơn VIP có giá sau ưu đãi ngay trên 500.000₫ thì được miễn phí vận chuyển
<!-- HET -->

### [YC-307] Tổng tiền đúng và khớp với đơn đã đặt

Loại: Yêu cầu. Nằm dưới: Epic C3. Nối với: US-303. Priority: High.

<!-- MO_TA -->
Tổng thanh toán bằng tạm tính trừ ưu đãi VIP, trừ mã giảm giá, cộng phí vận chuyển và không âm. Đơn trong trang Đơn hàng phải có cùng tổng tiền với trang thanh toán.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-309](https://nhom6dacntt.atlassian.net/browse/N7-102) Đơn ngay dưới 500.000₫ thì tính phí vận chuyển 30.000₫
- [TC-316](https://nhom6dacntt.atlassian.net/browse/N7-103) Phí vận chuyển ở giỏ hàng khớp với trang thanh toán
- [TC-318](https://nhom6dacntt.atlassian.net/browse/N7-104) Đơn đúng 500.000₫ thì được miễn phí vận chuyển
- [TC-319](https://nhom6dacntt.atlassian.net/browse/N7-105) Đơn ngay trên 500.000₫ thì được miễn phí vận chuyển
- [TC-801](https://nhom6dacntt.atlassian.net/browse/N7-41) Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá
- [TC-804](https://nhom6dacntt.atlassian.net/browse/N7-106) Luồng mã giảm giá: admin tạo mã, khách dùng mã, admin xoá mã
<!-- HET -->

### [TC-309] Đơn ngay dưới 500.000₫ thì tính phí vận chuyển 30.000₫

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-306, YC-307. Priority: High.

<!-- MO_TA -->
Đơn từ 500.000₫ được miễn phí vận chuyển, dưới mức đó thì tính 30.000₫. Ca này thử đơn 499.999₫.

Yêu cầu liên quan là YC-306 và YC-307. Ca có ưu tiên cao, thiết kế theo giá trị biên.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

#### Dữ liệu

[QA] Biên ship 499.999, giá 499.999₫, số lượng 1.

#### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc phí vận chuyển và tổng thanh toán.
3. Chọn COD, bấm Xác nhận Đặt hàng, đọc tổng tiền của đơn mới ở trang Đơn hàng.

#### Kết quả mong đợi

Ở bước 2, phí vận chuyển là 30.000₫, tổng 529.999₫. Ở bước 3, đơn mới cũng có tổng 529.999₫.
<!-- HET -->

### [TC-316] Phí vận chuyển ở giỏ hàng khớp với trang thanh toán

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-306, YC-307. Priority: High.

<!-- MO_TA -->
Khách xem phí vận chuyển ở giỏ hàng trước khi thanh toán. Số này phải giống ở trang thanh toán để khách không bị bất ngờ.

Yêu cầu liên quan là YC-306 và YC-307. Ca có ưu tiên cao, thiết kế theo luồng chính.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

#### Dữ liệu

[QA] Tồn kho & biến thể size L, giá 300.000₫.

#### Các bước

1. Thêm 1 sản phẩm vào giỏ, mở giỏ hàng, đọc phí vận chuyển và tổng cộng.
2. Bấm Thanh toán ngay, đọc phí vận chuyển và tổng thanh toán.

#### Kết quả mong đợi

Ở bước 1 và bước 2, phí vận chuyển đều là 30.000₫, tổng đều là 330.000₫.
<!-- HET -->

### [TC-318] Đơn đúng 500.000₫ thì được miễn phí vận chuyển

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-306, YC-307. Priority: High.

<!-- MO_TA -->
Đơn từ 500.000₫ được miễn phí vận chuyển, dưới mức đó thì tính 30.000₫. Ca này thử đơn 500.000₫.

Yêu cầu liên quan là YC-306 và YC-307. Ca có ưu tiên cao, thiết kế theo giá trị biên.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

#### Dữ liệu

[QA] Biên ship 500.000, giá 500.000₫, số lượng 1.

#### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc phí vận chuyển và tổng thanh toán.
3. Chọn COD, bấm Xác nhận Đặt hàng, đọc tổng tiền của đơn mới ở trang Đơn hàng.

#### Kết quả mong đợi

Ở bước 2, miễn phí vận chuyển, tổng 500.000₫. Ở bước 3, đơn mới cũng có tổng 500.000₫.
<!-- HET -->

### [TC-319] Đơn ngay trên 500.000₫ thì được miễn phí vận chuyển

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-306, YC-307. Priority: High.

<!-- MO_TA -->
Đơn từ 500.000₫ được miễn phí vận chuyển, dưới mức đó thì tính 30.000₫. Ca này thử đơn 500.001₫.

Yêu cầu liên quan là YC-306 và YC-307. Ca có ưu tiên cao, thiết kế theo giá trị biên.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ hàng trống.

#### Dữ liệu

[QA] Biên ship 500.001, giá 500.001₫, số lượng 1.

#### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc phí vận chuyển và tổng thanh toán.
3. Chọn COD, bấm Xác nhận Đặt hàng, đọc tổng tiền của đơn mới ở trang Đơn hàng.

#### Kết quả mong đợi

Ở bước 2, miễn phí vận chuyển, tổng 500.001₫. Ở bước 3, đơn mới cũng có tổng 500.001₫.
<!-- HET -->

### [TC-804] Luồng mã giảm giá: admin tạo mã, khách dùng mã, admin xoá mã

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-307, YC-402, YC-404. Priority: High.

<!-- MO_TA -->
Admin tạo mã giảm giá mới, khách nhìn thấy và dùng được. Khi admin xoá mã thì khách không còn dùng được nữa.

Yêu cầu liên quan là YC-307, YC-402 và YC-404. Ca có ưu tiên cao, thiết kế theo luồng hệ thống.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu, giỏ hàng trống. Dùng hai trình duyệt.

#### Dữ liệu

Mã TEST_V15 giảm 15%, giảm tối đa 40.000₫, đơn tối thiểu 200.000₫, hạn 31/12/2027. [QA] Tồn kho & biến thể size L giá 300.000₫. Admin dang@gmail.com, khách customer@gmail.com.

#### Các bước

1. Admin mở Mã giảm giá, tạo mã TEST_V15 theo dữ liệu.
2. Khách mở trang Mã Giảm Giá.
3. Khách thêm sản phẩm vào giỏ, mở trang thanh toán, áp mã TEST_V15.
4. Khách chọn COD, đặt hàng, xem tổng tiền đơn mới.
5. Admin xoá mã TEST_V15 và xác nhận.
6. Khách tải lại trang Mã Giảm Giá. Thêm lại sản phẩm vào giỏ, mở trang thanh toán, áp mã TEST_V15.

#### Kết quả mong đợi

Ở bước 1, trang báo "Tạo mã giảm giá thành công!". Danh sách của admin có cả mã EXPIRED với nhãn Hết hạn. Ở bước 2, khách thấy TEST_V15. Ở bước 3, giảm 40.000₫ vì 15% là 45.000₫ vượt mức tối đa, phí 30.000₫, tổng 290.000₫.

Ở bước 4, đơn mới có tổng 290.000₫. Ở bước 5, mã biến mất khỏi danh sách của admin. Ở bước 6, khách không còn thấy mã, áp mã thì báo "Voucher không tồn tại".
<!-- HET -->

### [BUG-51] Giỏ hàng ghi miễn phí vận chuyển nhưng trang thanh toán tính 30.000₫

Loại: Bug. Nằm dưới: Epic C3. Nối với: TC-316, YC-306. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-51.

<!-- MO_TA -->
Đơn dưới 500.000₫ phải trả 30.000₫ phí vận chuyển nhưng giỏ hàng ghi là miễn phí. Sang trang thanh toán khách mới thấy phải trả thêm.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-316, thuộc yêu cầu YC-306.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ hàng trống.

#### Các bước

1. Thêm 1 sản phẩm [QA] Tồn kho & biến thể size L vào giỏ, mở giỏ hàng.
2. Bấm Thanh toán ngay.

#### Kết quả thực tế

Giỏ hàng ghi phí Miễn phí, tổng 300.000₫. Trang thanh toán ghi phí 30.000₫, tổng 330.000₫.

#### Kết quả mong đợi

Hai trang đều ghi phí 30.000₫ và tổng 330.000₫.
<!-- HET -->

## Bộ US-304, Epic C3

US-304 nói người dùng muốn gì. UC-304 kể người dùng làm từng bước ra sao. YC-308, YC-309 và YC-310 nêu điều hệ thống phải đảm bảo. TC-310, TC-311, TC-312 và TC-315 kiểm lại các điều đó. BUG-15 là lỗi gặp khi chạy TC-310. BUG-16 là lỗi gặp khi chạy TC-312 và TC-315.

### [US-304] Là khách hàng, tôi muốn đặt hàng thành công hoặc được báo rõ vì sao không đặt được

Loại: Story. Nằm dưới: Epic C3. Nối với: không.

<!-- MO_TA -->
Khách hàng đặt hàng bằng COD hoặc chuyển khoản. Đặt không được thì trang nói rõ lý do.

User story này có use case UC-304, yêu cầu YC-308, YC-309 và YC-310.
<!-- HET -->

### [UC-304] Đặt hàng

Loại: Use case. Nằm dưới: Epic C3. Nối với: US-304.

<!-- MO_TA -->
Người thực hiện là khách hàng. Use case này thuộc US-304, yêu cầu liên quan là YC-308, YC-309 và YC-310.

**Mục đích.** Khách có một đơn hàng đang chờ xử lý.

**Điều kiện trước.** Khách hàng đã đăng nhập, giỏ có sản phẩm còn hàng và đã có địa chỉ giao hàng.

**Luồng chính**

1. Khách mở trang thanh toán, kiểm tra địa chỉ.
2. Khách chọn COD hoặc chuyển khoản. Chọn chuyển khoản thì trang hiện thông tin tài khoản ngân hàng.
3. Khách bấm Xác nhận Đặt hàng.
4. Trang báo đặt hàng thành công, làm trống giỏ và chuyển tới trang Đơn hàng.
5. Đơn mới ở trạng thái Đang xử lý, chi tiết đơn hiện đúng địa chỉ và hình thức đã chọn.

Luồng chính được kiểm bằng TC-310, TC-315 và TC-801.

**Ngoại lệ 1, chưa có địa chỉ giao hàng.** Xảy ra ở bước 3. Trang báo cần chọn địa chỉ, không có đơn mới. Kiểm bằng TC-311.

**Ngoại lệ 2, đặt quá số hàng còn lại.** Xảy ra ở bước 3. Trang báo không đủ hàng, không có đơn mới, số tồn giữ nguyên. Kiểm bằng TC-312.

**Ngoại lệ 3, chưa đăng nhập mà mở trang thanh toán.** Xảy ra ở bước 1. Trang chuyển tới trang đăng nhập. Kiểm bằng TC-317.

**Kết quả sau cùng.** Có một đơn mới và số tồn giảm đúng bằng số đã mua.
<!-- HET -->

### [YC-308] Đặt hàng bằng COD hoặc chuyển khoản

Loại: Yêu cầu. Nằm dưới: Epic C3. Nối với: US-304. Priority: High.

<!-- MO_TA -->
Chọn chuyển khoản thì trang hiện thông tin tài khoản ngân hàng. Bấm Xác nhận Đặt hàng thì hệ thống báo thành công, làm trống giỏ và chuyển tới trang Đơn hàng. Đơn mới ở trạng thái Đang xử lý và chi tiết đơn hiện đúng địa chỉ, hình thức thanh toán đã chọn.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-310](https://nhom6dacntt.atlassian.net/browse/N7-112) Đặt hàng chuyển khoản, chi tiết đơn hiện đúng thông tin đã chọn
- [TC-801](https://nhom6dacntt.atlassian.net/browse/N7-41) Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá
<!-- HET -->

### [YC-309] Không đặt được khi thiếu địa chỉ

Loại: Yêu cầu. Nằm dưới: Epic C3. Nối với: US-304. Priority: High.

<!-- MO_TA -->
Chưa có địa chỉ giao hàng thì không đặt được đơn. Trang báo rõ lý do và không có đơn mới.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng ca sau.

- [TC-311](https://nhom6dacntt.atlassian.net/browse/N7-113) Không đặt được hàng khi chưa có địa chỉ
<!-- HET -->

### [YC-310] Kiểm tra và trừ tồn kho khi đặt hàng

Loại: Yêu cầu. Nằm dưới: Epic C3. Nối với: US-304. Priority: High.

<!-- MO_TA -->
Không đặt được quá số hàng còn lại. Đặt thành công thì số tồn giảm đúng bằng số đã mua.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-312](https://nhom6dacntt.atlassian.net/browse/N7-114) Không đặt được quá số hàng còn lại
- [TC-315](https://nhom6dacntt.atlassian.net/browse/N7-115) Đặt hàng thành công thì số tồn giảm đúng số đã mua
<!-- HET -->

### [TC-310] Đặt hàng chuyển khoản, chi tiết đơn hiện đúng thông tin đã chọn

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-308. Priority: High.

<!-- MO_TA -->
Khách đặt hàng theo hình thức chuyển khoản và giao tới địa chỉ thứ hai. Đơn đã đặt phải ghi đúng địa chỉ và hình thức khách chọn.

Yêu cầu liên quan là YC-308. Ca có ưu tiên cao, thiết kế theo luồng chính.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com. Giỏ có 1 sản phẩm [QA] Biên ship 500.000.

#### Dữ liệu

Địa chỉ 96A Trần Phú, Hà Đông, Hà Nội. Hình thức Chuyển khoản Ngân hàng.

#### Các bước

1. Mở trang thanh toán từ giỏ hàng, chọn địa chỉ và hình thức theo dữ liệu.
2. Xem thông tin ngân hàng, bấm Xác nhận Đặt hàng.
3. Mở Xem chi tiết ở đơn vừa đặt.

#### Kết quả mong đợi

Ở bước 1, hiện thông tin tài khoản ngân hàng để chuyển khoản. Ở bước 2, trang báo đặt hàng thành công, giỏ hàng trống, đơn mới ở trạng thái Đang xử lý, tổng 500.000₫. Ở bước 3, chi tiết đơn hiện địa chỉ 96A Trần Phú và hình thức chuyển khoản.
<!-- HET -->

### [TC-311] Không đặt được hàng khi chưa có địa chỉ

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-309. Priority: High.

<!-- MO_TA -->
Khách bấm đặt hàng khi chưa có địa chỉ nhận. Hệ thống phải chặn lại, báo lý do và không tạo đơn.

Yêu cầu liên quan là YC-309. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập bằng noaddress@gmail.com (chưa có địa chỉ, chưa có đơn). Giỏ có 1 sản phẩm [QA] Tồn kho & biến thể size L.

#### Dữ liệu

Không thêm địa chỉ.

#### Các bước

1. Mở trang thanh toán từ giỏ hàng.
2. Bấm Xác nhận Đặt hàng.
3. Mở trang Đơn hàng.

#### Kết quả mong đợi

Ở bước 2, trang báo cần chọn địa chỉ giao hàng, không báo đặt hàng thành công. Ở bước 3, không có đơn nào.
<!-- HET -->

### [TC-312] Không đặt được quá số hàng còn lại

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-310. Priority: High.

<!-- MO_TA -->
Khách đặt nhiều hơn số hàng cửa hàng đang có. Hệ thống phải từ chối và giữ nguyên số tồn.

Yêu cầu liên quan là YC-310. Ca có ưu tiên cao, thiết kế theo giá trị biên.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Giỏ hàng trống. Trang bán hàng đăng nhập bằng customer@gmail.com, trang quản trị đăng nhập bằng dang@gmail.com.

#### Dữ liệu

[QA] Tồn kho & biến thể, size M còn 1. Số lượng đặt là 2.

#### Các bước

1. Ở trang quản trị, mở Sản phẩm, mở phần Biến thể của sản phẩm, ghi lại số tồn size M.
2. Ở trang bán hàng, thêm size M số lượng 2 vào giỏ rồi đặt hàng COD. Nếu bị chặn sớm hơn thì ghi lại bị chặn ở bước nào.
3. Ở trang quản trị, tải lại phần Biến thể, xem số tồn size M.

#### Kết quả mong đợi

Ở bước 1, size M còn 1. Ở bước 2, không đặt được, trang báo không đủ hàng. Ở bước 3, size M vẫn còn 1.
<!-- HET -->

### [TC-315] Đặt hàng thành công thì số tồn giảm đúng số đã mua

Loại: Ca kiểm thử. Nằm dưới: Epic C3. Nối với: YC-310. Priority: High.

<!-- MO_TA -->
Khách mua một sản phẩm còn hàng. Số tồn trên trang quản trị phải giảm đúng bằng số khách đã mua.

Yêu cầu liên quan là YC-310. Ca có ưu tiên cao, thiết kế theo luồng chính.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Giỏ hàng trống. Trang bán hàng đăng nhập bằng customer@gmail.com, trang quản trị đăng nhập bằng dang@gmail.com.

#### Dữ liệu

[QA] Tồn kho & biến thể, size L còn 100. Số lượng đặt là 1.

#### Các bước

1. Ở trang quản trị, mở Sản phẩm, mở phần Biến thể của sản phẩm, ghi lại số tồn size L.
2. Ở trang bán hàng, thêm size L số lượng 1 vào giỏ, đặt hàng COD.
3. Ở trang quản trị, tải lại phần Biến thể, xem số tồn size L.

#### Kết quả mong đợi

Ở bước 1, size L còn 100. Ở bước 2, đặt hàng thành công. Ở bước 3, size L còn 99.
<!-- HET -->

### [BUG-15] Chi tiết đơn không hiện đúng địa chỉ và hình thức chuyển khoản đã chọn

Loại: Bug. Nằm dưới: Epic C3. Nối với: TC-310, YC-308. Mức độ: Trung bình. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-15.

<!-- MO_TA -->
Khách chọn chuyển khoản và giao tới địa chỉ thứ hai, nhưng chi tiết đơn không hiện đúng hai thông tin này. Khách không kiểm tra lại được đơn mình vừa đặt.

Mức độ trung bình. Bug được tìm thấy khi chạy TC-310, thuộc yêu cầu YC-308.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com, giỏ có 1 sản phẩm [QA] Biên ship 500.000.

#### Các bước

1. Mở trang thanh toán từ giỏ hàng, chọn địa chỉ 96A Trần Phú, chọn Chuyển khoản Ngân hàng.
2. Bấm Xác nhận Đặt hàng.
3. Mở Xem chi tiết ở đơn vừa đặt.

#### Kết quả thực tế

Chi tiết đơn ghi người nhận Minh Tú (Demo), địa chỉ Số 1 Đại Cồ Việt và hình thức COD, khác hẳn những gì đã chọn.

#### Kết quả mong đợi

Chi tiết đơn hiện địa chỉ 96A Trần Phú và hình thức chuyển khoản.
<!-- HET -->

### [BUG-16] Đặt được nhiều hơn số hàng còn lại và số tồn không giảm

Loại: Bug. Nằm dưới: Epic C3. Nối với: TC-312, TC-315, YC-310. Mức độ: Nghiêm trọng. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-16.

<!-- MO_TA -->
Khách đặt được nhiều hơn số hàng cửa hàng còn. Sau khi đặt, số tồn trên trang quản trị cũng không giảm, nên cửa hàng có thể bán quá số hàng đang có.

Mức độ nghiêm trọng. Bug được tìm thấy khi chạy TC-312 và TC-315, thuộc yêu cầu YC-310.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Khách customer@gmail.com, admin dang@gmail.com.

#### Các bước

1. Admin mở Sản phẩm, xem Biến thể của [QA] Tồn kho & biến thể, size M còn 1.
2. Khách thêm size M số lượng 2 vào giỏ, đặt hàng COD.
3. Admin tải lại phần Biến thể, xem số tồn size M.
4. Khách đặt tiếp size L số lượng 1, đang còn 100. Admin tải lại phần Biến thể, xem số tồn size L.

#### Kết quả thực tế

Đặt hàng thành công 2 sản phẩm size M, số tồn size M vẫn là 1. Đặt xong size L thì số tồn vẫn là 100.

#### Kết quả mong đợi

Không đặt được 2 sản phẩm size M, trang báo không đủ hàng. Đặt xong 1 sản phẩm size L thì số tồn còn 99.
<!-- HET -->

# PHẦN CỦA Nguyễn Phan Anh

## Bộ US-601, Epic C6

US-601 nói người dùng muốn gì. UC-601 và UC-603 kể người dùng làm từng bước ra sao. YC-601, YC-602 và YC-603 nêu điều hệ thống phải đảm bảo. TC-601, TC-602, TC-603, TC-606, TC-607, TC-608 và TC-806 kiểm lại các điều đó. BUG-22 là lỗi gặp khi chạy TC-602 và TC-603.

### [US-601] Là khách hàng, tôi muốn nâng cấp VIP để hưởng ưu đãi

Loại: Story. Nằm dưới: Epic C6. Nối với: không.

<!-- MO_TA -->
Khách hàng nâng cấp thành viên VIP để xem khu ưu đãi và mua theo giá VIP trong 30 ngày.

User story này có use case UC-601 và UC-603, yêu cầu YC-601, YC-602 và YC-603.
<!-- HET -->

### [UC-601] Nâng cấp thành viên VIP

Loại: Use case. Nằm dưới: Epic C6. Nối với: US-601.

<!-- MO_TA -->
Người thực hiện là khách hàng. Use case này thuộc US-601, yêu cầu liên quan là YC-601.

**Mục đích.** Khách trở thành thành viên VIP trong 30 ngày.

**Điều kiện trước.** Khách hàng đã đăng nhập và chưa là VIP.

**Luồng chính**

1. Khách mở trang Hồ sơ, tab Thành viên VIP.
2. Khách bấm Nâng cấp ngay.
3. Trang báo đã trở thành thành viên VIP.
4. Trang hiện hạn dùng là 30 ngày kể từ hôm nay.

Luồng chính được kiểm bằng TC-606 và TC-806.

**Kết quả sau cùng.** Khách là thành viên VIP. Hạn dùng vẫn còn sau khi tải lại trang.
<!-- HET -->

### [UC-603] Xem khu ưu đãi VIP

Loại: Use case. Nằm dưới: Epic C6. Nối với: US-601.

<!-- MO_TA -->
Người thực hiện là khách hàng VIP còn hạn. Use case này thuộc US-601, yêu cầu liên quan là YC-602 và YC-603.

**Mục đích.** Khách VIP xem các sản phẩm và giá dành riêng cho mình.

**Điều kiện trước.** Khách đã đăng nhập và còn hạn VIP.

**Luồng chính**

1. Khách bấm Special Offers.
2. Trang hiện khu Thế Giới Ưu Đãi VIP và các sản phẩm ưu đãi.
3. Khách mở một sản phẩm có giá VIP.
4. Trang gạch giá thường và hiện giá VIP kèm chữ Giá VIP của bạn.

Luồng chính được kiểm bằng TC-608 và TC-806.

**Ngoại lệ 1, khách chưa đăng nhập.** Xảy ra ở bước 1. Trang bị khoá và mời đăng nhập. Kiểm bằng TC-601.

**Ngoại lệ 2, khách thường.** Xảy ra ở bước 1. Trang bị khoá và mời nâng cấp VIP. Kiểm bằng TC-607.

**Ngoại lệ 3, khách đã hết hạn VIP.** Xảy ra ở bước 1. Trang Hồ sơ cho biết đã hết hạn. Khu ưu đãi bị khoá và sản phẩm hiện giá thường. Kiểm bằng TC-602.

**Kết quả sau cùng.** Chỉ khách VIP còn hạn xem được khu ưu đãi và giá VIP.
<!-- HET -->

### [YC-601] Nâng cấp VIP 30 ngày

Loại: Yêu cầu. Nằm dưới: Epic C6. Nối với: US-601. Priority: High.

<!-- MO_TA -->
Khách hàng nâng cấp ở tab Thành viên VIP. Hạn VIP là 30 ngày kể từ ngày nâng cấp và vẫn còn sau khi tải lại trang.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-606](https://nhom6dacntt.atlassian.net/browse/N7-235) Nâng cấp VIP thành công, hạn dùng 30 ngày
- [TC-806](https://nhom6dacntt.atlassian.net/browse/N7-238) Luồng VIP: nâng cấp, thấy giá VIP, đặt hàng theo giá VIP
<!-- HET -->

### [YC-602] Khu vực ưu đãi và giá dành cho VIP

Loại: Yêu cầu. Nằm dưới: Epic C6. Nối với: US-601. Priority: High.

<!-- MO_TA -->
VIP còn hạn xem được trang Special Offers và thấy Giá VIP của bạn ở trang sản phẩm. Khách chưa đăng nhập và khách thường thấy trang ưu đãi bị khoá.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-601](https://nhom6dacntt.atlassian.net/browse/N7-232) Khách chưa đăng nhập không xem được khu ưu đãi VIP
- [TC-607](https://nhom6dacntt.atlassian.net/browse/N7-236) Khách thường không xem được khu ưu đãi VIP
- [TC-608](https://nhom6dacntt.atlassian.net/browse/N7-237) Khách VIP xem được khu ưu đãi và giá VIP
- [TC-806](https://nhom6dacntt.atlassian.net/browse/N7-238) Luồng VIP: nâng cấp, thấy giá VIP, đặt hàng theo giá VIP
<!-- HET -->

### [YC-603] VIP hết hạn thì không còn ưu đãi

Loại: Yêu cầu. Nằm dưới: Epic C6. Nối với: US-601. Priority: High.

<!-- MO_TA -->
Tài khoản hết hạn VIP trở về như khách thường ở trang Hồ sơ, Special Offers, trang sản phẩm và trang thanh toán.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-602](https://nhom6dacntt.atlassian.net/browse/N7-233) VIP hết hạn không còn thấy ưu đãi VIP
- [TC-603](https://nhom6dacntt.atlassian.net/browse/N7-234) VIP hết hạn đặt hàng theo giá thường
<!-- HET -->

### [TC-601] Khách chưa đăng nhập không xem được khu ưu đãi VIP

Loại: Ca kiểm thử. Nằm dưới: Epic C6. Nối với: YC-602. Priority: High.

<!-- MO_TA -->
Khu ưu đãi chỉ dành cho thành viên VIP. Người chưa đăng nhập chỉ thấy lời mời đăng nhập.

Yêu cầu liên quan là YC-602. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Chưa đăng nhập.

#### Các bước

1. Mở trang chủ, bấm Special Offers.

#### Kết quả mong đợi

Trang bị khoá, có nút mời đăng nhập, không thấy sản phẩm ưu đãi.
<!-- HET -->

### [TC-602] VIP hết hạn không còn thấy ưu đãi VIP

Loại: Ca kiểm thử. Nằm dưới: Epic C6. Nối với: YC-603. Priority: High.

<!-- MO_TA -->
Gói VIP của khách đã hết hạn. Khách phải trở về như khách thường, không còn thấy khu ưu đãi và giá VIP.

Yêu cầu liên quan là YC-603. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Chưa đăng nhập. Tài khoản vipexpired@gmail.com đã hết hạn VIP trong dữ liệu mẫu.

#### Dữ liệu

vipexpired@gmail.com với mật khẩu 123456. Sản phẩm [QA] Biên VIP 500.000.

#### Các bước

1. Đăng nhập, mở trang Hồ sơ, tab Thành viên VIP.
2. Bấm Special Offers.
3. Mở sản phẩm [QA] Biên VIP 500.000.

#### Kết quả mong đợi

Ở bước 1, trang cho biết gói VIP đã hết hạn và có nút gia hạn. Ở bước 2, trang ưu đãi bị khoá. Ở bước 3, không có chữ Giá VIP của bạn, giá đang áp dụng là 600.000₫.
<!-- HET -->

### [TC-603] VIP hết hạn đặt hàng theo giá thường

Loại: Ca kiểm thử. Nằm dưới: Epic C6. Nối với: YC-603, YC-604. Priority: High.

<!-- MO_TA -->
Khách đã hết hạn VIP đặt một sản phẩm có giá VIP. Trang thanh toán và đơn đã đặt đều phải tính giá thường.

Yêu cầu liên quan là YC-603 và YC-604. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập bằng vipexpired@gmail.com, giỏ hàng trống.

#### Dữ liệu

[QA] Biên VIP 500.000, giá thường 600.000₫, giá VIP 500.000₫.

#### Các bước

1. Thêm 1 sản phẩm vào giỏ, mở trang thanh toán từ giỏ hàng, ghi lại tổng thanh toán.
2. Chọn COD, bấm Xác nhận Đặt hàng.
3. Xem tổng tiền đơn mới ở trang Đơn hàng.

#### Kết quả mong đợi

Ở bước 1, không có dòng giảm giá VIP, miễn phí vận chuyển, tổng 600.000₫. Ở bước 3, đơn mới có tổng 600.000₫, bằng số ở trang thanh toán.
<!-- HET -->

### [TC-606] Nâng cấp VIP thành công, hạn dùng 30 ngày

Loại: Ca kiểm thử. Nằm dưới: Epic C6. Nối với: YC-601. Priority: High.

<!-- MO_TA -->
Khách thường nâng cấp lên VIP ở trang Hồ sơ. Khách phải thành VIP ngay, hạn dùng 30 ngày và vẫn còn sau khi tải lại trang.

Yêu cầu liên quan là YC-601. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com (chưa là VIP).

#### Dữ liệu

Ngày nâng cấp là ngày chạy ca này.

#### Các bước

1. Mở Hồ sơ, tab Thành viên VIP, bấm Nâng cấp ngay.
2. Xem hạn dùng của gói VIP.
3. Nhấn F5, mở lại tab Thành viên VIP.

#### Kết quả mong đợi

Ở bước 1, trang báo đã trở thành thành viên VIP. Ở bước 2, hạn dùng là 30 ngày kể từ hôm nay. Ở bước 3, vẫn là thành viên VIP với hạn dùng như ở bước 2.
<!-- HET -->

### [TC-607] Khách thường không xem được khu ưu đãi VIP

Loại: Ca kiểm thử. Nằm dưới: Epic C6. Nối với: YC-602. Priority: High.

<!-- MO_TA -->
Khu ưu đãi chỉ dành cho thành viên VIP. Khách thường chỉ thấy lời mời nâng cấp.

Yêu cầu liên quan là YC-602. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com (chưa là VIP).

#### Các bước

1. Mở trang chủ, bấm Special Offers.

#### Kết quả mong đợi

Trang bị khoá, có nút mời nâng cấp VIP, không thấy sản phẩm ưu đãi.
<!-- HET -->

### [TC-608] Khách VIP xem được khu ưu đãi và giá VIP

Loại: Ca kiểm thử. Nằm dưới: Epic C6. Nối với: YC-602. Priority: High.

<!-- MO_TA -->
Khách VIP còn hạn được vào khu ưu đãi và thấy giá dành riêng cho mình ở trang sản phẩm.

Yêu cầu liên quan là YC-602. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com.

#### Dữ liệu

Sản phẩm [QA] Biên VIP 500.000, giá thường 600.000₫, giá VIP 500.000₫.

#### Các bước

1. Mở trang chủ, bấm Special Offers.
2. Mở sản phẩm [QA] Biên VIP 500.000.

#### Kết quả mong đợi

Ở bước 1, thấy khu Thế Giới Ưu Đãi VIP và các sản phẩm ưu đãi. Ở bước 2, giá 600.000₫ bị gạch, giá 500.000₫ nổi bật kèm chữ Giá VIP của bạn.
<!-- HET -->

### [TC-806] Luồng VIP: nâng cấp, thấy giá VIP, đặt hàng theo giá VIP

Loại: Ca kiểm thử. Nằm dưới: Epic C6. Nối với: YC-601, YC-602, YC-604. Priority: High.

<!-- MO_TA -->
Khách thường nâng cấp lên VIP rồi mua hàng. Từ lúc nâng cấp, khách phải thấy khu ưu đãi, giá VIP và đơn đặt được tính theo giá VIP.

Yêu cầu liên quan là YC-601, YC-602 và YC-604. Ca có ưu tiên cao, thiết kế theo luồng hệ thống.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu, giỏ hàng trống. Đã đăng nhập bằng customer@gmail.com (chưa là VIP).

#### Dữ liệu

[QA] Biên VIP 500.000, giá thường 600.000₫, giá VIP 500.000₫.

#### Các bước

1. Mở Hồ sơ, tab Thành viên VIP, bấm Nâng cấp ngay.
2. Nhấn F5, mở lại tab Thành viên VIP.
3. Bấm Special Offers.
4. Mở sản phẩm, thêm 1 vào giỏ, mở trang thanh toán từ giỏ hàng.
5. Chọn COD, đặt hàng, xem đơn mới ở trang Đơn hàng.

#### Kết quả mong đợi

Ở bước 1, trang chúc mừng đã trở thành thành viên VIP. Ở bước 2, vẫn là Thành viên VIP, hạn dùng là 30 ngày kể từ hôm nay. Ở bước 3, xem được khu ưu đãi VIP.

Ở bước 4, có dòng giảm 100.000₫ của VIP, miễn phí vận chuyển, tổng 500.000₫. Ở bước 5, đơn mới có tổng 500.000₫.
<!-- HET -->

### [BUG-22] VIP hết hạn vẫn được hưởng ưu đãi, tổng tiền đơn khác trang thanh toán

Loại: Bug. Nằm dưới: Epic C6. Nối với: TC-602, TC-603, YC-603, YC-604. Mức độ: Cao. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-22.

<!-- MO_TA -->
Khách đã hết hạn VIP vẫn vào được khu ưu đãi và thấy giá VIP khi thanh toán. Đến lúc đặt xong thì đơn lại tính giá thường, nên khách phải trả nhiều hơn số đã thấy.

Mức độ cao. Bug được tìm thấy khi chạy TC-602 và TC-603, thuộc yêu cầu YC-603 và YC-604.

#### Chuẩn bị

Đã đăng nhập bằng vipexpired@gmail.com, giỏ hàng trống.

#### Các bước

1. Mở Hồ sơ, tab Thành viên VIP, rồi mở Special Offers.
2. Mở sản phẩm [QA] Biên VIP 500.000, thêm 1 vào giỏ, mở trang thanh toán.
3. Chọn COD, đặt hàng, xem tổng tiền đơn mới ở trang Đơn hàng.

#### Kết quả thực tế

Trang Hồ sơ vẫn ghi Thành viên VIP, Special Offers vẫn mở. Trang thanh toán báo 500.000₫ nhưng đơn đã đặt ghi 600.000₫.

#### Kết quả mong đợi

Special Offers bị khoá, trang thanh toán và đơn đều là 600.000₫.
<!-- HET -->

## Bộ US-602, Epic C6

US-602 nói người dùng muốn gì. UC-602 kể người dùng làm từng bước ra sao. YC-604 nêu điều hệ thống phải đảm bảo. TC-604, TC-605, TC-609, TC-610 và TC-611 kiểm lại các điều đó. BUG-23 là lỗi gặp khi chạy TC-605 và TC-611.

### [US-602] Là thành viên VIP, tôi muốn được tính đúng giá VIP khi thanh toán

Loại: Story. Nằm dưới: Epic C6. Nối với: không.

<!-- MO_TA -->
Khách VIP được trừ ưu đãi ở trang thanh toán. Số tiền của đơn đã đặt phải bằng số đã thấy.

User story này có use case UC-602, yêu cầu YC-604.
<!-- HET -->

### [UC-602] Đặt hàng theo giá VIP

Loại: Use case. Nằm dưới: Epic C6. Nối với: US-602.

<!-- MO_TA -->
Người thực hiện là khách hàng VIP còn hạn. Use case này thuộc US-602, yêu cầu liên quan là YC-604.

**Mục đích.** Khách VIP được trừ ưu đãi khi mua hàng.

**Điều kiện trước.** Khách đã đăng nhập, còn hạn VIP và giỏ có ít nhất một sản phẩm.

**Luồng chính**

1. Khách mở trang thanh toán từ giỏ hàng.
2. Trang hiện dòng giảm giá VIP, phí vận chuyển và tổng thanh toán. Giá sau ưu đãi từ 500.000₫ trở lên thì miễn phí vận chuyển.
3. Khách chọn COD, bấm Xác nhận Đặt hàng.
4. Đơn mới có cùng tổng tiền với trang thanh toán.

Luồng chính được kiểm bằng TC-609, TC-610 và TC-806.

**Ngoại lệ 1, giá sau ưu đãi dưới 500.000₫.** Xảy ra ở bước 2. Khách trả thêm phí vận chuyển 30.000₫. Kiểm bằng TC-604.

**Ngoại lệ 2, sản phẩm không có giá VIP, hoặc size có giá riêng.** Xảy ra ở bước 4. Tổng của đơn vẫn phải bằng tổng ở trang thanh toán. Kiểm bằng TC-605 và TC-611.

**Ngoại lệ 3, khách đã hết hạn VIP.** Xảy ra ở bước 2. Không có dòng giảm giá VIP, khách trả theo giá thường. Kiểm bằng TC-603.

**Kết quả sau cùng.** Đơn đã đặt có tổng tiền bằng số khách thấy ở trang thanh toán.
<!-- HET -->

### [YC-604] Tính đúng giá VIP khi thanh toán

Loại: Yêu cầu. Nằm dưới: Epic C6. Nối với: US-602. Priority: High.

<!-- MO_TA -->
VIP còn hạn được trừ ưu đãi VIP ở trang thanh toán. Tổng tiền phải khớp với đơn đã đặt.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-603](https://nhom6dacntt.atlassian.net/browse/N7-234) VIP hết hạn đặt hàng theo giá thường
- [TC-604](https://nhom6dacntt.atlassian.net/browse/N7-242) Đơn VIP có giá sau ưu đãi ngay dưới 500.000₫ thì tính phí vận chuyển
- [TC-605](https://nhom6dacntt.atlassian.net/browse/N7-243) VIP mua sản phẩm không có giá VIP, tổng thanh toán bằng tổng của đơn
- [TC-609](https://nhom6dacntt.atlassian.net/browse/N7-244) Đơn VIP có giá sau ưu đãi đúng 500.000₫ thì được miễn phí vận chuyển
- [TC-610](https://nhom6dacntt.atlassian.net/browse/N7-245) Đơn VIP có giá sau ưu đãi ngay trên 500.000₫ thì được miễn phí vận chuyển
- [TC-611](https://nhom6dacntt.atlassian.net/browse/N7-246) VIP mua size có giá riêng, tổng thanh toán bằng tổng của đơn
- [TC-806](https://nhom6dacntt.atlassian.net/browse/N7-238) Luồng VIP: nâng cấp, thấy giá VIP, đặt hàng theo giá VIP
<!-- HET -->

### [TC-604] Đơn VIP có giá sau ưu đãi ngay dưới 500.000₫ thì tính phí vận chuyển

Loại: Ca kiểm thử. Nằm dưới: Epic C6. Nối với: YC-306, YC-604. Priority: High.

<!-- MO_TA -->
Với khách VIP, mức 500.000₫ để miễn phí vận chuyển được tính trên giá sau ưu đãi. Ca này thử sản phẩm có giá VIP 499.999₫.

Yêu cầu liên quan là YC-306 và YC-604. Ca có ưu tiên cao, thiết kế theo giá trị biên.

#### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

#### Dữ liệu

[QA] Biên VIP 499.999, giá thường 600.000₫, giá VIP 499.999₫.

#### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc ưu đãi VIP, phí vận chuyển và tổng thanh toán.
3. Chọn COD, đặt hàng, xem tổng tiền đơn mới.

#### Kết quả mong đợi

Ở bước 2, có dòng giảm 100.001₫ của VIP, phí vận chuyển là 30.000₫, tổng 529.999₫. Ở bước 3, đơn mới cũng có tổng 529.999₫.
<!-- HET -->

### [TC-605] VIP mua sản phẩm không có giá VIP, tổng thanh toán bằng tổng của đơn

Loại: Ca kiểm thử. Nằm dưới: Epic C6. Nối với: YC-604. Priority: High.

<!-- MO_TA -->
Khách VIP mua sản phẩm không có giá VIP. Số tiền khách thấy lúc thanh toán phải đúng bằng số tiền của đơn.

Yêu cầu liên quan là YC-604. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

#### Dữ liệu

[QA] Không có giá VIP, giá 200.000₫.

#### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng, ghi lại tổng thanh toán.
2. Chọn COD, đặt hàng.
3. Xem tổng tiền đơn mới ở trang Đơn hàng.

#### Kết quả mong đợi

Ở bước 3, tổng của đơn mới bằng đúng tổng đã ghi ở bước 1.
<!-- HET -->

### [TC-609] Đơn VIP có giá sau ưu đãi đúng 500.000₫ thì được miễn phí vận chuyển

Loại: Ca kiểm thử. Nằm dưới: Epic C6. Nối với: YC-306, YC-604. Priority: High.

<!-- MO_TA -->
Với khách VIP, mức 500.000₫ để miễn phí vận chuyển được tính trên giá sau ưu đãi. Ca này thử sản phẩm có giá VIP 500.000₫.

Yêu cầu liên quan là YC-306 và YC-604. Ca có ưu tiên cao, thiết kế theo giá trị biên.

#### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

#### Dữ liệu

[QA] Biên VIP 500.000, giá thường 600.000₫, giá VIP 500.000₫.

#### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc ưu đãi VIP, phí vận chuyển và tổng thanh toán.
3. Chọn COD, đặt hàng, xem tổng tiền đơn mới.

#### Kết quả mong đợi

Ở bước 2, có dòng giảm 100.000₫ của VIP, miễn phí vận chuyển, tổng 500.000₫. Ở bước 3, đơn mới cũng có tổng 500.000₫.
<!-- HET -->

### [TC-610] Đơn VIP có giá sau ưu đãi ngay trên 500.000₫ thì được miễn phí vận chuyển

Loại: Ca kiểm thử. Nằm dưới: Epic C6. Nối với: YC-306, YC-604. Priority: High.

<!-- MO_TA -->
Với khách VIP, mức 500.000₫ để miễn phí vận chuyển được tính trên giá sau ưu đãi. Ca này thử sản phẩm có giá VIP 500.001₫.

Yêu cầu liên quan là YC-306 và YC-604. Ca có ưu tiên cao, thiết kế theo giá trị biên.

#### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

#### Dữ liệu

[QA] Biên VIP 500.001, giá thường 600.000₫, giá VIP 500.001₫.

#### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng.
2. Đọc ưu đãi VIP, phí vận chuyển và tổng thanh toán.
3. Chọn COD, đặt hàng, xem tổng tiền đơn mới.

#### Kết quả mong đợi

Ở bước 2, có dòng giảm 99.999₫ của VIP, miễn phí vận chuyển, tổng 500.001₫. Ở bước 3, đơn mới cũng có tổng 500.001₫.
<!-- HET -->

### [TC-611] VIP mua size có giá riêng, tổng thanh toán bằng tổng của đơn

Loại: Ca kiểm thử. Nằm dưới: Epic C6. Nối với: YC-604. Priority: High.

<!-- MO_TA -->
Khách VIP mua một size có giá khác các size còn lại. Số tiền khách thấy lúc thanh toán phải đúng bằng số tiền của đơn.

Yêu cầu liên quan là YC-604. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com. Giỏ hàng trống.

#### Dữ liệu

[QA] Tồn kho & biến thể size XL, giá 350.000₫.

#### Các bước

1. Thêm 1 sản phẩm theo dữ liệu vào giỏ, mở trang thanh toán từ giỏ hàng, ghi lại tổng thanh toán.
2. Chọn COD, đặt hàng.
3. Xem tổng tiền đơn mới ở trang Đơn hàng.

#### Kết quả mong đợi

Ở bước 3, tổng của đơn mới bằng đúng tổng đã ghi ở bước 1.
<!-- HET -->

### [BUG-23] Khách VIP thấy tổng tiền ở trang thanh toán thấp hơn tổng tiền của đơn

Loại: Bug. Nằm dưới: Epic C6. Nối với: TC-605, TC-611, YC-604. Mức độ: Cao. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-23.

<!-- MO_TA -->
Khách VIP thấy một số tiền ở trang thanh toán nhưng đơn đặt xong lại ghi số tiền cao hơn. Khách phải trả nhiều hơn số mình đã đồng ý.

Mức độ cao. Bug được tìm thấy khi chạy TC-605 và TC-611, thuộc yêu cầu YC-604.

#### Chuẩn bị

Đã đăng nhập bằng vip@gmail.com, giỏ hàng trống trước mỗi lần.

#### Các bước

1. Thêm [QA] Không có giá VIP (200.000₫) vào giỏ, mở trang thanh toán, đặt hàng COD.
2. Thêm [QA] Tồn kho & biến thể size XL (350.000₫) vào giỏ, mở trang thanh toán, đặt hàng COD.
3. So tổng ở trang thanh toán với tổng ở trang Đơn hàng.

#### Kết quả thực tế

Lần 1: trang thanh toán 210.000₫, đơn 230.000₫. Lần 2: trang thanh toán 300.000₫, đơn 345.000₫.

#### Kết quả mong đợi

Hai số bằng nhau ở cả hai lần.
<!-- HET -->

## Bộ US-701, Epic C7

US-701 nói người dùng muốn gì. UC-701 kể người dùng làm từng bước ra sao. YC-701 và YC-702 nêu điều hệ thống phải đảm bảo. TC-701, TC-702, TC-703 và TC-709 kiểm lại các điều đó.

### [US-701] Là khách hàng, tôi muốn đánh giá sản phẩm đã nhận

Loại: Story. Nằm dưới: Epic C7. Nối với: không.

<!-- MO_TA -->
Khách hàng viết đánh giá cho sản phẩm trong đơn đã hoàn thành. Người khác xem được đánh giá đó ở trang sản phẩm.

User story này có use case UC-701, yêu cầu YC-701 và YC-702.
<!-- HET -->

### [UC-701] Đánh giá sản phẩm

Loại: Use case. Nằm dưới: Epic C7. Nối với: US-701.

<!-- MO_TA -->
Người thực hiện là khách hàng. Use case này thuộc US-701, yêu cầu liên quan là YC-701 và YC-702.

**Mục đích.** Khách chia sẻ nhận xét về món đã mua.

**Điều kiện trước.** Khách hàng đã đăng nhập và có đơn Hoàn thành chưa đánh giá.

**Luồng chính**

1. Khách mở chi tiết đơn Hoàn thành, bấm Viết đánh giá.
2. Khách chọn số sao, nhập nhận xét, bấm Gửi đánh giá.
3. Trang báo đã gửi đánh giá thành công.
4. Đánh giá hiện ở trang sản phẩm, kèm tên khách và số sao.

Luồng chính được kiểm bằng TC-703 và TC-801.

**Ngoại lệ 1, đơn chưa hoàn thành.** Xảy ra ở bước 1. Đơn không có nút Viết đánh giá. Kiểm bằng TC-701.

**Ngoại lệ 2, nhận xét trống hoặc chỉ có khoảng trắng.** Xảy ra ở bước 2. Trang nhắc nhập nội dung, đánh giá chưa được gửi. Kiểm bằng TC-702 và TC-709.

**Ngoại lệ 3, sản phẩm trong đơn đã được đánh giá.** Xảy ra ở bước 1. Trang hiện Đã đánh giá, không còn nút Viết đánh giá. Kiểm bằng TC-703.

**Kết quả sau cùng.** Đánh giá hiện công khai. Mỗi sản phẩm trong một đơn chỉ đánh giá một lần.
<!-- HET -->

### [YC-701] Đánh giá sản phẩm trong đơn đã hoàn thành

Loại: Yêu cầu. Nằm dưới: Epic C7. Nối với: US-701. Priority: High.

<!-- MO_TA -->
Chỉ đơn Hoàn thành mới có nút Viết đánh giá. Đánh giá gửi xong hiện công khai ở trang sản phẩm.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-701](https://nhom6dacntt.atlassian.net/browse/N7-251) Chỉ đơn hoàn thành mới có nút Viết đánh giá
- [TC-801](https://nhom6dacntt.atlassian.net/browse/N7-41) Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá
<!-- HET -->

### [YC-702] Kiểm tra nội dung đánh giá

Loại: Yêu cầu. Nằm dưới: Epic C7. Nối với: US-701. Priority: High.

<!-- MO_TA -->
Nhận xét không được trống hoặc toàn khoảng trắng. Mỗi sản phẩm trong một đơn chỉ đánh giá một lần.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-702](https://nhom6dacntt.atlassian.net/browse/N7-252) Không gửi được đánh giá khi để trống nhận xét
- [TC-703](https://nhom6dacntt.atlassian.net/browse/N7-253) Mỗi sản phẩm trong đơn chỉ đánh giá được một lần
- [TC-709](https://nhom6dacntt.atlassian.net/browse/N7-254) Không gửi được đánh giá chỉ có khoảng trắng
<!-- HET -->

### [TC-701] Chỉ đơn hoàn thành mới có nút Viết đánh giá

Loại: Ca kiểm thử. Nằm dưới: Epic C7. Nối với: YC-701. Priority: High.

<!-- MO_TA -->
Khách chỉ được đánh giá sau khi đã nhận hàng. Ca này mở bốn đơn ở bốn trạng thái để xem đơn nào có nút đánh giá.

Yêu cầu liên quan là YC-701. Ca có ưu tiên cao, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

#### Dữ liệu

Đơn 1 Đang xử lý, đơn 2 Đang giao, đơn 3 Hoàn thành, đơn 4 Đã hủy.

#### Các bước

1. Mở trang Đơn hàng, lần lượt mở chi tiết đơn 1, 2, 3, 4.

#### Kết quả mong đợi

Ở bước 1, chỉ đơn 3 có nút Viết đánh giá.
<!-- HET -->

### [TC-702] Không gửi được đánh giá khi để trống nhận xét

Loại: Ca kiểm thử. Nằm dưới: Epic C7. Nối với: YC-702. Priority: High.

<!-- MO_TA -->
Khách chọn sao rồi bấm gửi mà chưa viết nhận xét. Hệ thống phải nhắc nhập nội dung và chưa gửi.

Yêu cầu liên quan là YC-702. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

#### Dữ liệu

Chọn 4 sao, nhận xét để trống.

#### Các bước

1. Mở chi tiết đơn 3, bấm Viết đánh giá.
2. Nhập dữ liệu, bấm Gửi đánh giá.

#### Kết quả mong đợi

Ở bước 2, trang nhắc nhập nội dung đánh giá, khung đánh giá vẫn mở.
<!-- HET -->

### [TC-703] Mỗi sản phẩm trong đơn chỉ đánh giá được một lần

Loại: Ca kiểm thử. Nằm dưới: Epic C7. Nối với: YC-702. Priority: Medium.

<!-- MO_TA -->
Khách đánh giá xong một sản phẩm rồi quay lại đơn đó. Trang phải ghi là đã đánh giá và không cho đánh giá lần nữa.

Yêu cầu liên quan là YC-702. Ca có ưu tiên trung bình, thiết kế theo chuyển trạng thái.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

#### Dữ liệu

Đơn 3, 5 sao, nhận xét Vải tốt.

#### Các bước

1. Mở chi tiết đơn 3, bấm Viết đánh giá, nhập dữ liệu, bấm Gửi đánh giá.
2. Tải lại trang chi tiết đơn 3.

#### Kết quả mong đợi

Ở bước 1, trang báo đã gửi đánh giá thành công. Ở bước 2, hiện Đã đánh giá, không còn nút Viết đánh giá.
<!-- HET -->

### [TC-709] Không gửi được đánh giá chỉ có khoảng trắng

Loại: Ca kiểm thử. Nằm dưới: Epic C7. Nối với: YC-702. Priority: High.

<!-- MO_TA -->
Khách chỉ gõ dấu cách vào ô nhận xét. Hệ thống phải coi như chưa nhập, nhắc khách và chưa gửi.

Yêu cầu liên quan là YC-702. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Đã đăng nhập bằng customer@gmail.com.

#### Dữ liệu

Chọn 4 sao, nhận xét là ba dấu cách.

#### Các bước

1. Mở chi tiết đơn 3, bấm Viết đánh giá.
2. Nhập dữ liệu, bấm Gửi đánh giá.

#### Kết quả mong đợi

Ở bước 2, trang nhắc nhập nội dung đánh giá, khung đánh giá vẫn mở.
<!-- HET -->

## Bộ US-702, Epic C7

US-702 nói người dùng muốn gì. UC-702 và UC-703 kể người dùng làm từng bước ra sao. YC-703, YC-704, YC-705 và YC-706 nêu điều hệ thống phải đảm bảo. TC-704, TC-705, TC-706, TC-707, TC-708, TC-710 và TC-711 kiểm lại các điều đó. BUG-24 là lỗi gặp khi chạy TC-707.

### [US-702] Là khách hàng, tôi muốn chat với bộ phận hỗ trợ và được trả lời

Loại: Story. Nằm dưới: Epic C7. Nối với: không.

<!-- MO_TA -->
Khách hàng nhắn tin hỏi ngay trên trang bán hàng. CSKH hoặc admin đọc và trả lời từ trang quản trị.

User story này có use case UC-702 và UC-703, yêu cầu YC-703, YC-704, YC-705 và YC-706.
<!-- HET -->

### [UC-702] Khách nhắn tin hỏi hỗ trợ

Loại: Use case. Nằm dưới: Epic C7. Nối với: US-702.

<!-- MO_TA -->
Người thực hiện là khách hàng. Use case này thuộc US-702, yêu cầu liên quan là YC-703 và YC-704.

**Mục đích.** Khách hỏi và nhận được câu trả lời ngay trên trang bán hàng.

**Điều kiện trước.** Khách hàng đã đăng nhập trang bán hàng.

**Luồng chính**

1. Khách bấm nút chat ở góc dưới bên phải.
2. Khách nhập tin nhắn, bấm gửi.
3. Tin nhắn hiện trong khung chat kèm giờ gửi.
4. Khi được trả lời, tin trả lời tự hiện trong khung chat đang mở.

Luồng chính được kiểm bằng TC-704 và TC-706.

**Ngoại lệ 1, chưa đăng nhập.** Xảy ra ở bước 1. Khung chat yêu cầu đăng nhập, không có ô nhập tin nhắn. Kiểm bằng TC-705.

**Ngoại lệ 2, tin nhắn chỉ có khoảng trắng.** Xảy ra ở bước 2. Tin không được gửi. Kiểm bằng TC-710.

**Ngoại lệ 3, khung chat đang đóng khi có tin trả lời.** Xảy ra ở bước 4. Nút chat hiện số tin chưa đọc cho tới khi khách mở khung chat. Kiểm bằng TC-707.

**Kết quả sau cùng.** Tin nhắn hai bên vẫn còn sau khi tải lại trang.
<!-- HET -->

### [UC-703] Trả lời khách hàng

Loại: Use case. Nằm dưới: Epic C7. Nối với: US-702.

<!-- MO_TA -->
Người thực hiện là CSKH, admin. Use case này thuộc US-702, yêu cầu liên quan là YC-705 và YC-706.

**Mục đích.** Khách được trả lời đúng cuộc trò chuyện của mình.

**Điều kiện trước.** CSKH hoặc admin đã đăng nhập trang quản trị. Khách đã gửi ít nhất một tin.

**Luồng chính**

1. Nhân viên mở CSKH Chat. Cuộc trò chuyện mới nhất đứng trước.
2. Nhân viên tìm khách theo tên và chọn cuộc trò chuyện.
3. Nhân viên đọc tin của khách, nhập câu trả lời và gửi.
4. Câu trả lời hiện ở khung chat của khách.

Luồng chính được kiểm bằng TC-706.

**Ngoại lệ, thủ kho hoặc shipper gõ đường dẫn trang chat.** Xảy ra ở bước 1. Không đọc được tin nhắn nào của khách. Kiểm bằng TC-708 và TC-711.

**Kết quả sau cùng.** Khách nhận được câu trả lời.
<!-- HET -->

### [YC-703] Khách hàng chat với bộ phận hỗ trợ

Loại: Yêu cầu. Nằm dưới: Epic C7. Nối với: US-702. Priority: High.

<!-- MO_TA -->
Khách đã đăng nhập gửi được tin nhắn, không gửi được tin trống. Lịch sử vẫn còn sau khi tải lại trang. Khách chưa đăng nhập được yêu cầu đăng nhập.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-704](https://nhom6dacntt.atlassian.net/browse/N7-263) Khách gửi tin nhắn hỗ trợ và lịch sử vẫn còn sau khi tải lại
- [TC-705](https://nhom6dacntt.atlassian.net/browse/N7-264) Khách chưa đăng nhập được yêu cầu đăng nhập để chat
- [TC-710](https://nhom6dacntt.atlassian.net/browse/N7-268) Không gửi được tin nhắn chỉ có khoảng trắng
<!-- HET -->

### [YC-704] Khách nhận tin trả lời mới

Loại: Yêu cầu. Nằm dưới: Epic C7. Nối với: US-702. Priority: Medium.

<!-- MO_TA -->
Tin trả lời tự hiện khi khung chat đang mở. Khi khung chat đóng, nút chat hiện đúng số tin chưa đọc và số này mất khi mở khung chat.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng các ca sau.

- [TC-706](https://nhom6dacntt.atlassian.net/browse/N7-265) CSKH tìm và trả lời khách, khách nhận được ngay
- [TC-707](https://nhom6dacntt.atlassian.net/browse/N7-266) Nút chat hiện đúng số tin chưa đọc khi khung chat đóng
<!-- HET -->

### [YC-705] CSKH xem và trả lời khách

Loại: Yêu cầu. Nằm dưới: Epic C7. Nối với: US-702. Priority: High.

<!-- MO_TA -->
CSKH và admin thấy các cuộc trò chuyện, cuộc mới nhất đứng trước, tìm được theo tên khách và trả lời được từng khách.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng ca sau.

- [TC-706](https://nhom6dacntt.atlassian.net/browse/N7-265) CSKH tìm và trả lời khách, khách nhận được ngay
<!-- HET -->

### [YC-706] Chỉ CSKH và admin vào được trang chat hỗ trợ

Loại: Yêu cầu. Nằm dưới: Epic C7. Nối với: US-702. Priority: High.

<!-- MO_TA -->
Thủ kho và shipper không thấy menu CSKH Chat và mở bằng đường dẫn cũng không đọc được tin nhắn của khách.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-708](https://nhom6dacntt.atlassian.net/browse/N7-267) Thủ kho không đọc được tin nhắn hỗ trợ của khách
- [TC-711](https://nhom6dacntt.atlassian.net/browse/N7-269) Shipper không đọc được tin nhắn hỗ trợ của khách
<!-- HET -->

### [TC-704] Khách gửi tin nhắn hỗ trợ và lịch sử vẫn còn sau khi tải lại

Loại: Ca kiểm thử. Nằm dưới: Epic C7. Nối với: YC-703. Priority: High.

<!-- MO_TA -->
Khách nhắn tin cho bộ phận hỗ trợ. Tin đã gửi phải hiện ngay và vẫn còn sau khi tải lại trang.

Yêu cầu liên quan là YC-703. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com.

#### Dữ liệu

Tin nhắn Shop ơi, đơn 1 bao giờ giao?

#### Các bước

1. Bấm nút chat ở góc dưới bên phải.
2. Nhập tin nhắn, bấm gửi.
3. Nhấn F5, mở lại khung chat.

#### Kết quả mong đợi

Ở bước 2, tin nhắn hiện trong khung chat kèm giờ gửi. Ở bước 3, tin nhắn vẫn còn.
<!-- HET -->

### [TC-705] Khách chưa đăng nhập được yêu cầu đăng nhập để chat

Loại: Ca kiểm thử. Nằm dưới: Epic C7. Nối với: YC-703. Priority: Medium.

<!-- MO_TA -->
Người chưa đăng nhập bấm vào nút chat. Hệ thống phải mời đăng nhập trước khi nhắn tin.

Yêu cầu liên quan là YC-703. Ca có ưu tiên trung bình, thiết kế theo phân quyền.

#### Chuẩn bị

Chưa đăng nhập.

#### Các bước

1. Bấm nút chat ở góc dưới bên phải.

#### Kết quả mong đợi

Ở bước 1, khung chat yêu cầu đăng nhập và có đường dẫn tới trang đăng nhập, không có ô nhập tin nhắn.
<!-- HET -->

### [TC-706] CSKH tìm và trả lời khách, khách nhận được ngay

Loại: Ca kiểm thử. Nằm dưới: Epic C7. Nối với: YC-704, YC-705. Priority: High.

<!-- MO_TA -->
Hai khách cùng nhắn tin, CSKH tìm đúng một người để trả lời. Khách đang mở khung chat phải thấy câu trả lời mà không cần tải lại trang.

Yêu cầu liên quan là YC-704 và YC-705. Ca có ưu tiên cao, thiết kế theo luồng chính.

#### Chuẩn bị

Vừa nạp lại dữ liệu mẫu. Dùng hai trình duyệt.

#### Dữ liệu

Trình duyệt A dùng cskh@gmail.com ở trang quản trị. Trình duyệt B mở trang bán hàng, dùng vip@gmail.com rồi customer@gmail.com. Câu trả lời là "Chào bạn, đơn 1 đang chờ xử lý."

#### Các bước

1. Ở trình duyệt B, đăng nhập vip@gmail.com, gửi một tin. Đăng xuất, đăng nhập customer@gmail.com, gửi một tin và để khung chat mở.
2. Ở trình duyệt A, mở CSKH Chat, xem thứ tự các cuộc trò chuyện.
3. Ở trình duyệt A, gõ customer vào ô tìm khách hàng, chọn Customer Demo.
4. Ở trình duyệt A, gửi câu trả lời.
5. Ở trình duyệt B, chờ vài giây, không tải lại trang.

#### Kết quả mong đợi

Ở bước 2, Customer Demo đứng trước Khách VIP Demo vì nhắn sau. Ở bước 3, chỉ còn Customer Demo, mở ra thấy đúng tin khách vừa gửi. Ở bước 4, câu trả lời hiện trong khung chat. Ở bước 5, khách thấy câu trả lời.
<!-- HET -->

### [TC-707] Nút chat hiện đúng số tin chưa đọc khi khung chat đóng

Loại: Ca kiểm thử. Nằm dưới: Epic C7. Nối với: YC-704. Priority: Medium.

<!-- MO_TA -->
Khách đã đóng khung chat thì CSKH gửi hai tin mới. Nút chat phải hiện đúng số tin chưa đọc.

Yêu cầu liên quan là YC-704. Ca có ưu tiên trung bình, thiết kế theo lớp tương đương.

#### Chuẩn bị

Khách customer@gmail.com đã gửi ít nhất một tin. Dùng hai trình duyệt.

#### Dữ liệu

Trình duyệt A dùng cskh@gmail.com. Trình duyệt B dùng customer@gmail.com. Hai tin nhắn là Tin số 1 và Tin số 2.

#### Các bước

1. Ở trình duyệt B, mở khung chat rồi đóng lại.
2. Ở trình duyệt A, gửi liên tiếp hai tin cho Customer Demo.
3. Ở trình duyệt B, xem nút chat ngay khi tin tới. Không mở khung chat, chờ thêm 10 giây rồi xem lại.
4. Ở trình duyệt B, mở khung chat.

#### Kết quả mong đợi

Ở bước 3, nút chat hiện số 2 và số này vẫn còn sau 10 giây. Ở bước 4, thấy đủ hai tin và số trên nút biến mất.
<!-- HET -->

### [TC-708] Thủ kho không đọc được tin nhắn hỗ trợ của khách

Loại: Ca kiểm thử. Nằm dưới: Epic C7. Nối với: YC-706. Priority: High.

<!-- MO_TA -->
Tin nhắn của khách chỉ dành cho CSKH và admin. Thủ kho không được thấy mục này, và gõ thẳng đường dẫn cũng không đọc được tin.

Yêu cầu liên quan là YC-706. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Đã có ít nhất một khách gửi tin nhắn hỗ trợ. Trang quản trị chưa đăng nhập.

#### Dữ liệu

thukho@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng thukho@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/chat.

#### Kết quả mong đợi

Ở bước 1, không có mục CSKH Chat. Ở bước 2, trang bị chặn hoặc không hiện cuộc trò chuyện nào của khách.
<!-- HET -->

### [TC-710] Không gửi được tin nhắn chỉ có khoảng trắng

Loại: Ca kiểm thử. Nằm dưới: Epic C7. Nối với: YC-703. Priority: High.

<!-- MO_TA -->
Khách chỉ gõ dấu cách vào ô chat rồi bấm gửi. Tin trống không được gửi đi.

Yêu cầu liên quan là YC-703. Ca có ưu tiên cao, thiết kế theo lớp tương đương.

#### Chuẩn bị

Đã đăng nhập bằng customer@gmail.com.

#### Dữ liệu

Ba dấu cách.

#### Các bước

1. Bấm nút chat ở góc dưới bên phải.
2. Nhập ba dấu cách, bấm gửi.

#### Kết quả mong đợi

Ở bước 2, không có tin nhắn mới trong khung chat.
<!-- HET -->

### [TC-711] Shipper không đọc được tin nhắn hỗ trợ của khách

Loại: Ca kiểm thử. Nằm dưới: Epic C7. Nối với: YC-706. Priority: High.

<!-- MO_TA -->
Tin nhắn của khách chỉ dành cho CSKH và admin. Shipper không được thấy mục này, và gõ thẳng đường dẫn cũng không đọc được tin.

Yêu cầu liên quan là YC-706. Ca có ưu tiên cao, thiết kế theo phân quyền.

#### Chuẩn bị

Đã có ít nhất một khách gửi tin nhắn hỗ trợ. Trang quản trị chưa đăng nhập.

#### Dữ liệu

shipper@gmail.com, mật khẩu 123456.

#### Các bước

1. Đăng nhập trang quản trị bằng shipper@gmail.com, xem menu trái.
2. Gõ vào thanh địa chỉ http://localhost:5173/admin/chat.

#### Kết quả mong đợi

Ở bước 1, không có mục CSKH Chat. Ở bước 2, trang bị chặn hoặc không hiện cuộc trò chuyện nào của khách.
<!-- HET -->

### [BUG-24] Số tin chưa đọc trên nút chat tự mất khi khách chưa mở khung chat

Loại: Bug. Nằm dưới: Epic C7. Nối với: TC-707, YC-704. Mức độ: Thấp. Chỉ đẩy khi: tệp kết quả của tôi có ghi BUG-24.

<!-- MO_TA -->
Khách nhận hai tin nhắn mới khi khung chat đang đóng. Nút chat hiện số 2 rồi số này tự mất, nên khách dễ bỏ lỡ tin. Tin nhắn không bị mất.

Mức độ thấp. Bug được tìm thấy khi chạy TC-707, thuộc yêu cầu YC-704.

#### Chuẩn bị

Khách customer@gmail.com đã gửi ít nhất một tin. Dùng hai trình duyệt.

#### Các bước

1. Ở trình duyệt B, khách mở khung chat rồi đóng lại.
2. Ở trình duyệt A, CSKH gửi liên tiếp hai tin cho Customer Demo.
3. Ở trình duyệt B, xem nút chat ngay khi tin tới. Không mở khung chat, chờ thêm 10 giây rồi xem lại.

#### Kết quả thực tế

Nút chat hiện số 2, khoảng 5 giây sau thì số này mất dù khách chưa mở khung chat.

#### Kết quả mong đợi

Nút chat hiện số 2 cho tới khi khách mở khung chat.
<!-- HET -->

