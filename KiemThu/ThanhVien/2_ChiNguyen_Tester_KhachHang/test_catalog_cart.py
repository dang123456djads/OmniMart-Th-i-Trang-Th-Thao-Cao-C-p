import pytest
from selenium.webdriver.support.ui import Select, WebDriverWait

from config import settings
from pages.client.home_page import HomePage
from pages.client.login_page import LoginPage
from pages.client.product_page import ProductPage
from pages.client.cart_page import CartPage
from pages.locators import HomeLocators, ProductDetailLocators
from utils.api_client import ApiClient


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
def test_TC_PROD_003_home_displays_categories_and_products(driver):
    home = HomePage(driver).load()
    assert len(home.get_product_names()) > 0


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.qa_data
def test_TC_PROD_004_filter_empty_category(driver):
    home = HomePage(driver).load()
    driver.get(f"{settings.CLIENT_URL}/categories")
    home.find_visible(("xpath", "//h1"))
    home.find_clickable(("xpath", "//aside//button[contains(., 'Phụ kiện')]")).click()
    home.find_visible(("xpath", "//h1[normalize-space()='Phụ kiện']"))
    home.find_clickable(("xpath", "//button[.//span[normalize-space()='[QA] Danh mục rỗng']]")).click()
    assert home.is_visible(("xpath", "//*[contains(text(), '0 sản phẩm')]"), timeout=5) or len(home.get_product_names()) == 0


@pytest.mark.regression
@pytest.mark.medium
def test_TC_PROD_005_search_nonexistent_keyword(driver):
    home = HomePage(driver).load()
    home.search_via_navbar("khong_ton_tai_xyz_99999")
    assert len(home.get_product_names()) == 0 or home.is_visible(HomeLocators.EMPTY_STATE, timeout=3)


@pytest.mark.regression
@pytest.mark.medium
def test_TC_PROD_006_search_special_chars_and_long_string(driver):
    home = HomePage(driver).load()
    home.search_via_navbar("@#$%^&*()_" + "a" * 80)
    assert "search=" in driver.current_url


