"""Tiện ích chuẩn hoá chuỗi tiền tệ VND (quy tắc P9)."""

import re


def parse_vnd(text: str) -> int:
    """Chuyển chuỗi tiền VND ('500,000₫', '-30.000₫', 'Miễn phí') sang số nguyên."""
    cleaned = (text or "").strip()
    if "miễn phí" in cleaned.lower():
        return 0
    negative = cleaned.startswith("-")
    digits = re.sub(r"[^\d]", "", cleaned)
    if not digits:
        return 0
    val = int(digits)
    return -val if negative else val
