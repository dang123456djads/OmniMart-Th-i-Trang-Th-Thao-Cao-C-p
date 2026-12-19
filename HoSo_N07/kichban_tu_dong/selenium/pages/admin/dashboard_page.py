"""Page Object trang Tổng quan WebAdmin (/admin)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AdminDashboardPage(BasePage):
    PENDING_CARD_LABEL = (By.XPATH, "//*[contains(normalize-space(), 'Đơn hàng chờ xử lý')]")  # Dashboard.jsx:139

    def open_dashboard(self) -> "AdminDashboardPage":
        self.open("/admin")
        self.wait_visible(self.PENDING_CARD_LABEL)
        return self

    def has_kpi_cards(self) -> bool:
        return self.is_visible(self.PENDING_CARD_LABEL, timeout=6)
