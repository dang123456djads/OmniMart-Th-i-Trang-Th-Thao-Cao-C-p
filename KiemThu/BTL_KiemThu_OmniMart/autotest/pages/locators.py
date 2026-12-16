from selenium.webdriver.common.by import By


class NavbarLocators:
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='Search for products...']")
    CART_LINK = (By.CSS_SELECTOR, "a[href='/cart']")
    CART_BADGE = (By.CSS_SELECTOR, "a[href='/cart'] span")
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login']")
    PROFILE_LINK = (By.CSS_SELECTOR, "a[href='/profile']")
    ORDERS_LINK = (By.CSS_SELECTOR, "a[href='/orders']")
    LOGOUT_BTN = (By.XPATH, "//button[normalize-space()='Logout']")


class LoginLocators:
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[placeholder='••••••••']")
    EYE_TOGGLE_BTN = (By.XPATH, "//input[@placeholder='••••••••']/following-sibling::button")
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_BOX = (By.XPATH, "//form/preceding-sibling::div[not(.//h2) and normalize-space()!='']")
    FORGOT_PASS_BTN = (By.XPATH, "//button[normalize-space()='Quên mật khẩu?']")
    SIGNUP_LINK = (By.CSS_SELECTOR, "a[href='/signup']")


class SignUpLocators:
    NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Nguyễn Văn A']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_INPUT = (By.XPATH, "(//input[@type='password'])[1]")
    CONFIRM_PASSWORD_INPUT = (By.XPATH, "(//input[@type='password'])[2]")
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login']")


class HomeLocators:
    HERO_TITLE = (By.XPATH, "//h1[normalize-space()='Nike']")
    INLINE_SEARCH = (By.CSS_SELECTOR, "input[placeholder='Search...']")
    CATEGORY_BTN = lambda name: (By.XPATH, f"//button[normalize-space()='{name}']")
    PRODUCT_CARDS = (By.CSS_SELECTOR, "a[href^='/product/'] h3")
    PRODUCT_LINK_BY_NAME = lambda name: (
        By.XPATH,
        f"//a[starts-with(@href, '/product/')]//h3[normalize-space()='{name}']",
    )
    LOAD_MORE_BTN = (By.XPATH, "//button[contains(., 'Xem thêm')]")
    SORT_SELECT = (By.TAG_NAME, "select")
    EMPTY_STATE = (By.XPATH, "//*[contains(text(), 'Không tìm thấy sản phẩm')]")
    SKELETON = (By.CSS_SELECTOR, "[class*='skeleton'], .animate-pulse")


class ProductDetailLocators:
    TITLE = (By.TAG_NAME, "h1")
    SIZE_BTN = lambda size: (
        By.XPATH,
        f"//h3[normalize-space()='Kích thước']/following-sibling::div//button[normalize-space()='{size}']",
    )
    COLOR_BTN = lambda color: (
        By.XPATH,
        f"//h3[normalize-space()='Màu sắc']/following-sibling::div//button[normalize-space()='{color}']",
    )
    ADD_TO_CART_BTN = (
        By.XPATH,
        "//button[contains(., 'Thêm vào giỏ hàng') or contains(., 'Đăng nhập để mua hàng')]",
    )
    BACK_BTN = (By.XPATH, "//button[contains(., 'Quay lại')] | //a[contains(., 'Quay lại')]")
    VIP_PRICE_BADGE = (By.XPATH, "//*[contains(text(), 'VIP') and contains(text(), 'đ')] | //*[contains(text(), 'Giá VIP')]")
    REVIEWS_SECTION = (By.XPATH, "//*[contains(text(), 'Đánh giá')]")


class CartLocators:
    PAGE_TITLE = (By.XPATH, "//h1[normalize-space()='Giỏ hàng của bạn']")
    EMPTY_TITLE = (By.XPATH, "//h2[normalize-space()='Giỏ hàng của bạn trống']")
    ITEM_NAMES = (By.CSS_SELECTOR, "h3")
    CHECKOUT_BTN = (By.XPATH, "//button[contains(., 'Thanh toán ngay')]")


