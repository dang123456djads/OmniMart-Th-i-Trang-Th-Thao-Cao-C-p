import json
import os
import time
from datetime import datetime, timezone, timedelta
import pytest

from config import settings
from utils.api_client import ApiClient


def _load_voucher_api_cases():
    path = os.path.join(settings.DATA_DIR, "voucher_api_data.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _load_voucher_admin_bva():
    path = os.path.join(settings.DATA_DIR, "voucher_admin_bva_data.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


@pytest.mark.regression
@pytest.mark.high
def test_TC_VOU_001_get_valid_voucher_list():
    api = ApiClient()
    status, data = api.get("/vouchers/list")
    assert status == 200
    assert isinstance(data, list)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.parametrize("case", _load_voucher_api_cases(), ids=lambda c: c["tc_id"])
def test_TC_VOU_002_013_018_apply_voucher_decision_and_bva(case):
    api = ApiClient()
    token, _ = api.login("customer")
    status, data = api.post(
        "/vouchers/apply",
        {"code": case["code"], "subtotal": case["subtotal"]},
        token=token,
    )
    assert status == case["expected_status"], f"{case['tc_id']}: expected {case['expected_status']}, got {status} {data}"
    if case["expected_discount"] is not None:
        assert data.get("discount_amount") == case["expected_discount"]


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_TC_VOU_014_voucher_expiring_today_vn_still_valid():
    api = ApiClient()
    token, _ = api.login("customer")
    status, data = api.post("/vouchers/apply", {"code": "TODAY", "subtotal": 500000}, token=token)
    assert status == 200, f"Voucher TODAY het han som: {status} {data}"


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A16): expired_at luu UTC 00:00 het han sau 07:00 VN", strict=False)
def test_TC_VOU_015_admin_voucher_today_valid_after_07_vn():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    cust_token, _ = api.login("customer")
    code = f"QATODAY{int(time.time()) % 10000}"
    today_vn = (datetime.now(timezone.utc) + timedelta(hours=7)).strftime("%Y-%m-%d")
    st_create, created = api.post(
        "/admin/vouchers",
        {"code": code, "discount_percent": 10, "expired_at": today_vn},
        token=admin_token,
    )
    assert st_create in (200, 201)
    try:
        st_apply, _ = api.post("/vouchers/apply", {"code": code, "subtotal": 500000}, token=cust_token)
        assert st_apply == 200
    finally:
        vid = created.get("id") if isinstance(created, dict) else None
        if vid:
            api.delete(f"/admin/vouchers/{vid}", token=admin_token)


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A16): moc 07:00 VN voi voucher UTC 00:00", strict=False)
def test_TC_VOU_016_voucher_utc_boundary_0700_vn():
    api = ApiClient()
    cust_token, _ = api.login("customer")
    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    status, _ = api.post("/vouchers/apply", {"code": "TODAY", "subtotal": 500000, "date": today_str}, token=cust_token)
    assert status == 200


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.qa_data
def test_TC_VOU_017_voucher_midnight_boundary_today_vs_expired():
    api = ApiClient()
    cust_token, _ = api.login("customer")
    st_today, _ = api.post("/vouchers/apply", {"code": "TODAY", "subtotal": 500000}, token=cust_token)
    st_exp, _ = api.post("/vouchers/apply", {"code": "EXPIRED", "subtotal": 500000}, token=cust_token)
    assert st_today == 200 and st_exp == 400


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.parametrize("case", _load_voucher_admin_bva(), ids=lambda c: c["tc_id"])
def test_TC_VOU_019_025_admin_create_voucher_percent_bva(case):
    if case["known_bug"]:
        pytest.xfail("Loi SUT da duoc ghi nhan (A6): Admin tao voucher khong validate discount_percent 1..100")
    api = ApiClient()
    admin_token, _ = api.login("admin")
    code = f"QABVA{case['tc_id'][-3:]}{int(time.time()) % 1000}"
    future_date = (datetime.now(timezone.utc) + timedelta(days=30)).strftime("%Y-%m-%d")
    status, created = api.post(
        "/admin/vouchers",
        {"code": code, "discount_percent": case["discount_percent"], "expired_at": future_date},
        token=admin_token,
    )
    try:
        if case["expect_success"]:
            assert status in (200, 201), f"Tao voucher that bai: {status} {created}"
        else:
            assert status == 400, f"Mong doi 400 cho %={case['discount_percent']}, nhan {status}"
    finally:
        vid = created.get("id") if isinstance(created, dict) else None
        if vid:
            api.delete(f"/admin/vouchers/{vid}", token=admin_token)


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A6): tao voucher chu thuong khong normalize uppercase", strict=False)
def test_TC_VOU_026_admin_create_lowercase_voucher_applicable():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    cust_token, _ = api.login("customer")
    code = f"test_low_{int(time.time()) % 10000}"
    future_date = (datetime.now(timezone.utc) + timedelta(days=30)).strftime("%Y-%m-%d")
    st, created = api.post(
        "/admin/vouchers",
        {"code": code, "discount_percent": 10, "expired_at": future_date},
        token=admin_token,
    )
    assert st in (200, 201)
    try:
        st_apply, _ = api.post("/vouchers/apply", {"code": code, "subtotal": 500000}, token=cust_token)
        assert st_apply == 200
    finally:
        vid = created.get("id") if isinstance(created, dict) else None
        if vid:
            api.delete(f"/admin/vouchers/{vid}", token=admin_token)
