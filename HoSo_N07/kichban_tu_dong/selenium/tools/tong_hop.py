"""Tổng hợp kết quả chạy lặp từ các tệp bao_cao/ket_qua_*.xml theo KBA."""

import re
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

REPORT_DIR = Path(__file__).resolve().parents[1] / "bao_cao"


def extract_kba(classname: str) -> str:
    m = re.search(r"test_(kba\d+)", classname.lower())
    return m.group(1).upper().replace("KBA", "KBA-") if m else "KHAC"


def main() -> None:
    xml_files = sorted(REPORT_DIR.glob("ket_qua_*.xml"))
    if not xml_files:
        print("Chưa có tệp bao_cao/ket_qua_*.xml nào.")
        return

    # per kba: list of (run_file, passed_all_in_kba, total_time, errors)
    stats: dict[str, list[tuple[str, bool, float, list[str]]]] = defaultdict(list)

    for xf in xml_files:
        tree = ET.parse(xf)
        root = tree.getroot()
        by_kba_pass: dict[str, bool] = defaultdict(lambda: True)
        by_kba_time: dict[str, float] = defaultdict(float)
        by_kba_err: dict[str, list[str]] = defaultdict(list)

        for tc in root.findall(".//testcase"):
            kba = extract_kba(tc.attrib.get("classname", ""))
            by_kba_time[kba] += float(tc.attrib.get("time", "0"))
            fail = tc.find("failure")
            err = tc.find("error")
            if fail is not None or err is not None:
                by_kba_pass[kba] = False
                msg = (fail if fail is not None else err).attrib.get("message", "Lỗi không rõ")
                by_kba_err[kba].append(f"{tc.attrib.get('name')}: {msg}")

        for kba in sorted(by_kba_time):
            stats[kba].append((xf.name, by_kba_pass[kba], by_kba_time[kba], by_kba_err[kba]))

    print(f"Tổng số lần chạy XML tìm thấy: {len(xml_files)}\n")
    print("| KBA | Số lần chạy | Số lần đạt | Thời gian TB (giây) | Ổn định | Ghi chú lỗi |")
    print("|---|---|---|---|---|---|")
    for kba in sorted(stats):
        runs = stats[kba]
        n_runs = len(runs)
        n_pass = sum(1 for r in runs if r[1])
        avg_t = sum(r[2] for r in runs) / n_runs
        if n_runs < 5:
            stability = "Chưa đủ số lần chạy để kết luận"
        elif n_pass in (0, n_runs):
            stability = "Ổn định"
        else:
            stability = "Không ổn định"
        errs = "; ".join(f"{r[0]} ({', '.join(r[3])})" for r in runs if r[3]) or "Không"
        print(f"| {kba} | {n_runs} | {n_pass} | {avg_t:.2f} | {stability} | {errs} |")


if __name__ == "__main__":
    main()
