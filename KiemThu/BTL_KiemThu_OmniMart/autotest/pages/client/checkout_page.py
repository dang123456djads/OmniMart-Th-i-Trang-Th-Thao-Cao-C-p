import re

from pages.base_page import BasePage
from pages.locators import CheckoutLocators


class CheckoutPage(BasePage):
    def select_cod(self):
        self.click(CheckoutLocators.PAYMENT_COD)

    def apply_voucher(self, code: str):
        self.type_text(CheckoutLocators.VOUCHER_INPUT, code)
        self.click(CheckoutLocators.VOUCHER_APPLY_BTN)

    def get_shipping_fee_int(self) -> int:
        txt = self.get_text(CheckoutLocators.SHIPPING_ROW_VALUE)
        if "Miễn phí" in txt:
            return 0
        digits = re.sub(r"[^\d]", "", txt)
        return int(digits) if digits else 0

    def get_total_price_int(self) -> int:
        txt = self.get_text(CheckoutLocators.TOTAL_PRICE_VALUE)
        digits = re.sub(r"[^\d]", "", txt)
        return int(digits) if digits else 0

    def place_order(self):
        self.find_visible(CheckoutLocators.LOADED_ADDRESS_CARD)
        self.click(CheckoutLocators.PLACE_ORDER_BTN)
        self.wait_url_contains("/orders")