@pytest.mark.regression
@pytest.mark.high
def test_TC_PROD_007_product_detail_select_variant(driver):
    home = HomePage(driver).load()
    home.open_product("Nike Metcon 8 Training")
    prod = ProductPage(driver)
    assert "Nike Metcon 8 Training" in prod.get_title()
    prod.select_size("42")
    prod.select_color("Xám Đen")


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_TC_PROD_008_variant_custom_price_displayed(driver):
    home = HomePage(driver).load()
    home.open_product("[QA] Tồn kho & biến thể")
    prod = ProductPage(driver)
    prod.select_size("XL")
    assert "350.000" in driver.page_source or "350,000" in driver.page_source


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_TC_PROD_009_vip_price_displayed_for_vip_user(driver):
    email, pw = settings.ACCOUNTS["vip"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()

    home = HomePage(driver).load()
    home.open_product("[QA] Tồn kho & biến thể")
    prod = ProductPage(driver)
    assert prod.has_vip_price_badge() or "VIP" in driver.page_source


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A8/Q10): gia VIP cho bien the gia rieng chua khop", strict=True)
def test_TC_PROD_010_vip_price_for_custom_price_variant(driver):
    email, pw = settings.ACCOUNTS["vip"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()

    home = HomePage(driver).load()
    home.open_product("[QA] Tồn kho & biến thể")
    prod = ProductPage(driver)
    prod.select_size("XL")
    # Expected (Q10): gia VIP bien the XL = 350.000 x 270.000 / 300.000 = 315.000d
    assert prod.has_vip_price_badge()
    assert "315.000" in driver.page_source or "315,000" in driver.page_source, "Khong hien thi gia VIP 315.000d cho bien the XL"


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.qa_data
def test_TC_PROD_011_product_without_vip_price_hides_vip_badge(driver):
    api = ApiClient()
    _, products = api.get("/products")
    no_vip = next((p for p in products if "[QA] Không có giá VIP" in (p.get("name") or "")), None)
    assert no_vip is not None, "Thieu san pham [QA] Khong co gia VIP"
    driver.get(f"{settings.CLIENT_URL}/product/{no_vip['id']}")
    prod = ProductPage(driver)
    prod.find_visible(ProductDetailLocators.TITLE)
    assert not prod.has_vip_price_badge()


@pytest.mark.regression
@pytest.mark.medium
def test_TC_PROD_012_sort_products_by_price_and_rating():
    # Expected: HTTP 200, danh sach dung thu tu gia tang / gia giam / danh gia giam dan
    api = ApiClient()
    for sort, key, reverse in (("price_asc", "price", False), ("price_desc", "price", True), ("rating", "rating", True)):
        status, products = api.get(f"/products?sort={sort}")
        assert status == 200 and len(products) >= 2, f"sort={sort} -> HTTP {status}"
        values = [float(p.get(key) or 0) for p in products]
        assert values == sorted(values, reverse=reverse), f"sort={sort} sai thu tu: {values[:8]}..."


@pytest.mark.regression
@pytest.mark.medium
def test_TC_PROD_013_product_detail_reviews_section(driver):
    home = HomePage(driver).load()
    home.open_product("Nike Metcon 8 Training")
    prod = ProductPage(driver)
    assert prod.has_reviews_section()


@pytest.mark.regression
@pytest.mark.low
def test_TC_PROD_014_home_load_more_pagination(driver):
    # Expected: ban dau hien thi 20 the; sau khi bam 'Xem them san pham' hien thi >= 21 the
    _, products = ApiClient().get("/products")
    if len(products) < 21:
        pytest.skip(f"Can >= 21 san pham, CSDL hien co {len(products)}")
    home = HomePage(driver).load()
    assert len(home.get_product_names()) == 20
    assert home.click_load_more_if_present(), "Khong thay nut 'Xem them san pham'"
    WebDriverWait(driver, settings.DEFAULT_TIMEOUT).until(lambda d: len(home.get_product_names()) > 20)
    assert len(home.get_product_names()) == min(len(products), 40)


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
def test_TC_CART_002_decrement_from_1_removes_item(driver):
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
    cart.decrement_first_item()
    assert cart.is_empty()


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.qa_data
def test_TC_CART_003_two_variants_same_product_stored_separately(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()

    home = HomePage(driver).load()
    home.open_product("[QA] Tồn kho & biến thể")
    prod = ProductPage(driver)
    prod.select_size("L")
    prod.select_color("Đỏ")
    prod.add_to_cart()
    prod.select_size("XL")
    prod.select_color("Đỏ")
    prod.add_to_cart()
    prod.go_to_cart()

    cart = CartPage(driver)
    assert len(cart.get_item_names()) >= 2


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A7): gio hang luu localStorage dung chung khong xoa khi logout", strict=True)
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

    admin_email, admin_pw = settings.ACCOUNTS["admin"]
    login_page.load()
    login_page.login(admin_email, admin_pw)
    cart = CartPage(driver).load()
    assert cart.is_empty(), "A7: Gio hang bi ro ri sang tai khoan khac tren cung trinh duyet"


@pytest.mark.regression
@pytest.mark.high
def test_TC_CART_005_api_post_cart_valid_quantity():
    api = ApiClient()
    token, _ = api.login("customer")
    _, products = api.get("/products")
    pid = products[0]["id"]
    _, detail = api.get(f"/products/{pid}")
    variants = detail.get("product_variants") or detail.get("variants") or []
    vid = next((v["id"] for v in variants if (v.get("stock") or 0) > 0), variants[0]["id"])
    status, _ = api.post("/cart", {"variant_id": vid, "quantity": 1}, token=token)
    assert status in (200, 201)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.parametrize("qty", [0, -1], ids=["qty_0", "qty_neg1"])
def test_TC_CART_006_api_post_cart_rejects_zero_or_negative(qty):
    api = ApiClient()
    token, _ = api.login("customer")
    _, products = api.get("/products")
    pid = products[0]["id"]
    status, _ = api.post("/cart", {"product_id": pid, "quantity": qty}, token=token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_TC_CART_007_api_post_cart_rejects_over_stock():
    api = ApiClient()
    token, _ = api.login("customer")
    _, products = api.get("/products")
    qa_prod = next(p for p in products if "[QA] Tồn kho" in p.get("name", ""))
    status, _ = api.post("/cart", {"product_id": qa_prod["id"], "quantity": 999999}, token=token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_TC_CART_008_api_post_cart_rejects_out_of_stock_variant():
    api = ApiClient()
    token, _ = api.login("customer")
    _, products = api.get("/products")
    qa_prod = next(p for p in products if "[QA] Tồn kho" in p.get("name", ""))
    _, detail = api.get(f"/products/{qa_prod['id']}")
    variants = detail.get("product_variants") or detail.get("variants") or []
    oos = next((v for v in variants if (v.get("stock") or 0) == 0), None)
    if not oos:
        pytest.skip("Khong tim thay bien the ton kho = 0")
    status, _ = api.post("/cart", {"product_id": qa_prod["id"], "variant_id": oos["id"], "quantity": 1}, token=token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A26): API /cart khong validate kieu du lieu quantity", strict=True)
@pytest.mark.parametrize("bad_qty", ["abc", "2", 1.5])
def test_TC_CART_009_api_post_cart_rejects_invalid_type(bad_qty):
    # Expected: HTTP 400 yeu cau so nguyen duong (gui variant_id hop le de chi kiem quantity)
    api = ApiClient()
    token, _ = api.login("customer")
    _, products = api.get("/products")
    _, detail = api.get(f"/products/{products[0]['id']}")
    variant = (detail.get("product_variants") or [])[0]
    status, _ = api.post("/cart", {"variant_id": variant["id"], "quantity": bad_qty}, token=token)
    _, cart = api.get("/cart", token=token)
    for row in cart or []:
        if (row.get("product_variants") or {}).get("id") == variant["id"]:
            api.delete(f"/cart/{row['id']}", token=token)
    assert status == 400, f"quantity={bad_qty!r} -> HTTP {status}"


@pytest.mark.regression
@pytest.mark.low
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A9/Q3): trang Gio hang hien thi sai phi ship", strict=True)
def test_TC_CART_010_cart_displays_shipping_fee_per_q3(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    home = HomePage(driver).load()
    home.open_product("[QA] Biên ship 499.999")
    prod = ProductPage(driver)
    prod.select_size("M")
    prod.select_color("Đen")
    prod.add_to_cart()
    prod.go_to_cart()
    assert "30.000" in driver.page_source


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan: 2 URL anh Unsplash ben ngoai tra ve 404/ORB", strict=True)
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
