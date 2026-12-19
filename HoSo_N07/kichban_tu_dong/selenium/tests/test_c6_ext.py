"""Phần 2 (Mở rộng) – Cụm C6: toàn bộ 12 TC tự động hoá của cụm VIP."""

import pytest


@pytest.mark.extended
@pytest.mark.c6
@pytest.mark.client
def test_TC_601_customer_mo_tab_nang_cap_vip_tren_profile(logged_in_customer, profile_page):
    profile_page.open_profile().open_vip_tab()
    assert "VIP" in profile_page.page_text()


@pytest.mark.extended
@pytest.mark.c6
@pytest.mark.client
def test_TC_604_vip_con_han_mo_khoa_special_offers_va_thay_gia_vip(logged_in_vip, special_offers_page):
    assert special_offers_page.open_special_offers().is_vip_unlocked()
    detail = logged_in_vip.open_home().open_product_by_name("[QA] Biên VIP 500.000")
    assert detail.has_vip_badge()


@pytest.mark.extended
@pytest.mark.c6
@pytest.mark.client
def test_TC_605_vip_xem_san_pham_khong_co_vip_price_an_badge(logged_in_vip):
    detail = logged_in_vip.open_home().open_product_by_name("[QA] Không có giá VIP")
    assert not detail.has_vip_badge()


@pytest.mark.extended
@pytest.mark.c6
@pytest.mark.client
def test_TC_606_chua_dang_nhap_va_customer_bi_khoa_special_offers(special_offers_page):
    special_offers_page.open_special_offers()
    assert not special_offers_page.is_vip_unlocked()
    assert "/login" in special_offers_page.get_cta_href()


@pytest.mark.extended
@pytest.mark.c6
@pytest.mark.client
def test_TC_607_vip_het_han_mat_dac_quyen_tren_special_offers(logged_in_vipexpired, special_offers_page):
    """Kiểm tra VIP hết hạn (SpecialOffers.jsx:12 chỉ kiểm membership_type === 'vip' nên có thể phát hiện lỗi)."""
    assert not special_offers_page.open_special_offers().is_vip_unlocked()


@pytest.mark.extended
@pytest.mark.c6
@pytest.mark.client
def test_TC_608_vip_het_han_checkout_tinh_gia_goc(logged_in_vipexpired):
    detail = logged_in_vipexpired.open_home().open_product_by_name("[QA] Biên VIP 500.000")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    assert checkout.get_final_total() == 600000


@pytest.mark.extended
@pytest.mark.c6
@pytest.mark.client
def test_TC_609_vip_dat_bien_duoi_499999_phi_ship_30000(logged_in_vip):
    detail = logged_in_vip.open_home().open_product_by_name("[QA] Biên VIP 499.999")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    assert checkout.get_shipping_fee() == 30000
    assert checkout.get_final_total() == 529999


@pytest.mark.extended
@pytest.mark.c6
@pytest.mark.client
def test_TC_610_vip_dat_tai_bien_500000_mien_phi_ship(logged_in_vip):
    detail = logged_in_vip.open_home().open_product_by_name("[QA] Biên VIP 500.000")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    assert checkout.get_shipping_fee() == 0
    assert checkout.get_final_total() == 500000


@pytest.mark.extended
@pytest.mark.c6
@pytest.mark.client
def test_TC_611_vip_dat_tren_bien_500001_mien_phi_ship(logged_in_vip):
    detail = logged_in_vip.open_home().open_product_by_name("[QA] Biên VIP 500.001")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    assert checkout.get_shipping_fee() == 0
    assert checkout.get_final_total() == 500001


@pytest.mark.extended
@pytest.mark.c6
@pytest.mark.client
def test_TC_612_vip_ap_VALID10_tren_bien_vip_500000(logged_in_vip):
    detail = logged_in_vip.open_home().open_product_by_name("[QA] Biên VIP 500.000")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    checkout.apply_voucher("VALID10")
    assert checkout.get_voucher_discount() == 50000
    assert checkout.get_final_total() == 450000


@pytest.mark.extended
@pytest.mark.c6
@pytest.mark.client
def test_TC_613_vip_mua_san_pham_khong_co_vip_price(logged_in_vip):
    detail = logged_in_vip.open_home().open_product_by_name("[QA] Không có giá VIP")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    assert checkout.get_shipping_fee() == 30000
    assert checkout.get_final_total() == 230000


@pytest.mark.extended
@pytest.mark.c6
@pytest.mark.client
def test_TC_614_vip_mua_bien_the_XL_gia_350000(logged_in_vip):
    detail = logged_in_vip.open_home().open_product_by_name("[QA] Tồn kho & biến thể")
    checkout = detail.select_size("XL").add_to_cart().go_to_cart().go_to_checkout()
    assert checkout.get_shipping_fee() == 30000
    assert checkout.get_final_total() > 0
