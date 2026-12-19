"""Lớp cơ sở BasePage dùng chung cho mọi Page Object (quy tắc P2, P8)."""

from urllib.parse import urlparse

from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import TIMEOUT


class BasePage:
    def __init__(self, driver: WebDriver, base_url: str, timeout: int = TIMEOUT):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def open(self, path: str = "/") -> "BasePage":
        url = f"{self.base_url}{path}" if path.startswith("/") else f"{self.base_url}/{path}"
        self.driver.get(url)
        return self

    def wait_visible(self, locator: tuple[str, str], timeout: int | None = None):
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_all_visible(self, locator: tuple[str, str], timeout: int | None = None) -> list:
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.visibility_of_all_elements_located(locator)
        )

    def wait_clickable(self, locator: tuple[str, str], timeout: int | None = None):
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def click(self, locator: tuple[str, str], timeout: int | None = None) -> None:
        el = self.wait_clickable(locator, timeout=timeout)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
        try:
            el.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", el)

    def type(self, locator: tuple[str, str], text: str, timeout: int | None = None) -> None:
        el = self.wait_visible(locator, timeout=timeout)
        el.clear()
        el.send_keys(text)

    def text_of(self, locator: tuple[str, str], timeout: int | None = None) -> str:
        return self.wait_visible(locator, timeout=timeout).text.strip()

    def is_visible(self, locator: tuple[str, str], timeout: int = 3) -> bool:
        try:
            self.wait_visible(locator, timeout=timeout)
            return True
        except TimeoutException:
            return False

    def current_path(self) -> str:
        return urlparse(self.driver.current_url).path

    def wait_url_contains(self, fragment: str, timeout: int | None = None) -> bool:
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.url_contains(fragment)
        )

    def wait_path_equals(self, expected_path: str, timeout: int | None = None) -> bool:
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            lambda d: urlparse(d.current_url).path == expected_path
        )

    def refresh(self) -> "BasePage":
        self.driver.refresh()
        return self

    def get_local_storage(self, key: str):
        return self.driver.execute_script("return window.localStorage.getItem(arguments[0]);", key)

    def accept_alert(self, timeout: int = 5) -> str:
        alert = WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
        txt = alert.text
        alert.accept()
        return txt

    def page_text(self) -> str:
        return self.driver.execute_script("return document.body ? document.body.innerText : '';") or ""
