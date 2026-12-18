from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By

from config import settings


class BasePage:
    """Lop co so cho tat ca Page Objects (chi dung Explicit Wait theo Tuan 7 & 11)."""

    def __init__(self, driver, timeout: int = settings.DEFAULT_TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str):
        self.driver.get(url)
        return self

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def find_all_present(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def wait_until_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def wait_url_contains(self, fragment: str):
        return self.wait.until(EC.url_contains(fragment))

    def is_visible(self, locator, timeout: int = 3) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    def click(self, locator):
        elem = self.find_clickable(locator)
        in_nav = self.driver.execute_script(
            "return Boolean(arguments[0].closest('nav'));", elem
        )
        if not in_nav:
            self.scroll_to_element(elem)
        self.driver.execute_script("arguments[0].click();", elem)
        return elem

    def js_click(self, locator):
        return self.click(locator)

    def type_text(self, locator, text: str, clear_first: bool = True):
        elem = self.find_visible(locator)
        self.scroll_to_element(elem)
        self.driver.execute_script("arguments[0].focus();", elem)
        if clear_first:
            elem.clear()
        elem.send_keys(text)
        # Fallback cho React controlled inputs trong headless Chrome neu send_keys bi rot ky tu
        current = elem.get_attribute("value") or ""
        expected = str(text)
        if expected and current != expected:
            self.driver.execute_script(
                """
                const el = arguments[0], val = arguments[1];
                const proto = el.tagName === 'TEXTAREA'
                    ? window.HTMLTextAreaElement.prototype
                    : window.HTMLInputElement.prototype;
                const setter = Object.getOwnPropertyDescriptor(proto, 'value').set;
                setter.call(el, val);
                el.dispatchEvent(new Event('input', { bubbles: true }));
                el.dispatchEvent(new Event('change', { bubbles: true }));
                """,
                elem,
                expected,
            )
        return elem

    def press_key(self, locator, key):
        elem = self.find_visible(locator)
        elem.send_keys(key)
        return elem

    def get_text(self, locator) -> str:
        return self.find_visible(locator).text.strip()

    def hover(self, locator):
        elem = self.find_visible(locator)
        ActionChains(self.driver).move_to_element(elem).perform()
        return elem

    def scroll_to_element(self, elem):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", elem
        )

    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def get_broken_images(self) -> list:
        """Tuan 9 W4: Kiem tra tat ca the <img> bang naturalWidth."""
        imgs = self.driver.find_elements(By.TAG_NAME, "img")
        broken = []
        for img in imgs:
            src = img.get_attribute("src") or ""
            is_loaded = self.driver.execute_script(
                "return arguments[0].complete && arguments[0].naturalWidth > 0;", img
            )
            if not is_loaded:
                broken.append(src)
        return broken

    def get_browser_console_errors(self) -> list:
        """Tuan 9 W4: Lay log SEVERE tu trinh duyet (ho tro Chrome)."""
        try:
            logs = self.driver.get_log("browser")
            return [entry for entry in logs if entry.get("level") == "SEVERE"]
        except Exception:
            return []

    def clear_local_storage(self):
        self.driver.execute_script("window.localStorage.clear();")
