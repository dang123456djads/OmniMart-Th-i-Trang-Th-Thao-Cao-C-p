"""Component Sidebar điều hướng theo vai trên WebAdmin (quy tắc P1)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class Sidebar(BasePage):
    NAV_LINKS = (By.CSS_SELECTOR, "aside a, nav a")  # Sidebar.jsx:25-44
    SHIPPER_PORTAL_LINK = (By.XPATH, "//a[@href='/admin/shipper']")  # Sidebar.jsx:39

    def get_menu_names(self) -> list[str]:
        elements = self.wait_all_visible(self.NAV_LINKS)
        return [el.text.strip() for el in elements if el.text.strip()]

    def open_shipper_portal(self):
        from pages.admin.shipper_portal_page import ShipperPortalPage

        self.click(self.SHIPPER_PORTAL_LINK)
        self.wait_url_contains("/admin/shipper")
        return ShipperPortalPage(self.driver, self.base_url, self.timeout)
