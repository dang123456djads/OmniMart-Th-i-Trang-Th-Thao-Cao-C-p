import pytest

from config import settings
from pages.admin.admin_login_page import AdminLoginPage
from pages.admin.dashboard_page import AdminDashboardPage
from pages.admin.orders_page import AdminOrdersPage
from pages.admin.vouchers_page import AdminVouchersPage
from pages.admin.shipper_page import ShipperPage


@pytest.mark.regression
@pytest.mark.high
def test_TC_ADM_001_admin_dashboard_and_navigation(driver):
    email, pw = settings.ACCOUNTS["admin"]
    login = AdminLoginPage(driver).load()
    login.login(email, pw)
    assert login.is_logged_in()

    dash = AdminDashboardPage(driver)
    assert dash.has_kpis()

    dash.go_to("/admin/orders")
    assert "/admin/orders" in driver.current_url

    dash.go_to("/admin/vouchers")
    vouchers = AdminVouchersPage(driver)
    assert vouchers.is_loaded()


@pytest.mark.regression
@pytest.mark.high
def test_TC_ADM_002_admin_orders_page_search(driver):
    email, pw = settings.ACCOUNTS["admin"]
    login = AdminLoginPage(driver).load()
    login.login(email, pw)
    assert login.is_logged_in()

    orders = AdminOrdersPage(driver).load()
    orders.search_order("1")
    assert "/admin/orders" in driver.current_url


@pytest.mark.regression
@pytest.mark.high
def test_TC_SHP_001_shipper_portal_tabs(driver):
    email, pw = settings.ACCOUNTS["shipper"]
    login = AdminLoginPage(driver).load()
    login.login(email, pw)
    assert login.is_logged_in()

    shipper = ShipperPage(driver).load()
    shipper.open_pending_tab()
    shipper.open_delivering_tab()
    assert "/admin/shipper" in driver.current_url
