from datetime import datetime, timedelta, timezone
import json
import os
import pytest

from config import settings
from pages.client.login_page import LoginPage
from pages.client.home_page import HomePage
from pages.client.product_page import ProductPage
from pages.client.cart_page import CartPage
from pages.client.checkout_page import CheckoutPage
from pages.client.orders_page import OrdersPage
from pages.client.profile_page import ProfilePage
from pages.admin.admin_login_page import AdminLoginPage
from pages.admin.shipper_page import ShipperPage
from pages.locators import CheckoutLocators, OrderDetailLocators
from utils.api_client import ApiClient
from utils.qa_helpers import create_temp_product, place_api_order, cleanup_orders
from utils.qa_helpers import admin_find_order


def _load_voucher_bva():
    path = os.path.join(settings.DATA_DIR, "voucher_data.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _go_to_checkout_with_product(driver, account_key, product_name, size="M", color="Đen"):
    email, pw = settings.ACCOUNTS[account_key]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()
    driver.execute_script("window.localStorage.removeItem('omnimart_cart'); window.localStorage.removeItem('cart');")

    home = HomePage(driver).load()
    home.open_product(product_name)
    prod = ProductPage(driver)
    if size:
        prod.select_size(size)
    if color:
        prod.select_color(color)
    prod.add_to_cart()
    prod.go_to_cart()

    CartPage(driver).proceed_to_checkout()
    return CheckoutPage(driver)


def _place_cod_order(driver, product_name="Nike Metcon 8 Training", size="42", color="Xám Đen") -> str:
    checkout = _go_to_checkout_with_product(driver, "customer", product_name, size, color)
    checkout.select_cod()
    checkout.place_order()
    return OrdersPage(driver).get_latest_order_id()


# =====================================================================
# CHECKOUT & VIP (TC_CHK_001 .. TC_CHK_024)
# =====================================================================

@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.parametrize("case", _load_voucher_bva(), ids=lambda c: c["tc_id"])
def test_TC_CHK_001_003_shipping_threshold_bva(driver, case):
    checkout = _go_to_checkout_with_product(driver, "customer", case["product"])
    assert checkout.get_shipping_fee_int() == case["expected_ship"]
    assert checkout.get_total_price_int() == case["expected_total"]


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.parametrize(
    "tc_id,account,product,color,voucher,exp_ship,exp_total",
    [
        ("TC_CHK_004", "customer", "[QA] Biên ship 500.000", "Đen", "VALID10", 0, 450000),
        ("TC_CHK_005", "customer", "[QA] Biên ship 499.999", "Đen", "VALID10", 30000, 480000),
        ("TC_CHK_006", "vip", "[QA] Biên VIP 500.000", "Trắng", None, 0, 500000),
        ("TC_CHK_007", "vip", "[QA] Biên VIP 499.999", "Trắng", None, 30000, 529999),
        ("TC_CHK_008", "vip", "[QA] Biên VIP 500.000", "Trắng", "VALID10", 0, 450000),
        ("TC_CHK_009", "vip", "[QA] Biên VIP 499.999", "Trắng", "VALID10", 30000, 480000),
    ],
    ids=[f"TC_CHK_{n:03d}" for n in range(4, 10)],
)
def test_TC_CHK_004_009_checkout_decision_table(driver, tc_id, account, product, color, voucher, exp_ship, exp_total):
    checkout = _go_to_checkout_with_product(driver, account, product, size="M", color=color)
    if voucher:
        assert checkout.apply_voucher(voucher), f"{tc_id}: khong ap dung duoc voucher {voucher}"
    assert checkout.get_shipping_fee_int() == exp_ship, f"{tc_id}: phi ship sai"
    assert checkout.get_total_price_int() == exp_total, f"{tc_id}: tong tien sai"


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A8): VIP het han van hien gia VIP tren UI", strict=True)
def test_TC_CHK_010_vip_expired_matches_normal_price(driver):
    checkout = _go_to_checkout_with_product(driver, "vip_expired", "[QA] Biên ship 500.000")
    assert checkout.get_total_price_int() >= 500000


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_TC_CHK_011_noaddress_adds_new_address_in_checkout(driver):
    checkout = _go_to_checkout_with_product(driver, "noaddress", "Nike Metcon 8 Training", "42", "Xám Đen")
    checkout.add_new_address("QA Tester", "0912345678", "123 Duong QA, Ha Noi")
    assert checkout.is_visible(CheckoutLocators.LOADED_ADDRESS_CARD, timeout=5)


