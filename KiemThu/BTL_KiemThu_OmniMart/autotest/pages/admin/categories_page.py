from config import settings
from pages.base_page import BasePage
from pages.locators import AdminCategoriesLocators


class AdminCategoriesPage(BasePage):
    URL = f"{settings.ADMIN_URL}/admin/categories"

    def load(self):
        self.open(self.URL)
        self.find_visible(AdminCategoriesLocators.PAGE_TITLE)
        return self

    def create_category(self, name: str, desc: str = ""):
        if self.is_visible(AdminCategoriesLocators.ADD_BTN, timeout=2):
            self.click(AdminCategoriesLocators.ADD_BTN)
        self.type_text(AdminCategoriesLocators.NAME_INPUT, name)
        if desc:
            self.type_text(AdminCategoriesLocators.DESC_INPUT, desc)
        self.click(AdminCategoriesLocators.SUBMIT_BTN)
