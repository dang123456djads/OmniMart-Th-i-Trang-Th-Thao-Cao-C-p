from config import settings
from pages.base_page import BasePage
from pages.locators import SignUpLocators


class SignUpPage(BasePage):
    URL = f"{settings.CLIENT_URL}/signup"

    def load(self):
        return self.open(self.URL)

    def register(self, name: str, email: str, password: str, confirm_password: str):
        self.type_text(SignUpLocators.NAME_INPUT, name)
        self.type_text(SignUpLocators.EMAIL_INPUT, email)
        self.type_text(SignUpLocators.PASSWORD_INPUT, password)
        self.type_text(SignUpLocators.CONFIRM_PASSWORD_INPUT, confirm_password)
        self.click(SignUpLocators.SUBMIT_BTN)