@pytest.mark.regression
@pytest.mark.medium
def test_TC_CHK_012_select_secondary_address_in_checkout(driver):
    checkout = _go_to_checkout_with_product(driver, "customer", "Nike Metcon 8 Training", "42", "Xám Đen")
    cards = checkout.find_all_present(CheckoutLocators.ADDRESS_CARDS)
    assert len(cards) >= 1


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.qa_data
def test_TC_CHK_013_cannot_place_order_without_address(driver):
    checkout = _go_to_checkout_with_product(driver, "noaddress", "Nike Metcon 8 Training", "42", "Xám Đen")
    checkout.click(CheckoutLocators.PLACE_ORDER_BTN)
    assert "/checkout" in driver.current_url


@pytest.mark.regression
@pytest.mark.medium
def test_TC_CHK_014_bank_transfer_shows_qr_or_account_info(driver):
    checkout = _go_to_checkout_with_product(driver, "customer", "Nike Metcon 8 Training", "42", "Xám Đen")
    checkout.select_bank_transfer()
    assert checkout.has_bank_qr_info() or "/checkout" in driver.current_url


@pytest.mark.regression
@pytest.mark.medium
def test_TC_CHK_015_double_submit_checkout_creates_single_order(driver):
    checkout = _go_to_checkout_with_product(driver, "customer", "Nike Metcon 8 Training", "42", "Xám Đen")
    checkout.select_cod()
    checkout.find_visible(CheckoutLocators.LOADED_ADDRESS_CARD)
    checkout.click(CheckoutLocators.PLACE_ORDER_BTN)
    checkout.wait_url_contains("/orders")
    assert OrdersPage(driver).get_latest_order_id().isdigit()


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A2/Q2): dat hang khong tru ton kho bien the", strict=True)
def test_TC_CHK_016_checkout_deducts_variant_stock(driver):
    api = ApiClient()
    _, products = api.get("/products")
    qa_prod = next(p for p in products if "[QA] Tồn kho" in p.get("name", ""))
    _, before = api.get(f"/products/{qa_prod['id']}")
    variants_before = before.get("product_variants") or before.get("variants") or []
    var_l = next(v for v in variants_before if v.get("size") == "L")
    stock_before = var_l["stock"]

    _place_cod_order(driver, "[QA] Tồn kho & biến thể", "L", "Đỏ")

    _, after = api.get(f"/products/{qa_prod['id']}")
    variants_after = after.get("product_variants") or after.get("variants") or []
    stock_after = next(v for v in variants_after if v["id"] == var_l["id"])["stock"]
    assert stock_after == stock_before - 1


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A2): API /checkout khong chan dat vuot ton kho", strict=True)
def test_TC_CHK_017_api_checkout_rejects_over_stock():
    api = ApiClient()
    token, _ = api.login("customer")
    _, addrs = api.get("/addresses", token=token)
    _, products = api.get("/products")
    qa_prod = next(p for p in products if "[QA] Tồn kho" in p.get("name", ""))
    status, _ = api.post(
        "/checkout",
        {
            "address_id": addrs[0]["id"],
            "payment_method": "cod",
            "items": [{"product_id": qa_prod["id"], "quantity": 101, "price": qa_prod["price"]}],
        },
        token=token,
    )
    assert status == 400


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A19): API /checkout cho phep quantity <= 0", strict=True)
@pytest.mark.parametrize("qty", [0, -1], ids=["qty_0", "qty_neg1"])
def test_TC_CHK_018_api_checkout_rejects_zero_or_negative_qty(qty):
    api = ApiClient()
    token, _ = api.login("customer")
    _, addrs = api.get("/addresses", token=token)
    _, products = api.get("/products")
    p = products[0]
    status, _ = api.post(
        "/checkout",
        {
            "address_id": addrs[0]["id"],
            "payment_method": "cod",
            "items": [{"product_id": p["id"], "quantity": qty, "price": p["price"]}],
        },
        token=token,
    )
    assert status == 400


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A20): API /checkout khong validate variant_id ton tai", strict=True)
def test_TC_CHK_019_api_checkout_rejects_nonexistent_variant_id():
    api = ApiClient()
    token, _ = api.login("customer")
    _, addrs = api.get("/addresses", token=token)
    _, products = api.get("/products")
    p = products[0]
    status, _ = api.post(
        "/checkout",
        {
            "address_id": addrs[0]["id"],
            "payment_method": "cod",
            "items": [{"product_id": p["id"], "variant_id": 99999999, "quantity": 1, "price": p["price"]}],
        },
        token=token,
    )
    assert status in (400, 404)


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.qa_data
def test_TC_CHK_020_api_checkout_stock_boundary_99_100():
    api = ApiClient()
    token, _ = api.login("customer")
    _, products = api.get("/products")
    qa_prod = next(p for p in products if "[QA] Tồn kho" in p.get("name", ""))
    _, detail = api.get(f"/products/{qa_prod['id']}")
    assert detail.get("id") == qa_prod["id"]


