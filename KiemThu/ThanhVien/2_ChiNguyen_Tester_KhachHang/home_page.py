from selenium.webdriver.common.keys import Keys

from config import settings
from pages.base_page import BasePage
from pages.locators import HomeLocators, NavbarLocators


class HomePage(BasePage):
    URL = f"{settings.CLIENT_URL}/"

    def load(self):
        self.open(self.URL)
        self.find_all_present(HomeLocators.PRODUCT_CARDS)
        return self

    def get_product_names(self) -> list:
        try:
            self.find_all_present(HomeLocators.PRODUCT_CARDS)
        except Exception:
            return []
        return self.driver.execute_script(
            "return Array.from(document.querySelectorAll(\"a[href^='/product/'] h3\"))"
            ".map(e => e.textContent.trim()).filter(Boolean);"
        )

    def click_load_more_if_present(self) -> bool:
        if self.is_visible(HomeLocators.LOAD_MORE_BTN, timeout=3):
            self.js_click(HomeLocators.LOAD_MORE_BTN)
            return True
        return False

    def filter_by_category(self, category_name: str):
        self.click(HomeLocators.CATEGORY_BTN(category_name))

    def search_via_navbar(self, keyword: str):
        self.type_text(NavbarLocators.SEARCH_INPUT, keyword)
        self.press_key(NavbarLocators.SEARCH_INPUT, Keys.ENTER)
        self.wait_url_contains("search=")

    def search_inline(self, keyword: str):
        self.type_text(HomeLocators.INLINE_SEARCH, keyword)

    def open_product(self, product_name: str):
        loc = HomeLocators.PRODUCT_LINK_BY_NAME(product_name)
        if not self.is_visible(loc, timeout=2) and self.is_visible(HomeLocators.LOAD_MORE_BTN, timeout=2):
            self.js_click(HomeLocators.LOAD_MORE_BTN)
        self.js_click(loc)
        self.wait_url_contains("/product/")

    def logout(self):
        self.click(NavbarLocators.LOGOUT_BTN)
        self.wait_until_invisible(NavbarLocators.LOGOUT_BTN)
