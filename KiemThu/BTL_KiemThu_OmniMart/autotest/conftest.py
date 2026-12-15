import os
import re
from datetime import datetime
from urllib.request import urlopen
import json
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

from config import settings


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "firefox", "edge"],
        help="Trinh duyet chay kiem thu: chrome | firefox | edge",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Chay trinh duyet o che do headless",
    )


def _create_driver(browser_name: str, headless: bool):
    if browser_name == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,900")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        # Tuan 9 W4: bat browser console logging
        options.set_capability("goog:loggingPrefs", {"browser": "ALL"})
        driver = webdriver.Chrome(options=options)
    elif browser_name == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
        driver.set_window_size(1440, 900)
    elif browser_name == "edge":
        options = EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,900")
        driver = webdriver.Edge(options=options)
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    driver.set_page_load_timeout(30)
    return driver


@pytest.fixture(scope="session")
def qa_data_available():
    """Kiem tra xem database da nap du lieu QA (seed_qa.sql) hay chua."""
    try:
        with urlopen(f"{settings.API_URL}/products", timeout=5) as resp:
            products = json.loads(resp.read().decode("utf-8"))
        return any((p.get("name") or "").startswith("[QA]") for p in products)
    except Exception:
        return False


@pytest.fixture(autouse=True)
def skip_if_missing_qa_data(request, qa_data_available):
    if request.node.get_closest_marker("qa_data") and not qa_data_available:
        pytest.skip("Bo qua: chua chay seed_qa.sql tren Supabase (thieu san pham/voucher [QA])")


@pytest.fixture
def driver(request):
    browser_name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    drv = _create_driver(browser_name, headless)
    request.node._driver = drv
    yield drv
    try:
        drv.quit()
    except Exception:
        pass


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Tuan 8 W3: tu dong chup anh man hinh khi test fail va dinh kem pytest-html."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = getattr(item, "_driver", None)
        if drv is not None:
            safe_name = re.sub(r"[^a-zA-Z0-9_.-]+", "_", item.name)[:80]
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            filepath = os.path.join(settings.SCREENS_DIR, f"{safe_name}_{ts}.png")
            try:
                drv.save_screenshot(filepath)
                pytest_html = item.config.pluginmanager.getplugin("html")
                if pytest_html is not None:
                    extras = getattr(report, "extras", [])
                    extras.append(pytest_html.extras.image(filepath))
                    report.extras = extras
            except Exception:
                pass