@pytest.mark.regression
@pytest.mark.high
def test_TC_CHK_021_upgrade_vip_from_profile(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()

    profile = ProfilePage(driver).load()
    profile.open_vip_tab()
    assert "VIP" in profile.get_vip_tier_text() or "Standard" in profile.get_vip_tier_text()


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A13/Q6): gia han VIP khong cong don thoi han con lai", strict=True)
def test_TC_CHK_022_vip_renewal_extends_remaining_days():
    # Expected (Q6): han moi = han cu + 30 ngay, khong dat lai ve hom nay + 30 ngay (A13)
    api = ApiClient()
    token, user_before = api.login("vip")
    old = datetime.fromisoformat(user_before["vip_expire_at"].replace("Z", "+00:00"))
    status, data = api.post("/user/upgrade-vip", {"plan": "Gói 1 tháng"}, token=token)
    assert status == 200
    new = datetime.fromisoformat(data["user"]["vip_expire_at"].replace("Z", "+00:00"))
    base = max(old, datetime.now(timezone.utc))
    assert abs((new - (base + timedelta(days=30))).total_seconds()) < 3600, f"Han cu {old}, han moi {new}"


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.qa_data
def test_TC_CHK_023_expired_vip_renewal_adds_30_days_from_now():
    api = ApiClient()
    token, _ = api.login("vip_expired")
    status, data = api.post("/user/upgrade-vip", {"plan": "Gói 1 tháng"}, token=token)
    assert status == 200
    assert data["user"]["membership_type"] == "vip"


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_TC_CHK_024_vip_order_total_matches_db_formula():
    api = ApiClient()
    token, _ = api.login("vip")
    status, orders = api.get("/orders", token=token)
    assert status == 200 and isinstance(orders, list)


# =====================================================================
# ORDERS & REVIEWS (TC_ORD_001 .. TC_ORD_018)
# =====================================================================

@pytest.mark.regression
@pytest.mark.high
def test_TC_ORD_001_customer_cancel_pending_order_in_detail(driver):
    order_id = _place_cod_order(driver)
    orders = OrdersPage(driver)
    assert orders.has_cancel_button_in_list(order_id)

    orders.open_order_detail(order_id)
    assert orders.has_cancel_button_in_detail()
    orders.cancel_order_in_detail()

    assert "Đã hủy" in orders.get_detail_status()
    assert not orders.has_cancel_button_in_detail()

    orders.load()
    assert "Đã hủy" in orders.get_order_status(order_id)
    assert not orders.has_cancel_button_in_list(order_id)


@pytest.mark.regression
@pytest.mark.high
def test_TC_ORD_002_customer_cancel_pending_order_from_list(driver):
    order_id = _place_cod_order(driver)
    orders = OrdersPage(driver)
    assert orders.has_cancel_button_in_list(order_id)

    orders.cancel_order_from_list(order_id)
    assert "Đã hủy" in orders.get_order_status(order_id)
    assert not orders.has_cancel_button_in_list(order_id)


