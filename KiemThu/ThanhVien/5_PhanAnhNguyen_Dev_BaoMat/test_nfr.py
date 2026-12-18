import time
from concurrent.futures import ThreadPoolExecutor
import pytest

from config import settings
from pages.client.home_page import HomePage
from pages.client.login_page import LoginPage
from pages.client.product_page import ProductPage
from pages.client.cart_page import CartPage
from utils.api_client import ApiClient


@pytest.mark.regression
@pytest.mark.medium
def test_TC_NFR_01_api_response_time_under_20_concurrent_requests():
    api = ApiClient()

    def _hit_products(_):
        t0 = time.perf_counter()
        status, _ = api.get("/products")
        return status, time.perf_counter() - t0

    with ThreadPoolExecutor(max_workers=20) as pool:
        results = list(pool.map(_hit_products, range(20)))

    statuses = [r[0] for r in results]
    latencies = [r[1] for r in results]
    avg_sec = sum(latencies) / len(latencies)
    assert all(s == 200 for s in statuses), f"Co request loi duoi tai 20 luong: {statuses}"
    assert avg_sec < 3.0, f"Thoi gian phan hoi trung binh qua cham: {avg_sec:.2f}s"


@pytest.mark.regression
@pytest.mark.high
def test_TC_NFR_02_browser_compatibility_home_and_login(driver):
    """Kiem tra tuong thich trinh duyet (chay voi --browser=chrome|firefox|edge)."""
    home = HomePage(driver).load()
    assert len(home.get_product_names()) > 0
    login = LoginPage(driver).load()
    email, pw = settings.ACCOUNTS["customer"]
    login.login(email, pw)
    assert login.is_logged_in()


@pytest.mark.regression
@pytest.mark.low
def test_TC_NFR_03_usability_uc01_flow_within_5_minutes(driver):
    start = time.perf_counter()
    email, pw = settings.ACCOUNTS["customer"]
    login = LoginPage(driver).load()
    login.login(email, pw)
    assert login.is_logged_in()

    home = HomePage(driver).load()
    home.open_product("Nike Metcon 8 Training")
    prod = ProductPage(driver)
    prod.select_size("42")
    prod.select_color("Xám Đen")
    prod.add_to_cart()
    prod.go_to_cart()
    assert "Nike Metcon 8 Training" in CartPage(driver).get_item_names()
    elapsed = time.perf_counter() - start
    assert elapsed <= 300, f"UC01 vuot qua 5 phut: {elapsed:.1f}s"


@pytest.mark.regression
@pytest.mark.high
def test_TC_NFR_04_password_not_exposed_in_login_response():
    api = ApiClient()
    email, pw = settings.ACCOUNTS["customer"]
    status, data = api.post("/auth/login", {"email": email, "password": pw})
    assert status == 200
    user_obj = data.get("user") if isinstance(data, dict) else {}
    assert "password" not in user_obj or user_obj.get("password") != pw
