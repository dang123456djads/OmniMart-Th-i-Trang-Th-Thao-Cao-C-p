"""Page Object trang chủ WebClient (/)."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class HomePage(BasePage):
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='Search...']")  # StoreHome.jsx:118-120
    PRODUCT_TITLES = (By.CSS_SELECTOR, "a[href^='/product/'] h3")  # StoreHome.jsx:147-148
    LOGOUT_BTN = (By.XPATH, "//button[normalize-space()='Logout']")  # Navbar.jsx:63

    def open_home(self) -> "HomePage":
        self.open("/")
        self.wait_visible(self.SEARCH_INPUT)
        return self

    def wait_products_loaded(self) -> None:
        self.wait_all_visible(self.PRODUCT_TITLES)

    def search(self, keyword: str) -> "HomePage":
        self.wait_products_loaded()
        self.type(self.SEARCH_INPUT, keyword)
        kw = keyword.lower()
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: (
                len(d.find_elements(*self.PRODUCT_TITLES)) > 0
                and all(kw in el.text.lower() for el in d.find_elements(*self.PRODUCT_TITLES))
            )
        )
        return self

    def count_products(self) -> int:
        return len(self.driver.find_elements(*self.PRODUCT_TITLES))

    def search_expect_empty(self, keyword: str) -> int:
        self.wait_products_loaded()
        self.type(self.SEARCH_INPUT, keyword)
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: len(d.find_elements(*self.PRODUCT_TITLES)) == 0
        )
        return self.count_products()

    def logout(self):
        from pages.client.login_page import LoginPage

        self.click(self.LOGOUT_BTN)
        self.wait_url_contains("/login")
        return LoginPage(self.driver, self.base_url, self.timeout)

    def is_logged_in(self) -> bool:
        return self.is_visible(self.LOGOUT_BTN, timeout=5)

    def open_product_by_name(self, product_name: str):
        from pages.client.product_detail_page import ProductDetailPage

        self.search(product_name)
        link_locator = (
            By.XPATH,
            f"//a[starts-with(@href, '/product/') and contains(., \"{product_name}\")]",
        )  # StoreHome.jsx:55-71
        self.click(link_locator)
        self.wait_url_contains("/product/")
        return ProductDetailPage(self.driver, self.base_url, self.timeout)
