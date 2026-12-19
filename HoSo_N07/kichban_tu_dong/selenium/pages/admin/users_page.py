"""Page Object trang Quản lý người dùng WebAdmin (/admin/users)."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class AdminUsersPage(BasePage):
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='Tìm kiếm theo tên, email...']")  # Users.jsx:64-65
    TABLE_ROWS = (By.CSS_SELECTOR, "tbody tr")  # Users.jsx:120-180
    EMPTY_TEXT = (By.XPATH, "//*[contains(normalize-space(), 'Không tìm thấy người dùng')]")  # Users.jsx:115

    def open_users(self) -> "AdminUsersPage":
        self.open("/admin/users")
        self.wait_visible(self.SEARCH_INPUT)
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: len(d.find_elements(*self.TABLE_ROWS)) >= 2
        )
        return self

    def search(self, keyword: str) -> "AdminUsersPage":
        self.type(self.SEARCH_INPUT, keyword)
        return self

    def count_rows(self) -> int:
        return len(self.driver.find_elements(*self.TABLE_ROWS))

    def has_empty_message(self) -> bool:
        return self.is_visible(self.EMPTY_TEXT, timeout=4)
