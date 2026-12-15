from pages.base_page import BasePage
from pages.locators import AdminDashboardLocators, AdminSidebarLocators


class AdminDashboardPage(BasePage):
    def has_kpis(self) -> bool:
        return (
            self.is_visible(AdminDashboardLocators.REVENUE_CARD, timeout=8)
            and self.is_visible(AdminDashboardLocators.USERS_CARD, timeout=5)
        )

    def go_to(self, path: str):
        self.click(AdminSidebarLocators.NAV_LINK(path))
        self.wait_url_contains(path)

    def logout(self):
        self.click(AdminSidebarLocators.LOGOUT_BTN)
        self.wait_url_contains("/login")
