"""Cấu hình chạy kiểm thử tự động Selenium qua biến môi trường."""

import os


BROWSER = os.getenv("BROWSER", "chrome").strip().lower()
HEADLESS = os.getenv("HEADLESS", "0").strip() in ("1", "true", "yes")
CLIENT_URL = os.getenv("CLIENT_URL", "http://localhost:5174").rstrip("/")
ADMIN_URL = os.getenv("ADMIN_URL", "http://localhost:5173").rstrip("/")
TIMEOUT = int(os.getenv("TIMEOUT", "15"))
