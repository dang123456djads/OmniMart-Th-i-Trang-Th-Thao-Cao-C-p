import pytest

from utils.api_client import ApiClient


@pytest.mark.regression
@pytest.mark.high
def test_WB_01_apply_voucher_missing_code_returns_400():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.post("/vouchers/apply", {"subtotal": 500000}, token=token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.high
def test_WB_02_apply_voucher_missing_subtotal_returns_400():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.post("/vouchers/apply", {"code": "VALID10"}, token=token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.high
def test_WB_03_apply_voucher_db_error_not_found_returns_404():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.post("/vouchers/apply", {"code": "WB_NOT_EXIST_404", "subtotal": 500000}, token=token)
    assert status == 404


@pytest.mark.regression
@pytest.mark.medium
def test_WB_04_apply_voucher_null_data_returns_404():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.post("/vouchers/apply", {"code": "___NULL_CODE___", "subtotal": 200000}, token=token)
    assert status == 404


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_WB_05_apply_voucher_expired_returns_400():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.post("/vouchers/apply", {"code": "EXPIRED", "subtotal": 500000}, token=token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_WB_06_apply_voucher_min300_below_threshold_returns_400():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.post("/vouchers/apply", {"code": "MIN300", "subtotal": 299999}, token=token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_WB_07_apply_voucher_min300_at_threshold_returns_30000():
    api = ApiClient()
    token, _ = api.login("customer")
    status, data = api.post("/vouchers/apply", {"code": "MIN300", "subtotal": 300000}, token=token)
    assert status == 200
    assert data.get("discount_amount") == 30000


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_WB_08_apply_voucher_cap50_capped_at_50000():
    api = ApiClient()
    token, _ = api.login("customer")
    status, data = api.post("/vouchers/apply", {"code": "CAP50", "subtotal": 1000000}, token=token)
    assert status == 200
    assert data.get("discount_amount") == 50000


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_WB_09_apply_voucher_cap50_below_cap_returns_40000():
    api = ApiClient()
    token, _ = api.login("customer")
    status, data = api.post("/vouchers/apply", {"code": "CAP50", "subtotal": 200000}, token=token)
    assert status == 200
    assert data.get("discount_amount") == 40000


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_WB_10_apply_voucher_lowercase_valid10_returns_20000():
    api = ApiClient()
    token, _ = api.login("customer")
    status, data = api.post("/vouchers/apply", {"code": "valid10", "subtotal": 200000}, token=token)
    assert status == 200
    assert data.get("discount_amount") == 20000


@pytest.mark.regression
@pytest.mark.medium
def test_WB_11_apply_voucher_malformed_payload_handled_gracefully():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.post("/vouchers/apply", {"code": {"nested": True}, "subtotal": 200000}, token=token)
    assert status in (400, 404, 500)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Chung minh 100% nhanh != het loi: code la so 123 gay 500 thay vi 400", strict=False)
def test_WB_12_apply_voucher_numeric_code_returns_400():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.post("/vouchers/apply", {"code": 123, "subtotal": 200000}, token=token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Chung minh 100% nhanh != het loi: subtotal am (-100000) khong bi chan 400", strict=False)
def test_WB_13_apply_voucher_negative_subtotal_returns_400():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.post("/vouchers/apply", {"code": "VALID10", "subtotal": -100000}, token=token)
    assert status == 400


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Chung minh 100% nhanh != het loi: subtotal chuoi 'abc' khong bi chan 400", strict=False)
def test_WB_14_apply_voucher_string_subtotal_returns_400():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.post("/vouchers/apply", {"code": "VALID10", "subtotal": "abc"}, token=token)
    assert status == 400
