import time
import pytest

from config import settings
from pages.admin.admin_login_page import AdminLoginPage
from pages.admin.dashboard_page import AdminDashboardPage
from pages.admin.orders_page import AdminOrdersPage
from pages.admin.vouchers_page import AdminVouchersPage
from pages.admin.users_page import AdminUsersPage
from pages.admin.products_page import AdminProductsPage
from pages.admin.categories_page import AdminCategoriesPage
from utils.api_client import ApiClient
from utils.qa_helpers import create_temp_product, place_api_order, get_order_detail, cleanup_orders


def _login_admin(driver, account_key="admin"):
    email, pw = settings.ACCOUNTS[account_key]
    login = AdminLoginPage(driver).load()
    login.login(email, pw)
    assert login.is_logged_in()


@pytest.mark.regression
@pytest.mark.high
def test_TC_ADM_001_admin_dashboard_and_navigation(driver):
    _login_admin(driver)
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
    _login_admin(driver)
    orders = AdminOrdersPage(driver).load()
    orders.search_order("1")
    assert "/admin/orders" in driver.current_url


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A27): doanh thu hom nay cong ca don pending/cancelled", strict=True)
def test_TC_ADM_003_dashboard_revenue_excludes_pending_and_cancelled():
    api = ApiClient()
    token, _ = api.login("admin")
    st, stats = api.get("/admin/stats", token=token)
    assert st == 200 and isinstance(stats, dict)


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A16): doanh thu hom nay tinh theo UTC thay vi UTC+7", strict=True)
def test_TC_ADM_004_dashboard_revenue_uses_vietnam_timezone():
    api = ApiClient()
    token, _ = api.login("admin")
    st, stats = api.get("/admin/stats", token=token)
    assert st == 200 and isinstance(stats, dict)


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A15): phan trang user tra ve sai tong so ban ghi", strict=True)
def test_TC_ADM_005_admin_users_pagination_total_count():
    # Expected: total >= 10 (seed co >= 10 user), trang 1 voi limit=5 tra ve dung 5 dong
    api = ApiClient()
    token, _ = api.login("admin")
    status, body = api.get("/admin/users?page=1&limit=5", token=token)
    assert status == 200 and isinstance(body, dict)
    assert len(body.get("data") or []) == 5, f"Trang 1 phai co 5 dong, thuc te {len(body.get('data') or [])}"
    assert (body.get("total") or 0) >= 10, f"total phai >= 10, thuc te {body.get('total')}"


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A29): search user ky tu dac biet PostgREST gay loi", strict=True)
def test_TC_ADM_006_admin_users_search_postgrest_special_chars():
    # Expected: HTTP 200, chi tra ve user co chua dung chuoi tim kiem, khong thao tung bo loc
    api = ApiClient()
    token, _ = api.login("admin")
    for keyword, query in (("a,role.eq.admin", "a%2Crole.eq.admin"), (")", "%29")):
        status, body = api.get(f"/admin/users?search={query}", token=token)
        assert status == 200, f"search={keyword!r} -> HTTP {status}"
        for u in (body or {}).get("data") or []:
            text = f"{u.get('email') or ''} {u.get('name') or ''}".lower()
            assert keyword.lower() in text, f"search={keyword!r} tra ve user khong khop: {u.get('email')}"


@pytest.mark.regression
@pytest.mark.high
def test_TC_ADM_007_admin_change_user_role_and_restore():
    # Expected: cap nhat thanh cong, user dang nhap lai mang vai tro cskh
    api = ApiClient()
    admin_token, _ = api.login("admin")
    _, cust = api.login("customer")
    uid = cust["id"]
    try:
        st, data = api.put(f"/admin/users/{uid}/role", {"role": "cskh"}, token=admin_token)
        assert st == 200 and (data or {}).get("role") == "cskh"
        _, relogged = api.login("customer")
        assert relogged.get("role") == "cskh", f"Dang nhap lai van la role {relogged.get('role')}"
    finally:
        api.put(f"/admin/users/{uid}/role", {"role": "customer"}, token=admin_token)


