# Yêu cầu

Bộ này có 23 User Story và 53 yêu cầu. Mỗi yêu cầu nói người dùng làm gì và nhìn thấy gì trên màn hình. Nội dung lấy từ tài liệu đặc tả SRS v2.0 và bản yêu cầu cũ của nhóm. Chỗ nào nhóm tự đề xuất thì ghi rõ là cần xác nhận.

## C1. Tài khoản và phân quyền

### US-101. Là khách, tôi muốn đăng ký tài khoản để mua hàng

#### YC-101. Khách đăng ký tài khoản mới

Khách nhập họ tên, email, mật khẩu và xác nhận mật khẩu hợp lệ rồi bấm Tạo tài khoản. Hệ thống báo đăng ký thành công, chuyển sang trang đăng nhập và tài khoản mới đăng nhập được ngay với vai khách hàng.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-114 và TC-803.

#### YC-102. Trang đăng ký kiểm tra dữ liệu nhập

Trang đăng ký từ chối khi xác nhận mật khẩu không khớp, khi họ tên chỉ gồm khoảng trắng hoặc khi mật khẩu ngắn hơn độ dài tối thiểu. Người dùng ở lại trang đăng ký và thấy lý do.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-101, TC-102 và TC-103.

### US-102. Là người dùng, tôi muốn đăng nhập và đăng xuất để dùng đúng tài khoản của mình

#### YC-103. Email không phân biệt chữ hoa, chữ thường

Mỗi email chỉ có một tài khoản. Viết hoa hay viết thường đều được coi là cùng một email, cả khi đăng ký và khi đăng nhập.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-104 và TC-105.

#### YC-104. Đăng nhập và đăng xuất

Nhập đúng email và mật khẩu thì vào trang chủ và thấy nút Logout. Bấm Logout thì về trang đăng nhập và không vào được trang Hồ sơ nữa.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-115, TC-116 và TC-803.

#### YC-105. Từ chối đăng nhập khi sai thông tin hoặc tài khoản bị khoá

Sai mật khẩu, email chưa đăng ký hoặc tài khoản bị khoá thì không đăng nhập được. Trang đăng nhập báo lý do bằng câu mà người dùng bình thường hiểu được.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Việc câu báo phải dễ hiểu là nhóm đề xuất, cần xác nhận. Ca kiểm tra là TC-106, TC-107 và TC-119.

### US-103. Là khách hàng, tôi muốn cập nhật hồ sơ và mật khẩu để thông tin luôn đúng

#### YC-106. Khách hàng sửa hồ sơ và ảnh đại diện

Khách hàng sửa được họ tên và số điện thoại ở trang Hồ sơ, không sửa được email. Số điện thoại chỉ nhận chữ số, họ tên không được để trống. Khách hàng đổi được ảnh đại diện nhưng chỉ nhận tệp ảnh. Thông tin đã lưu vẫn còn sau khi tải lại trang.

Yêu cầu này có ưu tiên trung bình, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Việc chỉ nhận tệp ảnh và giữ thông tin sau khi tải lại trang là nhóm đề xuất, cần xác nhận. Ca kiểm tra là TC-108, TC-113, TC-118, TC-120 và TC-803.

#### YC-107. Khách hàng đổi mật khẩu

Tab Bảo mật ở trang Hồ sơ cho khách hàng đổi mật khẩu.

Yêu cầu này có ưu tiên trung bình, lấy từ SRS v2.0. Ca kiểm tra là TC-109.

### US-104. Là admin, tôi muốn tìm, khoá và đổi vai người dùng để kiểm soát ai được vào hệ thống

#### YC-108. Admin khoá tài khoản, có hiệu lực ngay

Admin tìm người dùng theo tên hoặc email, bấm khoá hoặc mở khoá. Tài khoản bị khoá không đăng nhập được, và nếu đang mở trang thì cũng không thao tác tiếp được.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-110 và TC-117.

#### YC-109. Admin đổi vai người dùng, có hiệu lực ngay

Admin đổi vai người dùng ngay trên danh sách. Người bị đổi vai chỉ còn dùng được chức năng của vai mới, không phải chờ đăng nhập lại.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-111 và TC-803.

### US-105. Là nhân viên, tôi muốn chỉ thấy chức năng đúng vai của mình trên trang quản trị

