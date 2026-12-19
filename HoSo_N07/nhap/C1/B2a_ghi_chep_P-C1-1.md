---
buoc: B2a
cum: C1
phien: P-C1-1
nguoi_viet: Lê Quang Trường
trang_thai: NHAP
---

# Ghi chép phiên P-C1-1 – Tài khoản phía khách hàng (WebClient)

Hiến chương: `B2a_hien_chuong.md` mục 2.
Ngày chạy: 19/12/2026
Giờ bắt đầu: 17:22 (giờ ghi trong bảng là ước lượng)
Commit OmniMart đang chạy: 10a9fdb (backend có thay đổi cục bộ ở `routes/cart.js`, không thuộc C1)
Trình duyệt: Chrome

Ghi mỗi quan sát một dòng ngay sau thao tác. Quan sát ghi đúng điều thấy (thông báo, số, URL), không ghi "bình thường"/"đúng".
Ảnh lưu ở `HoSo_N07/bang_chung/` với tên `P-C1-1_<số thứ tự>.png`.

| Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh (tên tệp trong HoSo_N07/bang_chung/) |
|---|---|---|---|---|
| 17:22–17:23 | Ý 1: đăng ký `test_c1_01@gmail.com` / 123456, rồi đăng nhập bằng tài khoản đó | Toast "Đăng ký thành công! Vui lòng đăng nhập.", chuyển sang /login. Đăng nhập thành công, vào /. Header không hiện tên người dùng. | Header không cho biết đang đăng nhập bằng ai. | ảnh gốc không lưu; xem P-C1-1_01.png ở phần chụp lại 20:24 |
| 17:23–17:24 | Ý 2: đăng ký với mật khẩu nhập lại khác mật khẩu | Toast đỏ "Mật khẩu xác nhận không khớp", vẫn ở /signup. Không có báo lỗi dưới ô nhập, chỉ có toast. | | ảnh gốc không lưu; xem P-C1-1_02.png ở phần chụp lại 20:24 |
| 17:24–17:26 | Ý 3: đăng ký lại `customer@gmail.com`, sau đó `CUSTOMER@gmail.com` | `customer@gmail.com`: "Email đã tồn tại". `CUSTOMER@gmail.com`: "Tạo tài khoản thất bại", API trả 400 kèm lỗi cơ sở dữ liệu (`users_email_key`). Không có tài khoản mới nào được tạo. | Kiểm tra email trùng không nhất quán giữa chữ hoa và chữ thường. API lộ tên ràng buộc CSDL ra phía client. | ảnh gốc không lưu; xem P-C1-1_03.png ở phần chụp lại 20:24 |
| 17:26–17:40 | Ý 4: đăng ký mật khẩu 1 ký tự, tên chỉ có dấu cách | **Bỏ dở.** Chrome không nhận thao tác nên không gửi được form. Chưa tạo `test_c1_02`, `test_c1_03`. Bỏ qua theo quyết định của người chạy; đã chạy ở phần 17:52. | | xem phần 17:52 |
| 17:40–17:41 | Ý 5: đăng nhập `customer@gmail.com` sai mật khẩu; đăng nhập email chưa đăng ký | Cả hai trường hợp đều hiện cùng một thông báo "Request failed with status code 400". | Thông báo là câu lỗi kỹ thuật tiếng Anh, không nói nguyên nhân. | ảnh gốc không lưu; xem P-C1-1_04.png ở phần chụp lại 20:24 |
| ~17:43 | Ý 6: đăng nhập `locked@gmail.com` / 123456 | "Request failed with status code 403". Không nói tài khoản bị khoá. | Mã lỗi khác ý 5 (403 so với 400), nên phân biệt được tài khoản bị khoá với sai mật khẩu. | ảnh gốc không lưu; xem P-C1-1_05.png ở phần chụp lại 20:24 |
| ~17:44 | Ý 7: đăng nhập `Customer@Gmail.com` / 123456 | "Request failed with status code 400". | Đăng nhập phân biệt chữ hoa trong email. Xem ghi chú bổ sung 2. | ảnh gốc không lưu; xem P-C1-1_06.png ở phần chụp lại 20:24 |
| 17:44–17:46 | Ý 8: đăng nhập `dang@gmail.com` (admin) và `cskh@gmail.com` trên WebClient | Cả hai đều vào trang chủ khách hàng /. Menu giống khách hàng thường, không có lối vào trang quản trị. | Không điều hướng theo vai trò cho admin và CSKH, khác với F6 trong hiến chương. | ảnh gốc không lưu; xem P-C1-1_07.png ở phần chụp lại 20:24 |
| 17:46–17:47 | Ý 9: bấm "Quên mật khẩu?" | Không có phản ứng gì. | Chức năng quên mật khẩu chưa được cài đặt (D7 H-17). | ảnh gốc không lưu; xem P-C1-1_08.png ở phần chụp lại 20:24 |
| 17:47–17:48 | Ý 10: chưa đăng nhập, gõ thẳng http://localhost:5174/profile | Mở được /profile, thấy đủ form và nút "Lưu thay đổi". Phần 2 (đăng xuất rồi bấm Back) chưa làm được vì `test_c1_01` không đăng nhập được nữa (lỗi 400). | Trang /profile không được bảo vệ khi chưa đăng nhập. | ảnh gốc không lưu; xem P-C1-1_09.png, P-C1-1_10.png ở phần chụp lại 20:24 |
| — | Ý 11: sửa hồ sơ (tên trống, điện thoại `abc`, F5) | **Chưa chạy lúc này**, vì cần `test_c1_01`; đã chạy ở phần 17:52. | | xem phần 17:52 |
| — | Ý 12: tải ảnh đại diện, tệp `.txt`, tab "Bảo mật" | **Chưa chạy lúc này**, vì cần `test_c1_01`; đã chạy ở phần 17:52. | | xem phần 17:52 |