class CheckoutLocators:
    ADDRESS_CARDS = (By.XPATH, "//div[contains(@class,'glass')][.//h2[normalize-space()='Địa chỉ giao hàng']]//p")
    LOADED_ADDRESS_CARD = (
        By.XPATH,
        "//div[contains(@class,'glass')][.//h2[normalize-space()='Địa chỉ giao hàng']]//div[.//p and .//span]",
    )
    PAYMENT_COD = (By.XPATH, "//span[contains(., 'COD (Thanh toán khi nhận hàng)')]")
    PAYMENT_BANK = (By.XPATH, "//span[contains(., 'Chuyển khoản')]")
    BANK_QR_INFO = (By.XPATH, "//*[contains(text(), 'Số tài khoản') or contains(text(), 'QR') or contains(text(), 'Ngân hàng')]")
    ADD_ADDRESS_BTN = (By.XPATH, "//button[contains(., 'Thêm địa chỉ mới')]")
    ADDR_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Nguyễn Văn A']")
    ADDR_PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder='09xxxxxxxx']")
    ADDR_DETAIL_INPUT = (By.CSS_SELECTOR, "input[placeholder*='123 Đường Lê Lợi']")
    SAVE_ADDRESS_BTN = (By.XPATH, "//button[contains(., 'Lưu địa chỉ')]")
    VOUCHER_INPUT = (By.CSS_SELECTOR, "input[placeholder='Nhập mã voucher giảm giá']")
    VOUCHER_APPLY_BTN = (By.XPATH, "//button[normalize-space()='Áp dụng']")
    VOUCHER_REMOVE_BTN = (By.XPATH, "//button[normalize-space()='Hủy']")
    VOUCHER_APPLIED_MSG = (By.XPATH, "//*[contains(normalize-space(.), 'Đã áp dụng mã') and not(*[contains(normalize-space(.), 'Đã áp dụng mã')])]")
    SHIPPING_ROW_VALUE = (
        By.XPATH,
        "//span[normalize-space()='Phí vận chuyển']/following-sibling::span[1]",
    )
    TOTAL_PRICE_VALUE = (
        By.XPATH,
        "//span[normalize-space()='Tổng thanh toán']/following-sibling::span[1]",
    )
    PLACE_ORDER_BTN = (By.XPATH, "//button[contains(., 'Xác nhận Đặt hàng')]")


class OrdersLocators:
    PAGE_TITLE = (By.XPATH, "//h1[normalize-space()='Lịch sử Đơn hàng']")
    ORDER_IDS = (By.XPATH, "//span[starts-with(normalize-space(), 'Đơn hàng #')]")
    DETAILS_BTN_BY_ID = lambda oid: (
        By.XPATH,
        f"//span[normalize-space()='Đơn hàng #{oid}']/ancestor::div[3]//button[contains(., 'Xem chi tiết')]",
    )
    CANCEL_BTN_BY_ID = lambda oid: (
        By.XPATH,
        f"//span[normalize-space()='Đơn hàng #{oid}']/ancestor::div[3]//button[contains(., 'Hủy đơn hàng')]",
    )
    STATUS_BY_ID = lambda oid: (
        By.XPATH,
        f"//span[normalize-space()='Đơn hàng #{oid}']/parent::div/following-sibling::div[1]",
    )
    MODAL_CONFIRM_CANCEL = (By.XPATH, "//button[normalize-space()='Xác nhận hủy']")
    MODAL_KEEP = (By.XPATH, "//button[normalize-space()='Giữ lại']")


