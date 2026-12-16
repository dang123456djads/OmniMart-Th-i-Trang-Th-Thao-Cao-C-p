import pytest

from utils.api_client import ApiClient
from utils.qa_helpers import (
    create_temp_product, place_api_order, get_order_detail, admin_find_order,
    get_shop_balance, cleanup_orders,
)


@pytest.mark.regression
@pytest.mark.high
def test_TC_DB_001_orders_total_price_matches_formula_and_has_items():
    # Expected (D1): total_price = tam tinh (sum price*qty) + shipping_fee - discount_amount va so dong hang > 0
    api = ApiClient()
    admin_token, _ = api.login("admin")
    token, _ = api.login("customer")
    pid, vid = create_temp_product(api, admin_token, price=200000)
    oid = place_api_order(api, token, pid, vid, 200000, quantity=2, shipping_fee=30000)
    try:
        order, items = get_order_detail(api, token, oid)
        assert len(items) > 0, f"Don #{oid} khong co dong hang"
        subtotal = sum(i["price"] * i["quantity"] for i in items)
        expected = subtotal + (order.get("shipping_fee") or 0) - (order.get("discount_amount") or 0)
        assert subtotal == 400000
        assert order.get("total_price") == expected == 430000, f"total_price={order.get('total_price')}, cong thuc={expected}"
    finally:
        cleanup_orders(api, admin_token, [oid])


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A19/D2): co the ton tai don hang rong 0 order_items", strict=True)
def test_TC_DB_002_no_empty_orders_with_zero_items():
    # Expected (D2): khong ton tai don hang co 0 dong order_items
    api = ApiClient()
    admin_token, _ = api.login("admin")
    st, orders = api.get("/admin/orders", token=admin_token)
    assert st == 200 and orders
    empty = [o.get("id") for o in orders if not (o.get("order_items") if "order_items" in o else o.get("items"))]
    assert not empty, f"Don hang rong (0 order_items): {empty[:15]}"


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A2/D3): ton kho product_variants khong giam sau dat hang", strict=True)
def test_TC_DB_003_product_variants_stock_decreases_after_order():
    api = ApiClient()
    token, _ = api.login("customer")
    _, addrs = api.get("/addresses", token=token)
    _, products = api.get("/products")
    qa_prod = next(p for p in products if "[QA] Tồn kho" in p.get("name", ""))
    _, detail_before = api.get(f"/products/{qa_prod['id']}")
    variants = detail_before.get("product_variants") or detail_before.get("variants") or []
    var_l = next(v for v in variants if v.get("size") == "L")
    before_stock = var_l["stock"]

    api.post(
        "/checkout",
        {
            "address_id": addrs[0]["id"],
            "payment_method": "cod",
            "items": [{"product_id": qa_prod["id"], "variant_id": var_l["id"], "quantity": 1, "price": qa_prod["price"]}],
        },
        token=token,
    )
    _, detail_after = api.get(f"/products/{qa_prod['id']}")
    after_variants = detail_after.get("product_variants") or detail_after.get("variants") or []
    after_stock = next(v for v in after_variants if v["id"] == var_l["id"])["stock"]
    assert after_stock == before_stock - 1