## Phần chạy nốt – 19/12/2026, 17:52

**Người thao tác:** Claude, chạy bằng script Selenium trên Chrome (cửa sổ ẩn danh, 1366x900) theo yêu cầu của Trường. Đây không phải thao tác tay. Script: đăng ký lại `test_c1_01` (vì tài khoản cũ đã bị xoá), rồi chạy các ý còn lại. Cột "API" ghi phản hồi mạng mà trình duyệt nhận được.

| Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh |
|---|---|---|---|---|
| 17:52:22 | Ý 4a: đăng ký `test_c1_02@gmail.com`, mật khẩu `1`, nhập lại `1` | Toast "Đăng ký thành công! Vui lòng đăng nhập.", chuyển sang /login. API `POST /auth/register` trả 200. | Mật khẩu 1 ký tự được chấp nhận, không có độ dài tối thiểu. | P-C1-1_11.png |
| 17:52:25 | Ý 4b: đăng ký tên là 3 dấu cách, `test_c1_03@gmail.com` / 123456 | Toast "Đăng ký thành công! Vui lòng đăng nhập.". API trả 200, `"name":""` (tên được lưu thành chuỗi rỗng). | Tên chỉ có dấu cách vượt qua `required` của trình duyệt, tài khoản được tạo với tên rỗng (D7 H-13). | P-C1-1_12.png |
| 17:52:27 | Chuẩn bị: đăng ký lại `test_c1_01@gmail.com` / 123456, tên "Test C1 01" | Toast "Đăng ký thành công! Vui lòng đăng nhập.". API trả 200. | | P-C1-1_13.png |
| 17:52:30 | Ý 10: đăng nhập `test_c1_01` | Vào /. Navbar có nút "Logout". | | P-C1-1_14.png |
| 17:52:31 | Ý 10: mở /profile khi đã đăng nhập | Hiện hồ sơ "Test C1 01". | | P-C1-1_15.png |
| 17:52:33 | Ý 10: bấm "Logout" trên Navbar | Chuyển sang /login. `localStorage` chỉ còn khoá `omnimart_cart` (token và user đã bị xoá). | Giỏ hàng cục bộ vẫn giữ sau khi đăng xuất. | P-C1-1_16.png |
| 17:52:34 | Ý 10: bấm Back của trình duyệt | Về /profile. Navbar hiện "Login / Signup", nhưng trang vẫn hiện hồ sơ "Test C1 01", email `test_c1_01@gmail.com` và nút "Lưu thay đổi". | Sau khi đăng xuất, bấm Back vẫn thấy thông tin của người vừa đăng xuất. | P-C1-1_17.png |
| 17:52:41 | Ý 11a: xoá trống ô "Họ và tên" rồi bấm "Lưu thay đổi" | Trình duyệt hiện bong bóng "Please fill out this field." dưới ô tên. Không có lệnh gọi API. Khi ô tên trống, tên ở thẻ bên trái và chữ cái trong ảnh đại diện cũng biến mất. | Chặn tên trống chỉ nhờ `required` của trình duyệt, thông báo tiếng Anh. | P-C1-1_18.png |
| 17:52:42 | Ý 11b: nhập lại tên "Test C1 01", điện thoại `abc`, bấm "Lưu thay đổi" | Toast "Cập nhật hồ sơ thành công!". API `PUT /user/profile` trả 200, `"phone":"abc"`. | Số điện thoại không được kiểm tra định dạng. | P-C1-1_19.png |
| 17:52:45 | Ý 11c: tải lại trang (F5) | Tên "Test C1 01" còn. Ô "Số điện thoại" trống, dù API vừa lưu `"phone":"abc"`. | Sau khi tải lại, số điện thoại đã lưu không hiện lên form. | P-C1-1_20.png |
| 17:52:47 | Ý 12a: tải ảnh đại diện PNG 8x8 hợp lệ (ô tệp có `accept="image/*"`) | Toast "Cập nhật ảnh đại diện thành công!". API `POST /user/upload-avatar` trả 200, `avatarUrl` đuôi `.png`. | | P-C1-1_21.png |
| 17:52:48 | Ý 12b: chọn tệp `khong_phai_anh.txt` (script gửi thẳng vào ô tệp, tương đương đổi bộ lọc sang "All files") | Lại hiện toast "Cập nhật ảnh đại diện thành công!". API trả 200, `avatarUrl` đuôi `.plain`. Ảnh đại diện bị vỡ, chỉ còn chữ "Avatar". | Máy chủ nhận tệp không phải ảnh làm ảnh đại diện, không giới hạn loại tệp (F11). | P-C1-1_22.png |
| 17:52:49 | Ý 12c: bấm tab "Bảo mật" | Tab được tô sáng, khung nội dung bên phải trống hoàn toàn. | Tab "Bảo mật" không có nội dung, trong khi CNPM có đổi mật khẩu (F12). | P-C1-1_23.png |

