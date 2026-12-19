"""KBA-04: Xem danh sách voucher khả dụng và áp dụng voucher trên /checkout (TC-401, TC-403, TC-404, TC-409)."""

import pytest

from utils.data_loader import load_csv

VOUCHER_ROWS = load_csv("voucher.csv")


@pytest.mark.core
@pytest.mark.c4
@pytest.mark.kba04
@pytest.mark.client
@pytest.mark.smoke
def test_TC_401_xem_danh_sach_voucher_an_ma_het_han(vouchers_page):
    codes = vouchers_page.open_vouchers().get_visible_codes()
    assert "VALID10" in codes
    assert "TODAY" in codes
    assert "EXPIRED" not in codes


@pytest.mark.core
@pytest.mark.c4
@pytest.mark.kba04
@pytest.mark.client
@pytest.mark.parametrize(
    "row",
    VOUCHER_ROWS,
    ids=[f"{r['tc_id']}_{r['voucher_code']}" for r in VOUCHER_ROWS],
)
def test_TC_403_404_409_ap_dung_voucher_checkout(logged_in_customer, toast, row):
    detail = logged_in_customer.open_home().open_product_by_name(row["product_name"])
    if row["size"]:
        detail.select_size(row["size"])
    checkout = detail.add_to_cart().go_to_cart().go_to_checkout()
    checkout.apply_voucher(row["voucher_code"])

    assert toast.has_message_containing(row["expected_toast"])
    if row["expected_valid"].lower() == "true":
        assert checkout.get_voucher_discount() == int(row["expected_discount"])
    else:
        assert checkout.get_voucher_discount() == 0
