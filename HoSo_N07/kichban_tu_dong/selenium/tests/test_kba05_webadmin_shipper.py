"""KBA-05: Phân quyền Sidebar WebAdmin cho shipper và Shipper Portal (TC-134, TC-519)."""

import pytest


@pytest.mark.core
@pytest.mark.kba05
@pytest.mark.admin
def test_TC_134_sidebar_shipper_chi_hien_tong_quan_va_shipper_portal(logged_in_shipper):
    menus = logged_in_shipper.get_menu_names()
    assert "Tổng quan" in menus
    assert "Shipper Portal" in menus
    assert "Sản phẩm" not in menus
    assert "Mã giảm giá" not in menus


@pytest.mark.core
@pytest.mark.kba05
@pytest.mark.admin
def test_TC_519_shipper_portal_hien_hai_tab_don_hang(logged_in_shipper):
    portal = logged_in_shipper.open_shipper_portal()
    tabs = portal.get_tab_texts()
    assert len(tabs) >= 2