class OrderDetailLocators:
    TITLE = (By.XPATH, "//h1[starts-with(normalize-space(), 'Chi tiết đơn hàng #')]")
    STATUS_BADGE = (By.XPATH, "//h1[starts-with(normalize-space(), 'Chi tiết đơn hàng #')]/following-sibling::div[1]")
    CANCEL_ORDER_BTN = (By.XPATH, "//button[contains(., 'Hủy đơn hàng')]")
    MODAL_CONFIRM_CANCEL = (By.XPATH, "//button[normalize-space()='Xác nhận hủy']")
    BACK_BTN = (By.XPATH, "//button[contains(., 'Quay lại danh sách')]")
    REVIEW_BTN = (By.XPATH, "//button[contains(., 'Đánh giá')]")
    REVIEW_TEXTAREA = (By.CSS_SELECTOR, "textarea[placeholder*='Chia sẻ cảm nhận']")
    REVIEW_SUBMIT_BTN = (By.XPATH, "//button[contains(., 'Gửi đánh giá')]")
    MODAL_CLOSE_X = (By.XPATH, "//button[.//*[local-name()='svg'] and (contains(@aria-label,'close') or position()=1)]")


class ProfileLocators:
    TAB_PROFILE = (By.XPATH, "//button[contains(., 'Hồ sơ cá nhân')]")
    TAB_VIP = (By.XPATH, "//button[contains(., 'Thành viên VIP') or contains(., 'Gói VIP')]")
    TAB_ORDERS = (By.XPATH, "//button[contains(., 'Đơn hàng')]")
    TAB_ADDRESSES = (By.XPATH, "//button[contains(., 'Sổ địa chỉ')]")
    UPGRADE_VIP_BTN = (By.XPATH, "//button[contains(., 'Nâng cấp ngay')]")
    VIP_TIER_HEADING = (By.XPATH, "//h3[contains(., 'Thành viên VIP') or contains(., 'Gói Standard')]")
    CANCEL_BTN_BY_ID = lambda oid: (
        By.XPATH,
        f"//span[normalize-space()='Đơn hàng #{oid}']/ancestor::div[.//button[contains(., 'Hủy đơn hàng')]][1]//button[contains(., 'Hủy đơn hàng')]",
    )


class FloatingChatLocators:
    TOGGLE_BTN = (By.XPATH, "//button[contains(@style, 'position: fixed') or .//*[local-name()='svg']]")
    CHAT_WINDOW = (By.CSS_SELECTOR, ".glass-chat")
    CHAT_INPUT = (By.CSS_SELECTOR, "input[placeholder='Nhập câu hỏi tại đây...']")
    SEND_BTN = (By.CSS_SELECTOR, ".glass-chat button[type='submit']")
    MESSAGE_BUBBLES = (By.CSS_SELECTOR, ".glass-chat div")


class AdminLoginLocators:
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_BOX = (By.XPATH, "//form/preceding-sibling::div[not(.//h2) and normalize-space()!='']")


class AdminSidebarLocators:
    NAV_LINK = lambda path: (By.CSS_SELECTOR, f"a[href='{path}']")
    LOGOUT_BTN = (By.XPATH, "//button[contains(., 'Đăng xuất')]")


class AdminDashboardLocators:
    REVENUE_CARD = (By.XPATH, "//*[contains(text(), 'Doanh thu')]")
    USERS_CARD = (By.XPATH, "//*[contains(text(), 'Người dùng')]")


class AdminOrdersLocators:
    PAGE_TITLE = (By.XPATH, "//h1[normalize-space()='Quản lý đơn hàng']")
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder*='Tìm theo Mã đơn']")
    TABLE_ROWS = (By.CSS_SELECTOR, "tbody tr")
    DETAIL_BTN_BY_ID = lambda oid: (
        By.XPATH,
        f"//tr[.//span[normalize-space()='#{oid}']]//button[contains(., 'Chi tiết')]",
    )


class AdminVouchersLocators:
    ADD_VOUCHER_BTN = (By.XPATH, "//button[contains(., 'Tạo Voucher') or contains(., 'Thêm')]")
    TABLE_OR_LIST = (By.TAG_NAME, "main")
    CODE_INPUT = (By.CSS_SELECTOR, "input[placeholder='NHẬP MÃ']")
    PERCENT_INPUT = (By.CSS_SELECTOR, "input[placeholder='VD: 10']")
    MIN_ORDER_INPUT = (By.CSS_SELECTOR, "input[placeholder='VD: 100000']")
    MAX_DISCOUNT_INPUT = (By.CSS_SELECTOR, "input[placeholder='Để trống nếu không giới hạn']")