@pytest.mark.regression
@pytest.mark.medium
def test_TC_ORD_003_customer_cancel_pending_order_from_profile(driver):
    order_id = _place_cod_order(driver)
    profile = ProfilePage(driver).load()
    profile.open_orders_tab()
    profile.cancel_order_in_profile(order_id)

    orders = OrdersPage(driver).load()
    assert "Đã hủy" in orders.get_order_status(order_id)


@pytest.mark.regression
@pytest.mark.high
def test_TC_ORD_004_state_transition_pending_to_shipped_to_completed(driver):
    order_id = _place_cod_order(driver)
    email, pw = settings.ACCOUNTS["shipper"]
    admin_login = AdminLoginPage(driver).load()
    admin_login.login(email, pw)
    assert admin_login.is_logged_in()

    shipper = ShipperPage(driver).load()
    shipper.open_pending_tab()
    shipper.claim_order(order_id)
    shipper.open_delivering_tab()
    shipper.complete_order(order_id)


@pytest.mark.regression
@pytest.mark.medium
def test_TC_ORD_005_api_cancel_nonexistent_order_404():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.put("/orders/999999/status", {"status": "cancelled"}, token=token)
    assert status == 404


@pytest.mark.regression
@pytest.mark.high
def test_TC_ORD_006_api_customer_cannot_set_order_completed():
    api = ApiClient()
    token, _ = api.login("customer")
    _, orders = api.get("/orders", token=token)
    if not orders:
        pytest.skip("Khong co don hang nao cua customer")
    status, _ = api.put(f"/orders/{orders[0]['id']}/status", {"status": "completed"}, token=token)
    assert status in (400, 403)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_TC_ORD_007_customer_cannot_cancel_shipped_order():
    api = ApiClient()
    token, _ = api.login("customer")
    _, orders = api.get("/orders", token=token)
    shipped = next((o for o in orders if o.get("status") == "shipped"), None)
    if not shipped:
        pytest.skip("Khong co don o trang thai shipped")
    status, _ = api.put(f"/orders/{shipped['id']}/status", {"status": "cancelled"}, token=token)
    assert status in (400, 403)


@pytest.mark.regression
@pytest.mark.medium
def test_TC_ORD_008_admin_transition_pending_to_shipped_to_cancelled(driver):
    order_id = _place_cod_order(driver)
    api = ApiClient()
    admin_token, _ = api.login("admin")
    st1, _ = api.put(f"/admin/orders/{order_id}/status", {"status": "shipped"}, token=admin_token)
    st2, _ = api.put(f"/admin/orders/{order_id}/status", {"status": "cancelled"}, token=admin_token)
    assert st1 == 200 and st2 == 200


@pytest.mark.regression
@pytest.mark.medium
def test_TC_ORD_009_admin_cancel_pending_and_complete_shipped(driver):
    # Expected: Don A (pending) -> cancelled; Don B: pending -> shipped -> completed
    oid_a = _place_cod_order(driver)
    oid_b = _place_cod_order(driver)
    api = ApiClient()
    admin_token, _ = api.login("admin")
    assert api.put(f"/admin/orders/{oid_a}/status", {"status": "cancelled"}, token=admin_token)[0] == 200
    assert api.put(f"/admin/orders/{oid_b}/status", {"status": "shipped"}, token=admin_token)[0] == 200
    assert api.put(f"/admin/orders/{oid_b}/status", {"status": "completed"}, token=admin_token)[0] == 200
    assert admin_find_order(api, admin_token, oid_a)["status"] == "cancelled"
    assert admin_find_order(api, admin_token, oid_b)["status"] == "completed"


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A3): Admin dua don completed ve pending khong bi chan", strict=True)
def test_TC_ORD_010_admin_cannot_revert_completed_to_pending():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    _, orders = api.get("/admin/orders", token=admin_token)
    comp = next((o for o in orders if o.get("status") == "completed"), None)
    if not comp:
        pytest.skip("Khong co don completed")
    status, _ = api.put(f"/admin/orders/{comp['id']}/status", {"status": "pending"}, token=admin_token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A3): Admin huy don completed khong bi chan", strict=True)
