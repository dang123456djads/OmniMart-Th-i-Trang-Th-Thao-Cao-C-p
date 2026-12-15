from selenium.webdriver.support import expected_conditions as EC

from config import settings
from pages.base_page import BasePage
from pages.locators import ProfileLocators, OrdersLocators


class ProfilePage(BasePage):
    URL = f"{settings.CLIENT_URL}/profile"

    def load(self):
        self.open(self.URL)
        self.find_visible(ProfileLocators.TAB_PROFILE)
        return self

    def open_vip_tab(self):
        self.click(ProfileLocators.TAB_VIP)
        self.find_visible(ProfileLocators.VIP_TIER_HEADING)

    def open_orders_tab(self):
        self.click(ProfileLocators.TAB_ORDERS)

    def get_vip_tier_text(self) -> str:
        return self.get_text(ProfileLocators.VIP_TIER_HEADING)

    def upgrade_vip(self):
        self.click(ProfileLocators.UPGRADE_VIP_BTN)
        self.wait.until(
            EC.text_to_be_present_in_element(ProfileLocators.VIP_TIER_HEADING, "Thành viên VIP")
        )

    def cancel_order_in_profile(self, order_id: str):
        self.click(ProfileLocators.CANCEL_BTN_BY_ID(order_id))
        self.click(OrdersLocators.MODAL_CONFIRM_CANCEL)
        self.wait_until_invisible(OrdersLocators.MODAL_CONFIRM_CANCEL)
