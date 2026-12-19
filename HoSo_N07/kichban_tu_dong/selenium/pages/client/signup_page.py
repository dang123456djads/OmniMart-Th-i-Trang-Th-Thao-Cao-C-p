"""Page Object trang đăng ký WebClient (/signup)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SignUpPage(BasePage):
    NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Nguyễn Văn A']")  # SignUp.jsx:85-86
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")  # SignUp.jsx:100-101
    PASSWORD_INPUTS = (By.CSS_SELECTOR, "input[type='password']")  # SignUp.jsx:115,130
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")  # SignUp.jsx:141
    ERROR_BOX = (By.XPATH, "//form/preceding-sibling::div[not(.//h2)]")  # SignUp.jsx:65-75

    def open_signup(self) -> "SignUpPage":
        self.open("/signup")
        self.wait_visible(self.EMAIL_INPUT)
        return self

    def register(self, name: str, email: str, password: str, confirm_password: str) -> None:
        self.type(self.NAME_INPUT, name)
        self.type(self.EMAIL_INPUT, email)
        pw_fields = self.wait_all_visible(self.PASSWORD_INPUTS)
        pw_fields[0].clear()
        pw_fields[0].send_keys(password)
        pw_fields[1].clear()
        pw_fields[1].send_keys(confirm_password)
        self.click(self.SUBMIT_BTN)

    def get_error_text(self) -> str:
        return self.text_of(self.ERROR_BOX) if self.is_visible(self.ERROR_BOX, timeout=5) else ""
