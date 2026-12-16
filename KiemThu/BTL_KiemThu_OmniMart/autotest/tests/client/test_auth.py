import json
import os
import time
import pytest

from config import settings
from pages.client.login_page import LoginPage
from pages.client.signup_page import SignUpPage
from pages.client.home_page import HomePage
from pages.locators import LoginLocators
from utils.api_client import ApiClient


def _load_auth_cases():
    path = os.path.join(settings.DATA_DIR, "auth_data.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _load_signup_bva():
    path = os.path.join(settings.DATA_DIR, "signup_bva_data.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


@pytest.mark.regression
@pytest.mark.high
def test_TC_AUTH_001_login_valid_customer(driver):
    email, pw = settings.ACCOUNTS["customer"]
    page = LoginPage(driver).load()
    page.login(email, pw)
    assert page.is_logged_in()


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.parametrize("case", _load_auth_cases(), ids=lambda c: c["tc_id"])
def test_TC_AUTH_002_003_login_invalid_credentials(driver, case):
    page = LoginPage(driver).load()
    page.login(case["email"], case["password"])
    err = page.get_error_message()
    assert case["expected_error"] in err, f"Mong doi '{case['expected_error']}', nhan '{err}'"


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A10): dang nhap phan biet hoa/thuong email", strict=False)
def test_TC_AUTH_004_login_case_insensitive_email(driver):
    _, pw = settings.ACCOUNTS["customer"]
    page = LoginPage(driver).load()
    page.login("Customer@gmail.com", pw)
    assert page.is_logged_in(), "Q1: Email khong nen phan biet chu hoa/thuong"


@pytest.mark.regression
@pytest.mark.high
def test_TC_AUTH_005_logout_clears_session(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()

    home = HomePage(driver)
    home.logout()
    assert not login_page.is_logged_in()


@pytest.mark.regression
@pytest.mark.medium
def test_TC_AUTH_006_signup_password_mismatch_stays_on_signup(driver):
    signup = SignUpPage(driver).load()
    signup.register("Test User", "test_mismatch@gmail.com", "123456", "654321")
    assert "/signup" in driver.current_url


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
def test_TC_AUTH_007_locked_account_cannot_login(driver):
    email, pw = settings.ACCOUNTS["locked"]
    page = LoginPage(driver).load()
    page.login(email, pw)
    assert "Account locked" in page.get_error_message()


@pytest.mark.regression
@pytest.mark.high
def test_TC_AUTH_008_signup_valid_account(driver):
    unique_email = f"qa_auto_{int(time.time())}@gmail.com"
    signup = SignUpPage(driver).load()
    signup.register("QA Auto User", unique_email, "123456", "123456")
    login_page = LoginPage(driver)
    assert login_page.is_logged_in() or "/login" in driver.current_url


@pytest.mark.regression
@pytest.mark.medium
def test_TC_AUTH_009_signup_invalid_email_without_at(driver):
    signup = SignUpPage(driver).load()
    signup.register("Invalid Email", "invalid_email_no_at.com", "123456", "123456")
    assert "/signup" in driver.current_url


@pytest.mark.regression
@pytest.mark.medium
def test_TC_AUTH_010_signup_duplicate_email_case_insensitive(driver):
    signup = SignUpPage(driver).load()
    signup.register("Dup User", "Customer@gmail.com", "123456", "123456")
    assert "/signup" in driver.current_url


@pytest.mark.regression
@pytest.mark.medium
@pytest.mark.parametrize("case", _load_signup_bva(), ids=lambda c: c["tc_id"])
def test_TC_AUTH_011_015_signup_password_bva(driver, case):
    unique_email = f"qa_bva_{case['tc_id'].lower()}_{int(time.time())}@gmail.com"
    pw = "a" * case["length"]
    signup = SignUpPage(driver).load()
    signup.register("QA BVA User", unique_email, pw, pw)
    if case["expect_success"]:
        login_page = LoginPage(driver)
        assert login_page.is_logged_in() or "/login" in driver.current_url
    else:
        assert "/signup" in driver.current_url


@pytest.mark.regression
@pytest.mark.high
def test_TC_AUTH_016_forgot_password_request():
    api = ApiClient()
    email, _ = settings.ACCOUNTS["customer"]
    status, data = api.post(
        "/auth/forgot-password",
        {"email": email, "fullName": "Customer Demo", "phone": "0900000005"},
    )
    assert status in (200, 201), f"Gui yeu cau quen mat khau that bai: {status} {data}"


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A11/Q9): chua ho tro doi mat khau trong Profile", strict=False)
def test_TC_AUTH_017_change_password_from_profile(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()
    driver.get(f"{settings.CLIENT_URL}/profile")
    assert "Đổi mật khẩu" in driver.page_source


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.xfail(reason="Loi SUT da duoc ghi nhan (A22/Q13): tai khoan bi khoa giua phien khong bi thu hoi quyen ngay", strict=False)
def test_TC_AUTH_018_locked_mid_session_revokes_access():
    api = ApiClient()
    admin_token, _ = api.login("admin")
    cust_token, cust_user = api.login("customer")
    uid = cust_user["id"]
    try:
        st_lock, _ = api.put(f"/admin/users/{uid}/toggle-active", token=admin_token)
        assert st_lock == 200
        status, _ = api.get("/orders", token=cust_token)
        assert status in (401, 403), f"Tai khoan bi khoa van truy cap duoc API: status={status}"
    finally:
        _, users = api.get("/admin/users", token=admin_token)
        u = next((x for x in (users or {}).get("data", []) if x.get("id") == uid), None)
        if u and u.get("is_active") is False:
            api.put(f"/admin/users/{uid}/toggle-active", token=admin_token)
