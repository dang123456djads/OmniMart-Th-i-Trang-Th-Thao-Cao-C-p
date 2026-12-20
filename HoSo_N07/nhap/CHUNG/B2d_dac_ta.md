---
buoc: B2d
cum: CHUNG
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DAT
nguoi_ra_soat:
---

# Bản nháp B2d – Đặc tả yêu cầu phần mềm độc lập `[DOC-02]` (SRS v2.0)

---

## Work item – DOC-02

- **Work type:** Tài liệu
- **Summary:** `[DOC-02] Đặc tả yêu cầu phần mềm (SRS) v2.0`
- **Trường = giá trị:** `Loại tài liệu = Đặc tả`; `Assignee = Chí Nguyên`
- **Parent:** —
- **Labels:** —
- **Description:**

 ### 1. Giới thiệu và phạm vi hệ thống
 - **Mục đích tài liệu:** Tài liệu này là bản Đặc tả yêu cầu phần mềm (SRS) độc lập cho hệ thống thương mại điện tử **OmniMart – Thời trang Thể thao Cao cấp** (mô hình Single-Vendor). Tài liệu mô tả các yêu cầu nghiệp vụ, vai trò người dùng, yêu cầu chức năng, yêu cầu phi chức năng và phân quyền để làm chuẩn đối chiếu khách quan cho thiết kế, lập trình và kiểm thử độc lập (theo quy trình Software Engineering chuẩn).
 - **Phạm vi hệ thống trong tài liệu:**
 1. **Cổng Khách hàng (WebClient):** Duyệt sản phẩm, tìm kiếm, lọc danh mục, xem chi tiết biến thể, quản lý danh sách yêu thích, quản lý giỏ hàng, địa chỉ giao hàng, áp dụng mã giảm giá (voucher), đặt hàng, quản lý đơn hàng cá nhân, nâng cấp thành viên VIP, đánh giá sản phẩm và chat hỗ trợ trực tuyến.
 2. **Cổng Quản trị & Giao hàng (WebAdmin & Cổng Shipper):** Quản lý người dùng và phân quyền, quản lý sản phẩm/biến thể/danh mục, quản lý mã giảm giá, xử lý vòng đời đơn hàng, nhận và hoàn tất giao hàng, xem bảng điều khiển tổng quan và phản hồi chat hỗ trợ.
 3. **Dịch vụ nghiệp vụ phía máy chủ (Backend dịch vụ hệ thống):** Đảm bảo toàn vẹn dữ liệu, xác thực, phân quyền theo vai trò (RBAC) và tính toán giá/khuyến mãi/tồn kho phía máy chủ cho mọi thao tác của WebClient và WebAdmin.

 ### 2. Vai trò người dùng và Ma trận phân quyền (RBAC)

 | Vai trò | Mô tả quyền nghiệp vụ chính | Phân hệ liên quan |
 |---|---|---|
 | **Khách chưa đăng nhập** | Duyệt trang chủ, cây danh mục, tìm kiếm, xem chi tiết sản phẩm, xem danh sách voucher công khai, đăng ký tài khoản, đăng nhập. Bị chặn truy cập hồ sơ, giỏ hàng/đặt hàng, áp voucher, đơn hàng, đánh giá, chat hỗ trợ và toàn bộ WebAdmin. | C1, C2, C3, C4 |
 | **Khách hàng (`customer`)** | Toàn bộ quyền của khách chưa đăng nhập + quản lý hồ sơ cá nhân, ảnh đại diện, đổi mật khẩu, xem yêu thích, quản lý giỏ hàng, thêm địa chỉ, áp voucher, đặt hàng, xem/huỷ đơn hàng của chính mình, nâng cấp VIP, đánh giá sản phẩm đã mua hoàn tất, chat hỗ trợ CSKH. Bị chặn truy cập WebAdmin. | C1–C7 |
 | **Thành viên VIP (`VIP`)** | Toàn bộ quyền của `customer` + hưởng giá ưu đãi VIP và trang ưu đãi dành riêng cho VIP trong thời hạn hiệu lực 30 ngày kể từ ngày nâng cấp. Hết hạn quay về giá khách hàng thường. | C3, C6 |
 | **Quản trị viên (`admin`)** | Toàn quyền trên WebAdmin: xem tổng quan doanh thu/đơn hàng, quản lý người dùng (tìm kiếm, khoá/mở khoá, đổi vai trò), quản lý sản phẩm/biến thể/danh mục, quản lý đơn hàng, quản lý voucher (tạo/xoá), phản hồi chat hỗ trợ. | C1, C2, C4, C5, C7 |
 | **Chăm sóc khách hàng (`cskh`)** | Truy cập WebAdmin: xem và cập nhật trạng thái đơn hàng theo luồng cho phép, phản hồi chat hỗ trợ khách hàng. Bị chặn quản lý người dùng, sản phẩm, voucher và số liệu doanh thu quản trị. | C1, C5, C7 |
 | **Thủ kho (`thukho`)** | Truy cập WebAdmin: quản lý sản phẩm, biến thể, tồn kho, danh mục, xem và cập nhật trạng thái đơn hàng theo luồng cho phép. Bị chặn quản lý người dùng, voucher và số liệu doanh thu quản trị. | C1, C2, C5 |
 | **Nhân viên giao hàng (`shipper`)** | Truy cập Cổng Shipper trên WebAdmin: xem đơn hàng chờ giao, nhận giao đơn hàng, hoàn tất giao hàng cho đơn mình đã nhận. Bị chặn quản lý người dùng, sản phẩm, voucher, đơn hàng của shipper khác và số liệu doanh thu quản trị. | C1, C5 |

 ### 3. Cấu trúc phân hệ và phân công kiểm thử

 | Cụm | Tên phân hệ | Khoá Epic | Người phụ trách | Số US | Số YC |
 |---|---|---|---|---:|---:|
 | C1 | Tài khoản & phân quyền | `OMNI-60` | Lê Quang Trường | 5 | 25 |
 | C2 | Sản phẩm, danh mục, yêu thích | `OMNI-61` | Hà Doãn Quân | 5 | 11 |
 | C3 | Giỏ hàng & đặt hàng | `OMNI-62` | Trương Nguyễn Chí Nguyên | 4 | 14 |
 | C4 | Voucher | `OMNI-63` | Hà Doãn Quân | 3 | 8 |
 | C5 | Vòng đời đơn hàng | `OMNI-64` | Đặng Hải Đăng | 6 | 18 |
 | C6 | Thành viên VIP | `OMNI-65` | Nguyễn Phan Anh | 3 | 9 |
 | C7 | Đánh giá & chat hỗ trợ | `OMNI-66` | Nguyễn Phan Anh | 3 | 9 |
 | **Tổng** | | **7 Epic** | **5 thành viên** | **29** | **94** |

 ### 4. Danh sách User Story (29 US · 126 AC · phủ 91/91 YC chức năng & nghiệp vụ)

 | Epic | Mã US (Jira) | Vai trò | Số AC | Yêu cầu (YC) liên kết |
 |---|---|---|---:|---|
 | C1 | `US-101` (`OMNI-319`) | Khách chưa đăng nhập | 5 | `YC-101`, `YC-102`, `YC-103`, `YC-104`, `YC-105` |
 | C1 | `US-102` (`OMNI-320`) | Người dùng đã có tài khoản | 6 | `YC-106`, `YC-107`, `YC-108`, `YC-109`, `YC-110`, `YC-111` |
 | C1 | `US-103` (`OMNI-321`) | `customer` | 5 | `YC-112`, `YC-113`, `YC-114`, `YC-115`, `YC-116` |
 | C1 | `US-104` (`OMNI-322`) | `admin` | 6 | `YC-117`, `YC-118`, `YC-119`, `YC-120`, `YC-121`, `YC-124` |
 | C1 | `US-105` (`OMNI-323`) | Nhân viên nội bộ | 4 | `YC-122`, `YC-123`, `YC-124`, `YC-125` |
 | C2 | `US-201` (`OMNI-110`) | Khách chưa đăng nhập | 4 | `YC-201`, `YC-202`, `YC-203` |
 | C2 | `US-202` (`OMNI-111`) | Khách chưa đăng nhập | 4 | `YC-203`, `YC-204`, `YC-205` |
 | C2 | `US-203` (`OMNI-112`) | `customer` | 3 | `YC-206`, `YC-207` |
 | C2 | `US-204` (`OMNI-113`) | `admin` / `thukho` | 4 | `YC-208`, `YC-210` |
 | C2 | `US-205` (`OMNI-114`) | `admin` / `thukho` | 4 | `YC-209`, `YC-210` |
 | C3 | `US-301` (`OMNI-186`) | `customer` / `VIP` | 4 | `YC-301`, `YC-302`, `YC-303` |
 | C3 | `US-302` (`OMNI-187`) | `customer` / `VIP` | 4 | `YC-304`, `YC-305`, `YC-306` |
 | C3 | `US-303` (`OMNI-188`) | `customer` / `VIP` | 4 | `YC-307`, `YC-308`, `YC-309` |
 | C3 | `US-304` (`OMNI-189`) | `customer` / `VIP` | 5 | `YC-310`, `YC-311`, `YC-312`, `YC-313` |
 | C4 | `US-401` (`OMNI-115`) | Khách chưa đăng nhập | 4 | `YC-401`, `YC-402` |
 | C4 | `US-402` (`OMNI-116`) | `customer` | 5 | `YC-402`, `YC-403`, `YC-404`, `YC-405` |
 | C4 | `US-403` (`OMNI-117`) | `admin` | 4 | `YC-406`, `YC-407`, `YC-408` |
 | C5 | `US-501` (`OMNI-190`) | `customer` | 4 | `YC-501`, `YC-502`, `YC-503` |
 | C5 | `US-502` (`OMNI-191`) | `customer` | 4 | `YC-503`, `YC-504`, `YC-505` |
 | C5 | `US-503` (`OMNI-192`) | `admin` / `cskh` / `thukho` | 5 | `YC-506`, `YC-507`, `YC-508`, `YC-509` |
 | C5 | `US-504` (`OMNI-193`) | `shipper` | 5 | `YC-510`, `YC-511`, `YC-512`, `YC-515` |
 | C5 | `US-505` (`OMNI-194`) | `shipper` | 4 | `YC-513`, `YC-514`, `YC-515` |
 | C5 | `US-506` (`OMNI-195`) | Nhân viên WebAdmin | 4 | `YC-516`, `YC-517` |
 | C6 | `US-601` (`OMNI-236`) | `customer` | 3 | `YC-601`, `YC-602` |
 | C6 | `US-602` (`OMNI-237`) | `VIP` | 4 | `YC-603`, `YC-604`, `YC-605` |
 | C6 | `US-603` (`OMNI-238`) | `VIP` | 5 | `YC-605`, `YC-606`, `YC-607`, `YC-608`, `YC-609` |
 | C7 | `US-701` (`OMNI-239`) | `customer` | 5 | `YC-701`, `YC-702`, `YC-703` |
 | C7 | `US-702` (`OMNI-240`) | `customer` | 4 | `YC-704`, `YC-705`, `YC-706` |
 | C7 | `US-703` (`OMNI-241`) | `cskh` / `admin` | 4 | `YC-707`, `YC-708`, `YC-709` |

 ### 5. Tổng hợp Yêu cầu chức năng và Quy tắc nghiệp vụ cốt lõi (94 YC)

 | Cụm | Tổng YC | Chức năng | Luật nghiệp vụ | Bảo mật & PQ | Giao diện | Phi chức năng | Ưu tiên Cao | Trung bình |
 |---|---:|---:|---:|---:|---:|---:|---:|---:|
 | C1 | 25 | 9 | 6 | 10 | 0 | 0 | 15 | 10 |
 | C2 | 11 | 6 | 1 | 3 | 0 | 1 | 5 | 6 |
 | C3 | 14 | 4 | 4 | 4 | 1 | 1 | 12 | 2 |
 | C4 | 8 | 2 | 4 | 2 | 0 | 0 | 7 | 1 |
 | C5 | 18 | 9 | 3 | 5 | 0 | 1 | 10 | 8 |
 | C6 | 9 | 2 | 3 | 3 | 1 | 0 | 8 | 1 |
 | C7 | 9 | 4 | 1 | 3 | 1 | 0 | 8 | 1 |
 | **Tổng** | **94** | **36** | **22** | **30** | **3** | **3** | **65** | **29** |

 **Các quy tắc nghiệp vụ cốt lõi của hệ thống:**
 1. **Tài khoản & Bảo mật (`C1`):** Email đăng ký là duy nhất không phân biệt chữ hoa/chữ thường; mật khẩu và họ tên phải hợp lệ (không rỗng/khoảng trắng, đủ độ dài tối thiểu); tài khoản bị khoá hoặc bị đổi vai trò phải bị áp dụng hiệu lực phân quyền ngay lập tức; số liệu doanh thu quản trị chỉ hiển thị cho vai trò được cấp phép (`admin`).
 2. **Sản phẩm & Tồn kho (`C2`):** Số lượng đặt mua không được vượt quá số lượng tồn kho hiện có của biến thể; chỉ `admin` và `thukho` được quản lý sản phẩm và danh mục.
 3. **Giỏ hàng, Phí vận chuyển & Đặt hàng (`C3`):** Đơn hàng có tạm tính sau ưu đãi đạt từ `lỗi xử lý hệ thống.000₫` trở lên được miễn phí vận chuyển (`0₫`), dưới `lỗi xử lý hệ thống.000₫` áp dụng phí vận chuyển chuẩn (`30.000₫`). Mọi tính toán đơn giá, phí vận chuyển, chiết khấu voucher và kiểm tra/trừ tồn kho phải được thực hiện và xác thực hoàn toàn phía máy chủ.
 4. **Voucher (`C4`):** Voucher chỉ hợp lệ khi còn hạn sử dụng, đạt giá trị đơn tối thiểu, phần trăm/mức giảm hợp lệ (trong khoảng `1%–100%`) và chỉ `admin` được tạo/xoá voucher.
 5. **Vòng đời đơn hàng (`C5`):** Trạng thái đơn hàng chuyển tuần tự theo luồng hợp lệ (`Chờ xử lý → Đang giao → Hoàn tất` hoặc `Đã huỷ`), không được đi lùi hoặc hoàn tất đơn đã huỷ/chưa nhận; mỗi đơn hàng chỉ do một `shipper` nhận giao tại một thời điểm.
 6. **Thành viên VIP (`C6`):** Quyền lợi giá VIP có hiệu lực trong 30 ngày kể từ thời điểm nâng cấp; hệ thống tự động tính giá VIP phía máy chủ khi còn hạn và không tiết lộ thông tin nhạy cảm (mật khẩu mã hoá) trong dữ liệu phản hồi.
 7. **Đánh giá & Chat hỗ trợ (`C7`):** Khách hàng chỉ được đánh giá sản phẩm thuộc đơn hàng của chính mình đã hoàn tất giao hàng (số sao hợp lệ `1–5`); hội thoại chat hỗ trợ hai chiều bảo mật giữa đúng khách hàng và nhân viên CSKH/Admin.

 ### 6. Yêu cầu phi chức năng (3 YC)
 - **`YC-211` (Hiệu năng trang chủ):** Thời gian phản hồi dịch vụ lấy dữ liệu trang chủ đạt `≤ 2000 ms` trong điều kiện tải chuẩn trên môi trường kiểm thử.
 - **`YC-314` (Hiệu năng đặt hàng):** Thời gian phản hồi dịch vụ xác nhận đặt hàng đạt `≤ 2000 ms` trong điều kiện tải chuẩn trên môi trường kiểm thử.
 - **`YC-518` (Hiệu năng vòng đời đơn hàng):** Thời gian phản hồi các dịch vụ chính của vòng đời đơn hàng (xem danh sách, nhận đơn, cập nhật trạng thái) đạt `≤ 2000 ms` trong điều kiện tải chuẩn trên môi trường kiểm thử.

 ### 7. Phạm vi loại trừ
 - Loại trừ hoàn toàn Ứng dụng di động (Mobile App).
 - Loại trừ các chức năng không nằm trong phạm vi phiên bản web hiện tại: giỏ hàng đồng bộ phía máy chủ cho mobile, thao tác thêm/bỏ yêu thích từ giao diện web, chức năng quên mật khẩu, phân hệ người bán độc lập (sellerphân hệ gian hàng), chat theo từng sản phẩm, khách hàng tự xác nhận đã nhận hàng, sửa/xoá địa chỉ giao hàng và sửa/xoá danh mục.

 ### 8. Lịch sử phiên bản
 - **v1.0** – `19/12/2026` – Trương Nguyễn Chí Nguyên: Tổng hợp bản đặc tả yêu cầu ban đầu cho 7 phân hệ C1–C7 (`91 YC`, `29 US`, `126 AC`).
 - **v2.0** – `20/12/2026` – Trương Nguyễn Chí Nguyên: Chuẩn hoá thành tài liệu **SRS độc lập** theo quy trình Software Engineering chuẩn; loại bỏ hoàn toàn các tham chiếu mã nguồn/chi tiết cài đặt để đảm bảo tính khách quan làm chuẩn đối chiếu cho thiết kế và kiểm thử; bổ sung đầy đủ 3 yêu cầu phi chức năng (`YC-211`, `YC-314`, `YC-518` → tổng `94 YC`).
