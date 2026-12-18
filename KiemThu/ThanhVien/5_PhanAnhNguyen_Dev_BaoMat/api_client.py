import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from config import settings


class ApiClient:
    """Lightweight stdlib HTTP client cho cac ca API & setup du lieu trong autotest."""

    def __init__(self, base_url: str = settings.API_URL, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def request(self, method: str, path: str, body=None, token: str = None):
        url = f"{self.base_url}{path}"
        headers = {"Content-Type": "application/json"}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        data = json.dumps(body).encode("utf-8") if body is not None else None
        req = Request(url, data=data, headers=headers, method=method.upper())
        try:
            with urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read().decode("utf-8")
                try:
                    parsed = json.loads(raw) if raw else None
                except Exception:
                    parsed = raw
                return resp.status, parsed
        except HTTPError as err:
            raw = err.read().decode("utf-8", errors="ignore")
            try:
                parsed = json.loads(raw) if raw else None
            except Exception:
                parsed = raw
            return err.code, parsed

    def get(self, path: str, token: str = None):
        return self.request("GET", path, token=token)

    def post(self, path: str, body=None, token: str = None):
        return self.request("POST", path, body=body, token=token)

    def put(self, path: str, body=None, token: str = None):
        return self.request("PUT", path, body=body, token=token)

    def delete(self, path: str, token: str = None):
        return self.request("DELETE", path, token=token)

    def login(self, account_key: str):
        email, password = settings.ACCOUNTS[account_key]
        status, data = self.post("/auth/login", {"email": email, "password": password})
        if status != 200 or not isinstance(data, dict):
            raise AssertionError(f"Dang nhap API that bai ({account_key}): {status} {data}")
        return data.get("token"), data.get("user")
