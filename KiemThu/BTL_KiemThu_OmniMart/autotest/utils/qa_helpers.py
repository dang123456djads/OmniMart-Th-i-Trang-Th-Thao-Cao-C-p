"""Helper tao du lieu tam cho cac test can kich ban rieng (khong dung chung du lieu seed).

Quy uoc: san pham tam dat ten bat dau bang "[QA-TMP]" de de nhan biet/don dep.
Chay lai testdata/seed_qa.sql truoc moi Round de dua CSDL ve trang thai chuan.
"""
import time

from utils.api_client import ApiClient


def create_temp_product(api: ApiClient, admin_token: str, price: int = 123000, stock: int = 50):
    """Tao san pham + 1 bien the qua API Admin. Tra ve (product_id, variant_id)."""
    st, prod = api.post(
        "/admin/products",
        {"name": f"[QA-TMP] {int(time.time() * 1000)}", "price": price, "description": "Du lieu tam cho autotest"},
        token=admin_token,
    )
    assert st in (200, 201) and isinstance(prod, dict), f"Khong tao duoc san pham tam: {st} {prod}"
    st, var = api.post(
        f"/admin/products/{prod['id']}/variants",
        {"size": "M", "color": "Den", "price": price, "stock": stock},
        token=admin_token,
    )
    assert st in (200, 201) and isinstance(var, dict), f"Khong tao duoc bien the tam: {st} {var}"
    return prod["id"], var["id"]


def place_api_order(api: ApiClient, token: str, product_id, variant_id, price: int,
                    quantity: int = 1, shipping_fee: int = 0, discount_amount: int = 0):
    """Dat don COD qua POST /checkout bang dia chi dau tien cua tai khoan. Tra ve order_id."""
    st, addrs = api.get("/addresses", token=token)
    assert st == 200 and addrs, "Tai khoan chua co dia chi giao hang"
    body = {
        "address_id": addrs[0]["id"],
        "payment_method": "cod",
        "shipping_fee": shipping_fee,
        "discount_amount": discount_amount,
        "items": [{"product_id": product_id, "variant_id": variant_id, "quantity": quantity, "price": price}],
    }
    st, data = api.post("/checkout", body, token=token)
    assert st == 200 and isinstance(data, dict) and data.get("order_id"), f"Dat don that bai: {st} {data}"
    return data["order_id"]


def get_order_detail(api: ApiClient, token: str, order_id):
    """GET /orders/:id cua chinh chu don. Tra ve (order, items)."""
    st, data = api.get(f"/orders/{order_id}", token=token)
    assert st == 200 and isinstance(data, dict), f"Khong doc duoc don #{order_id}: {st} {data}"
    return data.get("order") or {}, data.get("items") or []


def admin_find_order(api: ApiClient, admin_token: str, order_id):
    """Tim don trong GET /admin/orders (co status, payment_status, shipper_id)."""
    st, orders = api.get("/admin/orders", token=admin_token)
    assert st == 200 and isinstance(orders, list)
    return next((o for o in orders if str(o.get("id")) == str(order_id)), None)


def get_shop_balance(api: ApiClient, admin_token: str, shop_id: int = 1):
    st, shops = api.get("/admin/shops", token=admin_token)
    assert st == 200 and isinstance(shops, list)
    shop = next((s for s in shops if s.get("id") == shop_id), None)
    assert shop is not None, f"Khong tim thay shop #{shop_id}"
    return float(shop.get("balance") or 0)


def cleanup_orders(api: ApiClient, admin_token: str, order_ids):
    for oid in order_ids:
        api.put(f"/admin/orders/{oid}/status", {"status": "cancelled"}, token=admin_token)
