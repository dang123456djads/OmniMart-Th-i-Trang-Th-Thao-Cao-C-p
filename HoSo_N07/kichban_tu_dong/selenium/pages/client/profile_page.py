"""Page Object trang Hồ sơ WebClient (/profile)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProfilePage(BasePage):
    NAME_INPUT = (By.CSS_SELECTOR, "input[type='text']")  # Profile.jsx:184
    PHONE_INPUT = (By.CSS_SELECTOR, "input[type='tel']")  # Profile.jsx:205
    SAVE_BTN = (By.XPATH, "//button[contains(., 'Lưu thay đổi')]")  # Profile.jsx:212
    AVATAR_FILE_INPUT = (By.CSS_SELECTOR, "input[type='file']")  # Profile.jsx:172
    FAVORITES_TAB = (By.XPATH, "//button[contains(., 'Yêu thích') or contains(., 'yêu thích')]")  # Profile.jsx:350
    VIP_TAB = (By.XPATH, "//button[contains(., 'VIP') or contains(., 'Thành viên')]")  # Profile.jsx:218
    SECURITY_TAB = (By.XPATH, "//button[contains(., 'Bảo mật') or contains(., 'Đổi mật khẩu')]")  # Profile.jsx
    UPGRADE_VIP_BTN = (By.XPATH, "//button[contains(., 'Nâng cấp') or contains(., 'Gia hạn') or contains(., 'Đăng ký VIP')]")  # Profile.jsx:225-260
    EMPTY_FAV_TEXT = (By.XPATH, "//*[contains(normalize-space(), 'Chưa có sản phẩm yêu thích')]")  # Profile.jsx:353

    def open_profile(self) -> "ProfilePage":
        self.open("/profile")
        self.wait_url_contains("/profile")
        return self

    def update_info(self, name: str, phone: str) -> "ProfilePage":
        self.type(self.NAME_INPUT, name)
        self.type(self.PHONE_INPUT, phone)
        self.click(self.SAVE_BTN)
        return self

    def upload_avatar(self, abs_file_path: str) -> "ProfilePage":
        el = self.driver.find_element(*self.AVATAR_FILE_INPUT)
        el.send_keys(abs_file_path)
        return self

    def open_favorites_tab(self) -> "ProfilePage":
        self.click(self.FAVORITES_TAB)
        return self

    def has_empty_favorites(self) -> bool:
        return self.is_visible(self.EMPTY_FAV_TEXT, timeout=5)

    def has_security_tab(self) -> bool:
        return self.is_visible(self.SECURITY_TAB, timeout=3)

    def open_vip_tab(self) -> "ProfilePage":
        self.click(self.VIP_TAB)
        return self

    def click_upgrade_vip(self) -> "ProfilePage":
        self.click(self.UPGRADE_VIP_BTN)
        return self
