# Yêu cầu

Bộ này có 23 User Story và 53 yêu cầu. Mỗi yêu cầu nói người dùng làm gì và nhìn thấy gì trên màn hình.

## C1. Tài khoản và phân quyền

### US-101. Là khách, tôi muốn đăng ký tài khoản để mua hàng

#### YC-101. Khách đăng ký tài khoản mới

Khách nhập họ tên, email, mật khẩu và xác nhận mật khẩu hợp lệ rồi bấm Tạo tài khoản. Hệ thống báo đăng ký thành công, chuyển sang trang đăng nhập và tài khoản mới đăng nhập được ngay với vai khách hàng.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-114](https://nhom6dacntt.atlassian.net/browse/N7-276) Đăng ký tài khoản mới thành công
- [TC-803](https://nhom6dacntt.atlassian.net/browse/N7-277) Luồng tài khoản: đăng ký, sửa hồ sơ, được cấp vai CSKH

#### YC-102. Trang đăng ký kiểm tra dữ liệu nhập

Trang đăng ký từ chối khi xác nhận mật khẩu không khớp, khi họ tên chỉ gồm khoảng trắng hoặc khi mật khẩu ngắn hơn độ dài tối thiểu. Người dùng ở lại trang đăng ký và thấy lý do.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-101](https://nhom6dacntt.atlassian.net/browse/N7-273) Không đăng ký được khi xác nhận mật khẩu không khớp
- [TC-102](https://nhom6dacntt.atlassian.net/browse/N7-274) Không đăng ký được khi họ tên chỉ có khoảng trắng
- [TC-103](https://nhom6dacntt.atlassian.net/browse/N7-275) Không đăng ký được với mật khẩu quá ngắn

### US-102. Là người dùng, tôi muốn đăng nhập và đăng xuất để dùng đúng tài khoản của mình

#### YC-103. Email không phân biệt chữ hoa, chữ thường

Mỗi email chỉ có một tài khoản. Viết hoa hay viết thường đều được coi là cùng một email, cả khi đăng ký và khi đăng nhập.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-104](https://nhom6dacntt.atlassian.net/browse/N7-283) Không đăng ký được bằng email đã có, viết khác chữ hoa
- [TC-105](https://nhom6dacntt.atlassian.net/browse/N7-284) Đăng nhập được khi gõ email có chữ hoa

#### YC-104. Đăng nhập và đăng xuất

Nhập đúng email và mật khẩu thì vào trang chủ và thấy nút Logout. Bấm Logout thì về trang đăng nhập và không vào được trang Hồ sơ nữa.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-115](https://nhom6dacntt.atlassian.net/browse/N7-287) Đăng nhập thành công bằng email và mật khẩu đúng
- [TC-116](https://nhom6dacntt.atlassian.net/browse/N7-288) Đăng xuất rồi thì không vào được trang Hồ sơ
- [TC-803](https://nhom6dacntt.atlassian.net/browse/N7-277) Luồng tài khoản: đăng ký, sửa hồ sơ, được cấp vai CSKH

#### YC-105. Từ chối đăng nhập khi sai thông tin hoặc tài khoản bị khoá

Sai mật khẩu, email chưa đăng ký hoặc tài khoản bị khoá thì không đăng nhập được. Trang đăng nhập báo lý do bằng câu mà người dùng bình thường hiểu được.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-106](https://nhom6dacntt.atlassian.net/browse/N7-285) Đăng nhập sai mật khẩu thì bị từ chối và được báo rõ
- [TC-107](https://nhom6dacntt.atlassian.net/browse/N7-286) Tài khoản bị khoá không đăng nhập được
- [TC-119](https://nhom6dacntt.atlassian.net/browse/N7-289) Đăng nhập bằng email chưa đăng ký thì bị từ chối và được báo rõ

### US-103. Là khách hàng, tôi muốn cập nhật hồ sơ và mật khẩu để thông tin luôn đúng

#### YC-106. Khách hàng sửa hồ sơ và ảnh đại diện

Khách hàng sửa được họ tên và số điện thoại ở trang Hồ sơ, không sửa được email. Số điện thoại chỉ nhận chữ số, họ tên không được để trống. Khách hàng đổi được ảnh đại diện nhưng chỉ nhận tệp ảnh. Thông tin đã lưu vẫn còn sau khi tải lại trang.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng các ca sau.

- [TC-108](https://nhom6dacntt.atlassian.net/browse/N7-295) Không lưu được hồ sơ có số điện thoại là chữ
- [TC-113](https://nhom6dacntt.atlassian.net/browse/N7-297) Không nhận tệp văn bản làm ảnh đại diện
- [TC-118](https://nhom6dacntt.atlassian.net/browse/N7-298) Đổi ảnh đại diện bằng ảnh hợp lệ, tải lại vẫn còn
- [TC-120](https://nhom6dacntt.atlassian.net/browse/N7-299) Không lưu được hồ sơ khi để trống họ tên, không sửa được email
- [TC-803](https://nhom6dacntt.atlassian.net/browse/N7-277) Luồng tài khoản: đăng ký, sửa hồ sơ, được cấp vai CSKH

#### YC-107. Khách hàng đổi mật khẩu

Tab Bảo mật ở trang Hồ sơ cho khách hàng đổi mật khẩu.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng ca sau.

- [TC-109](https://nhom6dacntt.atlassian.net/browse/N7-296) Khách hàng đổi mật khẩu ở tab Bảo mật

### US-104. Là admin, tôi muốn tìm, khoá và đổi vai người dùng để kiểm soát ai được vào hệ thống

#### YC-108. Admin khoá tài khoản, có hiệu lực ngay

Admin tìm người dùng theo tên hoặc email, bấm khoá hoặc mở khoá. Tài khoản bị khoá không đăng nhập được, và nếu đang mở trang thì cũng không thao tác tiếp được.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-110](https://nhom6dacntt.atlassian.net/browse/N7-305) Tài khoản bị khoá khi đang mở trang thì không thao tác tiếp được
- [TC-117](https://nhom6dacntt.atlassian.net/browse/N7-307) Tài khoản được mở khoá thì đăng nhập lại được

#### YC-109. Admin đổi vai người dùng, có hiệu lực ngay

Admin đổi vai người dùng ngay trên danh sách. Người bị đổi vai chỉ còn dùng được chức năng của vai mới, không phải chờ đăng nhập lại.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-111](https://nhom6dacntt.atlassian.net/browse/N7-306) Shipper bị đổi về khách hàng thì không dùng được cổng shipper nữa
- [TC-803](https://nhom6dacntt.atlassian.net/browse/N7-277) Luồng tài khoản: đăng ký, sửa hồ sơ, được cấp vai CSKH

### US-105. Là nhân viên, tôi muốn chỉ thấy chức năng đúng vai của mình trên trang quản trị

#### YC-110. Trang quản trị hiện menu theo vai

Admin thấy đủ 8 mục: Tổng quan, Khách hàng, Danh mục, Sản phẩm, Đơn hàng, Mã giảm giá, CSKH Chat, Shipper Portal. CSKH thấy Tổng quan, Đơn hàng, CSKH Chat. Thủ kho thấy Tổng quan, Danh mục, Sản phẩm, Đơn hàng. Shipper thấy Tổng quan, Shipper Portal. Khách hàng không vào được trang quản trị.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-112](https://nhom6dacntt.atlassian.net/browse/N7-312) Admin thấy đủ menu ở trang quản trị
- [TC-121](https://nhom6dacntt.atlassian.net/browse/N7-313) CSKH chỉ thấy đúng menu của mình ở trang quản trị
- [TC-122](https://nhom6dacntt.atlassian.net/browse/N7-314) Thủ kho chỉ thấy đúng menu của mình ở trang quản trị
- [TC-123](https://nhom6dacntt.atlassian.net/browse/N7-315) Shipper chỉ thấy đúng menu của mình ở trang quản trị
- [TC-124](https://nhom6dacntt.atlassian.net/browse/N7-316) Khách hàng không đăng nhập được trang quản trị

#### YC-111. Chỉ admin quản lý được người dùng

CSKH, thủ kho và shipper không thấy menu Khách hàng. Mở bằng đường dẫn thì không thấy thông tin của người dùng nào.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-125](https://nhom6dacntt.atlassian.net/browse/N7-317) CSKH không xem được danh sách khách hàng
- [TC-126](https://nhom6dacntt.atlassian.net/browse/N7-318) Thủ kho không xem được danh sách khách hàng
- [TC-127](https://nhom6dacntt.atlassian.net/browse/N7-319) Shipper không xem được danh sách khách hàng

## C2. Sản phẩm và danh mục

### US-201. Là khách, tôi muốn tìm và xem sản phẩm để chọn món cần mua

#### YC-201. Khách xem trang chủ và tìm sản phẩm

Khách chưa đăng nhập vẫn xem được trang chủ, lọc theo danh mục và tìm theo tên. Kết quả chỉ gồm sản phẩm có tên khớp.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-201](https://nhom6dacntt.atlassian.net/browse/N7-146) Tìm sản phẩm theo tên trên trang chủ khi chưa đăng nhập
- [TC-209](https://nhom6dacntt.atlassian.net/browse/N7-149) Tìm từ khoá không có thì không hiện sản phẩm nào
- [TC-212](https://nhom6dacntt.atlassian.net/browse/N7-150) Lọc sản phẩm theo danh mục trên trang chủ
- [TC-805](https://nhom6dacntt.atlassian.net/browse/N7-151) Luồng sản phẩm: thủ kho thêm, khách tìm thấy, thủ kho xoá

#### YC-202. Khách lọc theo danh mục con

Ở trang Categories, khách chọn danh mục cha rồi bật hoặc tắt danh mục con. Danh mục con không có sản phẩm thì hiện 0 sản phẩm kèm thông báo.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng ca sau.

- [TC-202](https://nhom6dacntt.atlassian.net/browse/N7-147) Lọc danh mục con không có sản phẩm rồi bỏ lọc

#### YC-203. Khách xem chi tiết sản phẩm và chọn size

Trang chi tiết hiện tên, ảnh, giá, size, màu và đánh giá. Đổi size thì giá đổi theo giá của size đó.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng ca sau.

- [TC-203](https://nhom6dacntt.atlassian.net/browse/N7-148) Đổi size thì giá đổi theo

### US-202. Là khách, tôi muốn chọn size và số lượng còn hàng để không đặt nhầm hàng đã hết

#### YC-204. Không thêm vào giỏ quá số hàng còn lại

Khách không thêm được size đã hết hàng vào giỏ và không chọn được số lượng lớn hơn số còn lại.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-204](https://nhom6dacntt.atlassian.net/browse/N7-155) Không thêm được size đã hết hàng vào giỏ
- [TC-205](https://nhom6dacntt.atlassian.net/browse/N7-156) Không chọn được số lượng nhiều hơn số còn lại

### US-203. Là admin hoặc thủ kho, tôi muốn quản lý sản phẩm và danh mục để gian hàng luôn đúng

#### YC-205. Quản lý sản phẩm

Admin và thủ kho thêm được sản phẩm có tên, giá, danh mục hợp lệ và xoá được sản phẩm sau khi xác nhận.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-206](https://nhom6dacntt.atlassian.net/browse/N7-163) Không tạo được sản phẩm có giá âm
- [TC-805](https://nhom6dacntt.atlassian.net/browse/N7-151) Luồng sản phẩm: thủ kho thêm, khách tìm thấy, thủ kho xoá

#### YC-206. Quản lý danh mục

Admin và thủ kho xem và thêm được danh mục. Tên danh mục là bắt buộc.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng các ca sau.

- [TC-207](https://nhom6dacntt.atlassian.net/browse/N7-164) Thêm danh mục mới thành công
- [TC-210](https://nhom6dacntt.atlassian.net/browse/N7-166) Không tạo được danh mục khi để trống tên

#### YC-207. Chỉ admin và thủ kho quản lý được sản phẩm, danh mục

CSKH và shipper không thấy menu Sản phẩm, Danh mục. Mở bằng đường dẫn thì không thấy dữ liệu và không thêm được gì.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-208](https://nhom6dacntt.atlassian.net/browse/N7-165) CSKH không quản lý được sản phẩm, danh mục
- [TC-211](https://nhom6dacntt.atlassian.net/browse/N7-167) Shipper không quản lý được sản phẩm, danh mục
- [TC-805](https://nhom6dacntt.atlassian.net/browse/N7-151) Luồng sản phẩm: thủ kho thêm, khách tìm thấy, thủ kho xoá

## C3. Giỏ hàng và đặt hàng

### US-301. Là khách hàng, tôi muốn quản lý giỏ hàng để chuẩn bị đơn

#### YC-301. Quản lý giỏ hàng

Khách hàng thêm sản phẩm theo size vào giỏ, tăng giảm số lượng, xoá sản phẩm. Tạm tính cập nhật ngay.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-301](https://nhom6dacntt.atlassian.net/browse/N7-83) Thêm hai size của cùng một sản phẩm vào giỏ
- [TC-313](https://nhom6dacntt.atlassian.net/browse/N7-87) Tăng giảm số lượng trong giỏ thì tạm tính thay đổi theo
- [TC-314](https://nhom6dacntt.atlassian.net/browse/N7-88) Xoá sản phẩm khỏi giỏ hàng

#### YC-302. Giỏ hàng giữ nguyên khi tải lại và tách riêng từng tài khoản

Tải lại trang thì giỏ vẫn còn. Đăng nhập tài khoản khác thì không thấy hàng trong giỏ của người trước.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng các ca sau.

- [TC-302](https://nhom6dacntt.atlassian.net/browse/N7-84) Tải lại trang thì giỏ hàng vẫn còn
- [TC-303](https://nhom6dacntt.atlassian.net/browse/N7-85) Tài khoản khác đăng nhập không thấy giỏ hàng của người trước

#### YC-303. Phải đăng nhập mới được mua hàng

Khách chưa đăng nhập bấm mua hoặc mở trang thanh toán thì được yêu cầu đăng nhập và chuyển tới trang đăng nhập.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-304](https://nhom6dacntt.atlassian.net/browse/N7-86) Khách chưa đăng nhập bấm mua hàng thì được yêu cầu đăng nhập
- [TC-317](https://nhom6dacntt.atlassian.net/browse/N7-89) Khách chưa đăng nhập không mở được trang thanh toán

### US-302. Là khách hàng, tôi muốn chọn hoặc thêm địa chỉ để nhận hàng đúng nơi

#### YC-304. Chọn và thêm địa chỉ giao hàng

Trang thanh toán chọn sẵn địa chỉ mặc định và cho chọn địa chỉ khác. Khách thêm được địa chỉ mới, địa chỉ đó được chọn ngay và còn khi mở lại trang.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-305](https://nhom6dacntt.atlassian.net/browse/N7-94) Trang thanh toán chọn sẵn địa chỉ mặc định và đổi được địa chỉ
- [TC-306](https://nhom6dacntt.atlassian.net/browse/N7-95) Thêm địa chỉ giao hàng đầu tiên

#### YC-305. Kiểm tra địa chỉ nhập vào

Họ tên, số điện thoại và địa chỉ là bắt buộc. Hệ thống không nhận nội dung toàn khoảng trắng hoặc số điện thoại có chữ.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-307](https://nhom6dacntt.atlassian.net/browse/N7-96) Không lưu được địa chỉ toàn khoảng trắng
- [TC-308](https://nhom6dacntt.atlassian.net/browse/N7-97) Không lưu được địa chỉ có số điện thoại là chữ

### US-303. Là khách hàng, tôi muốn thấy đúng phí vận chuyển và tổng tiền trước khi đặt

#### YC-306. Phí vận chuyển theo ngưỡng 500.000₫

Tạm tính sau ưu đãi VIP từ 500.000₫ trở lên thì miễn phí vận chuyển. Dưới 500.000₫ thì phí là 30.000₫.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-309](https://nhom6dacntt.atlassian.net/browse/N7-102) Đơn ngay dưới 500.000₫ thì tính phí vận chuyển 30.000₫
- [TC-316](https://nhom6dacntt.atlassian.net/browse/N7-103) Phí vận chuyển ở giỏ hàng khớp với trang thanh toán
- [TC-318](https://nhom6dacntt.atlassian.net/browse/N7-104) Đơn đúng 500.000₫ thì được miễn phí vận chuyển
- [TC-319](https://nhom6dacntt.atlassian.net/browse/N7-105) Đơn ngay trên 500.000₫ thì được miễn phí vận chuyển
- [TC-604](https://nhom6dacntt.atlassian.net/browse/N7-242) Đơn VIP có giá sau ưu đãi ngay dưới 500.000₫ thì tính phí vận chuyển
- [TC-609](https://nhom6dacntt.atlassian.net/browse/N7-244) Đơn VIP có giá sau ưu đãi đúng 500.000₫ thì được miễn phí vận chuyển
- [TC-610](https://nhom6dacntt.atlassian.net/browse/N7-245) Đơn VIP có giá sau ưu đãi ngay trên 500.000₫ thì được miễn phí vận chuyển

#### YC-307. Tổng tiền đúng và khớp với đơn đã đặt

Tổng thanh toán bằng tạm tính trừ ưu đãi VIP, trừ mã giảm giá, cộng phí vận chuyển và không âm. Đơn trong trang Đơn hàng phải có cùng tổng tiền với trang thanh toán.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-309](https://nhom6dacntt.atlassian.net/browse/N7-102) Đơn ngay dưới 500.000₫ thì tính phí vận chuyển 30.000₫
- [TC-316](https://nhom6dacntt.atlassian.net/browse/N7-103) Phí vận chuyển ở giỏ hàng khớp với trang thanh toán
- [TC-318](https://nhom6dacntt.atlassian.net/browse/N7-104) Đơn đúng 500.000₫ thì được miễn phí vận chuyển
- [TC-319](https://nhom6dacntt.atlassian.net/browse/N7-105) Đơn ngay trên 500.000₫ thì được miễn phí vận chuyển
- [TC-801](https://nhom6dacntt.atlassian.net/browse/N7-41) Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá
- [TC-804](https://nhom6dacntt.atlassian.net/browse/N7-106) Luồng mã giảm giá: admin tạo mã, khách dùng mã, admin xoá mã

### US-304. Là khách hàng, tôi muốn đặt hàng thành công hoặc được báo rõ vì sao không đặt được

#### YC-308. Đặt hàng bằng COD hoặc chuyển khoản

Chọn chuyển khoản thì trang hiện thông tin tài khoản ngân hàng. Bấm Xác nhận Đặt hàng thì hệ thống báo thành công, làm trống giỏ và chuyển tới trang Đơn hàng. Đơn mới ở trạng thái Đang xử lý và chi tiết đơn hiện đúng địa chỉ, hình thức thanh toán đã chọn.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-310](https://nhom6dacntt.atlassian.net/browse/N7-112) Đặt hàng chuyển khoản, chi tiết đơn hiện đúng thông tin đã chọn
- [TC-801](https://nhom6dacntt.atlassian.net/browse/N7-41) Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá

#### YC-309. Không đặt được khi thiếu địa chỉ

Chưa có địa chỉ giao hàng thì không đặt được đơn. Trang báo rõ lý do và không có đơn mới.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng ca sau.

- [TC-311](https://nhom6dacntt.atlassian.net/browse/N7-113) Không đặt được hàng khi chưa có địa chỉ

#### YC-310. Kiểm tra và trừ tồn kho khi đặt hàng

Không đặt được quá số hàng còn lại. Đặt thành công thì số tồn giảm đúng bằng số đã mua.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-312](https://nhom6dacntt.atlassian.net/browse/N7-114) Không đặt được quá số hàng còn lại
- [TC-315](https://nhom6dacntt.atlassian.net/browse/N7-115) Đặt hàng thành công thì số tồn giảm đúng số đã mua

## C4. Mã giảm giá

### US-401. Là khách, tôi muốn xem các mã giảm giá đang dùng được

#### YC-401. Xem danh sách mã giảm giá

Mọi khách xem được trang Mã Giảm Giá. Trang chỉ hiện mã còn hạn, kèm phần trăm giảm, điều kiện và nút Sao chép.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng ca sau.

- [TC-401](https://nhom6dacntt.atlassian.net/browse/N7-171) Khách xem mã giảm giá còn hạn và sao chép mã

### US-402. Là khách hàng, tôi muốn áp mã giảm giá để trả ít tiền hơn

#### YC-402. Áp mã giảm giá hợp lệ

Mã không phân biệt chữ hoa, chữ thường. Số tiền giảm tính theo phần trăm trên tiền hàng, không vượt mức giảm tối đa và không trừ vào phí vận chuyển.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-402](https://nhom6dacntt.atlassian.net/browse/N7-176) Áp mã giảm 10%, gõ chữ thường vẫn nhận
- [TC-408](https://nhom6dacntt.atlassian.net/browse/N7-179) Mã có mức giảm tối đa thì không giảm quá mức đó
- [TC-409](https://nhom6dacntt.atlassian.net/browse/N7-180) Mã giảm 100% không trừ vào phí vận chuyển
- [TC-410](https://nhom6dacntt.atlassian.net/browse/N7-181) Áp được mã khi đơn vừa đủ giá trị tối thiểu
- [TC-804](https://nhom6dacntt.atlassian.net/browse/N7-106) Luồng mã giảm giá: admin tạo mã, khách dùng mã, admin xoá mã

#### YC-403. Từ chối mã giảm giá không đủ điều kiện

Mã không tồn tại, hết hạn hoặc đơn chưa đủ giá trị tối thiểu thì không được áp. Trang báo rõ lý do và tổng tiền không đổi.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-403](https://nhom6dacntt.atlassian.net/browse/N7-177) Không áp được mã khi đơn chưa đủ giá trị tối thiểu
- [TC-404](https://nhom6dacntt.atlassian.net/browse/N7-178) Không áp được mã đã hết hạn
- [TC-410](https://nhom6dacntt.atlassian.net/browse/N7-181) Áp được mã khi đơn vừa đủ giá trị tối thiểu
- [TC-411](https://nhom6dacntt.atlassian.net/browse/N7-182) Không áp được mã không tồn tại

### US-403. Là admin, tôi muốn tạo và xoá mã giảm giá để chạy khuyến mại

#### YC-404. Admin tạo và xoá mã giảm giá

Admin thấy tất cả mã, kể cả mã hết hạn. Mã mới tạo hiện cho khách, mã đã xoá thì khách không còn dùng được.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng ca sau.

- [TC-804](https://nhom6dacntt.atlassian.net/browse/N7-106) Luồng mã giảm giá: admin tạo mã, khách dùng mã, admin xoá mã

#### YC-405. Kiểm tra dữ liệu khi tạo mã giảm giá

Phần trăm giảm phải từ 1 đến 100 và mã không được trùng. Nhập sai thì mã không được tạo và trang báo rõ sai ở đâu.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-405](https://nhom6dacntt.atlassian.net/browse/N7-189) Không tạo được mã giảm giá 0%
- [TC-406](https://nhom6dacntt.atlassian.net/browse/N7-190) Không tạo được mã giảm giá trùng
- [TC-412](https://nhom6dacntt.atlassian.net/browse/N7-192) Không tạo được mã giảm giá 101%
- [TC-413](https://nhom6dacntt.atlassian.net/browse/N7-193) Không tạo được mã giảm giá 150%

#### YC-406. Chỉ admin quản lý mã giảm giá

Các vai khác không thấy menu Mã giảm giá. Mở bằng đường dẫn thì không thấy mã nào và không thêm được mã.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-407](https://nhom6dacntt.atlassian.net/browse/N7-191) Thủ kho không quản lý được mã giảm giá
- [TC-414](https://nhom6dacntt.atlassian.net/browse/N7-194) CSKH không quản lý được mã giảm giá
- [TC-415](https://nhom6dacntt.atlassian.net/browse/N7-195) Shipper không quản lý được mã giảm giá

## C5. Vòng đời đơn hàng

### US-501. Là khách hàng, tôi muốn xem và huỷ đơn của mình

#### YC-501. Khách hàng xem danh sách và chi tiết đơn

Khách hàng thấy các đơn của mình với mã, ngày đặt, trạng thái, tổng tiền. Chi tiết đơn hiện sản phẩm, size, số lượng, đơn giá, và các dòng tiền cộng lại đúng bằng tổng cộng.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-501](https://nhom6dacntt.atlassian.net/browse/N7-15) Khách hàng xem danh sách đơn của mình
- [TC-502](https://nhom6dacntt.atlassian.net/browse/N7-16) Chi tiết đơn hiện đủ thông tin và các dòng tiền cộng đúng

#### YC-502. Khách hàng chỉ xem được đơn của mình

Chưa đăng nhập thì không xem được đơn nào. Đã đăng nhập thì không xem được đơn của người khác, kể cả khi mở bằng đường dẫn.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-503](https://nhom6dacntt.atlassian.net/browse/N7-17) Không xem được đơn hàng khi chưa đăng nhập
- [TC-513](https://nhom6dacntt.atlassian.net/browse/N7-19) Không xem được đơn hàng của người khác

#### YC-503. Khách hàng huỷ đơn đang xử lý

Khách hàng huỷ được đơn Đang xử lý sau khi xác nhận. Đơn Đang giao, Hoàn thành, Đã hủy không có nút huỷ.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-504](https://nhom6dacntt.atlassian.net/browse/N7-18) Không có nút huỷ ở đơn đang giao, đã hoàn thành, đã huỷ
- [TC-802](https://nhom6dacntt.atlassian.net/browse/N7-20) Luồng huỷ đơn: khách huỷ, shipper và admin đều thấy

### US-502. Là nhân viên, tôi muốn xem và chuyển trạng thái đơn để xử lý đơn hàng

#### YC-504. Nhân viên xem và tìm đơn

Admin, CSKH, thủ kho thấy đơn của mọi khách và tìm được theo mã đơn hoặc tên khách, không phân biệt chữ hoa, chữ thường. Shipper không thấy menu Đơn hàng, mở bằng đường dẫn thì không thấy đơn nào.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng các ca sau.

- [TC-505](https://nhom6dacntt.atlassian.net/browse/N7-25) Admin xem đơn của mọi khách và tìm đơn
- [TC-514](https://nhom6dacntt.atlassian.net/browse/N7-29) CSKH và thủ kho xem được đơn của mọi khách
- [TC-520](https://nhom6dacntt.atlassian.net/browse/N7-33) Shipper không xem được trang quản lý đơn hàng

#### YC-505. Trạng thái đơn chỉ đi tới, không đi lùi

Admin, CSKH và thủ kho chuyển được trạng thái đơn. Đơn chờ xử lý chuyển sang đang giao hoặc huỷ. Đơn đang giao chuyển sang hoàn thành hoặc huỷ. Đơn đã hoàn thành hoặc đã huỷ thì không đổi được nữa, kể cả khi thao tác từ trang mở từ trước.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-506](https://nhom6dacntt.atlassian.net/browse/N7-26) Admin chuyển đơn sang đang giao rồi hoàn thành
- [TC-507](https://nhom6dacntt.atlassian.net/browse/N7-27) Không huỷ được đơn đã hoàn thành từ trang mở từ trước
- [TC-510](https://nhom6dacntt.atlassian.net/browse/N7-28) Shipper không hoàn tất được đơn admin vừa huỷ
- [TC-515](https://nhom6dacntt.atlassian.net/browse/N7-30) Admin huỷ đơn đang chờ xử lý
- [TC-518](https://nhom6dacntt.atlassian.net/browse/N7-31) CSKH chuyển được trạng thái đơn
- [TC-519](https://nhom6dacntt.atlassian.net/browse/N7-32) Thủ kho chuyển được trạng thái đơn

### US-503. Là shipper, tôi muốn nhận và hoàn tất đơn giao

#### YC-506. Shipper nhận đơn đang chờ

Shipper thấy các đơn chờ nhận kèm người nhận, địa chỉ, tổng tiền. Mỗi đơn chỉ một shipper nhận được. Đơn đã huỷ thì không nhận được.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-508](https://nhom6dacntt.atlassian.net/browse/N7-39) Hai shipper cùng bấm nhận một đơn thì chỉ một người nhận được
- [TC-509](https://nhom6dacntt.atlassian.net/browse/N7-40) Shipper không nhận được đơn khách vừa huỷ
- [TC-801](https://nhom6dacntt.atlassian.net/browse/N7-41) Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá
- [TC-802](https://nhom6dacntt.atlassian.net/browse/N7-20) Luồng huỷ đơn: khách huỷ, shipper và admin đều thấy

#### YC-507. Shipper hoàn tất đơn mình đang giao

Shipper bấm Đã giao thành công thì đơn chuyển sang Hoàn thành ở phía khách và admin. Đơn đã huỷ thì không hoàn tất được.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-510](https://nhom6dacntt.atlassian.net/browse/N7-28) Shipper không hoàn tất được đơn admin vừa huỷ
- [TC-801](https://nhom6dacntt.atlassian.net/browse/N7-41) Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá

### US-504. Là nhân viên, tôi muốn xem trang Tổng quan để nắm tình hình đơn hàng

#### YC-508. Trang Tổng quan hiện đúng số liệu

Trang Tổng quan hiện doanh thu, tổng đơn, đơn chờ xử lý, đơn thành công và biểu đồ 7 ngày. Các số này phải khớp với danh sách đơn hàng. Doanh thu là tổng tiền của các đơn đã hoàn thành, không tính đơn huỷ.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng các ca sau.

- [TC-511](https://nhom6dacntt.atlassian.net/browse/N7-46) Số liệu trang Tổng quan khớp với danh sách đơn
- [TC-802](https://nhom6dacntt.atlassian.net/browse/N7-20) Luồng huỷ đơn: khách huỷ, shipper và admin đều thấy

#### YC-509. Chỉ admin thấy doanh thu

CSKH, thủ kho và shipper mở được trang Tổng quan nhưng không thấy số doanh thu và biểu đồ doanh thu.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-512](https://nhom6dacntt.atlassian.net/browse/N7-47) CSKH không thấy doanh thu
- [TC-516](https://nhom6dacntt.atlassian.net/browse/N7-48) Thủ kho không thấy doanh thu
- [TC-517](https://nhom6dacntt.atlassian.net/browse/N7-49) Shipper không thấy doanh thu

## C6. Thành viên VIP

### US-601. Là khách hàng, tôi muốn nâng cấp VIP để hưởng ưu đãi

#### YC-601. Nâng cấp VIP 30 ngày

Khách hàng nâng cấp ở tab Thành viên VIP. Hạn VIP là 30 ngày kể từ ngày nâng cấp và vẫn còn sau khi tải lại trang.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-606](https://nhom6dacntt.atlassian.net/browse/N7-235) Nâng cấp VIP thành công, hạn dùng 30 ngày
- [TC-806](https://nhom6dacntt.atlassian.net/browse/N7-238) Luồng VIP: nâng cấp, thấy giá VIP, đặt hàng theo giá VIP

#### YC-602. Khu vực ưu đãi và giá dành cho VIP

VIP còn hạn xem được trang Special Offers và thấy Giá VIP của bạn ở trang sản phẩm. Khách chưa đăng nhập và khách thường thấy trang ưu đãi bị khoá.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-601](https://nhom6dacntt.atlassian.net/browse/N7-232) Khách chưa đăng nhập không xem được khu ưu đãi VIP
- [TC-607](https://nhom6dacntt.atlassian.net/browse/N7-236) Khách thường không xem được khu ưu đãi VIP
- [TC-608](https://nhom6dacntt.atlassian.net/browse/N7-237) Khách VIP xem được khu ưu đãi và giá VIP
- [TC-806](https://nhom6dacntt.atlassian.net/browse/N7-238) Luồng VIP: nâng cấp, thấy giá VIP, đặt hàng theo giá VIP

#### YC-603. VIP hết hạn thì không còn ưu đãi

Tài khoản hết hạn VIP trở về như khách thường ở trang Hồ sơ, Special Offers, trang sản phẩm và trang thanh toán.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-602](https://nhom6dacntt.atlassian.net/browse/N7-233) VIP hết hạn không còn thấy ưu đãi VIP
- [TC-603](https://nhom6dacntt.atlassian.net/browse/N7-234) VIP hết hạn đặt hàng theo giá thường

### US-602. Là thành viên VIP, tôi muốn được tính đúng giá VIP khi thanh toán

#### YC-604. Tính đúng giá VIP khi thanh toán

VIP còn hạn được trừ ưu đãi VIP ở trang thanh toán. Tổng tiền phải khớp với đơn đã đặt.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-603](https://nhom6dacntt.atlassian.net/browse/N7-234) VIP hết hạn đặt hàng theo giá thường
- [TC-604](https://nhom6dacntt.atlassian.net/browse/N7-242) Đơn VIP có giá sau ưu đãi ngay dưới 500.000₫ thì tính phí vận chuyển
- [TC-605](https://nhom6dacntt.atlassian.net/browse/N7-243) VIP mua sản phẩm không có giá VIP, tổng thanh toán bằng tổng của đơn
- [TC-609](https://nhom6dacntt.atlassian.net/browse/N7-244) Đơn VIP có giá sau ưu đãi đúng 500.000₫ thì được miễn phí vận chuyển
- [TC-610](https://nhom6dacntt.atlassian.net/browse/N7-245) Đơn VIP có giá sau ưu đãi ngay trên 500.000₫ thì được miễn phí vận chuyển
- [TC-611](https://nhom6dacntt.atlassian.net/browse/N7-246) VIP mua size có giá riêng, tổng thanh toán bằng tổng của đơn
- [TC-806](https://nhom6dacntt.atlassian.net/browse/N7-238) Luồng VIP: nâng cấp, thấy giá VIP, đặt hàng theo giá VIP

## C7. Đánh giá và chat hỗ trợ

### US-701. Là khách hàng, tôi muốn đánh giá sản phẩm đã nhận

#### YC-701. Đánh giá sản phẩm trong đơn đã hoàn thành

Chỉ đơn Hoàn thành mới có nút Viết đánh giá. Đánh giá gửi xong hiện công khai ở trang sản phẩm.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-701](https://nhom6dacntt.atlassian.net/browse/N7-251) Chỉ đơn hoàn thành mới có nút Viết đánh giá
- [TC-801](https://nhom6dacntt.atlassian.net/browse/N7-41) Luồng mua hàng trọn vẹn: đặt hàng, giao hàng, hoàn thành, đánh giá

#### YC-702. Kiểm tra nội dung đánh giá

Nhận xét không được trống hoặc toàn khoảng trắng. Mỗi sản phẩm trong một đơn chỉ đánh giá một lần.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-702](https://nhom6dacntt.atlassian.net/browse/N7-252) Không gửi được đánh giá khi để trống nhận xét
- [TC-703](https://nhom6dacntt.atlassian.net/browse/N7-253) Mỗi sản phẩm trong đơn chỉ đánh giá được một lần
- [TC-709](https://nhom6dacntt.atlassian.net/browse/N7-254) Không gửi được đánh giá chỉ có khoảng trắng

### US-702. Là khách hàng, tôi muốn chat với bộ phận hỗ trợ và được trả lời

#### YC-703. Khách hàng chat với bộ phận hỗ trợ

Khách đã đăng nhập gửi được tin nhắn, không gửi được tin trống. Lịch sử vẫn còn sau khi tải lại trang. Khách chưa đăng nhập được yêu cầu đăng nhập.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-704](https://nhom6dacntt.atlassian.net/browse/N7-263) Khách gửi tin nhắn hỗ trợ và lịch sử vẫn còn sau khi tải lại
- [TC-705](https://nhom6dacntt.atlassian.net/browse/N7-264) Khách chưa đăng nhập được yêu cầu đăng nhập để chat
- [TC-710](https://nhom6dacntt.atlassian.net/browse/N7-268) Không gửi được tin nhắn chỉ có khoảng trắng

#### YC-704. Khách nhận tin trả lời mới

Tin trả lời tự hiện khi khung chat đang mở. Khi khung chat đóng, nút chat hiện đúng số tin chưa đọc và số này mất khi mở khung chat.

Yêu cầu này có ưu tiên trung bình, được kiểm tra bằng các ca sau.

- [TC-706](https://nhom6dacntt.atlassian.net/browse/N7-265) CSKH tìm và trả lời khách, khách nhận được ngay
- [TC-707](https://nhom6dacntt.atlassian.net/browse/N7-266) Nút chat hiện đúng số tin chưa đọc khi khung chat đóng

#### YC-705. CSKH xem và trả lời khách

CSKH và admin thấy các cuộc trò chuyện, cuộc mới nhất đứng trước, tìm được theo tên khách và trả lời được từng khách.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng ca sau.

- [TC-706](https://nhom6dacntt.atlassian.net/browse/N7-265) CSKH tìm và trả lời khách, khách nhận được ngay

#### YC-706. Chỉ CSKH và admin vào được trang chat hỗ trợ

Thủ kho và shipper không thấy menu CSKH Chat và mở bằng đường dẫn cũng không đọc được tin nhắn của khách.

Yêu cầu này có ưu tiên cao, được kiểm tra bằng các ca sau.

- [TC-708](https://nhom6dacntt.atlassian.net/browse/N7-267) Thủ kho không đọc được tin nhắn hỗ trợ của khách
- [TC-711](https://nhom6dacntt.atlassian.net/browse/N7-269) Shipper không đọc được tin nhắn hỗ trợ của khách

## Câu hỏi cần chốt trước khi chạy

### NV-01

Mật khẩu tối thiểu bao nhiêu ký tự? Đặc tả chỉ ghi "đủ độ dài tối thiểu". Đề xuất 6 ký tự, vì mật khẩu mẫu 123456 có 6 ký tự. Câu hỏi này ảnh hưởng đến TC-103 và BUG-02.

### NV-02

Đăng xuất rồi đăng nhập tài khoản khác thì giỏ hàng cũ có được hiện không? Bản yêu cầu cũ chỉ nói giỏ được giữ lại. Đề xuất không, mỗi tài khoản một giỏ. Câu hỏi này ảnh hưởng đến TC-303 và BUG-13.

### NV-04

Số điện thoại cần đúng bao nhiêu chữ số? Đề xuất chỉ nhận chữ số, dài 10 số. Câu hỏi này ảnh hưởng đến TC-108 và TC-308.

### NV-05

VIP còn hạn mà nâng cấp tiếp thì cộng thêm 30 ngày hay tính lại từ hôm nay? Hỏi trước, chưa viết ca. Câu hỏi này chưa có ca kiểm thử.

### NV-06

Khách VIP mua size có giá riêng (size XL 350.000₫) thì được giảm bao nhiêu? Đặc tả chỉ ghi giá VIP chung của sản phẩm. Hiện chỉ kiểm hai tổng tiền phải bằng nhau. Câu hỏi này ảnh hưởng đến TC-611 và BUG-23.

### NV-07

Trang Hồ sơ ghi VIP được giảm giá 10% cho mọi đơn hàng và miễn phí vận chuyển toàn quốc. SRS chỉ ghi VIP được giá ưu đãi, còn miễn phí vận chuyển thì từ 500.000₫ trở lên. Bên nào đúng? Hiện tính phí vận chuyển theo YC-306. Câu hỏi này ảnh hưởng đến TC-604, TC-605, TC-609, TC-610, TC-611 và BUG-23.
