#!/usr/bin/env python3
"""
Chuyển file JUnit XML của pytest Selenium thành báo cáo HTML trực quan
kèm bảng Độ phủ kiểm thử tự động (Test Automation Coverage) theo cụm C1–C7.

Cách dùng (tại HoSo_N07/kichban_tu_dong/selenium):
  python tools/xuat_html.py
  python tools/xuat_html.py --xml bao_cao/ket_qua_demo_core.xml --open
"""

import argparse
import html
import os
import re
import webbrowser
import xml.etree.ElementTree as ET
from pathlib import Path

# Tổng số Ca kiểm thử (TC) trên Jira theo từng cụm (tổng = 164 TC, gồm TC-000 Smoke)
CLUSTER_META = {
    "C1": ("Tài khoản & phân quyền", 39),
    "C2": ("Sản phẩm, danh mục, yêu thích", 18),
    "C3": ("Giỏ hàng & đặt hàng", 25),
    "C4": ("Voucher", 20),
    "C5": ("Vòng đời đơn hàng & Shipper", 31),
    "C6": ("Thành viên VIP", 15),
    "C7": ("Đánh giá & chat hỗ trợ", 15),
}
TOTAL_JIRA_TCS = 164  # 163 TC nghiệp vụ C1–C7 + TC-000 Smoke


def detect_cluster(name: str, classname: str) -> str:
    m = re.search(r"TC[_-](\d)\d\d", name)
    if m:
        return f"C{m.group(1)}"
    m2 = re.search(r"test_c([1-7])", classname.lower())
    if m2:
        return f"C{m2.group(1)}"
    m3 = re.search(r"kba0?([1-5])", classname.lower())
    kba_map = {"1": "C1", "2": "C2", "3": "C3", "4": "C4", "5": "C5"}
    if m3:
        return kba_map[m3.group(1)]
    return "Khác"


def extract_tc_codes(name: str) -> str:
    # Hỗ trợ cả test_TC_311_312_313_... và test_TC_101_...
    m_multi = re.search(r"TC_((?:\d{3}_)+)", name)
    if m_multi:
        nums = re.findall(r"\d{3}", m_multi.group(1))
        if nums:
            return ", ".join(f"TC-{n}" for n in nums)
    m = re.search(r"TC[_-](\d{3})", name)
    return f"TC-{m.group(1)}" if m else "—"


def format_duration(seconds: float) -> str:
    s = int(round(seconds))
    mins, rem = divmod(s, 60)
    return f"{mins}m {rem:02d}s" if mins else f"{seconds:.2f}s"


def find_screenshot(test_name: str, anh_loi_dir: Path, out_dir: Path) -> str:
    if not anh_loi_dir.exists():
        return ""
    safe = re.sub(r"[^a-zA-Z0-9_.-]+", "_", test_name)
    candidates = [
        anh_loi_dir / f"{test_name}.png",
        anh_loi_dir / f"{safe}.png",
    ]
    for p in candidates:
        if p.exists():
            return os.path.relpath(p, out_dir).replace("\\", "/")
    # Fallback tìm theo tiền tố TC
    m = re.search(r"TC[_-]\d{3}", test_name)
    if m:
        prefix = m.group(0)
        for p in sorted(anh_loi_dir.glob("*.png")):
            if prefix in p.name:
                return os.path.relpath(p, out_dir).replace("\\", "/")
    return ""


def parse_junit(xml_path: Path, anh_loi_dir: Path, out_dir: Path):
    tree = ET.parse(xml_path)
    root = tree.getroot()
    suite = root.find("testsuite") if root.tag == "testsuites" else root
    timestamp = suite.attrib.get("timestamp", "")
    total_time = float(suite.attrib.get("time", "0") or 0)

    cases = []
    for idx, tc in enumerate(suite.findall("testcase"), start=1):
        name = tc.attrib.get("name", "")
        classname = tc.attrib.get("classname", "")
        dur = float(tc.attrib.get("time", "0") or 0)

        failure = tc.find("failure")
        error = tc.find("error")
        skipped = tc.find("skipped")

        if failure is not None or error is not None:
            node = failure if failure is not None else error
            status = "Failed"
            msg = node.attrib.get("message", "")
            detail = (node.text or "").strip()
            img_rel = find_screenshot(name, anh_loi_dir, out_dir)
        elif skipped is not None:
            status = "Skipped"
            msg = skipped.attrib.get("message", "")
            detail = (skipped.text or "").strip()
            img_rel = ""
        else:
            status = "Passed"
            msg = ""
            detail = ""
            img_rel = ""

        cases.append({
            "idx": idx,
            "tc_codes": extract_tc_codes(name),
            "cluster": detect_cluster(name, classname),
            "classname": classname,
            "name": name,
            "time": dur,
            "status": status,
            "message": msg,
            "detail": detail,
            "screenshot": img_rel,
        })

    return {
        "timestamp": timestamp,
        "total_time": total_time,
        "cases": cases,
    }


