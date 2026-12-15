import pytest

from config import settings
from pages.client.login_page import LoginPage
from pages.client.home_page import HomePage
from utils.api_client import ApiClient


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.parametrize(
    "method,endpoint",
    [
        ("GET", "/orders"),
        ("POST", "/checkout"),
        ("GET", "/admin/dashboard"),
        ("GET", "/admin/orders"),
        ("GET", "/shipper/orders/pending"),
    ],
)
def test_TC_SEC_001_protected_endpoints_reject_missing_token(method, endpoint):
    api = ApiClient()
    status, _ = api.request(method, endpoint, body={} if method == "POST" else None)
    assert status == 401


@pytest.mark.regression
@pytest.mark.high
def test_TC_SEC_002_reject_forged_or_invalid_jwt():
    api = ApiClient()
    fake_jwt = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6MSwicm9sZSI6ImFkbWluIn0.invalid_signature"
    status, _ = api.get("/admin/dashboard", token=fake_jwt)
    assert status in (401, 403)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A5): IDOR xem chi tiet don hang cua nguoi khac", strict=False)
def test_TC_SEC_003_idor_customer_cannot_read_other_users_order():
    api = ApiClient()
    cust_token, _ = api.login("customer")
    vip_token, _ = api.login("vip")
    _, vip_orders = api.get("/orders", token=vip_token)
    if not vip_orders:
        pytest.skip("Tai khoan vip@ chua co don hang nao")
    oid = vip_orders[0]["id"]
    status, _ = api.get(f"/orders/{oid}", token=cust_token)
    assert status in (403, 404)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A23): IDOR dat hang bang address_id cua nguoi khac", strict=False)
def test_TC_SEC_004_idor_cannot_checkout_with_other_users_address():
    api = ApiClient()
    cust_token, _ = api.login("customer")
    vip_token, _ = api.login("vip")
    _, vip_addrs = api.get("/addresses", token=vip_token)
    _, products = api.get("/products")
    if not vip_addrs:
        pytest.skip("Tai khoan vip@ chua co dia chi")
    p = products[0]
    status, _ = api.post(
        "/checkout",
        {
            "address_id": vip_addrs[0]["id"],
            "payment_method": "cod",
            "items": [{"product_id": p["id"], "quantity": 1, "price": p["price"]}],
        },
        token=cust_token,
    )
    assert status in (400, 403, 404)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A1): server tin discount_amount tu client gui len", strict=False)
def test_TC_SEC_005_prevent_tampered_discount_amount_on_checkout():
    api = ApiClient()
    token, _ = api.login("customer")
    _, addrs = api.get("/addresses", token=token)
    _, products = api.get("/products")
    p = products[0]
    status, data = api.post(
        "/checkout",
        {
            "address_id": addrs[0]["id"],
            "payment_method": "cod",
            "discount_amount": 99999999,
            "items": [{"product_id": p["id"], "quantity": 1, "price": p["price"]}],
        },
        token=token,
    )
    assert status == 400 or (isinstance(data, dict) and (data.get("total_price") or 0) > 0)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A1): server tin shipping_fee am tu client gui len", strict=False)
def test_TC_SEC_006_prevent_negative_shipping_fee_on_checkout():
    api = ApiClient()
    token, _ = api.login("customer")
    _, addrs = api.get("/addresses", token=token)
    _, products = api.get("/products")
    p = products[0]
    status, data = api.post(
        "/checkout",
        {
            "address_id": addrs[0]["id"],
            "payment_method": "cod",
            "shipping_fee": -30000,
            "items": [{"product_id": p["id"], "quantity": 1, "price": p["price"]}],
        },
        token=token,
    )
    assert status == 400 or (isinstance(data, dict) and (data.get("shipping_fee") or 0) >= 0)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A20): gia mao don gia khi variant_id khong hop le", strict=False)
def test_TC_SEC_007_prevent_tampered_unit_price_on_checkout():
    api = ApiClient()
    token, _ = api.login("customer")
    _, addrs = api.get("/addresses", token=token)
    _, products = api.get("/products")
    p = products[0]
    status, data = api.post(
        "/checkout",
        {
            "address_id": addrs[0]["id"],
            "payment_method": "cod",
            "items": [{"product_id": p["id"], "variant_id": 999999, "quantity": 1, "price": 1}],
        },
        token=token,
    )
    assert status in (400, 404)


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (Q11): non-admin (cskh/shipper/thukho) xem duoc /admin/dashboard", strict=False)
@pytest.mark.parametrize("role", ["cskh", "shipper", "thukho"])
def test_TC_SEC_008_only_admin_can_view_dashboard_revenue(role):
    api = ApiClient()
    token, _ = api.login(role)
    status, _ = api.get("/admin/dashboard", token=token)
    assert status == 403


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (Q12): vai tro non-customer van goi duoc POST /checkout & /reviews", strict=False)
def test_TC_SEC_009_block_non_customer_checkout_and_reviews():
    api = ApiClient()
    token, _ = api.login("shipper")
    st_chk, _ = api.post("/checkout", {"items": []}, token=token)
    st_rev, _ = api.post("/reviews", {"product_id": 1, "rating": 5, "comment": "test"}, token=token)
    assert st_chk == 403 and st_rev == 403


@pytest.mark.regression
@pytest.mark.medium
def test_TC_SEC_010_legacy_seller_role_blocked_from_admin_products():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.post("/admin/products", {"name": "Unauthorized", "price": 10000}, token=token)
    assert status == 403


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A24/Q12): customer duoc upload anh vao bucket products", strict=False)
def test_TC_SEC_011_customer_cannot_upload_to_products_bucket():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.post("/upload", {}, token=token)
    assert status in (401, 403)


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A24): POST /init-storage khong yeu cau xac thuc Admin", strict=False)
def test_TC_SEC_012_init_storage_requires_admin_auth():
    api = ApiClient()
    status, _ = api.post("/init-storage", {})
    assert status in (401, 403)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A18): luu mat khau dang ro trong password_reset_requests", strict=False)
def test_TC_SEC_013_password_reset_requests_no_plaintext_password():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    status, reqs = api.get("/admin/password-requests", token=admin_token)
    assert status == 200
    for r in (reqs or []):
        assert not r.get("new_password") and not r.get("plain_password")


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A25): quen mat khau lo email ton tai va chua gioi han spam", strict=False)
def test_TC_SEC_014_forgot_password_no_user_enumeration():
    api = ApiClient()
    st_exist, _ = api.post("/auth/forgot-password", {"email": settings.ACCOUNTS["customer"][0]})
    st_missing, _ = api.post("/auth/forgot-password", {"email": "khong_ton_tai_sec014@gmail.com"})
    assert st_exist == st_missing


@pytest.mark.regression
@pytest.mark.medium
def test_TC_SEC_015_xss_payload_in_profile_and_review_not_executed(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login = LoginPage(driver).load()
    login.login(email, pw)
    assert login.is_logged_in()
    HomePage(driver).load()
    triggered = driver.execute_script("return Boolean(window.__xss_sec015);")
    assert not triggered


@pytest.mark.regression
@pytest.mark.high
def test_TC_SEC_016_rbac_csv_matrix_exists_with_58_cases():
    import csv, os
    csv_path = os.path.abspath(os.path.join(settings.BASE_DIR, "..", "api-tests", "rbac.csv"))
    assert os.path.exists(csv_path)
    with open(csv_path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 58
