"""Page Object trang thanh toán WebClient (/checkout)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.money import parse_vnd


class CheckoutPage(BasePage):
    VOUCHER_INPUT = (By.CSS_SELECTOR, "input[placeholder='Nhập mã voucher giảm giá']")  # Checkout.jsx:374-375
    VOUCHER_APPLY_BTN = (By.XPATH, "//button[@type='submit' and normalize-space()='Áp dụng']")  # Checkout.jsx:387-388
    VOUCHER_DISCOUNT_VALUE = (By.XPATH, "//span[starts-with(normalize-space(), 'Mã giảm giá (')]/following-sibling::span[1]")  # Checkout.jsx:420-421
    SHIPPING_FEE_VALUE = (By.XPATH, "//span[normalize-space()='Phí vận chuyển']/following-sibling::span[1]")  # Checkout.jsx:426-427
    FINAL_TOTAL_VALUE = (By.XPATH, "//span[normalize-space()='Tổng thanh toán']/following-sibling::span[1]")  # Checkout.jsx:439-440
    PLACE_ORDER_BTN = (By.XPATH, "//button[contains(., 'Xác nhận Đặt hàng')]")  # Checkout.jsx:443-456
    BANKING_OPTION = (By.XPATH, "//span[normalize-space()='Chuyển khoản Ngân hàng']")  # Checkout.jsx:321
    TECHCOMBANK_INFO = (By.XPATH, "//*[contains(normalize-space(), 'Techcombank')]")  # Checkout.jsx:332
    ADDR_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Nguyễn Văn A']")  # Checkout.jsx:212
    ADDR_PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder='09xxxxxxxx']")  # Checkout.jsx:223
    ADDR_TEXT_INPUT = (By.CSS_SELECTOR, "input[placeholder='123 Đường Lê Lợi, Quận 1, TP. Hồ Chí Minh']")  # Checkout.jsx:235
    SAVE_ADDR_BTN = (By.XPATH, "//button[@type='submit' and (contains(., 'Lưu') or contains(., 'Thêm'))]")  # Checkout.jsx:242

    def apply_voucher(self, code: str) -> "CheckoutPage":
        self.type(self.VOUCHER_INPUT, code)
        self.click(self.VOUCHER_APPLY_BTN)
        return self

    def select_banking(self) -> "CheckoutPage":
        self.click(self.BANKING_OPTION)
        return self

    def wait_address_containing(self, fragment: str) -> bool:
        loc = (By.XPATH, f"//*[contains(normalize-space(), \"{fragment}\")]")  # Checkout.jsx:250-280
        return self.is_visible(loc, timeout=6)

    def has_techcombank_info(self) -> bool:
        return self.is_visible(self.TECHCOMBANK_INFO, timeout=5)

    def add_first_address(self, name: str, phone: str, addr: str) -> "CheckoutPage":
        self.type(self.ADDR_NAME_INPUT, name)
        self.type(self.ADDR_PHONE_INPUT, phone)
        self.type(self.ADDR_TEXT_INPUT, addr)
        self.click(self.SAVE_ADDR_BTN)
        return self

    def place_order(self) -> "CheckoutPage":
        self.click(self.PLACE_ORDER_BTN)
        return self

    def get_shipping_fee(self) -> int:
        return parse_vnd(self.text_of(self.SHIPPING_FEE_VALUE))

    def get_voucher_discount(self) -> int:
        if not self.is_visible(self.VOUCHER_DISCOUNT_VALUE, timeout=5):
            return 0
        return abs(parse_vnd(self.text_of(self.VOUCHER_DISCOUNT_VALUE)))

    def get_final_total(self) -> int:
        return parse_vnd(self.text_of(self.FINAL_TOTAL_VALUE))