def render_html(data: dict, xml_name: str) -> str:
    cases = data["cases"]
    total_run = len(cases)
    passed = sum(1 for c in cases if c["status"] == "Passed")
    failed = sum(1 for c in cases if c["status"] == "Failed")
    skipped = sum(1 for c in cases if c["status"] == "Skipped")
    pass_rate = (passed / total_run * 100.0) if total_run else 0.0
    cov_rate = (total_run / TOTAL_JIRA_TCS * 100.0) if TOTAL_JIRA_TCS else 0.0

    # Tính theo từng cụm C1–C7
    cluster_rows = []
    for code, (label, jira_total) in CLUSTER_META.items():
        c_cases = [c for c in cases if c["cluster"] == code]
        c_auto = len(c_cases)
        c_manual = max(0, jira_total - c_auto)
        c_pass = sum(1 for c in c_cases if c["status"] == "Passed")
        c_fail = sum(1 for c in c_cases if c["status"] == "Failed")
        c_cov = (c_auto / jira_total * 100.0) if jira_total else 0.0
        cluster_rows.append(
            f"""
            <tr>
              <td><strong>{code}</strong></td>
              <td>{html.escape(label)}</td>
              <td class="num">{jira_total}</td>
              <td class="num"><strong>{c_auto}</strong></td>
              <td class="num">{c_manual}</td>
              <td>
                <div class="bar-wrap">
                  <div class="bar-bg"><div class="bar-fill" style="width:{c_cov:.1f}%"></div></div>
                  <span class="bar-txt">{c_cov:.1f}%</span>
                </div>
              </td>
              <td class="num pass-txt">{c_pass}</td>
              <td class="num {'fail-txt' if c_fail else 'muted'}">{c_fail}</td>
            </tr>
            """
        )

    case_rows = []
    for c in cases:
        badge_cls = "badge-pass" if c["status"] == "Passed" else ("badge-fail" if c["status"] == "Failed" else "badge-skip")
        extra_html = ""
        if c["status"] != "Passed":
            short_msg = html.escape(c["message"].splitlines()[0] if c["message"] else "Xem chi tiết lỗi")
            detail_esc = html.escape(c["detail"] or c["message"])
            img_block = ""
            if c["screenshot"]:
                img_esc = html.escape(c["screenshot"])
                img_block = f'<div class="shot"><a href="{img_esc}" target="_blank">🖼️ Mở ảnh chụp lỗi ({img_esc})</a></div>'
            extra_html = f"""
              <details class="err-box">
                <summary>{short_msg}</summary>
                {img_block}
                <pre>{detail_esc}</pre>
              </details>
            """

        case_rows.append(
            f"""
            <tr class="tc-row" data-status="{c['status']}" data-cluster="{c['cluster']}">
              <td class="num muted">{c['idx']}</td>
              <td><span class="cluster-pill">{c['cluster']}</span></td>
              <td class="mono">{html.escape(c['tc_codes'])}</td>
              <td>
                <div class="tc-name mono">{html.escape(c['name'])}</div>
                <div class="tc-mod">{html.escape(c['classname'])}</div>
                {extra_html}
              </td>
              <td><span class="badge {badge_cls}">{c['status']}</span></td>
              <td class="num mono">{c['time']:.2f}s</td>
            </tr>
            """
        )

    ts_display = html.escape(data["timestamp"][:19].replace("T", " ")) if data["timestamp"] else "—"

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Báo cáo Selenium Automation &amp; Coverage – OmniMart N07</title>
<style>
  :root {{
    --bg: #f8fafc; --card: #ffffff; --border: #e2e8f0;
    --text: #0f172a; --muted: #64748b;
    --primary: #2563eb; --pass: #16a34a; --fail: #dc2626; --warn: #d97706;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: var(--bg); color: var(--text); line-height: 1.5; }}
  .wrap {{ max-width: 1240px; margin: 0 auto; padding: 24px 20px 48px; }}
  header {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 12px; margin-bottom: 20px; border-bottom: 2px solid var(--border); padding-bottom: 14px; }}
  h1 {{ margin: 0; font-size: 22px; }}
  .sub {{ color: var(--muted); font-size: 13px; margin-top: 4px; }}
  .note {{ background: #eff6ff; border: 1px solid #bfdbfe; color: #1e3a8a; padding: 10px 14px; border-radius: 8px; font-size: 13px; margin-bottom: 20px; }}
  .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 14px; margin-bottom: 22px; }}
  .kpi {{ background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; }}
  .kpi .lbl {{ font-size: 12px; color: var(--muted); text-transform: uppercase; letter-spacing: .04em; }}
  .kpi .val {{ font-size: 26px; font-weight: 700; margin: 4px 0 2px; }}
  .kpi .hint {{ font-size: 12px; color: var(--muted); }}
  .pass-txt {{ color: var(--pass); font-weight: 600; }}
  .fail-txt {{ color: var(--fail); font-weight: 600; }}
  .pri-txt {{ color: var(--primary); }}
  .muted {{ color: var(--muted); }}
  .card {{ background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 16px 18px; margin-bottom: 22px; }}
  .card h2 {{ margin: 0 0 12px; font-size: 16px; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
  th, td {{ padding: 9px 10px; border-bottom: 1px solid var(--border); text-align: left; vertical-align: top; }}
  th {{ background: #f1f5f9; font-weight: 600; color: #334155; position: sticky; top: 0; }}
  .num {{ text-align: right; white-space: nowrap; }}
  .mono {{ font-family: ui-monospace, SFMono-Regular, Consolas, monospace; }}
  .bar-wrap {{ display: flex; align-items: center; gap: 8px; min-width: 140px; }}
  .bar-bg {{ flex: 1; height: 9px; background: #e2e8f0; border-radius: 999px; overflow: hidden; }}
  .bar-fill {{ height: 100%; background: var(--primary); border-radius: 999px; }}
  .bar-txt {{ width: 44px; text-align: right; font-size: 12px; font-weight: 600; }}
  .controls {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-bottom: 12px; }}
  .pill {{ border: 1px solid var(--border); background: #fff; padding: 6px 12px; border-radius: 999px; font-size: 13px; cursor: pointer; }}
  .pill.active {{ background: var(--primary); color: #fff; border-color: var(--primary); }}
  select, input[type="search"] {{ padding: 6px 10px; border: 1px solid var(--border); border-radius: 6px; font-size: 13px; }}
  input[type="search"] {{ min-width: 240px; flex: 1; max-width: 360px; }}
  .badge {{ display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 12px; font-weight: 600; }}
  .badge-pass {{ background: #dcfce7; color: #166534; }}
  .badge-fail {{ background: #fee2e2; color: #991b1b; }}
  .badge-skip {{ background: #fef3c7; color: #92400e; }}
  .cluster-pill {{ display: inline-block; padding: 2px 7px; border-radius: 5px; background: #e2e8f0; font-weight: 600; font-size: 12px; }}
  .tc-name {{ font-weight: 600; word-break: break-word; }}
  .tc-mod {{ font-size: 11px; color: var(--muted); }}
  .err-box {{ margin-top: 6px; background: #fef2f2; border: 1px solid #fecaca; border-radius: 6px; padding: 6px 10px; }}
  .err-box summary {{ cursor: pointer; color: #991b1b; font-weight: 500; font-size: 12px; }}
  .err-box pre {{ margin: 8px 0 0; white-space: pre-wrap; word-break: break-word; font-size: 11.5px; color: #7f1d1d; max-height: 260px; overflow: auto; }}
  .shot {{ margin-top: 6px; font-size: 12px; }}
  .shot a {{ color: var(--primary); text-decoration: none; font-weight: 600; }}
  .shot a:hover {{ text-decoration: underline; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>🧪 Báo cáo Kiểm thử Tự động Selenium &amp; Automation Coverage – OmniMart N07</h1>
      <div class="sub">Nguồn XML: <strong>{html.escape(xml_name)}</strong> · Thời điểm chạy: <strong>{ts_display}</strong></div>
    </div>
    <div class="sub">Jira Space: <strong>OMNI</strong> · AIO Cycle: <strong>OMNI-CY-5</strong></div>
  </header>

  <div class="note">
    <strong>Phân biệt 2 loại độ phủ của dự án:</strong>
    Báo cáo này thể hiện <strong>Test Automation Coverage ({total_run}/{TOTAL_JIRA_TCS} TC = {cov_rate:.2f}%)</strong> của bộ Selenium E2E (hộp đen).
    Riêng <strong>Code Coverage (phủ nhánh mã nguồn Backend = 99,69%)</strong> được đo bằng Jest Hộp trắng và lưu tại <code>HoSo_N07/bang_chung/coverage_lcov.zip</code> (đính kèm trên <code>OMNI-605..609</code>).
  </div>

  <section class="kpis">
    <div class="kpi">
      <div class="lbl">Automation Coverage</div>
      <div class="val pri-txt">{cov_rate:.2f}%</div>
      <div class="hint">{total_run} / {TOTAL_JIRA_TCS} tổng TC trên Jira</div>
    </div>
    <div class="kpi">
      <div class="lbl">Tổng ca đã chạy</div>
      <div class="val">{total_run}</div>
      <div class="hint">Selenium + pytest (POM)</div>
    </div>
    <div class="kpi">
      <div class="lbl">Passed</div>
      <div class="val pass-txt">{passed}</div>
      <div class="hint">{pass_rate:.2f}% tổng ca chạy</div>
    </div>
    <div class="kpi">
      <div class="lbl">Failed</div>
      <div class="val fail-txt">{failed}</div>
      <div class="hint">{(failed / total_run * 100.0 if total_run else 0):.2f}% (bắt lỗi thật chưa sửa)</div>
    </div>
    <div class="kpi">
      <div class="lbl">Tổng thời gian chạy</div>
      <div class="val">{format_duration(data['total_time'])}</div>
      <div class="hint">{data['total_time']:.1f} giây</div>
    </div>
  </section>

  <section class="card">
    <h2>1. Độ phủ Kiểm thử Tự động (Automation Coverage) theo Cụm C1–C7</h2>
    <table>
      <thead>
        <tr>
          <th>Cụm</th>
          <th>Tên phân hệ</th>
          <th class="num">Tổng TC Jira</th>
          <th class="num">Ca chạy Auto</th>
          <th class="num">Giữ Manual</th>
          <th>% Automation Coverage</th>
          <th class="num">Passed</th>
          <th class="num">Failed</th>
        </tr>
      </thead>
      <tbody>
        {''.join(cluster_rows)}
        <tr style="background:#f8fafc;font-weight:700;">
          <td colspan="2">Tổng cộng (gồm TC-000 Smoke)</td>
          <td class="num">{TOTAL_JIRA_TCS}</td>
          <td class="num">{total_run}</td>
          <td class="num">{max(0, TOTAL_JIRA_TCS - total_run)}</td>
          <td>
            <div class="bar-wrap">
              <div class="bar-bg"><div class="bar-fill" style="width:{cov_rate:.1f}%"></div></div>
              <span class="bar-txt">{cov_rate:.1f}%</span>
            </div>
          </td>
          <td class="num pass-txt">{passed}</td>
          <td class="num fail-txt">{failed}</td>
        </tr>
      </tbody>
    </table>
  </section>

  <section class="card">
    <h2>2. Chi tiết từng ca kiểm thử (<span id="shown-count">{total_run}</span> / {total_run})</h2>
    <div class="controls">
      <button class="pill active" data-st="ALL">Tất cả ({total_run})</button>
      <button class="pill" data-st="Passed">Passed ({passed})</button>
      <button class="pill" data-st="Failed">Failed ({failed})</button>
      <select id="cluster-filter">
        <option value="ALL">Mọi cụm (C1–C7)</option>
        <option value="C1">C1 – Tài khoản &amp; phân quyền</option>
        <option value="C2">C2 – Sản phẩm &amp; danh mục</option>
        <option value="C3">C3 – Giỏ hàng &amp; đặt hàng</option>
        <option value="C4">C4 – Voucher</option>
        <option value="C5">C5 – Đơn hàng &amp; Shipper</option>
        <option value="C6">C6 – Thành viên VIP</option>
        <option value="C7">C7 – Đánh giá &amp; CSKH</option>
      </select>
      <input type="search" id="search-box" placeholder="Tìm theo mã TC-xxx hoặc tên ca..." />
    </div>
    <table>
      <thead>
        <tr>
          <th class="num" style="width:44px">#</th>
          <th style="width:66px">Cụm</th>
          <th style="width:120px">Mã TC</th>
          <th>Tên ca kiểm thử &amp; Chi tiết lỗi</th>
          <th style="width:92px">Kết quả</th>
          <th class="num" style="width:84px">Thời gian</th>
        </tr>
      </thead>
      <tbody id="tc-tbody">
        {''.join(case_rows)}
      </tbody>
    </table>
  </section>
</div>
<script>
  let curStatus = "ALL";
  const pills = document.querySelectorAll(".pill");
  const clusterSel = document.getElementById("cluster-filter");
  const searchBox = document.getElementById("search-box");
  const rows = Array.from(document.querySelectorAll(".tc-row"));
  const shownEl = document.getElementById("shown-count");

  function applyFilter() {{
    const cl = clusterSel.value;
    const q = searchBox.value.trim().toLowerCase();
    let shown = 0;
    for (const r of rows) {{
      const okSt = curStatus === "ALL" || r.dataset.status === curStatus;
      const okCl = cl === "ALL" || r.dataset.cluster === cl;
      const okQ = !q || r.textContent.toLowerCase().includes(q);
      const vis = okSt && okCl && okQ;
      r.style.display = vis ? "" : "none";
      if (vis) shown++;
    }}
    shownEl.textContent = shown;
  }}

  pills.forEach(p => p.addEventListener("click", () => {{
    pills.forEach(x => x.classList.remove("active"));
    p.classList.add("active");
    curStatus = p.dataset.st;
    applyFilter();
  }}));
  clusterSel.addEventListener("change", applyFilter);
  searchBox.addEventListener("input", applyFilter);
</script>
</body>
</html>
"""


def main() -> int:
    base_dir = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Xuất báo cáo HTML Selenium & Automation Coverage từ JUnit XML")
    parser.add_argument("--xml", default=str(base_dir / "bao_cao" / "ket_qua_full_103.xml"), help="Đường dẫn file JUnit XML")
    parser.add_argument("--out", default="", help="Đường dẫn file HTML đầu ra (mặc định đặt cạnh file XML)")
    parser.add_argument("--open", action="store_true", help="Tự động mở file HTML bằng trình duyệt sau khi xuất")
    args = parser.parse_args()

    xml_path = Path(args.xml).resolve()
    if not xml_path.exists():
        print(f"Lỗi: không tìm thấy file XML tại {xml_path}")
        return 1

    if args.out:
        out_path = Path(args.out).resolve()
    elif xml_path.name == "ket_qua_full_103.xml":
        out_path = xml_path.parent / "bao_cao_selenium_103.html"
    else:
        out_path = xml_path.with_suffix(".html")

    anh_loi_dir = base_dir / "bao_cao" / "anh_loi"
    data = parse_junit(xml_path, anh_loi_dir, out_path.parent)
    html_text = render_html(data, xml_path.name)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html_text, encoding="utf-8")

    total = len(data["cases"])
    passed = sum(1 for c in data["cases"] if c["status"] == "Passed")
    failed = sum(1 for c in data["cases"] if c["status"] == "Failed")
    print(f"Đã xuất báo cáo HTML: {out_path}")
    print(f"Tổng={total}, Passed={passed}, Failed={failed}, Coverage={total}/{TOTAL_JIRA_TCS} ({total/TOTAL_JIRA_TCS*100:.2f}%)")

    if args.open:
        webbrowser.open(out_path.as_uri())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
