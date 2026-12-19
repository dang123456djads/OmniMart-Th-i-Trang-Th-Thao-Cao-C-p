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

    def _ensure_size_active(self, size: str) -> None:
        from selenium.webdriver.support.ui import WebDriverWait

        size_btn = (By.XPATH, f"//button[normalize-space()='{size}']")  # ProductDetail.jsx:257-266
        self.click(size_btn)

        def _is_active(drv):
            el = drv.find_element(*size_btn)
            style = el.get_attribute("style") or ""
            if "227, 102, 49" in style or "var(--primary)" in style:
                return True
            el.click()
            return False

        WebDriverWait(self.driver, self.timeout).until(_is_active)

    def select_size(self, size: str) -> "ProductDetailPage":
        self._desired_size = size
        self._ensure_size_active(size)
        return self

    def increase_quantity(self, times: int = 1) -> "ProductDetailPage":
        for _ in range(times):
            self.click(self.PLUS_QTY_BTN)
        return self

    def add_to_cart(self) -> "ProductDetailPage":
        desired = getattr(self, "_desired_size", None)
        if desired:
            self._ensure_size_active(desired)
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
