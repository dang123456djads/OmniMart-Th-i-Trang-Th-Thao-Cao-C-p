"""Fixture pytest: driver, Page Object, đăng nhập theo vai, dọn localStorage, chụp ảnh khi lỗi (P10)."""

from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

from pages.admin.admin_login_page import AdminLoginPage
from pages.admin.categories_page import AdminCategoriesPage
from pages.admin.chat_support_page import AdminChatSupportPage
from pages.admin.dashboard_page import AdminDashboardPage
from pages.admin.orders_page import AdminOrdersPage
from pages.admin.products_page import AdminProductsPage
from pages.admin.shipper_portal_page import ShipperPortalPage
from pages.admin.users_page import AdminUsersPage
from pages.admin.vouchers_page import AdminVouchersPage
from pages.client.cart_page import CartPage
from pages.client.categories_page import CategoriesPage
from pages.client.checkout_page import CheckoutPage
from pages.client.home_page import HomePage
from pages.client.login_page import LoginPage
from pages.client.order_detail_page import OrderDetailPage, OrderHistoryPage
from pages.client.product_detail_page import ProductDetailPage
from pages.client.profile_page import ProfilePage
from pages.client.signup_page import SignUpPage
from pages.client.special_offers_page import FloatingChat, SpecialOffersPage
from pages.client.vouchers_page import VouchersPage
from pages.components.toast import Toast
from utils.config import ADMIN_URL, BROWSER, CLIENT_URL, HEADLESS, TIMEOUT
from utils.data_loader import get_account

ERR_IMG_DIR = Path(__file__).resolve().parent / "bao_cao" / "anh_loi"


@pytest.fixture(scope="function")
def driver(request):
    if BROWSER == "edge":
        opts = EdgeOptions()
        if HEADLESS:
            opts.add_argument("--headless=new")
        opts.add_argument("--window-size=1366,900")
        drv = webdriver.Edge(options=opts)
    else:
        opts = ChromeOptions()
        if HEADLESS:
            opts.add_argument("--headless=new")
        opts.add_argument("--window-size=1366,900")
        opts.add_argument("--disable-features=PasswordLeakDetection")
        opts.add_experimental_option(
            "prefs",
            {
                "credentials_enable_service": False,
                "profile.password_manager_enabled": False,
                "profile.password_manager_leak_detection": False,
            },
        )
        drv = webdriver.Chrome(options=opts)

    drv.implicitly_wait(0)
    drv.set_window_size(1366, 900)
    yield drv

    rep_call = getattr(request.node, "rep_call", None)
    if rep_call and rep_call.failed:
        ERR_IMG_DIR.mkdir(parents=True, exist_ok=True)
        safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in request.node.name)
        drv.save_screenshot(str(ERR_IMG_DIR / f"{safe_name}.png"))

    try:
        drv.execute_script(
            "window.localStorage.removeItem('omnimart_token');"
            "window.localStorage.removeItem('omnimart_user');"
            "window.localStorage.removeItem('omnimart_cart');"
        )
        drv.delete_all_cookies()
    except Exception:
        pass
    drv.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


@pytest.fixture
def client_url():
    return CLIENT_URL


@pytest.fixture
def admin_url():
    return ADMIN_URL


@pytest.fixture
def login_page(driver, client_url):
    return LoginPage(driver, client_url, TIMEOUT)


@pytest.fixture
def signup_page(driver, client_url):
    return SignUpPage(driver, client_url, TIMEOUT)


@pytest.fixture
def home_page(driver, client_url):
    return HomePage(driver, client_url, TIMEOUT)


@pytest.fixture
def categories_page(driver, client_url):
    return CategoriesPage(driver, client_url, TIMEOUT)


@pytest.fixture
def product_detail_page(driver, client_url):
    return ProductDetailPage(driver, client_url, TIMEOUT)


@pytest.fixture
def cart_page(driver, client_url):
    return CartPage(driver, client_url, TIMEOUT)


@pytest.fixture
def checkout_page(driver, client_url):
    return CheckoutPage(driver, client_url, TIMEOUT)