#### YC-110. Trang quản trị hiện menu theo vai

Admin thấy đủ 8 mục: Tổng quan, Khách hàng, Danh mục, Sản phẩm, Đơn hàng, Mã giảm giá, CSKH Chat, Shipper Portal. CSKH thấy Tổng quan, Đơn hàng, CSKH Chat. Thủ kho thấy Tổng quan, Danh mục, Sản phẩm, Đơn hàng. Shipper thấy Tổng quan, Shipper Portal. Khách hàng không vào được trang quản trị.

Yêu cầu này có ưu tiên cao, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Ca kiểm tra là TC-112, TC-121, TC-122, TC-123 và TC-124.

#### YC-111. Chỉ admin quản lý được người dùng

CSKH, thủ kho và shipper không thấy menu Khách hàng. Mở bằng đường dẫn thì không thấy thông tin của người dùng nào.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-125, TC-126 và TC-127.

## C2. Sản phẩm và danh mục

### US-201. Là khách, tôi muốn tìm và xem sản phẩm để chọn món cần mua

#### YC-201. Khách xem trang chủ và tìm sản phẩm

Khách chưa đăng nhập vẫn xem được trang chủ, lọc theo danh mục và tìm theo tên. Kết quả chỉ gồm sản phẩm có tên khớp.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-201, TC-209, TC-212 và TC-805.

#### YC-202. Khách lọc theo danh mục con

Ở trang Categories, khách chọn danh mục cha rồi bật hoặc tắt danh mục con. Danh mục con không có sản phẩm thì hiện 0 sản phẩm kèm thông báo.

Yêu cầu này có ưu tiên trung bình, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Ca kiểm tra là TC-202.

#### YC-203. Khách xem chi tiết sản phẩm và chọn size

Trang chi tiết hiện tên, ảnh, giá, size, màu và đánh giá. Đổi size thì giá đổi theo giá của size đó.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-203.

### US-202. Là khách, tôi muốn chọn size và số lượng còn hàng để không đặt nhầm hàng đã hết

#### YC-204. Không thêm vào giỏ quá số hàng còn lại

Khách không thêm được size đã hết hàng vào giỏ và không chọn được số lượng lớn hơn số còn lại.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-204 và TC-205.

### US-203. Là admin hoặc thủ kho, tôi muốn quản lý sản phẩm và danh mục để gian hàng luôn đúng

#### YC-205. Quản lý sản phẩm

Admin và thủ kho thêm được sản phẩm có tên, giá, danh mục hợp lệ và xoá được sản phẩm sau khi xác nhận.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-206 và TC-805.

#### YC-206. Quản lý danh mục

Admin và thủ kho xem và thêm được danh mục. Tên danh mục là bắt buộc.

Yêu cầu này có ưu tiên trung bình, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Ca kiểm tra là TC-207 và TC-210.

#### YC-207. Chỉ admin và thủ kho quản lý được sản phẩm, danh mục

CSKH và shipper không thấy menu Sản phẩm, Danh mục. Mở bằng đường dẫn thì không thấy dữ liệu và không thêm được gì.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-208, TC-211 và TC-805.

## C3. Giỏ hàng và đặt hàng

### US-301. Là khách hàng, tôi muốn quản lý giỏ hàng để chuẩn bị đơn

#### YC-301. Quản lý giỏ hàng

Khách hàng thêm sản phẩm theo size vào giỏ, tăng giảm số lượng, xoá sản phẩm. Tạm tính cập nhật ngay.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-301, TC-313 và TC-314.

#### YC-302. Giỏ hàng giữ nguyên khi tải lại và tách riêng từng tài khoản

Tải lại trang thì giỏ vẫn còn. Đăng nhập tài khoản khác thì không thấy hàng trong giỏ của người trước.

Yêu cầu này có ưu tiên trung bình, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Việc tách giỏ theo từng tài khoản là nhóm đề xuất, cần xác nhận. Ca kiểm tra là TC-302 và TC-303.

#### YC-303. Phải đăng nhập mới được mua hàng

Khách chưa đăng nhập bấm mua hoặc mở trang thanh toán thì được yêu cầu đăng nhập và chuyển tới trang đăng nhập.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-304 và TC-317.