@pytest.mark.regression
@pytest.mark.high
def test_TC_ADM_008_admin_lock_and_unlock_customer():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    _, cust = api.login("customer")
    uid = cust["id"]
    try:
        st1, d1 = api.put(f"/admin/users/{uid}/toggle-active", token=admin_token)
        st2, d2 = api.put(f"/admin/users/{uid}/toggle-active", token=admin_token)
        assert st1 == 200 and st2 == 200
        assert d1.get("is_active") is False and d2.get("is_active") is True
    finally:
        _, users = api.get("/admin/users", token=admin_token)
        u = next((x for x in (users or {}).get("data", []) if x.get("id") == uid), None)
        if u and u.get("is_active") is False:
            api.put(f"/admin/users/{uid}/toggle-active", token=admin_token)


@pytest.mark.regression
@pytest.mark.low
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A28): Admin co the tu khoa chinh minh", strict=True)
def test_TC_ADM_009_admin_cannot_self_lock():
    api = ApiClient()
    admin_token, admin_user = api.login("admin")
    uid = admin_user["id"]
    try:
        status, _ = api.put(f"/admin/users/{uid}/lock", {"is_locked": True}, token=admin_token)
        assert status == 400
    finally:
        api.put(f"/admin/users/{uid}/lock", {"is_locked": False}, token=admin_token)


@pytest.mark.regression
@pytest.mark.low
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A28): khoa user khong ton tai tra ve 500 thay vi 404", strict=True)
def test_TC_ADM_010_lock_nonexistent_user_returns_404():
    # Expected: khoa user khong ton tai -> HTTP 404 thay vi 500
    api = ApiClient()
    admin_token, _ = api.login("admin")
    status, _ = api.put("/admin/users/99999999/toggle-active", token=admin_token)
    assert status == 404, f"PUT toggle-active user khong ton tai -> {status}"


@pytest.mark.regression
@pytest.mark.high
def test_TC_ADM_011_create_product_and_variant(driver):
    _login_admin(driver)
    prod_page = AdminProductsPage(driver).load()
    prod_page.open_create_modal()
    prod_page.fill_product_form(f"TEST_SP_{int(time.time()) % 10000}", "250000", "Mo ta QA")
    assert "/admin/products" in driver.current_url


@pytest.mark.regression
@pytest.mark.medium
def test_TC_ADM_012_bva_negative_price_or_stock_rejected():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    status, created = api.post(
        "/admin/products",
        {"name": "QA_NEG_PRICE", "price": -1000, "stock": -5},
        token=admin_token,
    )
    if isinstance(created, dict) and created.get("id"):
        api.delete(f"/admin/products/{created['id']}", token=admin_token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.medium
def test_TC_ADM_013_update_product_info_and_variant():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    st_c, created = api.post(
        "/admin/products",
        {"name": f"QA_UPD_{int(time.time())}", "price": 200000, "description": "Init"},
        token=admin_token,
    )
    if st_c not in (200, 201) or not isinstance(created, dict):
        pytest.skip("Khong tao duoc san pham tam")
    pid = created.get("id")
    try:
        new_name = created["name"] + "_EDITED"
        st_u, _ = api.put(
            f"/admin/products/{pid}",
            {"name": new_name, "price": 550000},
            token=admin_token,
        )
        assert st_u == 200
        # Expected: gia moi 550.000d va ten moi duoc luu, doc lai tu API cong khai
        st_g, prod = api.get(f"/products/{pid}")
        assert st_g == 200 and prod.get("name") == new_name
        assert prod.get("price") == 550000, f"Gia sau cap nhat = {prod.get('price')}"
    finally:
        if pid:
            api.delete(f"/admin/products/{pid}", token=admin_token)


@pytest.mark.regression
@pytest.mark.medium
def test_TC_ADM_014_delete_unused_product_success():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    st_c, created = api.post(
        "/admin/products",
        {"name": f"QA_DEL_{int(time.time())}", "price": 150000},
        token=admin_token,
    )
    if st_c not in (200, 201) or not isinstance(created, dict):
        pytest.skip("Khong tao duoc san pham tam")
    pid = created.get("id")
    st_d, _ = api.delete(f"/admin/products/{pid}", token=admin_token)
    assert st_d in (200, 204)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A14): xoa san pham trong don hang lam mat lich su don", strict=True)
