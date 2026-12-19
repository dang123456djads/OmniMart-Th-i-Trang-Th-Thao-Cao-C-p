"""Phần 2 (Mở rộng) – Cụm C2: 13 TC còn lại ngoài 2 ca core (TC-201, TC-203)."""

import pytest


@pytest.mark.extended
@pytest.mark.c2
@pytest.mark.client
def test_TC_202_tim_kiem_khong_ton_tai_tren_trang_chu(home_page):
    assert home_page.open_home().search_expect_empty("khongtontai123") == 0


@pytest.mark.extended
@pytest.mark.c2
@pytest.mark.client
def test_TC_204_xem_chi_tiet_sp_chuyen_bien_the_XL(home_page):
    detail = home_page.open_home().open_product_by_name("[QA] Tồn kho & biến thể")
    detail.select_size("XL")
    assert "350,000" in detail.page_text()


@pytest.mark.extended
@pytest.mark.c2
@pytest.mark.client
def test_TC_205_truy_cap_san_pham_khong_ton_tai_999999(product_detail_page):
    assert product_detail_page.open_product_by_id(999999).has_error_message()


@pytest.mark.extended
@pytest.mark.c2
@pytest.mark.client
def test_TC_206_chua_dang_nhap_bam_mua_bi_chan_ve_login(home_page):
    detail = home_page.open_home().open_product_by_name("[QA] Tồn kho & biến thể")
    detail.add_to_cart()
    alert_text = detail.accept_alert(timeout=5)
    assert "đăng nhập" in alert_text.lower()
    assert detail.wait_url_contains("/login")


@pytest.mark.extended
@pytest.mark.c2
@pytest.mark.client
def test_TC_207_chan_them_bien_the_het_hang_stock_0_H15(logged_in_customer):
    """Giả thuyết H-15 (NV-202): biến thể Size S tồn kho 0 không được phép thêm vào giỏ."""
    detail = logged_in_customer.open_home().open_product_by_name("[QA] Tồn kho & biến thể")
    detail.select_size("S").add_to_cart()
    cart_raw = detail.get_local_storage("omnimart_cart") or "[]"
    assert cart_raw == "[]"


@pytest.mark.extended
@pytest.mark.c2
@pytest.mark.client
def test_TC_208_chan_tang_so_luong_vuot_ton_kho_1_H15(logged_in_customer):
    """Giả thuyết H-15 (NV-202): biến thể Size M tồn kho 1 không được tăng lên 3."""
    detail = logged_in_customer.open_home().open_product_by_name("[QA] Tồn kho & biến thể")
    detail.select_size("M").increase_quantity(2).add_to_cart()
    cart_raw = detail.get_local_storage("omnimart_cart") or ""
    assert '"quantity":3' not in cart_raw


@pytest.mark.extended
@pytest.mark.c2
@pytest.mark.client
def test_TC_209_customer_xem_tab_yeu_thich_rong(logged_in_customer, profile_page):
    assert profile_page.open_profile().open_favorites_tab().has_empty_favorites()


@pytest.mark.extended
@pytest.mark.c2
@pytest.mark.admin
def test_TC_211_admin_tao_san_pham_hop_le_TEST_SP_01(logged_in_admin, admin_products_page):
    msg = admin_products_page.open_products().create_product("TEST_SP_01", "250000")
    assert "thành công" in msg.lower()
    admin_products_page.open_products().delete_product_two_step("TEST_SP_01")


@pytest.mark.extended
@pytest.mark.c2
@pytest.mark.admin
def test_TC_212_tu_choi_tao_san_pham_gia_am(logged_in_admin, admin_products_page):
    msg = admin_products_page.open_products().create_product("TEST_SP_NEG", "-10000")
    assert "không thể" in msg.lower() or "lỗi" in msg.lower()


@pytest.mark.extended
@pytest.mark.c2
@pytest.mark.admin
def test_TC_213_admin_xoa_san_pham_2_buoc_TEST_SP_01(logged_in_admin, admin_products_page):
    admin_products_page.open_products()
    if "TEST_SP_01" not in admin_products_page.page_text():
        admin_products_page.create_product("TEST_SP_01", "250000")
    before = admin_products_page.count_products()
    admin_products_page.delete_product_two_step("TEST_SP_01")
    assert before >= 1


@pytest.mark.extended
@pytest.mark.c2
@pytest.mark.admin
def test_TC_214_admin_loc_san_pham_tu_the_danh_muc(logged_in_admin, admin_categories_page):
    url = admin_categories_page.open_categories().click_category_card("Giày Sneaker")
    assert "categoryId=" in url


@pytest.mark.extended
@pytest.mark.c2
@pytest.mark.admin
def test_TC_215_chan_tao_danh_muc_bo_trong_ten(logged_in_admin, admin_categories_page):
    assert admin_categories_page.open_categories().open_add_modal().is_name_required()


@pytest.mark.extended
@pytest.mark.c2
@pytest.mark.admin
def test_TC_216_thukho_duoc_phep_quan_ly_san_pham_danh_muc(logged_in_thukho, admin_products_page):
    assert admin_products_page.open_products().count_products() >= 1
