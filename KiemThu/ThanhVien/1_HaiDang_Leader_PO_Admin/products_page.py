from config import settings
from pages.base_page import BasePage
from pages.locators import AdminProductsLocators


class AdminProductsPage(BasePage):
    URL = f"{settings.ADMIN_URL}/admin/products"

    def load(self):
        self.open(self.URL)
        self.find_visible(AdminProductsLocators.PAGE_TITLE)
        return self

    def search_product(self, name: str):
        self.type_text(AdminProductsLocators.SEARCH_INPUT, name)

    def open_create_modal(self):
        self.click(AdminProductsLocators.ADD_PRODUCT_BTN)
        self.find_visible(AdminProductsLocators.NAME_INPUT)

    def fill_product_form(self, name: str, price: str, desc: str = "", image_url: str = ""):
        self.type_text(AdminProductsLocators.NAME_INPUT, name)
        self.type_text(AdminProductsLocators.PRICE_INPUT, str(price))
        if desc:
            self.type_text(AdminProductsLocators.DESC_INPUT, desc)
        if image_url:
            self.type_text(AdminProductsLocators.IMAGE_INPUT, image_url)

    def submit_form(self):
        self.click(AdminProductsLocators.SUBMIT_BTN)
