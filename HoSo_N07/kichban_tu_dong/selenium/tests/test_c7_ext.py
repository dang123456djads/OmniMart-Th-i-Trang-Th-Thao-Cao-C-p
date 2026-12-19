"""Phần 2 (Mở rộng) – Cụm C7: toàn bộ 7 TC tự động hoá của Đánh giá & Chat hỗ trợ."""

import pytest


@pytest.mark.extended
@pytest.mark.c7
@pytest.mark.client
def test_TC_701_customer_mo_modal_viet_danh_gia_don_3_completed(logged_in_customer, order_detail_page):
    order_detail_page.open_order(3).open_review_modal()
    assert "Đánh giá" in order_detail_page.page_text()


@pytest.mark.extended
@pytest.mark.c7
@pytest.mark.client
def test_TC_702_chan_gui_danh_gia_rong_va_khoang_trang(logged_in_customer, order_detail_page, toast):
    order_detail_page.open_order(3).open_review_modal().submit_review("   ")
    assert toast.has_message_containing("Vui lòng nhập nội dung đánh giá")


@pytest.mark.extended
@pytest.mark.c7
@pytest.mark.client
def test_TC_706_an_nut_viet_danh_gia_o_don_pending_shipped_cancelled(logged_in_customer, order_detail_page):
    for oid in (1, 2, 4):
        order_detail_page.open_order(oid)
        assert not order_detail_page.has_review_button()


@pytest.mark.extended
@pytest.mark.c7
@pytest.mark.client
def test_TC_709_floating_chat_hien_thi_an_toan_khi_dang_nhap(logged_in_customer, floating_chat):
    floating_chat.open_chat()
    assert "OmniMart" in floating_chat.page_text()


@pytest.mark.extended
@pytest.mark.c7
@pytest.mark.client
def test_TC_710_chan_gui_tin_nhan_rong_tren_floating_chat(logged_in_customer, floating_chat):
    floating_chat.open_chat()
    assert floating_chat.is_send_disabled()


@pytest.mark.extended
@pytest.mark.c7
@pytest.mark.admin
def test_TC_713_cskh_mo_chat_va_tim_khach_hang(logged_in_cskh, admin_chat_page):
    admin_chat_page.open_chat_support().search_customer("customer")
    assert admin_chat_page.current_path() == "/admin/chat"


@pytest.mark.extended
@pytest.mark.c7
@pytest.mark.admin
def test_TC_714_cskh_chan_gui_phan_hoi_rong_tren_admin_chat(logged_in_cskh, admin_chat_page):
    admin_chat_page.open_chat_support()
    assert admin_chat_page.is_reply_send_disabled()
