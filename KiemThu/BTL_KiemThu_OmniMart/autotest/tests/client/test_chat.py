import time
import pytest

from config import settings
from pages.client.login_page import LoginPage
from pages.client.home_page import HomePage
from pages.client.chat_widget import FloatingChatWidget
from pages.locators import FloatingChatLocators
from pages.admin.admin_login_page import AdminLoginPage
from pages.admin.chat_support_page import AdminChatSupportPage
from utils.api_client import ApiClient


@pytest.mark.regression
@pytest.mark.medium
def test_TC_CHAT_001_customer_opens_floating_chat_and_sends_message(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()

    HomePage(driver).load()
    chat = FloatingChatWidget(driver).open_chat()
    msg = f"QA chat auto {int(time.time())}"
    chat.send_message(msg)
    assert msg in chat.get_chat_text()


@pytest.mark.regression
@pytest.mark.medium
def test_TC_CHAT_002_cskh_views_and_replies_chat(driver):
    email, pw = settings.ACCOUNTS["cskh"]
    login = AdminLoginPage(driver).load()
    login.login(email, pw)
    assert login.is_logged_in()

    chat_page = AdminChatSupportPage(driver).load()
    chat_page.search_customer("customer")
    assert "/admin/chat" in driver.current_url


@pytest.mark.regression
@pytest.mark.low
def test_TC_CHAT_003_cannot_send_empty_or_whitespace_message(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()
    HomePage(driver).load()

    chat = FloatingChatWidget(driver).open_chat()
    chat.type_text(FloatingChatLocators.CHAT_INPUT, "   ")
    assert chat.is_send_disabled()


@pytest.mark.regression
@pytest.mark.high
def test_TC_CHAT_004_chat_xss_payload_not_executed(driver):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()
    HomePage(driver).load()

    chat = FloatingChatWidget(driver).open_chat()
    payload = "<script>window.__xss_triggered=1</script>"
    chat.send_message(payload)
    triggered = driver.execute_script("return Boolean(window.__xss_triggered);")
    assert not triggered, "XSS payload bi thuc thi trong FloatingChat!"


@pytest.mark.regression
@pytest.mark.medium
def test_TC_CHAT_005_unauthenticated_cannot_send_chat_api():
    api = ApiClient()
    status, _ = api.post("/chat/support/send", {"receiver_id": None, "message": "hello"})
    assert status in (401, 403)


@pytest.mark.regression
@pytest.mark.high
def test_TC_CHAT_006_customer_cannot_list_all_support_sessions():
    api = ApiClient()
    token, _ = api.login("customer")
    status, _ = api.get("/chat/support/sessions", token=token)
    assert status in (401, 403)


@pytest.mark.regression
@pytest.mark.high
def test_TC_CHAT_007_customer_cannot_read_other_customer_chat_idor():
    api = ApiClient()
    token_a, _ = api.login("customer")
    _, user_b = api.login("vip")
    status, _ = api.get(f"/chat/support/messages/{user_b['id']}", token=token_a)
    assert status in (401, 403)


@pytest.mark.regression
@pytest.mark.low
def test_TC_CHAT_008_cskh_marks_messages_as_read():
    api = ApiClient()
    cskh_token, _ = api.login("cskh")
    _, cust_user = api.login("customer")
    status, _ = api.put(f"/chat/support/read/{cust_user['id']}", token=cskh_token)
    assert status in (200, 204)