## Phần chạy lại ý 1–10 để lấy ảnh – 19/12/2026, 20:24

**Người thao tác:** Claude, script Selenium trên Chrome (ẩn danh, 1366x900), gõ từng ký tự vào ô nhập và bấm nút như người dùng. Mục đích: ảnh của lần chạy 17:22 không được lưu nên chạy lại ý 1–10 để có bằng chứng. Ý 1 dùng `test_c1_04` vì `test_c1_01` đã tồn tại. Kết quả so với lần 17:22 ghi ở cột Nghi vấn.

| Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh |
|---|---|---|---|---|
| 20:24:23 | Ý 1: đăng ký `test_c1_04@gmail.com` / 123456, tên "Test C1 04" | Toast "Đăng ký thành công! Vui lòng đăng nhập.", chuyển sang /login. API trả 200. | Giống lần 17:22. | (không chụp) |
| 20:24:27 | Ý 1: đăng nhập `test_c1_04` | Vào /. Navbar có "Logout", không hiện tên người dùng. | Giống lần 17:22. | P-C1-1_01.png |
| 20:24:32 | Ý 2: đăng ký `test_c1_05@gmail.com`, mật khẩu `123456`, nhập lại `654321` | Toast "Mật khẩu xác nhận không khớp", vẫn ở /signup. Không có lệnh gọi API (chặn ở phía trình duyệt). | Giống lần 17:22. | P-C1-1_02.png |
| 20:24:37 | Ý 3: đăng ký lại `customer@gmail.com` | Toast "Email đã tồn tại". API trả 400 `{"message":"Email đã tồn tại"}`. | | (không chụp) |
| 20:24:42 | Ý 3: đăng ký `CUSTOMER@gmail.com` | Toast "Tạo tài khoản thất bại". API trả 400 kèm `"details":"duplicate key value violates unique constraint \"users_email_key\""`. | Giống lần 17:22: API lộ chi tiết lỗi CSDL. | P-C1-1_03.png |
| 20:24:46 | Ý 5: đăng nhập `test_khongco_c1@gmail.com` / 123456 | "Request failed with status code 400". API trả `{"message":"User not found"}`. | Web hiện cùng câu với sai mật khẩu, nhưng API trả thông điệp khác nhau. | (không chụp) |
| 20:24:50 | Ý 5: đăng nhập `customer@gmail.com` / `sai123` | "Request failed with status code 400". API trả `{"message":"Wrong password"}`. | API cho biết email có tồn tại hay không (dò được tài khoản). | P-C1-1_04.png |
| 20:24:54 | Ý 6: đăng nhập `locked@gmail.com` / 123456 | "Request failed with status code 403". API trả `{"message":"Account locked"}`. | Giống lần 17:22. | P-C1-1_05.png |
| 20:24:58 | Ý 7: đăng nhập `Customer@Gmail.com` / 123456 | "Request failed with status code 400". API trả `{"message":"User not found"}`. | Xác nhận: đăng nhập phân biệt chữ hoa thường trong email. | P-C1-1_06.png |
| 20:25:02 | Ý 8: đăng nhập `dang@gmail.com` (admin) trên WebClient | Vào /, menu khách hàng, có "Logout". Trang tải tin nhắn hỗ trợ của tài khoản admin. | Giống lần 17:22. | P-C1-1_07.png |
| 20:25:06 | Ý 8: đăng nhập `cskh@gmail.com` trên WebClient | Vào /, menu khách hàng. | Giống lần 17:22. | (không chụp) |
| 20:25:09 | Ý 9: bấm "Quên mật khẩu?" | Không có thay đổi trên trang, không có lệnh gọi API, URL vẫn /login. | Giống lần 17:22. | P-C1-1_08.png |
| 20:25:12 | Ý 10: chưa đăng nhập (`localStorage` chỉ còn `omnimart_cart`), gõ thẳng /profile | Trang Hồ sơ mở ra, Navbar hiện "Login / Signup", có menu Hồ sơ cá nhân, Thành viên VIP, Sổ địa chỉ, Đơn hàng của tôi… | Giống lần 17:22. | P-C1-1_09.png |
| 20:25:14 | Ý 10 (thử thêm): vẫn chưa đăng nhập, bấm "Lưu thay đổi" | Không có lệnh gọi API, không có thông báo mới. | Trang không báo cần đăng nhập. | P-C1-1_10.png |

