from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.locators import FloatingChatLocators


class FloatingChatWidget(BasePage):
    def open_chat(self):
        # Floating button la nut cuoi cung nam co dinh goc duoi phai
        btn = (By.XPATH, "(//button)[last()]")
        self.click(btn)
        self.find_visible(FloatingChatLocators.CHAT_WINDOW)
        return self

    def send_message(self, text: str):
        self.type_text(FloatingChatLocators.CHAT_INPUT, text)
        self.click(FloatingChatLocators.SEND_BTN)

    def is_send_disabled(self) -> bool:
        btn = self.find_visible(FloatingChatLocators.SEND_BTN)
        return btn.get_attribute("disabled") is not None

    def get_chat_text(self) -> str:
        return self.get_text(FloatingChatLocators.CHAT_WINDOW)
