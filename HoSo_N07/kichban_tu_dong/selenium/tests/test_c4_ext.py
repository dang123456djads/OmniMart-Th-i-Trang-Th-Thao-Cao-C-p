"""Phần 2 (Mở rộng) – Cụm C4: 11 TC còn lại ngoài 4 ca core (TC-401, TC-403, TC-404, TC-409)."""

import pytest


@pytest.mark.extended
@pytest.mark.c4
@pytest.mark.client
def test_TC_402_sao_chep_ma_voucher_VALID10(vouchers_page, toast):
    assert vouchers_page.open_vouchers().click_copy("VALID10")
    assert toast.has_message_containing("VALID10")


@pytest.mark.extended
@pytest.mark.c4
@pytest.mark.client
def test_TC_405_chap_nhan_MIN300_tai_bien_300000(logged_in_customer):
    detail = logged_in_customer.open_home().open_product_by_name("[QA] Tồn kho & biến thể")
    checkout = detail.select_size("L").add_to_cart().go_to_cart().go_to_checkout()
    checkout.apply_voucher("MIN300")
    assert checkout.get_voucher_discount() == 30000


@pytest.mark.extended
@pytest.mark.c4
@pytest.mark.client
def test_TC_406_tran_giam_toi_da_CAP50_tren_500000(logged_in_customer):
    detail = logged_in_customer.open_home().open_product_by_name("[QA] Biên ship 500.000")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    checkout.apply_voucher("CAP50")
    assert checkout.get_voucher_discount() == 50000


@pytest.mark.extended
@pytest.mark.c4
@pytest.mark.client
def test_TC_407_ap_PCT100_khong_tru_phi_ship_30000(logged_in_customer):
    detail = logged_in_customer.open_home().open_product_by_name("[QA] Tồn kho & biến thể")
    checkout = detail.select_size("L").add_to_cart().go_to_cart().go_to_checkout()
    checkout.apply_voucher("PCT100")
    assert checkout.get_voucher_discount() == 300000
    assert checkout.get_shipping_fee() == 30000
    assert checkout.get_final_total() == 30000


@pytest.mark.extended
@pytest.mark.c4
@pytest.mark.client
def test_TC_408_vip_ap_VALID10_tinh_tren_sau_VIP(logged_in_vip):
    detail = logged_in_vip.open_home().open_product_by_name("[QA] Biên VIP 500.000")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    checkout.apply_voucher("VALID10")
    assert checkout.get_voucher_discount() == 50000


@pytest.mark.extended
@pytest.mark.c4
@pytest.mark.client
def test_TC_410_tu_choi_voucher_khong_ton_tai(logged_in_customer, toast):
    detail = logged_in_customer.open_home().open_product_by_name("[QA] Không có giá VIP")
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    checkout.apply_voucher("KHONGTONTAI")
    assert toast.has_message_containing("Voucher không tồn tại")


@pytest.mark.extended
@pytest.mark.c4
@pytest.mark.admin
def test_TC_415_admin_xem_EXPIRED_tao_va_xoa_TEST_V15(logged_in_admin, admin_vouchers_page):
    admin_vouchers_page.open_vouchers()
    assert "EXPIRED" in admin_vouchers_page.get_codes(wait_non_empty=True)
    msg = admin_vouchers_page.create_voucher("TEST_V15", "15")
    assert "thành công" in msg.lower()
    admin_vouchers_page.delete_voucher("TEST_V15")


@pytest.mark.extended
@pytest.mark.c4
@pytest.mark.admin
def test_TC_416_tu_choi_voucher_0_phan_tram_H10(logged_in_admin, admin_vouchers_page):
    """Giả thuyết H-10 (NV-404): mong đợi thông báo nghiệp vụ rõ ràng (không phải Server error)."""
    msg = admin_vouchers_page.open_vouchers().create_voucher("TEST_V0", "0")
    assert "1 đến 100" in msg


@pytest.mark.extended
@pytest.mark.c4
@pytest.mark.admin
def test_TC_417_tu_choi_voucher_150_phan_tram_H10(logged_in_admin, admin_vouchers_page):
    """Giả thuyết H-10 (NV-404): mong đợi thông báo nghiệp vụ rõ ràng (không phải Server error)."""
    msg = admin_vouchers_page.open_vouchers().create_voucher("TEST_V150", "150")
    assert "1 đến 100" in msg


@pytest.mark.extended
@pytest.mark.c4
@pytest.mark.admin
def test_TC_418_tu_choi_tao_voucher_trung_VALID10_H10(logged_in_admin, admin_vouchers_page):
    """Giả thuyết H-10 (NV-404): mong đợi thông báo mã đã tồn tại (không phải Server error)."""
    msg = admin_vouchers_page.open_vouchers().create_voucher("VALID10", "10")
    assert "đã tồn tại" in msg.lower()


@pytest.mark.extended
@pytest.mark.c4
@pytest.mark.admin
def test_TC_419_chan_thukho_truy_cap_quan_tri_voucher(logged_in_thukho, admin_vouchers_page):
    assert "Mã giảm giá" not in logged_in_thukho.get_menu_names()
    admin_vouchers_page.open_vouchers()
    assert len(admin_vouchers_page.get_codes()) == 0
