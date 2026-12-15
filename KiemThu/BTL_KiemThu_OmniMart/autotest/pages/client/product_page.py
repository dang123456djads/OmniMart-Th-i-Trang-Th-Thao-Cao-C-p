from pages.base_page import BasePage
from pages.locators import ProductDetailLocators, NavbarLocators


class ProductPage(BasePage):
    def get_title(self) -> str:
        return self.get_text(ProductDetailLocators.TITLE)

    def select_size(self, size: str):
        self.click(ProductDetailLocators.SIZE_BTN(size))

    def select_color(self, color: str):
        self.click(ProductDetailLocators.COLOR_BTN(color))

    def add_to_cart(self):
        self.click(ProductDetailLocators.ADD_TO_CART_BTN)
        self.find_visible(NavbarLocators.CART_BADGE)

    def go_to_cart(self):
        self.click(NavbarLocators.CART_LINK)
        self.wait_url_contains("/cart")

    def has_vip_price_badge(self) -> bool:
        return self.is_visible(ProductDetailLocators.VIP_PRICE_BADGE, timeout=3)

    def has_reviews_section(self) -> bool:
        return self.is_visible(ProductDetailLocators.REVIEWS_SECTION, timeout=3)

    def go_back(self):
        self.click(ProductDetailLocators.BACK_BTN)
