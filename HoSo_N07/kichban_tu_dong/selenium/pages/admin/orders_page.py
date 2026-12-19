"""Page Object trang Quản lý đơn hàng WebAdmin (/admin/orders)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AdminOrdersPage(BasePage):
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='Tìm theo Mã đơn hoặc Tên khách hàng...']")  # WebAdmin/Orders.jsx:87-88
    TABLE_ROWS = (By.CSS_SELECTOR, "tbody tr")  # WebAdmin/Orders.jsx:120-165

    def open_orders(self) -> "AdminOrdersPage":
        self.open("/admin/orders")
        self.wait_visible(self.SEARCH_INPUT)
        return self

    def search(self, keyword: str) -> "AdminOrdersPage":
        self.type(self.SEARCH_INPUT, keyword)
        return self

    def count_rows(self) -> int:
        return len(self.driver.find_elements(*self.TABLE_ROWS))
