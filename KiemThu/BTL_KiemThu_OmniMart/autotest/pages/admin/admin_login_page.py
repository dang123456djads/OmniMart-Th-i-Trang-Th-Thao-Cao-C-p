from config import settings
from pages.base_page import BasePage
from pages.locators import AdminLoginLocators, AdminSidebarLocators


class AdminLoginPage(BasePage):
    URL = f"{settings.ADMIN_URL}/login"

    def load(self):
        return self.open(self.URL)

    def login(self, email: str, password: str):
        self.type_text(AdminLoginLocators.EMAIL_INPUT, email)
        self.type_text(AdminLoginLocators.PASSWORD_INPUT, password)
        self.click(AdminLoginLocators.SUBMIT_BTN)

    def is_logged_in(self) -> bool:
        return self.is_visible(AdminSidebarLocators.LOGOUT_BTN, timeout=8)
