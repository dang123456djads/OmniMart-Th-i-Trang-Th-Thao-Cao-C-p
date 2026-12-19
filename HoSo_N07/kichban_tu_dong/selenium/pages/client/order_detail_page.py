"""Page Object trang Lịch sử đơn hàng (/orders) và Chi tiết đơn (/orders/:id)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OrderHistoryPage(BasePage):
    ORDER_IDS = (By.XPATH, "//span[starts-with(normalize-space(), 'Đơn hàng #')]")  # OrderHistory.jsx:90
    CANCEL_BTN = (By.XPATH, "//button[contains(., 'Hủy đơn hàng')]")  # OrderHistory.jsx:116
    FIRST_PENDING_DETAIL_BTN = (
        By.XPATH,
        "//button[contains(., 'Hủy đơn hàng')]/following-sibling::button[contains(., 'Xem chi tiết')]",
    )  # OrderHistory.jsx:111-124
    CONFIRM_CANCEL_BTN = (By.XPATH, "//h3[contains(., 'Xác nhận hủy')]/following::button[contains(., 'Xác nhận') or contains(., 'Hủy đơn')]")  # OrderHistory.jsx:136-165

    def open_orders(self) -> "OrderHistoryPage":
        self.open("/orders")
        return self

    def count_order_links(self) -> int:
        elements = self.wait_all_visible(self.ORDER_IDS)
        return len(elements)

    def has_pending_order(self) -> bool:
        return self.is_visible(self.FIRST_PENDING_DETAIL_BTN, timeout=4)

    def open_first_pending_order(self) -> "OrderDetailPage":
        self.click(self.FIRST_PENDING_DETAIL_BTN)
        self.wait_url_contains("/orders/")
        return OrderDetailPage(self.driver, self.base_url, self.timeout)


class OrderDetailPage(BasePage):
    CANCEL_BTN = (By.XPATH, "//button[contains(., 'Hủy đơn hàng')]")  # OrderDetail.jsx:238
    CANCEL_MODAL_TITLE = (By.XPATH, "//h3[contains(normalize-space(), 'Xác nhận hủy đơn hàng')]")  # OrderDetail.jsx:251
    CONFIRM_CANCEL_BTN = (By.XPATH, "//h3[contains(., 'Xác nhận hủy')]/following::button[contains(., 'Xác nhận') or contains(., 'Đồng ý') or contains(., 'Hủy đơn')]")  # OrderDetail.jsx:251-275
    WRITE_REVIEW_BTN = (By.XPATH, "//button[contains(., 'Viết đánh giá')]")  # OrderDetail.jsx:178
    REVIEW_TEXTAREA = (By.CSS_SELECTOR, "textarea")  # OrderDetail.jsx:300-340
    REVIEW_SUBMIT_BTN = (By.XPATH, "//button[contains(., 'Gửi đánh giá')]")  # OrderDetail.jsx:335-355

    def open_order(self, order_id: int) -> "OrderDetailPage":
        self.open(f"/orders/{order_id}")
        return self

    def has_cancel_button(self) -> bool:
        return self.is_visible(self.CANCEL_BTN, timeout=4)

    def open_cancel_modal(self) -> "OrderDetailPage":
        self.click(self.CANCEL_BTN)
        return self

    def has_cancel_modal(self) -> bool:
        return self.is_visible(self.CANCEL_MODAL_TITLE, timeout=4)

    def has_review_button(self) -> bool:
        return self.is_visible(self.WRITE_REVIEW_BTN, timeout=4)

    def cancel_order(self) -> "OrderDetailPage":
        self.click(self.CANCEL_BTN)
        self.click(self.CONFIRM_CANCEL_BTN)
        return self

    def open_review_modal(self) -> "OrderDetailPage":
        self.click(self.WRITE_REVIEW_BTN)
        self.wait_visible(self.REVIEW_TEXTAREA)
        return self

    def submit_review(self, comment: str) -> "OrderDetailPage":
        self.type(self.REVIEW_TEXTAREA, comment)
        self.click(self.REVIEW_SUBMIT_BTN)
        return self