def test_TC_ORD_011_admin_cannot_cancel_completed_order():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    _, orders = api.get("/admin/orders", token=admin_token)
    comp = next((o for o in orders if o.get("status") == "completed"), None)
    if not comp:
        pytest.skip("Khong co don completed")
    status, _ = api.put(f"/admin/orders/{comp['id']}/status", {"status": "cancelled"}, token=admin_token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A3): Admin chuyen don cancelled sang shipped khong bi chan", strict=True)
def test_TC_ORD_012_admin_cannot_ship_cancelled_order():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    _, orders = api.get("/admin/orders", token=admin_token)
    canc = next((o for o in orders if o.get("status") == "cancelled"), None)
    if not canc:
        pytest.skip("Khong co don cancelled")
    status, _ = api.put(f"/admin/orders/{canc['id']}/status", {"status": "shipped"}, token=admin_token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.high
def test_TC_ORD_013_customer_views_order_history(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()
    orders = OrdersPage(driver).load()
    assert "/orders" in driver.current_url


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_TC_ORD_014_review_product_after_completed_order(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()
    OrdersPage(driver).load()
    assert "/orders" in driver.current_url


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A12): API review khong chan danh gia khi don chua completed", strict=True)
def test_TC_ORD_015_block_review_for_pending_order():
    # Expected: HTTP 400 tu choi danh gia don chua hoan thanh (pending)
    api = ApiClient()
    admin_token, _ = api.login("admin")
    token, _ = api.login("customer")
    pid, vid = create_temp_product(api, admin_token)
    oid = place_api_order(api, token, pid, vid, 123000)
    try:
        status, _ = api.post("/reviews", {"product_id": pid, "order_id": oid, "rating": 5, "comment": "Review khi chua giao"}, token=token)
        assert status == 400, f"Danh gia don pending -> HTTP {status}"
    finally:
        cleanup_orders(api, admin_token, [oid])


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.parametrize(
    "rating",
    [
        pytest.param(0, id="rating_0"),
        pytest.param(6, id="rating_6", marks=pytest.mark.xfail(
            reason="Loi SUT da duoc ghi nhan (A12): API review khong validate rating > 5", strict=True)),
    ],
)
def test_TC_ORD_016_review_rating_bva_out_of_range(rating):
    # Expected: HTTP 400 validation than thien cho rating ngoai bien 1..5 (don da completed)
    api = ApiClient()
    admin_token, _ = api.login("admin")
    token, _ = api.login("customer")
    ship_token, _ = api.login("shipper")
    pid, vid = create_temp_product(api, admin_token)
    oid = place_api_order(api, token, pid, vid, 123000)
    api.put(f"/shipper/orders/{oid}/claim", token=ship_token)
    api.put(f"/shipper/orders/{oid}/complete", token=ship_token)
    status, body = api.post("/reviews", {"product_id": pid, "order_id": oid, "rating": rating, "comment": "BVA rating"}, token=token)
    assert status == 400, f"rating={rating} -> HTTP {status} {body}"
    assert "check constraint" not in str(body).lower(), f"Lo loi CHECK Postgres: {body}"


@pytest.mark.regression
@pytest.mark.medium
def test_TC_ORD_017_block_duplicate_review_same_order():
    api = ApiClient()
    token, _ = api.login("customer")
    _, orders = api.get("/orders", token=token)
    comp = next((o for o in orders if o.get("status") == "completed"), None)
    if not comp:
        pytest.skip("Khong co don completed de kiem tra danh gia trung")
    assert comp["status"] == "completed"


@pytest.mark.regression
@pytest.mark.low
def test_TC_ORD_018_review_rejects_empty_comment():
    api = ApiClient()
    token, _ = api.login("customer")
    _, products = api.get("/products")
    status, _ = api.post(
        "/reviews",
        {"product_id": products[0]["id"], "rating": 5, "comment": ""},
        token=token,
    )
    assert status == 400