Dữ liệu để lại: `test_c1_04` (seed sau sẽ xoá). `test_c1_05` không được tạo.

Dữ liệu để lại trên CSDL chung (phần 17:52): `test_c1_01` (điện thoại `abc`, ảnh đại diện lỗi), `test_c1_02`, `test_c1_03`. Cả ba sẽ bị `seed_qa.sql` xoá ở lần seed sau. Hai tệp đã tải lên kho `avatars` trên Supabase không bị seed xoá.

Quan sát thêm: trang chủ đang hiện danh mục và sản phẩm có tên dạng dữ liệu kiểm thử (`QA_CAT`, `[QA-TMP]`).

## Ghi chú bổ sung (Claude kiểm tra qua API, không phải trên web, sau phiên)

1. `test_c1_01@gmail.com` không còn trong bảng `users`: API đăng nhập trả 400 "User not found". `seed_qa.sql` dòng 22 xoá mọi tài khoản `test_%`, nên nhiều khả năng có người chạy lại seed trong lúc phiên đang chạy. Chưa xác nhận được ai chạy. Đây là vấn đề môi trường dùng chung, không phải lỗi sản phẩm.
2. Ý 7: `customer@gmail.com` / 123456 đăng nhập được (lần chạy TC-000 trước phiên), còn `Customer@Gmail.com` / 123456 bị API trả 400 "User not found". Vậy đăng nhập so khớp email phân biệt chữ hoa thường, đúng như mã `auth.js:16-23`.

Thời lượng thực tế: khoảng 26 phút (17:22–17:48), cộng phần chạy nốt bằng script lúc 17:52 (khoảng 1 phút) và phần chạy lại lấy ảnh lúc 20:24 (khoảng 1 phút). Đã phủ đủ 12 ý.
Ảnh: P-C1-1_01 đến P-C1-1_10 chụp ở lần chạy lại 20:24; P-C1-1_11 đến P-C1-1_23 chụp ở phần chạy nốt 17:52. Ảnh của lần chạy 17:22 không được lưu.