@pytest.fixture
def vouchers_page(driver, client_url):
    return VouchersPage(driver, client_url, TIMEOUT)


@pytest.fixture
def profile_page(driver, client_url):
    return ProfilePage(driver, client_url, TIMEOUT)


@pytest.fixture
def order_history_page(driver, client_url):
    return OrderHistoryPage(driver, client_url, TIMEOUT)


@pytest.fixture
def order_detail_page(driver, client_url):
    return OrderDetailPage(driver, client_url, TIMEOUT)


@pytest.fixture
def special_offers_page(driver, client_url):
    return SpecialOffersPage(driver, client_url, TIMEOUT)


@pytest.fixture
def floating_chat(driver, client_url):
    return FloatingChat(driver, client_url, TIMEOUT)


@pytest.fixture
def toast(driver, client_url):
    return Toast(driver, client_url, TIMEOUT)


@pytest.fixture
def admin_login_page(driver, admin_url):
    return AdminLoginPage(driver, admin_url, TIMEOUT)


@pytest.fixture
def admin_dashboard_page(driver, admin_url):
    return AdminDashboardPage(driver, admin_url, TIMEOUT)


@pytest.fixture
def admin_users_page(driver, admin_url):
    return AdminUsersPage(driver, admin_url, TIMEOUT)


@pytest.fixture
def admin_products_page(driver, admin_url):
    return AdminProductsPage(driver, admin_url, TIMEOUT)


@pytest.fixture
def admin_categories_page(driver, admin_url):
    return AdminCategoriesPage(driver, admin_url, TIMEOUT)


@pytest.fixture
def admin_orders_page(driver, admin_url):
    return AdminOrdersPage(driver, admin_url, TIMEOUT)


@pytest.fixture
def admin_vouchers_page(driver, admin_url):
    return AdminVouchersPage(driver, admin_url, TIMEOUT)


@pytest.fixture
def admin_chat_page(driver, admin_url):
    return AdminChatSupportPage(driver, admin_url, TIMEOUT)


@pytest.fixture
def shipper_portal_page(driver, admin_url):
    return ShipperPortalPage(driver, admin_url, TIMEOUT)


@pytest.fixture
def logged_in_customer(login_page):
    acc = get_account("customer")
    return login_page.open_login().login(acc["email"], acc["password"])


@pytest.fixture
def logged_in_vip(login_page):
    acc = get_account("vip")
    return login_page.open_login().login(acc["email"], acc["password"])


@pytest.fixture
def logged_in_vipexpired(login_page):
    acc = get_account("vipexpired")
    return login_page.open_login().login(acc["email"], acc["password"])


@pytest.fixture
def logged_in_noaddress(login_page):
    acc = get_account("noaddress")
    return login_page.open_login().login(acc["email"], acc["password"])


@pytest.fixture
def logged_in_admin(admin_login_page):
    acc = get_account("admin")
    return admin_login_page.open_login().login_as_staff(acc["email"], acc["password"])


@pytest.fixture
def logged_in_cskh(admin_login_page):
    acc = get_account("cskh")
    return admin_login_page.open_login().login_as_staff(acc["email"], acc["password"])


@pytest.fixture
def logged_in_thukho(admin_login_page):
    acc = get_account("thukho")
    return admin_login_page.open_login().login_as_staff(acc["email"], acc["password"])


@pytest.fixture
def logged_in_shipper(admin_login_page):
    acc = get_account("shipper")
    return admin_login_page.open_login().login_as_staff(acc["email"], acc["password"])


@pytest.fixture
def customer_pending_order(logged_in_customer, order_history_page):
    """Mở chi tiết 1 đơn pending của customer; nếu chưa có (VD đơn #1 đã bị hủy) thì đặt mới 1 đơn COD."""
    order_history_page.open_orders()
    if not order_history_page.has_pending_order():
        detail = logged_in_customer.open_home().open_product_by_name("[QA] Biên ship 500.000")
        checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
        checkout.place_order()
        order_history_page.wait_path_equals("/orders")
    return order_history_page.open_first_pending_order()
