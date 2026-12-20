"""Page Object trang đăng nhập WebClient (/login)."""

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")  # WebClient/Login.jsx:65-66
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[placeholder='••••••••']")  # WebClient/Login.jsx:83-84
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")  # WebClient/Login.jsx:100-107
    ERROR_ALERT = (By.XPATH, "//form/preceding-sibling::div[not(.//h2)]")  # WebClient/Login.jsx:57

    def open_login(self) -> "LoginPage":
        self.open("/login")
        self.wait_visible(self.EMAIL_INPUT)
        return self

    def login(self, email: str, password: str):
        from pages.client.home_page import HomePage

        for attempt in range(2):
            self.type(self.EMAIL_INPUT, email)
            self.type(self.PASSWORD_INPUT, password)
            self.click(self.SUBMIT_BTN)
            try:
                self.wait_path_equals("/", timeout=max(self.timeout, 15))
                return HomePage(self.driver, self.base_url, self.timeout)
            except TimeoutException:
                if attempt == 1:
                    raise
                self.open_login()

    def login_expect_failure(self, email: str, password: str) -> str:
        self.type(self.EMAIL_INPUT, email)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BTN)
        return self.text_of(self.ERROR_ALERT)
