"""Page Object trang CSKH Chat WebAdmin (/admin/chat)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AdminChatSupportPage(BasePage):
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='Tìm khách hàng...']")  # ChatSupport.jsx:144-145
    REPLY_INPUT = (By.CSS_SELECTOR, "input[placeholder='Nhập câu trả lời hỗ trợ khách hàng...']")  # ChatSupport.jsx:294-295
    SEND_BTN = (By.XPATH, "//input[@placeholder='Nhập câu trả lời hỗ trợ khách hàng...']/following-sibling::button[@type='submit']")  # ChatSupport.jsx:301

    def open_chat_support(self) -> "AdminChatSupportPage":
        self.open("/admin/chat")
        self.wait_visible(self.SEARCH_INPUT)
        return self

    def search_customer(self, keyword: str) -> "AdminChatSupportPage":
        self.type(self.SEARCH_INPUT, keyword)
        return self

    def is_reply_send_disabled(self) -> bool:
        if not self.is_visible(self.SEND_BTN, timeout=3):
            return True
        return not self.wait_visible(self.SEND_BTN).is_enabled()
