"""Page Object trang đăng nhập WebAdmin (/login)."""

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class AdminLoginPage(BasePage):
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")  # WebAdmin/Login.jsx:59-60
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[placeholder='••••••••']")  # WebAdmin/Login.jsx:76-77
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")  # WebAdmin/Login.jsx:93-94

    def open_login(self) -> "AdminLoginPage":
        self.open("/login")
        self.wait_visible(self.EMAIL_INPUT)
        return self

    def login_as_staff(self, email: str, password: str):
        from pages.components.sidebar import Sidebar

        for attempt in range(2):
            self.type(self.EMAIL_INPUT, email)
            self.type(self.PASSWORD_INPUT, password)
            self.click(self.SUBMIT_BTN)
            try:
                self.wait_url_contains("/admin", timeout=max(self.timeout, 15))
                return Sidebar(self.driver, self.base_url, self.timeout)
            except TimeoutException:
                if attempt == 1:
                    raise
                self.open_login()

    def attempt_login_blocked(self, email: str, password: str) -> str:
        self.type(self.EMAIL_INPUT, email)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BTN)
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: "/login" in d.current_url
        )
        return self.current_path()
