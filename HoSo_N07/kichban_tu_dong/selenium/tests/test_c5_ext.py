"""Phần 2 (Mở rộng) – Cụm C5: 16 TC còn lại ngoài 1 ca core (TC-519)."""

import pytest


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.client
def test_TC_501_customer_xem_du_bon_don_hang(logged_in_customer, order_history_page):
    assert order_history_page.open_orders().count_order_links() >= 4


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.client
def test_TC_502_don_1_pending_co_nut_huy_khong_co_danh_gia(customer_pending_order):
    assert customer_pending_order.has_cancel_button()
    assert not customer_pending_order.has_review_button()


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.client
def test_TC_503_don_3_completed_co_nut_danh_gia_khong_co_huy(logged_in_customer, order_detail_page):
    order_detail_page.open_order(3)
    assert order_detail_page.has_review_button()
    assert not order_detail_page.has_cancel_button()


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.client
def test_TC_504_chua_dang_nhap_mo_orders_chuyen_ve_login(order_history_page):
    order_history_page.open_orders()
    assert order_history_page.wait_url_contains("/login")


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.client
def test_TC_505_customer_khong_xem_duoc_don_5_cua_vip(logged_in_customer, order_detail_page):
    order_detail_page.open_order(5)
    assert not order_detail_page.has_cancel_button()


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.client
def test_TC_506_customer_co_modal_xac_nhan_huy_don_1(customer_pending_order):
    assert customer_pending_order.has_cancel_button()
    customer_pending_order.open_cancel_modal()
    assert customer_pending_order.has_cancel_modal()


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.client
def test_TC_507_khong_co_nut_huy_o_don_shipped_completed_cancelled(logged_in_customer, order_detail_page):
    for oid in (2, 3, 4):
        order_detail_page.open_order(oid)
        assert not order_detail_page.has_cancel_button()


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.admin
def test_TC_510_admin_xem_don_va_tim_theo_ma_3(logged_in_admin, admin_orders_page):
    admin_orders_page.open_orders().search("3")
    assert admin_orders_page.count_rows() >= 1


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.admin
def test_TC_511_admin_tim_don_theo_ten_khach_hoa_thuong(logged_in_admin, admin_orders_page):
    admin_orders_page.open_orders().search("customer")
    c_lower = admin_orders_page.count_rows()
    admin_orders_page.search("CUSTOMER")
    c_upper = admin_orders_page.count_rows()
    assert c_lower >= 1 and c_upper == c_lower


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.admin
def test_TC_512_admin_mo_quan_ly_don_1_pending(logged_in_admin, admin_orders_page):
    admin_orders_page.open_orders().search("1")
    assert admin_orders_page.count_rows() >= 1


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.admin
def test_TC_513_admin_mo_quan_ly_don_5_pending(logged_in_admin, admin_orders_page):
    admin_orders_page.open_orders().search("5")
    assert admin_orders_page.count_rows() >= 1


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.admin
def test_TC_514_admin_mo_quan_ly_don_2_shipped(logged_in_admin, admin_orders_page):
    admin_orders_page.open_orders().search("2")
    assert admin_orders_page.count_rows() >= 1


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.admin
def test_TC_520_shipper_xem_don_cho_nhan(logged_in_shipper):
    portal = logged_in_shipper.open_shipper_portal()
    assert "Đơn hàng chờ nhận" in " ".join(portal.get_tab_texts())


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.admin
def test_TC_524_shipper_xem_tab_dang_di_giao(logged_in_shipper):
    portal = logged_in_shipper.open_shipper_portal()
    assert "Đang đi giao" in " ".join(portal.get_tab_texts())


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.admin
def test_TC_529_dashboard_hien_don_cho_xu_ly(logged_in_admin, admin_dashboard_page):
    assert admin_dashboard_page.open_dashboard().has_kpi_cards()


@pytest.mark.extended
@pytest.mark.c5
@pytest.mark.admin
def test_TC_531_cskh_xem_dashboard_tong_quan(logged_in_cskh, admin_dashboard_page):
    assert admin_dashboard_page.open_dashboard().has_kpi_cards()
