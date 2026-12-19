"""Page Object trang Quản lý mã giảm giá WebAdmin (/admin/vouchers)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AdminVouchersPage(BasePage):
    ADD_BTN = (By.XPATH, "//button[contains(., 'Thêm mã mới')]")  # WebAdmin/Vouchers.jsx:82-85
    CODE_INPUT = (By.CSS_SELECTOR, "form input[type='text']")  # WebAdmin/Vouchers.jsx:160
    NUMBER_INPUTS = (By.CSS_SELECTOR, "form input[type='number']")  # WebAdmin/Vouchers.jsx:175-210
    DATE_INPUT = (By.CSS_SELECTOR, "form input[type='date']")  # WebAdmin/Vouchers.jsx:225
    SUBMIT_BTN = (By.CSS_SELECTOR, "form button[type='submit']")  # WebAdmin/Vouchers.jsx:240
    VOUCHER_CODES = (By.CSS_SELECTOR, "h3")  # WebAdmin/Vouchers.jsx:104

    def open_vouchers(self) -> "AdminVouchersPage":
        self.open("/admin/vouchers")
        self.wait_visible(self.ADD_BTN)
        return self

    def get_codes(self, wait_non_empty: bool = False) -> list[str]:
        if wait_non_empty:
            self.wait_all_visible(self.VOUCHER_CODES)
        return [el.text.strip() for el in self.driver.find_elements(*self.VOUCHER_CODES) if el.text.strip()]

    def create_voucher(self, code: str, percent: str, expired_at: str = "2027-12-31") -> str:
        self.click(self.ADD_BTN)
        self.type(self.CODE_INPUT, code)
        nums = self.wait_all_visible(self.NUMBER_INPUTS)
        nums[0].clear()
        nums[0].send_keys(percent)
        self.type(self.DATE_INPUT, expired_at)
        self.click(self.SUBMIT_BTN)
        return self.accept_alert(timeout=6)

    def delete_voucher(self, code: str) -> str:
        btn = (By.XPATH, f"//h3[normalize-space()='{code}']/following-sibling::button[1]")  # WebAdmin/Vouchers.jsx:104-110
        self.click(btn)
        return self.accept_alert(timeout=5)
