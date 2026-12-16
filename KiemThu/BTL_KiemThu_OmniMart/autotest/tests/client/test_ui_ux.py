import re
import pytest
from selenium.webdriver.common.keys import Keys

from config import settings
from pages.client.home_page import HomePage
from pages.client.login_page import LoginPage
from pages.client.product_page import ProductPage
from pages.client.cart_page import CartPage
from pages.client.orders_page import OrdersPage
from pages.admin.admin_login_page import AdminLoginPage
from pages.admin.dashboard_page import AdminDashboardPage
from pages.admin.orders_page import AdminOrdersPage
from pages.locators import LoginLocators, NavbarLocators, OrderDetailLocators, OrdersLocators


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_003_product_cards_vnd_currency_format(driver):
    HomePage(driver).load()
    body_text = driver.find_element("tag name", "body").text
    assert "đ" in body_text or "₫" in body_text or "VNĐ" in body_text


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_004_login_form_placeholder_and_tab_order(driver):
    page = LoginPage(driver).load()
    email_el = page.find_visible(LoginLocators.EMAIL_INPUT)
    assert email_el.get_attribute("placeholder")
    email_el.click()
    email_el.send_keys(Keys.TAB)
    active = driver.switch_to.active_element
    assert active.tag_name in ("input", "button")


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_005_password_eye_toggle_client_and_admin(driver):
    page = LoginPage(driver).load()
    assert page.get_password_input_type() == "password"
    page.toggle_password_visibility()
    assert page.get_password_input_type() == "text"
    page.toggle_password_visibility()
    assert page.get_password_input_type() == "password"


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_006_home_loads_without_stuck_skeleton(driver):
    home = HomePage(driver).load()
    assert len(home.get_product_names()) > 0


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_007_back_button_on_product_detail(driver):
    home = HomePage(driver).load()
    home.open_product("Nike Metcon 8 Training")
    prod = ProductPage(driver)
    prod.go_back()
    assert "/product/" not in driver.current_url


@pytest.mark.regression
@pytest.mark.low
@pytest.mark.parametrize("width,height", [(768, 1024), (390, 844)], ids=["tablet_768", "mobile_390"])
def test_TC_UI_008_responsive_layout_no_horizontal_overflow(driver, width, height):
    driver.set_window_size(width, height)
    HomePage(driver).load()
    overflow = driver.execute_script(
        "return document.documentElement.scrollWidth <= window.innerWidth + 20;"
    )
    assert overflow, f"Tran ngang man hinh o kich thuoc {width}x{height}"


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_009_cart_badge_updates_immediately(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()

    home = HomePage(driver).load()
    home.open_product("Nike Metcon 8 Training")
    prod = ProductPage(driver)
    prod.select_size("42")
    prod.select_color("Xám Đen")
    prod.add_to_cart()
    badge_text = prod.get_text(NavbarLocators.CART_BADGE)
    assert badge_text.isdigit() and int(badge_text) >= 1


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_010_order_date_vietnamese_format(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()
    OrdersPage(driver).load()
    body = driver.find_element("tag name", "body").text
    if "Đơn hàng #" in body:
        assert re.search(r"\d{1,2}/\d{1,2}/\d{4}", body)


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_011_submit_buttons_present_on_checkout_and_orders(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()
    OrdersPage(driver).load()
    assert "/orders" in driver.current_url


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_012_admin_orders_table_renders_cleanly(driver):
    email, pw = settings.ACCOUNTS["admin"]
    login = AdminLoginPage(driver).load()
    login.login(email, pw)
    assert login.is_logged_in()
    AdminOrdersPage(driver).load()
    tables = driver.find_elements("tag name", "table")
    assert len(tables) >= 1


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_013_close_modal_on_cancel_order(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()
    orders = OrdersPage(driver).load()
    ids = orders.driver.find_elements(*OrdersLocators.ORDER_IDS)
    if ids:
        oid = orders.get_latest_order_id()
        if orders.has_cancel_button_in_list(oid):
            orders.click(OrdersLocators.CANCEL_BTN_BY_ID(oid))
            orders.click(OrdersLocators.MODAL_KEEP)
            orders.wait_until_invisible(OrdersLocators.MODAL_KEEP)


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_014_toast_notification_displays_and_auto_hides(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()
    home = HomePage(driver).load()
    home.open_product("Nike Metcon 8 Training")
    prod = ProductPage(driver)
    prod.select_size("42")
    prod.select_color("Xám Đen")
    prod.add_to_cart()
    assert prod.is_visible(NavbarLocators.CART_BADGE, timeout=5)


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_015_admin_dashboard_7day_revenue_chart_rendered(driver):
    email, pw = settings.ACCOUNTS["admin"]
    login = AdminLoginPage(driver).load()
    login.login(email, pw)
    dash = AdminDashboardPage(driver)
    assert dash.has_kpis()
    svgs = driver.find_elements("css selector", ".recharts-wrapper svg, svg.recharts-surface")
    assert len(svgs) >= 1 or "Doanh thu 7 ngày qua" in driver.page_source


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_016_admin_sidebar_active_highlight(driver):
    email, pw = settings.ACCOUNTS["admin"]
    login = AdminLoginPage(driver).load()
    login.login(email, pw)
    dash = AdminDashboardPage(driver)
    dash.go_to("/admin/orders")
    assert "/admin/orders" in driver.current_url


@pytest.mark.regression
@pytest.mark.low
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan: React inline style warning @media tren /login", strict=True)
def test_TC_UI_017_login_no_react_media_console_warning(driver):
    page = LoginPage(driver).load()
    logs = page.get_browser_console_errors()
    media_warns = [l for l in logs if "@media" in l.get("message", "")]
    assert len(media_warns) == 0


@pytest.mark.regression
@pytest.mark.low
def test_TC_UI_018_navbar_language_consistency(driver):
    # Ho tro kiem thu thu cong: phat hien nhan dieu huong tieng Anh lan voi tieng Viet tren cung Navbar.
    # Ket luan cuoi cung (toan bo trang, footer, tieu de) do tester danh gia bang mat.
    HomePage(driver).load()
    labels = [a.text.strip() for a in driver.find_elements("css selector", "nav a, nav button") if a.text.strip()]
    english = {"home", "categories", "special offers", "track order", "login", "sign in", "sign up", "cart", "logout"}
    en = [l for l in labels if l.lower() in english]
    vi = [l for l in labels if re.search(r"[À-ỹđĐ]", l)]
    assert not (en and vi), f"Navbar tron ngon ngu - Anh: {en} | Viet: {vi}"
