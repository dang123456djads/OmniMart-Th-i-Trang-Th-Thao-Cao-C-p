from config import settings
from pages.base_page import BasePage
from pages.locators import AdminChatLocators


class AdminChatSupportPage(BasePage):
    URL = f"{settings.ADMIN_URL}/admin/chat"

    def load(self):
        self.open(self.URL)
        self.find_visible(AdminChatLocators.PAGE_TITLE)
        return self

    def search_customer(self, query: str):
        self.type_text(AdminChatLocators.SEARCH_INPUT, query)

    def reply(self, message: str):
        self.type_text(AdminChatLocators.REPLY_INPUT, message)
        self.click(AdminChatLocators.SEND_BTN)