### US-302. Là khách hàng, tôi muốn chọn hoặc thêm địa chỉ để nhận hàng đúng nơi

#### YC-304. Chọn và thêm địa chỉ giao hàng

Trang thanh toán chọn sẵn địa chỉ mặc định và cho chọn địa chỉ khác. Khách thêm được địa chỉ mới, địa chỉ đó được chọn ngay và còn khi mở lại trang.

Yêu cầu này có ưu tiên cao, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Ca kiểm tra là TC-305 và TC-306.

#### YC-305. Kiểm tra địa chỉ nhập vào

Họ tên, số điện thoại và địa chỉ là bắt buộc. Hệ thống không nhận nội dung toàn khoảng trắng hoặc số điện thoại có chữ.

Yêu cầu này có ưu tiên cao, là nhóm đề xuất vì SRS v2.0 không ghi, cần xác nhận. Ca kiểm tra là TC-307 và TC-308.

### US-303. Là khách hàng, tôi muốn thấy đúng phí vận chuyển và tổng tiền trước khi đặt

#### YC-306. Phí vận chuyển theo ngưỡng 500.000₫

Tạm tính sau ưu đãi VIP từ 500.000₫ trở lên thì miễn phí vận chuyển. Dưới 500.000₫ thì phí là 30.000₫.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-309, TC-316, TC-318, TC-319, TC-604, TC-609 và TC-610.

#### YC-307. Tổng tiền đúng và khớp với đơn đã đặt

Tổng thanh toán bằng tạm tính trừ ưu đãi VIP, trừ mã giảm giá, cộng phí vận chuyển và không âm. Đơn trong trang Đơn hàng phải có cùng tổng tiền với trang thanh toán.

Yêu cầu này có ưu tiên cao, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Ca kiểm tra là TC-309, TC-316, TC-318, TC-319, TC-801 và TC-804.

### US-304. Là khách hàng, tôi muốn đặt hàng thành công hoặc được báo rõ vì sao không đặt được

#### YC-308. Đặt hàng bằng COD hoặc chuyển khoản

Chọn chuyển khoản thì trang hiện thông tin tài khoản ngân hàng. Bấm Xác nhận Đặt hàng thì hệ thống báo thành công, làm trống giỏ và chuyển tới trang Đơn hàng. Đơn mới ở trạng thái Đang xử lý và chi tiết đơn hiện đúng địa chỉ, hình thức thanh toán đã chọn.

Yêu cầu này có ưu tiên cao, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Việc chi tiết đơn ghi đúng địa chỉ và hình thức thanh toán là nhóm đề xuất, cần xác nhận. Ca kiểm tra là TC-310 và TC-801.

#### YC-309. Không đặt được khi thiếu địa chỉ

Chưa có địa chỉ giao hàng thì không đặt được đơn. Trang báo rõ lý do và không có đơn mới.

Yêu cầu này có ưu tiên cao, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Ca kiểm tra là TC-311.

#### YC-310. Kiểm tra và trừ tồn kho khi đặt hàng

Không đặt được quá số hàng còn lại. Đặt thành công thì số tồn giảm đúng bằng số đã mua.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-312 và TC-315.

## C4. Mã giảm giá

### US-401. Là khách, tôi muốn xem các mã giảm giá đang dùng được

#### YC-401. Xem danh sách mã giảm giá

Mọi khách xem được trang Mã Giảm Giá. Trang chỉ hiện mã còn hạn, kèm phần trăm giảm, điều kiện và nút Sao chép.

Yêu cầu này có ưu tiên trung bình, lấy từ SRS v2.0. Ca kiểm tra là TC-401.

### US-402. Là khách hàng, tôi muốn áp mã giảm giá để trả ít tiền hơn

#### YC-402. Áp mã giảm giá hợp lệ

Mã không phân biệt chữ hoa, chữ thường. Số tiền giảm tính theo phần trăm trên tiền hàng, không vượt mức giảm tối đa và không trừ vào phí vận chuyển.

Yêu cầu này có ưu tiên cao, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Ca kiểm tra là TC-402, TC-408, TC-409, TC-410 và TC-804.

#### YC-403. Từ chối mã giảm giá không đủ điều kiện

