import csv
import json
import os
import pytest

from config import settings
from utils.api_client import ApiClient


RBAC_CSV_PATH = os.path.abspath(
    os.path.join(settings.BASE_DIR, "..", "api-tests", "rbac.csv")
)


def _load_rbac_cases():
    if not os.path.exists(RBAC_CSV_PATH):
        return []
    with open(RBAC_CSV_PATH, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


@pytest.fixture(scope="module")
def rbac_tokens():
    api = ApiClient()
    tokens = {"guest": None}
    for role in ("customer", "cskh", "shipper", "thukho", "admin"):
        try:
            tok, _ = api.login(role)
            tokens[role] = tok
        except Exception:
            tokens[role] = None
    return tokens


@pytest.mark.regression
@pytest.mark.high
@pytest.mark.parametrize("case", _load_rbac_cases(), ids=lambda c: c["tc_id"])
def test_TC_RBAC_matrix(case, rbac_tokens):
    note = case.get("note") or ""
    known_bug = "du doan code" in note.lower() or "a24" in note.lower()

    api = ApiClient()
    role = case["role"].strip().lower()
    token = rbac_tokens.get(role)
    if role != "guest" and token is None:
        pytest.skip(f"Khong dang nhap duoc role '{role}' (server chua chay hoac thieu tai khoan)")

    raw_body = (case.get("body") or "").strip()
    body = None
    if raw_body and raw_body != "(none)":
        try:
            body = json.loads(raw_body)
        except Exception:
            body = {}

    status, data = api.request(case["method"], case["endpoint"], body=body, token=token)
    expected = int(case["expected_status"])
    # Ca loi da biet: van GUI request that roi moi ket luan (tuong duong xfail strict)
    if known_bug:
        if status != expected:
            pytest.xfail(f"Loi phan quyen SUT da ghi nhan: {note} (expected {expected}, got {status})")
        pytest.fail(f"{case['tc_id']}: loi da ghi nhan khong con tai hien (got {status}) - cap nhat bug tren Jira va bo danh dau")
    assert status == expected, (
        f"{case['tc_id']} ({role} {case['method']} {case['endpoint']}): "
        f"expected {expected}, got {status} ({data}) | {note}"
    )