@pytest.mark.regression
@pytest.mark.high
def test_TC_DB_004_orders_status_payment_shipper_sync():
    # Expected (D4): status, payment_status, shipper_id dong bo sau huy / shipper nhan / hoan thanh
    api = ApiClient()
    admin_token, _ = api.login("admin")
    token, _ = api.login("customer")
    ship_token, shipper = api.login("shipper")
    pid, vid = create_temp_product(api, admin_token)
    oid_cancel = place_api_order(api, token, pid, vid, 123000)
    oid_ship = place_api_order(api, token, pid, vid, 123000)

    api.put(f"/admin/orders/{oid_cancel}/status", {"status": "cancelled"}, token=admin_token)
    o = admin_find_order(api, admin_token, oid_cancel)
    assert o["status"] == "cancelled" and o.get("payment_status") == "cancelled"

    st, _ = api.put(f"/shipper/orders/{oid_ship}/claim", token=ship_token)
    assert st == 200
    o = admin_find_order(api, admin_token, oid_ship)
    assert o["status"] == "shipped" and str(o.get("shipper_id")) == str(shipper["id"])

    st, _ = api.put(f"/shipper/orders/{oid_ship}/complete", token=ship_token)
    assert st == 200
    o = admin_find_order(api, admin_token, oid_ship)
    assert o["status"] == "completed" and o.get("payment_status") == "completed"


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A30/D5): shops.balance khong tang 95% khi hoan thanh don", strict=True)
def test_TC_DB_005_shop_balance_increases_95_percent_on_complete():
    # Expected (D5): hoan thanh don -> shops.balance tang dung 95% total_price
    api = ApiClient()
    admin_token, _ = api.login("admin")
    token, _ = api.login("customer")
    ship_token, _ = api.login("shipper")
    pid, vid = create_temp_product(api, admin_token, price=200000)
    oid = place_api_order(api, token, pid, vid, 200000)
    order, _ = get_order_detail(api, token, oid)
    before = get_shop_balance(api, admin_token)
    assert api.put(f"/shipper/orders/{oid}/claim", token=ship_token)[0] == 200
    assert api.put(f"/shipper/orders/{oid}/complete", token=ship_token)[0] == 200
    after = get_shop_balance(api, admin_token)
    expected = round(order["total_price"] * 0.95)
    assert round(after - before) == expected, f"balance tang {after - before}, mong doi {expected}"


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A18/D6): password_reset_requests luu mat khau dang ro", strict=True)
def test_TC_DB_006_password_reset_requests_no_plaintext():
    # Cot new_password_plain khong duoc API tra ve -> chi kiem duoc bang SQL D6 tren Supabase (thuc hien thu cong)
    pytest.skip("MANUAL: chay SQL D6 tren Supabase SQL Editor - API khong lo cot new_password_plain")


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A14/D7): xoa san pham lam mat order_items lich su", strict=True)
def test_TC_DB_007_order_items_integrity_after_product_delete():
    # Expected (D7): xoa san pham khong lam mat cac dong order_items cua don cu
    api = ApiClient()
    admin_token, _ = api.login("admin")
    token, _ = api.login("customer")
    pid, vid = create_temp_product(api, admin_token, price=150000)
    oid = place_api_order(api, token, pid, vid, 150000, quantity=2)
    _, items_before = get_order_detail(api, token, oid)
    api.delete(f"/admin/products/{pid}", token=admin_token)
    _, items_after = get_order_detail(api, token, oid)
    try:
        assert len(items_after) == len(items_before) == 1, f"order_items cua don #{oid}: {len(items_before)} -> {len(items_after)}"
        assert items_after[0]["quantity"] == 2 and items_after[0]["price"] == 150000
    finally:
        cleanup_orders(api, admin_token, [oid])


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A16/D8): expired_at voucher luu UTC thay vi gio VN", strict=True)
def test_TC_DB_008_voucher_expired_at_stored_in_vn_timezone():
    api = ApiClient()
    st, vouchers = api.get("/vouchers/list")
    assert st == 200 and isinstance(vouchers, list)
    for v in vouchers:
        if v.get("expired_at"):
            assert "+07" in str(v["expired_at"]) or "23:59" in str(v["expired_at"])


@pytest.mark.regression
@pytest.mark.medium
def test_TC_DB_009_cart_persists_user_id_and_variant_id():
    # Expected: ban ghi cart ton tai voi dung user_id, variant_id va quantity
    api = ApiClient()
    admin_token, _ = api.login("admin")
    token, _ = api.login("customer")
    vip_token, _ = api.login("vip")
    pid, vid = create_temp_product(api, admin_token)
    try:
        st, _ = api.post("/cart", {"variant_id": vid, "quantity": 3}, token=token)
        assert st == 200
        _, cart = api.get("/cart", token=token)
        row = next((c for c in cart if (c.get("product_variants") or {}).get("id") == vid), None)
        assert row is not None, "Khong thay ban ghi cart cua variant vua them"
        assert row["quantity"] == 3
        _, vip_cart = api.get("/cart", token=vip_token)
        assert all((c.get("product_variants") or {}).get("id") != vid for c in vip_cart), "Cart lan sang user khac"
    finally:
        api.delete(f"/admin/products/{pid}", token=admin_token)


@pytest.mark.regression
@pytest.mark.medium
def test_TC_DB_010_product_rating_and_count_trigger_consistency():
    # Expected: sau 2 danh gia 5 sao va 3 sao -> rating = 4.0, rating_count = 2
    api = ApiClient()
    admin_token, _ = api.login("admin")
    pid, vid = create_temp_product(api, admin_token)
    orders = []
    for account, stars in (("customer", 5), ("vip", 3)):
        token, _ = api.login(account)
        oid = place_api_order(api, token, pid, vid, 123000)
        orders.append(oid)
        st, _ = api.post("/reviews", {"product_id": pid, "order_id": oid, "rating": stars, "comment": "QA auto"}, token=token)
        assert st == 200
    try:
        _, product = api.get(f"/products/{pid}")
        assert product.get("rating_count") == 2, f"rating_count={product.get('rating_count')}"
        assert abs(float(product.get("rating") or 0) - 4.0) < 0.01, f"rating={product.get('rating')}"
    finally:
        cleanup_orders(api, admin_token, orders)