Mã không tồn tại, hết hạn hoặc đơn chưa đủ giá trị tối thiểu thì không được áp. Trang báo rõ lý do và tổng tiền không đổi.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-403, TC-404, TC-410 và TC-411.

### US-403. Là admin, tôi muốn tạo và xoá mã giảm giá để chạy khuyến mại

#### YC-404. Admin tạo và xoá mã giảm giá

Admin thấy tất cả mã, kể cả mã hết hạn. Mã mới tạo hiện cho khách, mã đã xoá thì khách không còn dùng được.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-804.

#### YC-405. Kiểm tra dữ liệu khi tạo mã giảm giá

Phần trăm giảm phải từ 1 đến 100 và mã không được trùng. Nhập sai thì mã không được tạo và trang báo rõ sai ở đâu.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-405, TC-406, TC-412 và TC-413.

#### YC-406. Chỉ admin quản lý mã giảm giá

Các vai khác không thấy menu Mã giảm giá. Mở bằng đường dẫn thì không thấy mã nào và không thêm được mã.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-407, TC-414 và TC-415.

## C5. Vòng đời đơn hàng

### US-501. Là khách hàng, tôi muốn xem và huỷ đơn của mình

#### YC-501. Khách hàng xem danh sách và chi tiết đơn

Khách hàng thấy các đơn của mình với mã, ngày đặt, trạng thái, tổng tiền. Chi tiết đơn hiện sản phẩm, size, số lượng, đơn giá, và các dòng tiền cộng lại đúng bằng tổng cộng.

Yêu cầu này có ưu tiên cao, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Việc các dòng tiền cộng đúng bằng tổng cộng là nhóm đề xuất, cần xác nhận. Ca kiểm tra là TC-501 và TC-502.

#### YC-502. Khách hàng chỉ xem được đơn của mình

Chưa đăng nhập thì không xem được đơn nào. Đã đăng nhập thì không xem được đơn của người khác, kể cả khi mở bằng đường dẫn.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-503 và TC-513.

#### YC-503. Khách hàng huỷ đơn đang xử lý

Khách hàng huỷ được đơn Đang xử lý sau khi xác nhận. Đơn Đang giao, Hoàn thành, Đã hủy không có nút huỷ.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-504 và TC-802.

### US-502. Là nhân viên, tôi muốn xem và chuyển trạng thái đơn để xử lý đơn hàng

#### YC-504. Nhân viên xem và tìm đơn

Admin, CSKH, thủ kho thấy đơn của mọi khách và tìm được theo mã đơn hoặc tên khách, không phân biệt chữ hoa, chữ thường. Shipper không thấy menu Đơn hàng, mở bằng đường dẫn thì không thấy đơn nào.

Yêu cầu này có ưu tiên trung bình, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Việc shipper không xem được trang này lấy từ SRS v2.0. Ca kiểm tra là TC-505, TC-514 và TC-520.

#### YC-505. Trạng thái đơn chỉ đi tới, không đi lùi

Admin, CSKH và thủ kho chuyển được trạng thái đơn. Đơn chờ xử lý chuyển sang đang giao hoặc huỷ. Đơn đang giao chuyển sang hoàn thành hoặc huỷ. Đơn đã hoàn thành hoặc đã huỷ thì không đổi được nữa, kể cả khi thao tác từ trang mở từ trước.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-506, TC-507, TC-510, TC-515, TC-518 và TC-519.

### US-503. Là shipper, tôi muốn nhận và hoàn tất đơn giao

#### YC-506. Shipper nhận đơn đang chờ

Shipper thấy các đơn chờ nhận kèm người nhận, địa chỉ, tổng tiền. Mỗi đơn chỉ một shipper nhận được. Đơn đã huỷ thì không nhận được.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-508, TC-509, TC-801 và TC-802.

#### YC-507. Shipper hoàn tất đơn mình đang giao

Shipper bấm Đã giao thành công thì đơn chuyển sang Hoàn thành ở phía khách và admin. Đơn đã huỷ thì không hoàn tất được.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-510 và TC-801.

### US-504. Là nhân viên, tôi muốn xem trang Tổng quan để nắm tình hình đơn hàng

#### YC-508. Trang Tổng quan hiện đúng số liệu

