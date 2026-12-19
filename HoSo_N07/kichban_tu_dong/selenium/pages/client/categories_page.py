"""Page Object trang danh mục WebClient (/categories)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CategoriesPage(BasePage):
    EMPTY_MESSAGE = (By.XPATH, "//*[contains(normalize-space(), 'Hiện chưa có sản phẩm nào thuộc mục này')]")  # Categories.jsx:200-220
    ZERO_COUNT_LABEL = (By.XPATH, "//*[normalize-space()='0 sản phẩm']")  # Categories.jsx:180-195

    def open_categories(self) -> "CategoriesPage":
        self.open("/categories")
        self.wait_url_contains("/categories")
        return self

    def select_parent(self, parent_name: str) -> "CategoriesPage":
        loc = (By.XPATH, f"//aside//button[contains(., \"{parent_name}\")]")  # Categories.jsx:108-119
        self.click(loc)
        return self

    def toggle_sub(self, sub_name: str) -> "CategoriesPage":
        loc = (By.XPATH, f"//button[contains(., \"{sub_name}\")]")  # Categories.jsx:60-62
        self.click(loc)
        return self

    def has_empty_state(self) -> bool:
        return self.is_visible(self.EMPTY_MESSAGE) and self.is_visible(self.ZERO_COUNT_LABEL)
