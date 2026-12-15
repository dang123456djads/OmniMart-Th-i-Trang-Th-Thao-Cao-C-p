import json
import os
import pytest

from config import settings
from pages.client.login_page import LoginPage
from pages.client.home_page import HomePage
from pages.client.product_page import ProductPage
from pages.client.cart_page import CartPage
from pages.client.checkout_page import CheckoutPage
from pages.client.orders_page import OrdersPage


def _load_voucher_bva():
    path = os.path.join(settings.DATA_DIR, "voucher_data.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _place_cod_order(driver, product_name="Nike Metcon 8 Training", size="42", color="Xám Đen") -> str:
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()

    home = HomePage(driver).load()
    home.open_product(product_name)

    prod = ProductPage(driver)
    if size:
        prod.select_size(size)
    if color:
        prod.select_color(color)
    prod.add_to_cart()
    prod.go_to_cart()

    cart = CartPage(driver)
    cart.proceed_to_checkout()

    checkout = CheckoutPage(driver)
    checkout.select_cod()
    checkout.place_order()

    orders = OrdersPage(driver)
    return orders.get_latest_order_id()


@pytest.mark.regression
@pytest.mark.high
def test_TC_ORD_001_customer_cancel_pending_order_in_detail(driver):
    order_id = _place_cod_order(driver)
    orders = OrdersPage(driver)
    assert orders.has_cancel_button_in_list(order_id)

    orders.open_order_detail(order_id)
    assert orders.has_cancel_button_in_detail()
    orders.cancel_order_in_detail()

    assert "Đã hủy" in orders.get_detail_status()
    assert not orders.has_cancel_button_in_detail()

    orders.load()
    assert "Đã hủy" in orders.get_order_status(order_id)
    assert not orders.has_cancel_button_in_list(order_id)


@pytest.mark.regression
@pytest.mark.high
def test_TC_ORD_002_customer_cancel_pending_order_from_list(driver):
    order_id = _place_cod_order(driver)
    orders = OrdersPage(driver)
    assert orders.has_cancel_button_in_list(order_id)

    orders.cancel_order_from_list(order_id)
    assert "Đã hủy" in orders.get_order_status(order_id)
    assert not orders.has_cancel_button_in_list(order_id)


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.qa_data
@pytest.mark.parametrize("case", _load_voucher_bva(), ids=lambda c: c["tc_id"])
def test_TC_CHK_BVA_shipping_threshold(driver, case):
    email, pw = settings.ACCOUNTS["customer"]
    login_page = LoginPage(driver).load()
    login_page.login(email, pw)
    assert login_page.is_logged_in()

    home = HomePage(driver).load()
    home.open_product(case["product"])

    prod = ProductPage(driver)
    prod.select_size("M")
    prod.select_color("Đen")
    prod.add_to_cart()
    prod.go_to_cart()

    cart = CartPage(driver)
    cart.proceed_to_checkout()

    checkout = CheckoutPage(driver)
    assert checkout.get_shipping_fee_int() == case["expected_ship"]
    assert checkout.get_total_price_int() == case["expected_total"]
