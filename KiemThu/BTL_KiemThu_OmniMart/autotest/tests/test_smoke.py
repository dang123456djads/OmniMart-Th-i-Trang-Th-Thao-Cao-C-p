import json
from urllib.request import urlopen, Request
import pytest

from config import settings
from pages.client.home_page import HomePage
from pages.client.login_page import LoginPage
from pages.client.product_page import ProductPage
from pages.client.cart_page import CartPage
from pages.client.checkout_page import CheckoutPage
from pages.client.orders_page import OrdersPage
from pages.admin.admin_login_page import AdminLoginPage
from pages.admin.dashboard_page import AdminDashboardPage
from pages.admin.orders_page import AdminOrdersPage
from pages.admin.shipper_page import ShipperPage

_SMOKE_CTX = {}


def _pick_smoke_product(qa_data_available: bool):
    if qa_data_available:
        return ("[QA] Tồn kho & biến thể", "L", "Đỏ")
    return ("Nike Metcon 8 Training", "42", "Xám Đen")


@pytest.mark.smoke
@pytest.mark.high
def test_SMK_01_home_renders_products(driver):
    home = HomePage(driver).load()
    names = home.get_product_names()
    assert len(names) > 0, "Trang chu khong hien thi san pham nao"


@pytest.mark.smoke
@pytest.mark.high
def test_SMK_02_customer_login_success(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in(), "Khach hang dang nhap khong thanh cong"


@pytest.mark.smoke
@pytest.mark.high
def test_SMK_03_product_detail_add_to_cart(driver, qa_data_available):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()

    prod_name, size, color = _pick_smoke_product(qa_data_available)
    home = HomePage(driver).load()
    home.open_product(prod_name)

    prod_page = ProductPage(driver)
    assert prod_name in prod_page.get_title()
    prod_page.select_size(size)
    prod_page.select_color(color)
    prod_page.add_to_cart()
    prod_page.go_to_cart()

    cart_page = CartPage(driver)
    assert prod_name in cart_page.get_item_names()


@pytest.mark.smoke
@pytest.mark.high
def test_SMK_04_checkout_cod_creates_pending_order(driver, qa_data_available):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()

    prod_name, size, color = _pick_smoke_product(qa_data_available)
    home = HomePage(driver).load()
    home.open_product(prod_name)

    prod_page = ProductPage(driver)
    prod_page.select_size(size)
    prod_page.select_color(color)
    prod_page.add_to_cart()
    prod_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.select_cod()
    checkout_page.place_order()

    orders_page = OrdersPage(driver)
    latest_id = orders_page.get_latest_order_id()
    assert latest_id.isdigit(), "Khong lay duoc ma don hang sau checkout"
    assert "Đang xử lý" in orders_page.get_order_status(latest_id)
    _SMOKE_CTX["order_id"] = latest_id


@pytest.mark.smoke
@pytest.mark.high
def test_SMK_05_admin_login_and_dashboard(driver):
    email, pw = settings.ACCOUNTS["admin"]
    admin_login = AdminLoginPage(driver).load()
    admin_login.login(email, pw)
    assert admin_login.is_logged_in()

    dashboard = AdminDashboardPage(driver)
    assert dashboard.has_kpis(), "Dashboard WebAdmin khong hien thi KPI"


@pytest.mark.smoke
@pytest.mark.high
def test_SMK_06_admin_orders_lists_latest_order(driver):
    email, pw = settings.ACCOUNTS["admin"]
    admin_login = AdminLoginPage(driver).load()
    admin_login.login(email, pw)
    assert admin_login.is_logged_in()

    orders_page = AdminOrdersPage(driver).load()
    order_id = _SMOKE_CTX.get("order_id")
    if order_id:
        orders_page.search_order(order_id)
        assert orders_page.has_order(order_id), f"Khong thay don #{order_id} trong WebAdmin"


@pytest.mark.smoke
@pytest.mark.high
def test_SMK_07_shipper_claim_and_complete_order(driver):
    order_id = _SMOKE_CTX.get("order_id")
    if not order_id:
        pytest.skip("Can chay SMK_04 truoc de tao don pending cho smoke test")

    email, pw = settings.ACCOUNTS["shipper"]
    admin_login = AdminLoginPage(driver).load()
    admin_login.login(email, pw)
    assert admin_login.is_logged_in()

    shipper_page = ShipperPage(driver).load()
    shipper_page.open_pending_tab()
    shipper_page.claim_order(order_id)

    shipper_page.open_delivering_tab()
    shipper_page.complete_order(order_id)


@pytest.mark.smoke
@pytest.mark.high
def test_SMK_08_api_get_products_200():
    req = Request(f"{settings.API_URL}/products")
    with urlopen(req, timeout=10) as resp:
        assert resp.status == 200
        data = json.loads(resp.read().decode("utf-8"))
        assert isinstance(data, list) and len(data) > 0
