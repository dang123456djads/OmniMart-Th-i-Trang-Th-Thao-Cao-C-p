import re

from pages.base_page import BasePage
from pages.locators import CheckoutLocators


class CheckoutPage(BasePage):
    def select_cod(self):
        self.click(CheckoutLocators.PAYMENT_COD)

    def select_bank_transfer(self):
        self.click(CheckoutLocators.PAYMENT_BANK)

    def has_bank_qr_info(self) -> bool:
        return self.is_visible(CheckoutLocators.BANK_QR_INFO, timeout=4)

    def add_new_address(self, full_name: str, phone: str, detail: str):
        self.click(CheckoutLocators.ADD_ADDRESS_BTN)
        self.type_text(CheckoutLocators.ADDR_NAME_INPUT, full_name)
        self.type_text(CheckoutLocators.ADDR_PHONE_INPUT, phone)
        self.type_text(CheckoutLocators.ADDR_DETAIL_INPUT, detail)
        self.click(CheckoutLocators.SAVE_ADDRESS_BTN)
        self.find_visible(CheckoutLocators.LOADED_ADDRESS_CARD)

    def apply_voucher(self, code: str):
        self.type_text(CheckoutLocators.VOUCHER_INPUT, code)
        self.click(CheckoutLocators.VOUCHER_APPLY_BTN)
        # Cho API /vouchers/apply tra ve va UI cap nhat (banner "Da ap dung ma ...")
        # truoc khi doc tong tien; ma khong hop le thi banner khong hien, het timeout van di tiep.
        return self.is_visible(CheckoutLocators.VOUCHER_APPLIED_MSG, timeout=10)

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
