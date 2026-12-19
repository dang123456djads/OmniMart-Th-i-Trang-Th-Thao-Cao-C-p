"""Page Object trang Shipper Portal trên WebAdmin (/admin/shipper)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ShipperPortalPage(BasePage):
    TAB_BUTTONS = (By.XPATH, "//button[contains(., 'Đơn hàng chờ nhận') or contains(., 'Đang đi giao')]")  # ShipperPortal.jsx:120,131

    def open_portal(self) -> "ShipperPortalPage":
        self.open("/admin/shipper")
        self.wait_url_contains("/admin/shipper")
        return self

    def get_tab_texts(self) -> list[str]:
        elements = self.wait_all_visible(self.TAB_BUTTONS)
        return [el.text.strip() for el in elements if el.text.strip()]
