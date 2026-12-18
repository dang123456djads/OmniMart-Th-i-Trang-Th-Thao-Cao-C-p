import os

CLIENT_URL = os.getenv("OMNIMART_CLIENT_URL", "http://localhost:5174")
ADMIN_URL = os.getenv("OMNIMART_ADMIN_URL", "http://localhost:5173")
API_URL = os.getenv("OMNIMART_API_URL", "http://localhost:3000")

DEFAULT_TIMEOUT = int(os.getenv("OMNIMART_TIMEOUT", "15"))

ACCOUNTS = {
    "admin": ("dang@gmail.com", "123456"),
    "cskh": ("cskh@gmail.com", "123456"),
    "shipper": ("shipper@gmail.com", "123456"),
    "shipper2": ("shipper2@gmail.com", "123456"),
    "thukho": ("thukho@gmail.com", "123456"),
    "customer": ("customer@gmail.com", "123456"),
    "vip": ("vip@gmail.com", "123456"),
    "vip_expired": ("vipexpired@gmail.com", "123456"),
    "locked": ("locked@gmail.com", "123456"),
    "noaddress": ("noaddress@gmail.com", "123456"),
}

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
SCREENS_DIR = os.path.join(REPORTS_DIR, "screens")

os.makedirs(SCREENS_DIR, exist_ok=True)
