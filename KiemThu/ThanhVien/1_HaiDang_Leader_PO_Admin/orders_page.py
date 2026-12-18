from config import settings
from pages.base_page import BasePage
from pages.locators import AdminOrdersLocators


class AdminOrdersPage(BasePage):
    URL = f"{settings.ADMIN_URL}/admin/orders"

    def load(self):
        self.open(self.URL)
        self.find_visible(AdminOrdersLocators.PAGE_TITLE)
        return self

    def search_order(self, query: str):
        self.type_text(AdminOrdersLocators.SEARCH_INPUT, query)

    def has_order(self, order_id: str) -> bool:
        return self.is_visible(AdminOrdersLocators.DETAIL_BTN_BY_ID(order_id), timeout=5)
