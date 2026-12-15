from config import settings
from pages.base_page import BasePage
from pages.locators import AdminVouchersLocators


class AdminVouchersPage(BasePage):
    URL = f"{settings.ADMIN_URL}/admin/vouchers"

    def load(self):
        self.open(self.URL)
        self.find_visible(AdminVouchersLocators.TABLE_OR_LIST)
        return self

    def is_loaded(self) -> bool:
        return self.is_visible(AdminVouchersLocators.ADD_VOUCHER_BTN, timeout=5)
