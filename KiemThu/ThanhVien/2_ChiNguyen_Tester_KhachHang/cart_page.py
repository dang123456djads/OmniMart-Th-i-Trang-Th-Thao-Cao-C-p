from selenium.webdriver.common.by import By

from config import settings
from pages.base_page import BasePage
from pages.locators import CartLocators


class CartPage(BasePage):
    URL = f"{settings.CLIENT_URL}/cart"

    def load(self):
        return self.open(self.URL)

    def get_item_names(self) -> list:
        if self.is_visible(CartLocators.EMPTY_TITLE, timeout=2):
            return []
        elems = self.find_all_present(CartLocators.ITEM_NAMES)
        return [e.text.strip() for e in elems if e.text.strip()]

    def is_empty(self) -> bool:
        return self.is_visible(CartLocators.EMPTY_TITLE, timeout=3)

    def increment_first_item(self):
        btn = (By.XPATH, "(//h3/following-sibling::div//button)[2]")
        self.click(btn)

    def decrement_first_item(self):
        btn = (By.XPATH, "(//h3/following-sibling::div//button)[1]")
        self.click(btn)

    def remove_first_item(self):
        btn = (By.XPATH, "(//h3/following-sibling::div/button)[1]")
        self.click(btn)

    def proceed_to_checkout(self):
        self.click(CartLocators.CHECKOUT_BTN)
        self.wait_url_contains("/checkout")
