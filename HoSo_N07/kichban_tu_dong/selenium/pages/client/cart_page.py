"""Page Object trang giỏ hàng WebClient (/cart)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    CHECKOUT_BTN = (By.XPATH, "//button[contains(., 'Thanh toán ngay')]")  # Cart.jsx:108-112
    EMPTY_CART_TEXT = (By.XPATH, "//*[contains(normalize-space(), 'Giỏ hàng') and contains(normalize-space(), 'trống')]")  # Cart.jsx:30-45

    def open_cart(self) -> "CartPage":
        self.open("/cart")
        self.wait_url_contains("/cart")
        return self

    def go_to_checkout(self):
        from pages.client.checkout_page import CheckoutPage

        self.click(self.CHECKOUT_BTN)
        self.wait_url_contains("/checkout")
        return CheckoutPage(self.driver, self.base_url, self.timeout)

    def click_checkout_expect_login(self) -> str:
        self.click(self.CHECKOUT_BTN)
        self.wait_url_contains("/login")
        return self.current_path()

    def is_empty(self) -> bool:
        return self.is_visible(self.EMPTY_CART_TEXT, timeout=4)
