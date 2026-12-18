from config import settings
from pages.base_page import BasePage
from pages.locators import ShipperLocators


class ShipperPage(BasePage):
    URL = f"{settings.ADMIN_URL}/admin/shipper"

    def load(self):
        self.open(self.URL)
        self.find_visible(ShipperLocators.PAGE_TITLE)
        return self

    def open_pending_tab(self):
        self.click(ShipperLocators.TAB_PENDING)
        self.wait_until_invisible(ShipperLocators.LOADING_TEXT)

    def open_delivering_tab(self):
        self.click(ShipperLocators.TAB_DELIVERING)
        self.wait_until_invisible(ShipperLocators.LOADING_TEXT)

    def claim_order(self, order_id: str):
        self.click(ShipperLocators.CLAIM_BTN_BY_ID(order_id))
        self.find_visible(ShipperLocators.CLAIM_SUCCESS_TOAST)
        self.wait_until_invisible(ShipperLocators.LOADING_TEXT)
        self.wait_until_invisible(ShipperLocators.CLAIM_BTN_BY_ID(order_id))

    def complete_order(self, order_id: str):
        self.click(ShipperLocators.COMPLETE_BTN_BY_ID(order_id))
        self.wait_until_invisible(ShipperLocators.COMPLETE_BTN_BY_ID(order_id))
