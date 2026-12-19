"""KBA-02: Tìm kiếm sản phẩm và lọc danh mục rỗng trên WebClient (TC-201, TC-203)."""

import pytest


@pytest.mark.core
@pytest.mark.c2
@pytest.mark.kba02
@pytest.mark.client
@pytest.mark.smoke
def test_TC_201_tim_kiem_san_pham_qa_tren_trang_chu(home_page):
    home_page.open_home().search("[QA]")
    assert home_page.count_products() == 8


@pytest.mark.core
@pytest.mark.c2
@pytest.mark.kba02
@pytest.mark.client
def test_TC_203_loc_danh_muc_rong_tren_categories(categories_page):
    categories_page.open_categories().select_parent("Phụ kiện").toggle_sub("[QA] Danh mục rỗng")
    assert categories_page.has_empty_state()
