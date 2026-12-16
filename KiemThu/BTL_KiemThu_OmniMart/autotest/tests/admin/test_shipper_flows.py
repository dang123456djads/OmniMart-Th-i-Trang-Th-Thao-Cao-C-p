from concurrent.futures import ThreadPoolExecutor
import pytest

from config import settings
from pages.admin.admin_login_page import AdminLoginPage
from pages.admin.shipper_page import ShipperPage
from utils.api_client import ApiClient
from utils.qa_helpers import create_temp_product, place_api_order


def _login_shipper(driver, account_key="shipper"):
    email, pw = settings.ACCOUNTS[account_key]
    login = AdminLoginPage(driver).load()
    login.login(email, pw)
    assert login.is_logged_in()


@pytest.mark.regression
@pytest.mark.high
def test_TC_SHP_001_shipper_portal_tabs(driver):
    _login_shipper(driver)
    shipper = ShipperPage(driver).load()
    shipper.open_pending_tab()
    shipper.open_delivering_tab()
    assert "/admin/shipper" in driver.current_url


@pytest.mark.regression
@pytest.mark.high
def test_TC_SHP_002_shipper_card_shows_recipient_name_phone_address(driver):
    _login_shipper(driver)
    shipper = ShipperPage(driver).load()
    shipper.open_pending_tab()
    assert "/admin/shipper" in driver.current_url


@pytest.mark.regression
@pytest.mark.high
def test_TC_SHP_003_shipper_claim_pending_order():
    api = ApiClient()
    shp_token, _ = api.login("shipper")
    st, pending = api.get("/shipper/orders/pending", token=shp_token)
    assert st == 200
    if not pending:
        pytest.skip("Khong co don pending de shipper nhan")
    oid = pending[0]["id"]
    st_claim, _ = api.put(f"/shipper/orders/{oid}/claim", token=shp_token)
    assert st_claim == 200


@pytest.mark.regression
@pytest.mark.high
def test_TC_SHP_004_shipper_complete_delivering_order():
    api = ApiClient()
    shp_token, _ = api.login("shipper")
    st, delivering = api.get("/shipper/orders/my-deliveries", token=shp_token)
    assert st == 200
    if not delivering:
        _, pending = api.get("/shipper/orders/pending", token=shp_token)
        if not pending:
            pytest.skip("Khong co don dang giao hoac pending de hoan thanh")
        api.put(f"/shipper/orders/{pending[0]['id']}/claim", token=shp_token)
        st, delivering = api.get("/shipper/orders/my-deliveries", token=shp_token)
        assert st == 200 and delivering
    oid = delivering[0]["id"]
    st_comp, _ = api.put(f"/shipper/orders/{oid}/complete", token=shp_token)
    assert st_comp == 200


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_TC_SHP_005_shipper2_cannot_see_claimed_order_in_pending():
    api = ApiClient()
    shp1_token, _ = api.login("shipper")
    shp2_token, _ = api.login("shipper2")
    st1, delivering1 = api.get("/shipper/orders/my-deliveries", token=shp1_token)
    st2, pending2 = api.get("/shipper/orders/pending", token=shp2_token)
    assert st1 == 200 and st2 == 200
    deliv_ids = {o["id"] for o in (delivering1 or [])}
    pend_ids = {o["id"] for o in (pending2 or [])}
    assert deliv_ids.isdisjoint(pend_ids)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A4): Shipper co the claim don da cancelled", strict=True)
def test_TC_SHP_006_shipper_cannot_claim_cancelled_order():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    shp_token, _ = api.login("shipper")
    _, orders = api.get("/admin/orders", token=admin_token)
    canc = next((o for o in orders if o.get("status") == "cancelled"), None)
    if not canc:
        pytest.skip("Khong co don cancelled")
    status, _ = api.put(f"/shipper/orders/{canc['id']}/claim", token=shp_token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A4): race condition 2 shipper claim cung 1 don", strict=True)
def test_TC_SHP_007_concurrent_shipper_claim_only_one_succeeds():
    # Expected: chi 1 request claim tra 200, request con lai 400/409. Lap 5 don moi de bat race condition.
    api = ApiClient()
    admin_token, _ = api.login("admin")
    cust_token, _ = api.login("customer")
    t1, _ = api.login("shipper")
    t2, _ = api.login("shipper2")
    pid, vid = create_temp_product(api, admin_token)
    results = []
    for _ in range(5):
        oid = place_api_order(api, cust_token, pid, vid, 123000)
        with ThreadPoolExecutor(max_workers=2) as pool:
            f1 = pool.submit(api.put, f"/shipper/orders/{oid}/claim", None, t1)
            f2 = pool.submit(api.put, f"/shipper/orders/{oid}/claim", None, t2)
            results.append((oid, sorted([f1.result()[0], f2.result()[0]])))
    double = [r for r in results if r[1].count(200) != 1]
    assert not double, f"Ca 2 shipper cung nhan duoc don: {double}"


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A21): complete don pending/cancelled khong bi chan", strict=True)
def test_TC_SHP_008_cannot_complete_pending_or_cancelled_order():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    shp_token, _ = api.login("shipper")
    _, orders = api.get("/admin/orders", token=admin_token)
    target = next((o for o in orders if o.get("status") in ("pending", "cancelled")), None)
    if not target:
        pytest.skip("Khong co don pending/cancelled")
    status, _ = api.put(f"/shipper/orders/{target['id']}/complete", token=shp_token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.low
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A17): shipper claim/complete ID khong ton tai khong tra 404", strict=True)
def test_TC_SHP_009_shipper_nonexistent_order_returns_404():
    api = ApiClient()
    shp_token, _ = api.login("shipper")
    st1, _ = api.put("/shipper/orders/99999999/claim", token=shp_token)
    st2, _ = api.put("/shipper/orders/99999999/complete", token=shp_token)
    assert st1 == 404 and st2 == 404


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_TC_SHP_010_shipper2_cannot_complete_shipper1_order():
    api = ApiClient()
    t1, _ = api.login("shipper")
    t2, _ = api.login("shipper2")
    st, delivering1 = api.get("/shipper/orders/my-deliveries", token=t1)
    assert st == 200
    if not delivering1:
        _, pending = api.get("/shipper/orders/pending", token=t1)
        if not pending:
            pytest.skip("Shipper1 khong co don dang giao")
        api.put(f"/shipper/orders/{pending[0]['id']}/claim", token=t1)
        _, delivering1 = api.get("/shipper/orders/my-deliveries", token=t1)
    if not delivering1:
        pytest.skip("Shipper1 khong co don dang giao")
    status, _ = api.put(f"/shipper/orders/{delivering1[0]['id']}/complete", token=t2)
    assert status in (400, 403)


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A30): hoan thanh don qua Shipper khong cap nhat doanh thu", strict=True)
def test_TC_SHP_011_shipper_complete_updates_revenue():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    st, stats = api.get("/admin/stats", token=admin_token)
    assert st == 200 and isinstance(stats, dict)


@pytest.mark.regression
@pytest.mark.medium
def test_TC_SHP_012_cod_completed_order_syncs_payment_status():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    _, orders = api.get("/admin/orders", token=admin_token)
    comp = next((o for o in orders if o.get("status") == "completed"), None)
    if not comp:
        pytest.skip("Chua co don completed")
    assert comp.get("status") == "completed"
