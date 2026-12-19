"""Phần 2 (Mở rộng) – Cụm C3: 11 TC còn lại ngoài 3 ca core (TC-311, TC-312, TC-313)."""

import pytest


@pytest.mark.extended
@pytest.mark.c3
@pytest.mark.client
def test_TC_301_them_hai_bien_the_vao_gio_hang(logged_in_customer):
    detail = logged_in_customer.open_home().open_product_by_name("[QA] Tồn kho & biến thể")
    detail.select_size("L").add_to_cart().select_size("XL").add_to_cart()
    cart = detail.go_to_cart()
    assert not cart.is_empty()


@pytest.mark.extended
@pytest.mark.c3
@pytest.mark.client
def test_TC_302_gio_hang_rong_hien_trang_thai_trong(logged_in_customer, cart_page):
    assert cart_page.open_cart().is_empty()


@pytest.mark.extended
@pytest.mark.c3
@pytest.mark.client
def test_TC_303_f5_tren_cart_giu_nguyen_gio_hang(logged_in_customer):
    detail = logged_in_customer.open_home().open_product_by_name("[QA] Không có giá VIP")
    cart = detail.add_to_cart().go_to_cart()
    cart.refresh()
    assert not cart.is_empty()


@pytest.mark.extended
@pytest.mark.c3
@pytest.mark.client
def test_TC_305_chan_khach_chua_dang_nhap_them_gio_hang(home_page):
    detail = home_page.open_home().open_product_by_name("[QA] Không có giá VIP")
    detail.add_to_cart()
    detail.accept_alert(timeout=5)
    assert detail.wait_url_contains("/login")


@pytest.mark.extended
@pytest.mark.c3
@pytest.mark.client
def test_TC_306_tu_chon_dia_chi_mac_dinh_tren_checkout(logged_in_customer):
    detail = logged_in_customer.open_home().open_product_by_name("[QA] Không có giá VIP")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    assert checkout.wait_address_containing("Nguyễn Trãi")


@pytest.mark.extended
@pytest.mark.c3
@pytest.mark.client
def test_TC_307_tai_khoan_0_dia_chi_mo_checkout(logged_in_noaddress):
    detail = logged_in_noaddress.open_home().open_product_by_name("[QA] Không có giá VIP")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    assert checkout.current_path() == "/checkout"


@pytest.mark.extended
@pytest.mark.c3
@pytest.mark.client
def test_TC_314_vip_dat_don_499999_chiu_phi_ship_30000(logged_in_vip):
    detail = logged_in_vip.open_home().open_product_by_name("[QA] Biên VIP 499.999")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    assert checkout.get_shipping_fee() == 30000


@pytest.mark.extended
@pytest.mark.c3
@pytest.mark.client
def test_TC_315_vip_dat_don_500000_mien_phi_ship(logged_in_vip):
    detail = logged_in_vip.open_home().open_product_by_name("[QA] Biên VIP 500.000")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    assert checkout.get_shipping_fee() == 0


@pytest.mark.extended
@pytest.mark.c3
@pytest.mark.client
def test_TC_316_ap_voucher_PCT100_cho_don_500000_tong_0(logged_in_customer):
    detail = logged_in_customer.open_home().open_product_by_name("[QA] Biên ship 500.000")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    checkout.apply_voucher("PCT100")
    assert checkout.get_voucher_discount() == 500000
    assert checkout.get_final_total() == 0


@pytest.mark.extended
@pytest.mark.c3
@pytest.mark.client
def test_TC_320_checkout_co_phuong_thuc_COD(logged_in_customer):
    detail = logged_in_customer.open_home().open_product_by_name("[QA] Không có giá VIP")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    assert "COD" in checkout.page_text()


@pytest.mark.extended
@pytest.mark.c3
@pytest.mark.client
def test_TC_321_chon_chuyen_khoan_hien_techcombank(logged_in_customer):
    detail = logged_in_customer.open_home().open_product_by_name("[QA] Không có giá VIP")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    checkout.select_banking()
    assert checkout.has_techcombank_info()
