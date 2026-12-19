"""Page Object trang Quản lý danh mục WebAdmin (/admin/categories)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AdminCategoriesPage(BasePage):
    ADD_BTN = (By.XPATH, "//button[contains(., 'Thêm danh mục')]")  # WebAdmin/Categories.jsx:57-60
    NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='VD: Điện tử, Thời trang...']")  # WebAdmin/Categories.jsx:101-106
    SUBMIT_BTN = (By.XPATH, "//button[contains(., 'Tạo danh mục')]")  # WebAdmin/Categories.jsx:145

    def open_categories(self) -> "AdminCategoriesPage":
        self.open("/admin/categories")
        self.wait_visible(self.ADD_BTN)
        return self

    def click_category_card(self, name: str) -> str:
        card = (By.XPATH, f"//h3[normalize-space()='{name}']/ancestor::div[2]")  # WebAdmin/Categories.jsx:69-83
        self.click(card)
        self.wait_url_contains("categoryId=")
        return self.driver.current_url

    def open_add_modal(self) -> "AdminCategoriesPage":
        self.click(self.ADD_BTN)
        self.wait_visible(self.NAME_INPUT)
        return self

    def is_name_required(self) -> bool:
        el = self.wait_visible(self.NAME_INPUT)
        return el.get_attribute("required") is not None
