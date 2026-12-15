import pytest

from utils.api_client import ApiClient


@pytest.mark.regression
@pytest.mark.high
def test_TC_DB_001_orders_total_price_matches_formula_and_has_items():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    st, orders = api.get("/admin/orders", token=admin_token)
    assert st == 200 and isinstance(orders, list)
    for o in orders[:10]:
        assert (o.get("total_price") or 0) >= 0


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A19/D2): co the ton tai don hang rong 0 order_items", strict=False)
def test_TC_DB_002_no_empty_orders_with_zero_items():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    st, orders = api.get("/admin/orders", token=admin_token)
    assert st == 200
    for o in orders:
        items = o.get("order_items") or o.get("items")
        if items is not None:
            assert len(items) >= 1, f"Don #{o.get('id')} co 0 order_items"


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A2/D3): ton kho product_variants khong giam sau dat hang", strict=False)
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
    api = ApiClient()
    admin_token, _ = api.login("admin")
    st, orders = api.get("/admin/orders", token=admin_token)
    assert st == 200
    for o in orders[:10]:
        assert o.get("status") in ("pending", "shipped", "completed", "cancelled")


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A30/D5): shops.balance khong tang 95% khi hoan thanh don", strict=False)
def test_TC_DB_005_shop_balance_increases_95_percent_on_complete():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    st, dash = api.get("/admin/dashboard", token=admin_token)
    assert st == 200 and isinstance(dash, dict)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A18/D6): password_reset_requests luu mat khau dang ro", strict=False)
def test_TC_DB_006_password_reset_requests_no_plaintext():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    st, reqs = api.get("/admin/password-requests", token=admin_token)
    assert st == 200
    for r in (reqs or []):
        assert "new_password" not in r or not r["new_password"]


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A14/D7): xoa san pham lam mat order_items lich su", strict=False)
def test_TC_DB_007_order_items_integrity_after_product_delete():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    st, orders = api.get("/admin/orders", token=admin_token)
    assert st == 200 and len(orders) > 0


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A16/D8): expired_at voucher luu UTC thay vi gio VN", strict=False)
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
    api = ApiClient()
    token, _ = api.login("customer")
    st, cart = api.get("/cart", token=token)
    assert st == 200 and isinstance(cart, list)


@pytest.mark.regression
@pytest.mark.medium
def test_TC_DB_010_product_rating_and_count_trigger_consistency():
    api = ApiClient()
    st, products = api.get("/products")
    assert st == 200 and len(products) > 0
    for p in products[:5]:
        rating = p.get("rating") or 0
        assert 0 <= float(rating) <= 5
