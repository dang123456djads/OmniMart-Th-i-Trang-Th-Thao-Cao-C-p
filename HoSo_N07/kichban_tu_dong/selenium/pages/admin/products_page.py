"""Page Object trang Quản lý sản phẩm WebAdmin (/admin/products)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AdminProductsPage(BasePage):
    ADD_BTN = (By.XPATH, "//button[contains(., 'Thêm sản phẩm')]")  # WebAdmin/Products.jsx:300
    NAME_INPUT = (By.CSS_SELECTOR, "form input[type='text']")  # WebAdmin/Products.jsx:420
    PRICE_INPUT = (By.CSS_SELECTOR, "form input[type='number']")  # WebAdmin/Products.jsx:435
    SUBMIT_BTN = (By.CSS_SELECTOR, "form button[type='submit']")  # WebAdmin/Products.jsx:490
    PRODUCT_CARDS = (By.XPATH, "//button[contains(., 'Gỡ bỏ') or contains(., 'Xác nhận xóa?')]")  # WebAdmin/Products.jsx:83-92

    def open_products(self) -> "AdminProductsPage":
        self.open("/admin/products")
        self.wait_visible(self.ADD_BTN)
        self.wait_visible(self.PRODUCT_CARDS)
        return self

    def count_products(self) -> int:
        return len(self.driver.find_elements(*self.PRODUCT_CARDS))

    def create_product(self, name: str, price: str) -> str:
        self.click(self.ADD_BTN)
        self.type(self.NAME_INPUT, name)
        self.type(self.PRICE_INPUT, price)
        self.click(self.SUBMIT_BTN)
        return self.accept_alert(timeout=6)

    def delete_product_two_step(self, name: str) -> None:
        from selenium.webdriver.support.ui import WebDriverWait

        name_loc = (By.XPATH, f"//*[normalize-space()=\"{name}\"]")
        self.wait_visible(name_loc)
        before = len(self.driver.find_elements(*name_loc))
        btn = (By.XPATH, f"//*[contains(normalize-space(), \"{name}\")]/ancestor::div[2]//button[contains(., 'Gỡ bỏ') or contains(., 'Xác nhận xóa?')]")  # WebAdmin/Products.jsx:83-92
        self.click(btn)
        confirm_btn = (By.XPATH, "//button[contains(., 'Xác nhận xóa?')]")  # WebAdmin/Products.jsx:88
        self.click(confirm_btn)
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: len(d.find_elements(*name_loc)) < before
        )