Trang Tổng quan hiện doanh thu, tổng đơn, đơn chờ xử lý, đơn thành công và biểu đồ 7 ngày. Các số này phải khớp với danh sách đơn hàng. Doanh thu là tổng tiền của các đơn đã hoàn thành, không tính đơn huỷ.

Yêu cầu này có ưu tiên trung bình, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Ca kiểm tra là TC-511 và TC-802.

#### YC-509. Chỉ admin thấy doanh thu

CSKH, thủ kho và shipper mở được trang Tổng quan nhưng không thấy số doanh thu và biểu đồ doanh thu.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-512, TC-516 và TC-517.

## C6. Thành viên VIP

### US-601. Là khách hàng, tôi muốn nâng cấp VIP để hưởng ưu đãi

#### YC-601. Nâng cấp VIP 30 ngày

Khách hàng nâng cấp ở tab Thành viên VIP. Hạn VIP là 30 ngày kể từ ngày nâng cấp và vẫn còn sau khi tải lại trang.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-606 và TC-806.

#### YC-602. Khu vực ưu đãi và giá dành cho VIP

VIP còn hạn xem được trang Special Offers và thấy Giá VIP của bạn ở trang sản phẩm. Khách chưa đăng nhập và khách thường thấy trang ưu đãi bị khoá.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-601, TC-607, TC-608 và TC-806.

#### YC-603. VIP hết hạn thì không còn ưu đãi

Tài khoản hết hạn VIP trở về như khách thường ở trang Hồ sơ, Special Offers, trang sản phẩm và trang thanh toán.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-602 và TC-603.

### US-602. Là thành viên VIP, tôi muốn được tính đúng giá VIP khi thanh toán

#### YC-604. Tính đúng giá VIP khi thanh toán

VIP còn hạn được trừ ưu đãi VIP ở trang thanh toán. Tổng tiền phải khớp với đơn đã đặt.

Yêu cầu này có ưu tiên cao, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Ca kiểm tra là TC-603, TC-604, TC-605, TC-609, TC-610, TC-611 và TC-806.

## C7. Đánh giá và chat hỗ trợ

### US-701. Là khách hàng, tôi muốn đánh giá sản phẩm đã nhận

#### YC-701. Đánh giá sản phẩm trong đơn đã hoàn thành

Chỉ đơn Hoàn thành mới có nút Viết đánh giá. Đánh giá gửi xong hiện công khai ở trang sản phẩm.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-701 và TC-801.

#### YC-702. Kiểm tra nội dung đánh giá

Nhận xét không được trống hoặc toàn khoảng trắng. Mỗi sản phẩm trong một đơn chỉ đánh giá một lần.

Yêu cầu này có ưu tiên cao, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Ca kiểm tra là TC-702, TC-703 và TC-709.

### US-702. Là khách hàng, tôi muốn chat với bộ phận hỗ trợ và được trả lời

#### YC-703. Khách hàng chat với bộ phận hỗ trợ

Khách đã đăng nhập gửi được tin nhắn, không gửi được tin trống. Lịch sử vẫn còn sau khi tải lại trang. Khách chưa đăng nhập được yêu cầu đăng nhập.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-704, TC-705 và TC-710.

#### YC-704. Khách nhận tin trả lời mới

Tin trả lời tự hiện khi khung chat đang mở. Khi khung chat đóng, nút chat hiện đúng số tin chưa đọc và số này mất khi mở khung chat.

Yêu cầu này có ưu tiên trung bình, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Ca kiểm tra là TC-706 và TC-707.

#### YC-705. CSKH xem và trả lời khách

CSKH và admin thấy các cuộc trò chuyện, cuộc mới nhất đứng trước, tìm được theo tên khách và trả lời được từng khách.

Yêu cầu này có ưu tiên cao, lấy từ bản yêu cầu cũ của nhóm, SRS v2.0 không ghi chi tiết. Ca kiểm tra là TC-706.

#### YC-706. Chỉ CSKH và admin vào được trang chat hỗ trợ

Thủ kho và shipper không thấy menu CSKH Chat và mở bằng đường dẫn cũng không đọc được tin nhắn của khách.

Yêu cầu này có ưu tiên cao, lấy từ SRS v2.0. Ca kiểm tra là TC-708 và TC-711.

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