class AdminUsersLocators:
    PAGE_TITLE = (By.XPATH, "//h1[normalize-space()='Quản lý người dùng']")
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='Tìm kiếm theo tên, email...']")
    TABLE_ROWS = (By.CSS_SELECTOR, "tbody tr")
    ROLE_SELECT_BY_EMAIL = lambda email: (
        By.XPATH,
        f"//tr[.//*[contains(text(), '{email}')]]//select",
    )
    LOCK_BTN_BY_EMAIL = lambda email: (
        By.XPATH,
        f"//tr[.//*[contains(text(), '{email}')]]//button[contains(., 'Khóa') or contains(., 'Mở khóa')]",
    )


class AdminProductsLocators:
    PAGE_TITLE = (By.XPATH, "//h1[normalize-space()='Quản lý sản phẩm']")
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='Tìm tên sản phẩm...']")
    ADD_PRODUCT_BTN = (By.XPATH, "//button[contains(., 'Thêm sản phẩm')]")
    NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder*='Giày Nike Air Max']")
    PRICE_INPUT = (By.CSS_SELECTOR, "input[placeholder='1000000']")
    DESC_INPUT = (By.CSS_SELECTOR, "textarea[placeholder*='Mô tả chi tiết']")
    IMAGE_INPUT = (By.CSS_SELECTOR, "input[placeholder*='https://images.unsplash.com']")
    SUBMIT_BTN = (By.CSS_SELECTOR, "form button[type='submit']")


class AdminCategoriesLocators:
    PAGE_TITLE = (By.XPATH, "//h1[normalize-space()='Quản lý Danh mục']")
    ADD_BTN = (By.XPATH, "//button[contains(., 'Thêm danh mục')]")
    NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder*='Điện tử, Thời trang']")
    DESC_INPUT = (By.CSS_SELECTOR, "textarea[placeholder*='Mô tả ngắn gọn']")
    SUBMIT_BTN = (By.XPATH, "//button[normalize-space()='Tạo danh mục']")


class AdminChatLocators:
    PAGE_TITLE = (By.XPATH, "//*[contains(text(), 'Hộp thư CSKH trực tuyến') or contains(text(), 'Hỗ trợ trực tuyến')]")
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='Tìm khách hàng...']")
    REPLY_INPUT = (By.CSS_SELECTOR, "input[placeholder='Nhập câu trả lời hỗ trợ khách hàng...']")
    SEND_BTN = (By.CSS_SELECTOR, "form button[type='submit']")


class ShipperLocators:
    PAGE_TITLE = (By.XPATH, "//h1[normalize-space()='Cổng thông tin Shipper']")
    LOADING_TEXT = (By.XPATH, "//p[contains(., 'Đang tải dữ liệu đơn hàng')]")
    CLAIM_SUCCESS_TOAST = (By.XPATH, "//span[contains(., 'nhận giao đơn hàng thành công')]")
    TAB_PENDING = (By.XPATH, "//button[contains(., 'Đơn hàng chờ nhận')]")
    TAB_DELIVERING = (By.XPATH, "//button[contains(., 'Đang đi giao')]")
    CLAIM_BTN_BY_ID = lambda oid: (
        By.XPATH,
        f"//span[normalize-space()='#{oid}']/ancestor::div[contains(@class, 'shipper-card')]//button[contains(., 'Nhận giao đơn này')]",
    )
    COMPLETE_BTN_BY_ID = lambda oid: (
        By.XPATH,
        f"//span[normalize-space()='#{oid}']/ancestor::div[contains(@class, 'shipper-card')]//button[contains(., 'Đã giao thành công')]",
    )
