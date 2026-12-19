"""Đọc tệp dữ liệu CSV UTF-8 trong thư mục data/ (quy tắc P10)."""

import csv
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def load_csv(filename: str) -> list[dict[str, str]]:
    path = DATA_DIR / filename
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def get_account(role: str) -> dict[str, str]:
    for row in load_csv("tai_khoan.csv"):
        if row["role"].strip().lower() == role.strip().lower():
            return row
    raise KeyError(f"Không tìm thấy tài khoản cho vai: {role}")
