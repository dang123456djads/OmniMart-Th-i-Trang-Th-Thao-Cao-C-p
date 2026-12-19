"""Page Object trang danh sách voucher WebClient (/vouchers)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class VouchersPage(BasePage):
    VOUCHER_HEADER = (By.XPATH, "//h2[normalize-space()='Mã giảm giá đang hoạt động']")  # Vouchers.jsx:60
    VOUCHER_CODES = (By.XPATH, "//button[contains(., 'Sao chép') or contains(., 'Đã lưu')]/preceding-sibling::span[1]")  # Vouchers.jsx:105-119

    def open_vouchers(self) -> "VouchersPage":
        self.open("/vouchers")
        self.wait_visible(self.VOUCHER_HEADER)
        return self

    def get_visible_codes(self) -> list[str]:
        elements = self.wait_all_visible(self.VOUCHER_CODES)
        return [el.text.strip() for el in elements if el.text.strip()]

    def click_copy(self, code: str) -> bool:
        btn = (By.XPATH, f"//span[normalize-space()='{code}']/following-sibling::button[1]")  # Vouchers.jsx:105-119
        self.click(btn)
        saved_btn = (By.XPATH, f"//span[normalize-space()='{code}']/following-sibling::button[contains(., 'Đã lưu')]")  # Vouchers.jsx:117
        return self.is_visible(saved_btn, timeout=3)
