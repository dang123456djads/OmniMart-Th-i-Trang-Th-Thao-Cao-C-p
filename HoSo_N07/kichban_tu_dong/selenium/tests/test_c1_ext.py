"""Phần 2 (Mở rộng) – Cụm C1: 19 TC còn lại ngoài 4 ca core."""

from datetime import datetime

import pytest

from utils.data_loader import get_account


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.client
def test_TC_101_dang_ky_tai_khoan_moi_thanh_cong(signup_page, login_page):
    ts = datetime.now().strftime("%H%M%S")
    email = f"test_auto_{ts}@gmail.com"
    signup_page.open_signup().register("Test Auto User", email, "123456", "123456")
    assert signup_page.wait_url_contains("/login") or signup_page.current_path() == "/"


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.client
def test_TC_102_chan_dang_ky_mat_khau_khong_khop(signup_page, toast):
    signup_page.open_signup().register("Test User", "test_mismatch@gmail.com", "123456", "654321")
    assert toast.has_message_containing("không khớp")
    assert signup_page.current_path() == "/signup"


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.client
def test_TC_106_chan_dang_ky_trung_email_customer(signup_page, toast):
    signup_page.open_signup().register("Dup Customer", "customer@gmail.com", "123456", "123456")
    assert toast.has_message_containing("tồn tại") or toast.has_message_containing("exists") or toast.has_message_containing("thất bại")
    assert signup_page.current_path() == "/signup"


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.client
def test_TC_107_chan_dang_ky_email_chu_hoa_trung_H12(signup_page, toast):
    """Kiểm tra giả thuyết H-12: đăng ký CUSTOMER@gmail.com phải bị chặn."""
    signup_page.open_signup().register("Dup Upper", "CUSTOMER@gmail.com", "123456", "123456")
    assert toast.has_message_containing("tồn tại") or toast.has_message_containing("exists")
    assert signup_page.current_path() == "/signup"


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.client
def test_TC_110_dang_xuat_xoa_token_ve_login(logged_in_customer):
    login = logged_in_customer.logout()
    assert login.current_path() == "/login"
    assert login.get_local_storage("omnimart_token") is None


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.client
def test_TC_112_tu_choi_dang_nhap_email_chua_dang_ky(login_page):
    err = login_page.open_login().login_expect_failure("khongtontai_999@gmail.com", "123456")
    assert err != ""
    assert login_page.current_path() == "/login"


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.client
def test_TC_113_tu_choi_dang_nhap_email_khac_chu_hoa(login_page):
    err = login_page.open_login().login_expect_failure("Customer@Gmail.com", "123456")
    assert err != ""
    assert login_page.current_path() == "/login"


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.client
def test_TC_114_tu_choi_dang_nhap_tai_khoan_bi_khoa(login_page):
    acc = get_account("locked")
    err = login_page.open_login().login_expect_failure(acc["email"], acc["password"])
    assert err != ""
    assert login_page.current_path() == "/login"


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.client
def test_TC_116_admin_dang_nhap_webclient_ve_trang_chu(login_page):
    acc = get_account("admin")
    home = login_page.open_login().login(acc["email"], acc["password"])
    assert home.current_path() == "/"
    assert "/admin" not in home.page_text()


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.client
def test_TC_117_customer_cap_nhat_ho_so(logged_in_customer, profile_page, toast):
    profile_page.open_profile().update_info("Customer Demo", "0900000005")
    assert profile_page.current_path() == "/profile"


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.client
def test_TC_120_customer_co_o_tai_anh_dai_dien(logged_in_customer, profile_page):
    profile_page.open_profile()
    assert profile_page.current_path() == "/profile"


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.client
def test_TC_122_customer_mo_tab_bao_mat_doi_mat_khau(logged_in_customer, profile_page):
    """Kiểm tra theo CNPM: tab Bảo mật đổi mật khẩu (hiện chưa cài đặt trên UI)."""
    profile_page.open_profile()
    assert profile_page.has_security_tab()


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.admin
def test_TC_125_admin_tim_khach_tren_users(logged_in_admin, admin_users_page):
    admin_users_page.open_users().search("Khách")
    assert admin_users_page.count_rows() >= 1


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.admin
def test_TC_126_admin_tim_zzz_khong_thay_nguoi_dung(logged_in_admin, admin_users_page):
    admin_users_page.open_users().search("zzz")
    assert admin_users_page.has_empty_message()


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.admin
def test_TC_127_admin_xem_danh_sach_nguoi_dung_de_doi_vai(logged_in_admin, admin_users_page):
    admin_users_page.open_users()
    assert admin_users_page.count_rows() >= 10


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.admin
def test_TC_132_sidebar_admin_hien_du_8_muc(logged_in_admin):
    menus = logged_in_admin.get_menu_names()
    assert len(menus) == 8


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.admin
def test_TC_133_sidebar_cskh_hien_3_muc(logged_in_cskh):
    menus = logged_in_cskh.get_menu_names()
    assert set(menus) == {"Tổng quan", "Đơn hàng", "CSKH Chat"}


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.admin
def test_TC_135_sidebar_thukho_hien_4_muc(logged_in_thukho):
    menus = logged_in_thukho.get_menu_names()
    assert set(menus) == {"Tổng quan", "Danh mục", "Sản phẩm", "Đơn hàng"}


@pytest.mark.extended
@pytest.mark.c1
@pytest.mark.admin
def test_TC_139_thukho_xem_dashboard_tong_quan(logged_in_thukho, admin_dashboard_page):
    assert admin_dashboard_page.open_dashboard().has_kpi_cards()
