from config import settings
from pages.base_page import BasePage
from pages.locators import LoginLocators, NavbarLocators


class LoginPage(BasePage):
    URL = f"{settings.CLIENT_URL}/login"

    def load(self):
        return self.open(self.URL)

    def login(self, email: str, password: str):
        self.type_text(LoginLocators.EMAIL_INPUT, email)
        self.type_text(LoginLocators.PASSWORD_INPUT, password)
        self.click(LoginLocators.SUBMIT_BTN)

    def get_error_message(self) -> str:
        if self.is_visible(LoginLocators.ERROR_BOX, timeout=8):
            return self.get_text(LoginLocators.ERROR_BOX)
        return ""

    def is_logged_in(self) -> bool:
        return self.is_visible(NavbarLocators.LOGOUT_BTN, timeout=8)

    def toggle_password_visibility(self):
        self.click(LoginLocators.EYE_TOGGLE_BTN)

    def get_password_input_type(self) -> str:
        return self.find_visible(LoginLocators.PASSWORD_INPUT).get_attribute("type")
