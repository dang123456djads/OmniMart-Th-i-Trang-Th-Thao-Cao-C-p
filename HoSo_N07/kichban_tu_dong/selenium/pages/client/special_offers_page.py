"""Page Object trang Ưu đãi VIP (/special-offers) và FloatingChat."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SpecialOffersPage(BasePage):
    VIP_HERO_TITLE = (By.XPATH, "//h1[contains(., 'Thế Giới Ưu Đãi VIP')]")  # SpecialOffers.jsx:69
    CTA_LINK = (By.CSS_SELECTOR, "a[href='/login'], a[href='/profile']")  # SpecialOffers.jsx:140-175

    def open_special_offers(self) -> "SpecialOffersPage":
        self.open("/special-offers")
        self.wait_url_contains("/special-offers")
        return self

    def is_vip_unlocked(self) -> bool:
        return self.is_visible(self.VIP_HERO_TITLE, timeout=6)

    def get_cta_href(self) -> str:
        el = self.wait_visible(self.CTA_LINK)
        return el.get_attribute("href") or ""


class FloatingChat(BasePage):
    TOGGLE_BTN = (By.XPATH, "//button[contains(@style, 'fixed') or .//*[local-name()='svg']]")  # FloatingChat.jsx:100-120
    CHAT_INPUT = (By.CSS_SELECTOR, "input[placeholder='Nhập câu hỏi tại đây...']")  # FloatingChat.jsx:190
    SEND_BTN = (By.XPATH, "//input[@placeholder='Nhập câu hỏi tại đây...']/following-sibling::button[@type='submit']")  # FloatingChat.jsx:196

    def open_chat(self) -> "FloatingChat":
        if not self.is_visible(self.CHAT_INPUT, timeout=2):
            btns = self.driver.find_elements(By.CSS_SELECTOR, "button")
            if btns:
                self.driver.execute_script("arguments[0].click();", btns[-1])
        return self

    def is_send_disabled(self) -> bool:
        el = self.wait_visible(self.SEND_BTN)
        return not el.is_enabled()

    def send_message(self, text: str) -> "FloatingChat":
        self.type(self.CHAT_INPUT, text)
        self.click(self.SEND_BTN)
        return self
