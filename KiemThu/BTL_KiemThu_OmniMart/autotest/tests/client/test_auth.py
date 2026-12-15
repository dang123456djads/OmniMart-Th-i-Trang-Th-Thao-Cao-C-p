import json
import os
import pytest

from config import settings
from pages.client.login_page import LoginPage
from pages.client.signup_page import SignUpPage
from pages.client.home_page import HomePage


def _load_auth_cases():
    path = os.path.join(settings.DATA_DIR, "auth_data.json")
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
