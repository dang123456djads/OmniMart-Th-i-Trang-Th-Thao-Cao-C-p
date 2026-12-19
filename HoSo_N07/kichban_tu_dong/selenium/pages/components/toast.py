"""Component Toast dùng chung trên WebClient (quy tắc P1)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class Toast(BasePage):
    TOAST_MESSAGES = (By.XPATH, "//div[contains(@style, 'fixed')]//span")  # Toast.jsx:20-40

    def has_message_containing(self, expected_substring: str, timeout: int = 6) -> bool:
        locator = (
            By.XPATH,
            f"//*[contains(normalize-space(), \"{expected_substring}\")]",
        )  # Toast.jsx:20-40
        return self.is_visible(locator, timeout=timeout)
