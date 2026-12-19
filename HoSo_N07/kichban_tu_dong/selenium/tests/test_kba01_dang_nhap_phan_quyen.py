"""KBA-01: Đăng nhập theo vai và chặn customer vào WebAdmin (TC-109, TC-111, TC-136)."""

import pytest

from utils.data_loader import get_account


@pytest.mark.core
@pytest.mark.c1
@pytest.mark.kba01
@pytest.mark.client
@pytest.mark.smoke
def test_TC_109_customer_dang_nhap_webclient_thanh_cong(login_page):
    acc = get_account("customer")
    home = login_page.open_login().login(acc["email"], acc["password"])
    assert home.current_path() == "/"
    assert home.is_logged_in()


@pytest.mark.core
@pytest.mark.c1
@pytest.mark.kba01
@pytest.mark.client
def test_TC_111_tu_choi_dang_nhap_webclient_sai_mat_khau(login_page):
    acc = get_account("customer")
    err_msg = login_page.open_login().login_expect_failure(acc["email"], "sai_mat_khau")
    assert err_msg != ""
    assert login_page.current_path() == "/login"


@pytest.mark.core
@pytest.mark.c1
@pytest.mark.kba01
@pytest.mark.admin
def test_TC_136_chan_customer_dang_nhap_webadmin(admin_login_page):
    acc = get_account("customer")
    path = admin_login_page.open_login().attempt_login_blocked(acc["email"], acc["password"])
    assert path == "/login"
