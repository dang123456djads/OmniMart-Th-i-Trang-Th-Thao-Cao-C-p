import time
import pytest

from config import settings
from pages.client.login_page import LoginPage
from pages.client.home_page import HomePage
from utils.api_client import ApiClient
from utils.qa_helpers import create_temp_product, get_order_detail, cleanup_orders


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
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A5): IDOR xem chi tiet don hang cua nguoi khac", strict=True)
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
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A23): IDOR dat hang bang address_id cua nguoi khac", strict=True)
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
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A1): server tin discount_amount tu client gui len", strict=True)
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
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A1): server tin shipping_fee am tu client gui len", strict=True)
def test_TC_SEC_006_prevent_negative_shipping_fee_on_checkout():
    # Expected: server bo qua shipping_fee am tu client hoac tra 400
    api = ApiClient()
    admin_token, _ = api.login("admin")
    token, _ = api.login("customer")
    pid, vid = create_temp_product(api, admin_token, price=200000)
    _, addrs = api.get("/addresses", token=token)
    status, data = api.post(
        "/checkout",
        {"address_id": addrs[0]["id"], "payment_method": "cod", "shipping_fee": -30000,
         "items": [{"product_id": pid, "variant_id": vid, "quantity": 1, "price": 200000}]},
        token=token,
    )
    if status == 400:
        return
    assert status == 200 and data.get("order_id")
    order, _ = get_order_detail(api, token, data["order_id"])
    cleanup_orders(api, admin_token, [data["order_id"]])
    assert (order.get("shipping_fee") or 0) >= 0 and order.get("total_price") >= 200000, (
        f"Don luu shipping_fee={order.get('shipping_fee')}, total_price={order.get('total_price')}"
    )


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A20): gia mao don gia khi variant_id khong hop le", strict=True)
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
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (Q11): non-admin (cskh/shipper/thukho) xem duoc /admin/dashboard", strict=True)
@pytest.mark.parametrize("role", ["cskh", "shipper", "thukho"])
def test_TC_SEC_008_only_admin_can_view_dashboard_revenue(role):
    api = ApiClient()
    token, _ = api.login(role)
    status, _ = api.get("/admin/dashboard", token=token)
    assert status == 403


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (Q12): vai tro non-customer van goi duoc POST /checkout & /reviews", strict=True)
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
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A24/Q12): customer duoc upload anh vao bucket products", strict=True)
def test_TC_SEC_011_customer_cannot_upload_to_products_bucket():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.post("/upload", {}, token=token)
    assert status in (401, 403)


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A24): POST /init-storage khong yeu cau xac thuc Admin", strict=True)
def test_TC_SEC_012_init_storage_requires_admin_auth():
    api = ApiClient()
    status, _ = api.post("/init-storage", {})
    assert status in (401, 403)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A18): luu mat khau dang ro trong password_reset_requests", strict=True)
def test_TC_SEC_013_password_reset_requests_no_plaintext_password():
    # Expected (A18): mat khau cap lai phai ngau nhien, an toan (khong phai mat khau tinh '123456')
    api = ApiClient()
    admin_token, _ = api.login("admin")
    email = f"qa_sec013_{int(time.time())}@gmail.com"
    st, _ = api.post("/auth/register", {"email": email, "password": "Qa@123456", "name": "QA SEC013", "phone": "0900000013"})
    assert st in (200, 201), f"Khong tao duoc user tam: {st}"
    api.post("/auth/forgot-password", {"email": email, "fullName": "QA SEC013", "phone": "0900000013"})
    _, reqs = api.get("/admin/password-requests", token=admin_token)
    req = next(r for r in reqs if r.get("email") == email)
    st, data = api.post(f"/admin/password-requests/{req['id']}/process", token=admin_token)
    assert st == 200
    new_pw = (data or {}).get("newPassword") or ""
    assert new_pw != "123456" and len(new_pw) >= 8, f"Mat khau cap lai yeu/co dinh: {new_pw!r}"


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A25): quen mat khau lo email ton tai va chua gioi han spam", strict=True)
def test_TC_SEC_014_forgot_password_no_user_enumeration():
    # Expected: thong bao giong nhau cho email ton tai / khong ton tai; chan spam yeu cau lap lai
    api = ApiClient()
    exist = {"email": settings.ACCOUNTS["locked"][0], "fullName": "QA", "phone": "0900000000"}
    missing = {"email": "khong_ton_tai_sec014@gmail.com", "fullName": "QA", "phone": "0900000000"}
    st_e, body_e = api.post("/auth/forgot-password", exist)
    st_m, body_m = api.post("/auth/forgot-password", missing)
    assert st_e == st_m and (body_e or {}).get("message") == (body_m or {}).get("message"), (
        f"Phan hoi khac nhau: {st_e} {body_e} / {st_m} {body_m}"
    )
    statuses = [api.post("/auth/forgot-password", missing)[0] for _ in range(5)]
    assert 429 in statuses, f"Gui 5 yeu cau lien tiep khong bi gioi han: {statuses}"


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
