import re
from selenium.webdriver.support import expected_conditions as EC

from config import settings
from pages.base_page import BasePage
from pages.locators import OrdersLocators, OrderDetailLocators


class OrdersPage(BasePage):
    URL = f"{settings.CLIENT_URL}/orders"

    def load(self):
        self.open(self.URL)
        self.find_visible(OrdersLocators.PAGE_TITLE)
        return self

    def get_latest_order_id(self) -> str:
        elems = self.find_all_present(OrdersLocators.ORDER_IDS)
        m = re.search(r"#(\d+)", elems[0].text)
        return m.group(1) if m else ""

    def get_order_status(self, order_id: str) -> str:
        return self.get_text(OrdersLocators.STATUS_BY_ID(order_id))

    def has_cancel_button_in_list(self, order_id: str) -> bool:
        return self.is_visible(OrdersLocators.CANCEL_BTN_BY_ID(order_id), timeout=2)

    def cancel_order_from_list(self, order_id: str):
        self.click(OrdersLocators.CANCEL_BTN_BY_ID(order_id))
        self.click(OrdersLocators.MODAL_CONFIRM_CANCEL)
        self.wait_until_invisible(OrdersLocators.MODAL_CONFIRM_CANCEL)
        self.wait.until(
            EC.text_to_be_present_in_element(OrdersLocators.STATUS_BY_ID(order_id), "Đã hủy")
        )

    def open_order_detail(self, order_id: str):
        self.click(OrdersLocators.DETAILS_BTN_BY_ID(order_id))
        self.wait_url_contains(f"/orders/{order_id}")
        self.find_visible(OrderDetailLocators.TITLE)

    def get_detail_status(self) -> str:
        return self.get_text(OrderDetailLocators.STATUS_BADGE)

    def has_cancel_button_in_detail(self) -> bool:
        return self.is_visible(OrderDetailLocators.CANCEL_ORDER_BTN, timeout=2)

    def cancel_order_in_detail(self):
        self.click(OrderDetailLocators.CANCEL_ORDER_BTN)
        self.click(OrderDetailLocators.MODAL_CONFIRM_CANCEL)
        self.wait_until_invisible(OrderDetailLocators.MODAL_CONFIRM_CANCEL)
        self.wait.until(
            EC.text_to_be_present_in_element(OrderDetailLocators.STATUS_BADGE, "Đã hủy")
        )