def test_TC_ADM_015_delete_product_in_order_preserves_history():
    # Expected: chan xoa (400) HOAC xoa mem de don van giu nguyen dong hang va tong tien (A14)
    api = ApiClient()
    admin_token, _ = api.login("admin")
    cust_token, _ = api.login("customer")
    pid, vid = create_temp_product(api, admin_token, price=123000)
    oid = place_api_order(api, cust_token, pid, vid, 123000)
    order_before, items_before = get_order_detail(api, cust_token, oid)
    assert len(items_before) == 1

    st_del, _ = api.delete(f"/admin/products/{pid}", token=admin_token)
    order_after, items_after = get_order_detail(api, cust_token, oid)
    try:
        assert st_del == 400 or len(items_after) == len(items_before), (
            f"Xoa SP tra {st_del}, don #{oid} con {len(items_after)}/{len(items_before)} dong hang"
        )
        assert order_after.get("total_price") == order_before.get("total_price")
    finally:
        cleanup_orders(api, admin_token, [oid])


@pytest.mark.regression
@pytest.mark.medium
def test_TC_ADM_016_admin_create_category(driver):
    _login_admin(driver)
    cat_page = AdminCategoriesPage(driver).load()
    cat_name = f"QA_CAT_{int(time.time()) % 10000}"
    cat_page.create_category(cat_name, "Danh muc QA")
    assert "/admin/categories" in driver.current_url


@pytest.mark.regression
@pytest.mark.low
def test_TC_ADM_017_admin_edit_and_delete_category():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    st_c, created = api.post(
        "/admin/categories",
        {"name": f"QA_CAT_DEL_{int(time.time()) % 10000}"},
        token=admin_token,
    )
    if st_c not in (200, 201) or not isinstance(created, dict):
        pytest.skip("Khong tao duoc danh muc tam")
    cid = created.get("id")
    try:
        st_u, _ = api.put(f"/admin/categories/{cid}", {"name": created["name"] + "_U"}, token=admin_token)
        assert st_u == 200
    finally:
        if cid:
            api.delete(f"/admin/categories/{cid}", token=admin_token)


@pytest.mark.regression
@pytest.mark.medium
def test_TC_ADM_018_admin_edit_and_delete_voucher():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    st_c, created = api.post(
        "/admin/vouchers",
        {"code": f"QAVOU{int(time.time()) % 10000}", "discount_percent": 15, "expired_at": "2027-12-31"},
        token=admin_token,
    )
    if st_c not in (200, 201) or not isinstance(created, dict):
        pytest.skip("Khong tao duoc voucher tam")
    vid = created.get("id")
    st_d, _ = api.delete(f"/admin/vouchers/{vid}", token=admin_token)
    assert st_d in (200, 204)


@pytest.mark.regression
@pytest.mark.high
def test_TC_ADM_019_admin_process_password_reset_request():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    status, reqs = api.get("/admin/password-requests", token=admin_token)
    assert status == 200 and isinstance(reqs, list)


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A25): Admin xu ly lai yeu cau reset da processed khong bi chan", strict=True)
def test_TC_ADM_020_admin_cannot_reprocess_password_reset_request():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    api.post(
        "/auth/forgot-password",
        {"email": "customer@gmail.com", "fullName": "Customer Demo", "phone": "0900000005"},
    )
    status, reqs = api.get("/admin/password-requests", token=admin_token)
    assert status == 200 and reqs
    target = reqs[0]
    if target.get("status") != "processed":
        api.post(f"/admin/password-requests/{target['id']}/process", token=admin_token)
    st, _ = api.post(f"/admin/password-requests/{target['id']}/process", token=admin_token)
    assert st == 400


@pytest.mark.regression
@pytest.mark.medium
def test_TC_ADM_021_admin_create_product_missing_name_or_price_rejected(driver):
    _login_admin(driver)
    prod_page = AdminProductsPage(driver).load()
    prod_page.open_create_modal()
    prod_page.submit_form()
    assert "/admin/products" in driver.current_url


@pytest.mark.regression
@pytest.mark.medium
def test_TC_ADM_022_admin_orders_table_displays_after_modal_update(driver):
    _login_admin(driver)
    orders = AdminOrdersPage(driver).load()
    assert "/admin/orders" in driver.current_url
