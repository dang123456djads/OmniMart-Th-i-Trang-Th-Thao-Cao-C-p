from selenium.webdriver.support.ui import Select

from config import settings
from pages.base_page import BasePage
from pages.locators import AdminUsersLocators


class AdminUsersPage(BasePage):
    URL = f"{settings.ADMIN_URL}/admin/users"

    def load(self):
        self.open(self.URL)
        self.find_visible(AdminUsersLocators.PAGE_TITLE)
        return self

    def search_user(self, query: str):
        self.type_text(AdminUsersLocators.SEARCH_INPUT, query)

    def get_row_count(self) -> int:
        try:
            return len(self.find_all_present(AdminUsersLocators.TABLE_ROWS))
        except Exception:
            return 0

    def change_role(self, email: str, role_value: str):
        elem = self.find_visible(AdminUsersLocators.ROLE_SELECT_BY_EMAIL(email))
        Select(elem).select_by_value(role_value)

    def toggle_lock(self, email: str):
        self.click(AdminUsersLocators.LOCK_BTN_BY_EMAIL(email))
