import pytest

from config import settings
from pages.client.home_page import HomePage
from pages.client.login_page import LoginPage
from pages.client.product_page import ProductPage
from pages.client.cart_page import CartPage


@pytest.mark.regression
@pytest.mark.high
def test_TC_PROD_001_filter_by_category(driver):
    home = HomePage(driver).load()
    all_count = len(home.get_product_names())
    home.filter_by_category("Phụ kiện")
    filtered = home.get_product_names()
    assert 0 < len(filtered) < all_count


@pytest.mark.regression
@pytest.mark.high
def test_TC_PROD_002_search_via_navbar_enter(driver):
    home = HomePage(driver).load()
    home.search_via_navbar("Nike")
    results = home.get_product_names()
    assert len(results) > 0
    assert all("nike" in name.lower() for name in results)


@pytest.mark.regression
@pytest.mark.high
def test_TC_CART_001_add_increment_and_remove_item(driver):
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
    prod.go_to_cart()

    cart = CartPage(driver)
    assert "Nike Metcon 8 Training" in cart.get_item_names()
    cart.increment_first_item()
    cart.remove_first_item()
    assert cart.is_empty(), "Gio hang phai trong sau khi xoa san pham"


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A7): gio hang luu localStorage dung chung khong xoa khi logout", strict=False)
def test_TC_CART_004_cart_not_leaked_after_logout(driver):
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

    home.load()
    home.logout()

    # Dang nhap tai khoan thu 2 va kiem tra gio hang khong bi ke thua tu tai khoan truoc
    admin_email, admin_pw = settings.ACCOUNTS["admin"]
    login_page.load()
    login_page.login(admin_email, admin_pw)
    cart = CartPage(driver).load()
    assert cart.is_empty(), "A7: Gio hang bi ro ri sang tai khoan khac tren cung trinh duyet"


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan: 2 URL anh Unsplash ben ngoai tra ve 404/ORB", strict=False)
def test_TC_UI_001_home_no_broken_images(driver):
    home = HomePage(driver).load()
    home.scroll_to_bottom()
    broken = home.get_broken_images()
    assert len(broken) == 0, f"Phat hien anh hong: {broken}"


@pytest.mark.regression
@pytest.mark.medium
def test_TC_UI_002_home_no_uncaught_js_errors(driver):
    home = HomePage(driver).load()
    severe = [
        log for log in home.get_browser_console_errors()
        if "ERR_BLOCKED_BY_ORB" not in log.get("message", "")
        and "404" not in log.get("message", "")
    ]
    assert len(severe) == 0, f"Co loi JS nghiem trong trong console: {severe}"
