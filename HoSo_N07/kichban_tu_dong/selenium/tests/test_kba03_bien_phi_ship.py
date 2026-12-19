"""KBA-03: Kiểm tra biên phí vận chuyển 499.999 / 500.000 / 500.001₫ trên /checkout (TC-311, TC-312, TC-313)."""

import pytest

from utils.data_loader import load_csv

SHIPPING_ROWS = load_csv("bien_phi_ship.csv")


@pytest.mark.core
@pytest.mark.c3
@pytest.mark.kba03
@pytest.mark.client
@pytest.mark.parametrize(
    "row",
    SHIPPING_ROWS,
    ids=[f"{r['tc_id']}_{r['expected_shipping_fee']}" for r in SHIPPING_ROWS],
)
def test_TC_311_312_313_bien_phi_ship_500000(logged_in_customer, row):
    detail = logged_in_customer.open_home().open_product_by_name(row["product_name"])
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()

    assert checkout.get_shipping_fee() == int(row["expected_shipping_fee"])
    assert checkout.get_final_total() == int(row["expected_total"])
