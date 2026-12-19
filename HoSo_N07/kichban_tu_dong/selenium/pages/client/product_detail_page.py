"""Page Object trang chi tiết sản phẩm WebClient (/product/:id)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    ADD_TO_CART_BTN = (By.XPATH, "//button[contains(., 'Thêm vào giỏ hàng') or contains(., 'Đăng nhập để mua hàng')]")  # ProductDetail.jsx:292-315
    PLUS_QTY_BTN = (By.XPATH, "//button[contains(., 'Thêm vào giỏ hàng')]/preceding::button[1]")  # ProductDetail.jsx:301
    CART_LINK = (By.CSS_SELECTOR, "a[href='/cart']")  # Navbar.jsx:50-60
    VIP_BADGE = (By.XPATH, "//span[contains(normalize-space(), 'Giá VIP của bạn')]")  # ProductDetail.jsx:241
    ERROR_TEXT = (By.XPATH, "//*[contains(normalize-space(), 'Không thể tải thông tin sản phẩm')]")  # ProductDetail.jsx:39,118

    def open_product_by_id(self, product_id: int) -> "ProductDetailPage":
        self.open(f"/product/{product_id}")
        return self

    def select_size(self, size: str) -> "ProductDetailPage":
        size_btn = (By.XPATH, f"//button[normalize-space()='{size}']")  # ProductDetail.jsx:250-275
        self.click(size_btn)
        return self

    def increase_quantity(self, times: int = 1) -> "ProductDetailPage":
        for _ in range(times):
            self.click(self.PLUS_QTY_BTN)
        return self

    def add_to_cart(self) -> "ProductDetailPage":
        self.click(self.ADD_TO_CART_BTN)
        return self

    def has_vip_badge(self) -> bool:
        return self.is_visible(self.VIP_BADGE, timeout=4)

    def has_error_message(self) -> bool:
        return self.is_visible(self.ERROR_TEXT, timeout=5)

    def go_to_cart(self):
        from pages.client.cart_page import CartPage

        self.click(self.CART_LINK)
        self.wait_url_contains("/cart")
        return CartPage(self.driver, self.base_url, self.timeout)
