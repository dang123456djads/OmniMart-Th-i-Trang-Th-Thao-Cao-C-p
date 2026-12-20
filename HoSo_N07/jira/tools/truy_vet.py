#!/usr/bin/env python3
"""
B14 – Sinh Ma trận truy vết (DOC-06) từ snapshot Jira mới nhất.
Chỉ đọc tệp JSON trong HoSo_N07/jira/snapshot/latest/ (không gọi mạng).
Chạy:
    python HoSo_N07/jira/tools/truy_vet.py --out HoSo_N07/nhap/CHUNG/B14_truy_vet.md
"""

import argparse
import json
import os
import re
from collections import defaultdict

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT_DIR = os.path.join(os.path.dirname(SCRIPT_DIR), "snapshot", "latest")


def load_issues(fn):
    with open(os.path.join(SNAPSHOT_DIR, fn), "r", encoding="utf-8") as f:
        return json.load(f).get("issues", [])


def adf_to_text(node):
    if node is None:
        return ""
    if isinstance(node, str):
        return node
    if isinstance(node, list):
        return "\n".join(adf_to_text(x) for x in node if x)
    if isinstance(node, dict):
        if node.get("type") == "text":
            return node.get("text", "")
        return " ".join(adf_to_text(c) for c in node.get("content", []))
    return ""


def code_of(summary, prefix):
    m = re.search(rf"\[({prefix}-\d+)\]", summary or "")
    return m.group(1) if m else None


def code_sort_key(c):
    m = re.search(r"(\d+)$", c)
    return (re.sub(r"\d+$", "", c), int(m.group(1)) if m else 0)


def cluster_of(labels):
    for lb in labels or []:
        if re.fullmatch(r"c[1-7]", lb.lower()):
            return lb.upper()
    return "CHUNG"


def linked_codes(issue, prefix):
    out = set()
    for lnk in issue.get("issuelinks") or []:
        for side in ("inwardIssue", "outwardIssue"):
            o = lnk.get(side) or {}
            c = code_of((o.get("fields") or {}).get("summary", ""), prefix)
            if c:
                out.add(c)
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="", help="Đường dẫn tệp markdown xuất B14_truy_vet.md")
    args = parser.parse_args()

    stories = load_issues("story.json")
    ycs = load_issues("yeu_cau.json")
    kbs = load_issues("kich_ban.json")
    pts = load_issues("phan_tich_dau_vao.json")
    tcs = load_issues("ca_kiem_thu.json")
    runs = load_issues("lan_chay.json")
    bugs = load_issues("bug.json")
    kbas = load_issues("kich_ban_tu_dong.json")

    # Map code -> issue
    us_map = {code_of(x["summary"], "US"): x for x in stories if code_of(x["summary"], "US")}
    yc_map = {code_of(x["summary"], "YC"): x for x in ycs if code_of(x["summary"], "YC")}
    kb_map = {code_of(x["summary"], "KB"): x for x in kbs if code_of(x["summary"], "KB")}
    pt_map = {code_of(x["summary"], "PT"): x for x in pts if code_of(x["summary"], "PT")}
    tc_map = {code_of(x["summary"], "TC"): x for x in tcs if code_of(x["summary"], "TC")}
    bug_map = {code_of(x["summary"], "BUG"): x for x in bugs if code_of(x["summary"], "BUG")}

    # Latest L1 run per TC
    run_res = {}
    for r in runs:
        tc_c = code_of(r.get("summary", ""), "TC")
        if not tc_c:
            tc_c = code_of(((r.get("parent") or {}).get("fields") or {}).get("summary", ""), "TC")
        if tc_c and tc_c not in run_res:
            run_res[tc_c] = (r.get("customfield_10077") or {}).get("value", "")

    # KBA -> TCs
    kba_tcs = set()
    for kba in kbas:
        kba_tcs |= linked_codes(kba, "TC")
        kba_tcs |= set(re.findall(r"TC-\d+", adf_to_text(kba.get("description"))))

    # Build bidirectional relations
    yc_to_us = defaultdict(set)
    us_to_yc = defaultdict(set)
    us_to_acs = defaultdict(set)
    ac_to_us = {}
    for us_c, us in us_map.items():
        y_set = linked_codes(us, "YC")
        txt = adf_to_text(us.get("description"))
        y_set |= set(re.findall(r"YC-\d+", txt)) & set(yc_map.keys())
        for yc_c in y_set:
            yc_to_us[yc_c].add(us_c)
            us_to_yc[us_c].add(yc_c)
        for ac in re.findall(r"US-\d+-AC\d+", txt):
            us_to_acs[us_c].add(ac)
            ac_to_us[ac] = us_c

    yc_to_kb = defaultdict(set)
    kb_to_yc = defaultdict(set)
    for kb_c, kb in kb_map.items():
        y_set = linked_codes(kb, "YC")
        y_set |= set(re.findall(r"YC-\d+", adf_to_text(kb.get("description")))) & set(yc_map.keys())
        for yc_c in y_set:
            yc_to_kb[yc_c].add(kb_c)
            kb_to_yc[kb_c].add(yc_c)

    yc_to_pt = defaultdict(set)
    kb_to_pt = defaultdict(set)
    for pt_c, pt in pt_map.items():
        for kb_c in linked_codes(pt, "KB"):
            kb_to_pt[kb_c].add(pt_c)
            for yc_c in kb_to_yc[kb_c]:
                yc_to_pt[yc_c].add(pt_c)
        for yc_c in linked_codes(pt, "YC"):
            yc_to_pt[yc_c].add(pt_c)

    yc_to_tc = defaultdict(set)
    tc_to_yc = defaultdict(set)
    ac_to_tc = defaultdict(set)
    us_to_tc = defaultdict(set)
    for tc_c, tc in tc_map.items():
        txt = adf_to_text(tc.get("description"))
        y_set = linked_codes(tc, "YC")
        for kb_c in linked_codes(tc, "KB"):
            y_set |= kb_to_yc[kb_c]
        y_set |= set(re.findall(r"YC-\d+", txt)) & set(yc_map.keys())
        for yc_c in y_set:
            yc_to_tc[yc_c].add(tc_c)
            tc_to_yc[tc_c].add(yc_c)
        for ac in re.findall(r"US-\d+-AC\d+", txt):
            ac_to_tc[ac].add(tc_c)
            us_to_tc[ac.split("-AC")[0]].add(tc_c)
        for us_c in linked_codes(tc, "US"):
            us_to_tc[us_c].add(tc_c)

    yc_to_bug = defaultdict(set)
    bug_to_yc = defaultdict(set)
    tc_to_bug = defaultdict(set)
    us_to_bug = defaultdict(set)
    for b_c, b in bug_map.items():
        y_set = linked_codes(b, "YC")
        t_set = linked_codes(b, "TC")
        for tc_c in t_set:
            tc_to_bug[tc_c].add(b_c)
            y_set |= tc_to_yc[tc_c]
        for yc_c in y_set:
            yc_to_bug[yc_c].add(b_c)
            bug_to_yc[b_c].add(yc_c)
            for us_c in yc_to_us[yc_c]:
                us_to_bug[us_c].add(b_c)

    # 1. Table YC (1 row per YC)
    yc_rows = []
    yc_missing_design = []
    yc_unexecuted = []
    for yc_c in sorted(yc_map.keys(), key=code_sort_key):
        yc = yc_map[yc_c]
        cl = cluster_of(yc.get("labels"))
        us_s = ", ".join(sorted(yc_to_us[yc_c], key=code_sort_key)) or "—"
        kb_s = ", ".join(sorted(yc_to_kb[yc_c], key=code_sort_key)) or "—"
        pt_s = ", ".join(sorted(yc_to_pt[yc_c], key=code_sort_key)) or "—"
        tcs_of_yc = sorted(yc_to_tc[yc_c], key=code_sort_key)
        tc_s = ", ".join(tcs_of_yc) or "—"
        bug_s = ", ".join(sorted(yc_to_bug[yc_c], key=code_sort_key)) or "—"
        auto_s = "Có" if any(t in kba_tcs for t in tcs_of_yc) else "Không"

        statuses = [run_res.get(t, "") for t in tcs_of_yc]
        if not tcs_of_yc or any(s in ("", "Không chạy được", "Bỏ qua") for s in statuses):
            da_chay = "Chưa chạy"
        elif any(s == "Bị chặn" for s in statuses):
            da_chay = "Bị chặn"
        else:
            da_chay = "Đã chạy"

        if da_chay == "Chưa chạy":
            kq = "—"
        elif any(s == "Không đạt" for s in statuses):
            kq = "Không đạt"
        elif any(s == "Bị chặn" for s in statuses):
            kq = "Bị chặn"
        else:
            kq = "Đạt"

        if not yc_to_kb[yc_c] or not tcs_of_yc:
            tt = "Thiếu thiết kế"
            yc_missing_design.append(yc_c)
        elif da_chay == "Chưa chạy":
            tt = "Chưa chạy"
            yc_unexecuted.append(yc_c)
        else:
            tt = "Đầy đủ"

        yc_rows.append(f"| {us_s} | {yc_c} | {cl} | {kb_s} | {pt_s} | {tc_s} | {da_chay} | {kq} | {bug_s} | {auto_s} | {tt} |")

    # 2. Table US
    us_rows = []
    us_missing = []
    for us_c in sorted(us_map.keys(), key=code_sort_key):
        us = us_map[us_c]
        cl = cluster_of(us.get("labels"))
        m_role = re.search(r"Là\s+([^,]+),", us.get("summary", ""))
        vai = m_role.group(1).strip() if m_role else "—"
        y_cnt = len(us_to_yc[us_c])
        acs = sorted(us_to_acs[us_c], key=code_sort_key)
        ac_cov = sum(1 for a in acs if ac_to_tc[a])
        tcs_u = set(us_to_tc[us_c])
        for y in us_to_yc[us_c]:
            tcs_u |= yc_to_tc[y]
        tcs_u = sorted(tcs_u, key=code_sort_key)
        run_cnt = sum(1 for t in tcs_u if run_res.get(t) in ("Đạt", "Không đạt", "Bị chặn"))
        if run_cnt == 0:
            kq_u = "—"
        elif any(run_res.get(t) == "Không đạt" for t in tcs_u):
            kq_u = "Không đạt"
        elif any(run_res.get(t) == "Bị chặn" for t in tcs_u):
            kq_u = "Bị chặn"
        else:
            kq_u = "Đạt"
        bugs_u = set(us_to_bug[us_c])
        for t in tcs_u:
            bugs_u |= tc_to_bug[t]
        bug_s = ", ".join(sorted(bugs_u, key=code_sort_key)) or "—"
        if y_cnt == 0 or len(tcs_u) == 0:
            us_missing.append(us_c)
        us_rows.append(f"| {us_c} | {cl} | {vai} | {y_cnt} | {len(acs)} | {ac_cov}/{len(acs)} | {len(tcs_u)} | {run_cnt}/{len(tcs_u)} | {kq_u} | {bug_s} |")

    # 3. Table AC
    ac_rows = []
    ac_uncovered = []
    all_acs = sorted(ac_to_us.keys(), key=code_sort_key)
    for ac in all_acs:
        tcs_a = sorted(ac_to_tc[ac], key=code_sort_key)
        if not tcs_a:
            ac_uncovered.append(ac)
        statuses = [run_res.get(t, "") for t in tcs_a]
        if not tcs_a or all(s == "" for s in statuses):
            kq_a = "—"
        elif any(s == "Không đạt" for s in statuses):
            kq_a = "Không đạt"
        elif any(s == "Bị chặn" for s in statuses):
            kq_a = "Bị chặn"
        else:
            kq_a = "Đạt"
        ac_rows.append(f"| {ac} | {', '.join(tcs_a) or '—'} | {kq_a} |")

    tc_no_yc = sorted([t for t in tc_map if not tc_to_yc[t]], key=code_sort_key)
    bug_no_yc = sorted([b for b in bug_map if not bug_to_yc[b]], key=code_sort_key)

    ac_cov_total = len(all_acs) - len(ac_uncovered)

    md = [
        "---",
        "buoc: B14",
        "cum: CHUNG",
        "nguoi_viet: Trương Nguyễn Chí Nguyên",
        "trang_thai: DAT",
        "nguoi_ra_soat:",
        "---",
        "",
        "# B14 – Ma trận truy vết (`[DOC-06]`)",
        "",
        "- **Work type:** `Tài liệu`",
        "- **Summary:** `[DOC-06] Ma trận truy vết`",
        "- **Assignee:** `Chí Nguyên` (`712020:fa251b1c-c51d-4104-a03c-beeddeeffffc`)",
        "- **Nguồn dữ liệu:** Snapshot Jira `OMNI` mới nhất (752 work items: 29 Story, 126 AC, 94 YC, 71 KB, 37 PT, 164 TC, 165 Lần chạy, 26 Bug, 5 KBA).",
        "",
        "## 1. Ma trận truy vết theo Yêu cầu (94 YC)",
        "",
        "| US | YC | Cụm | KB | PT | TC | Đã chạy | Kết quả L1 | Bug | Tự động | Trạng thái truy vết |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
        *yc_rows,
        "",
        "## 2. Bảng tóm tắt theo User Story (29 US)",
        "",
        "| US | Cụm | Vai | Số YC | Số AC | AC có TC | Số TC | Đã chạy | Kết quả L1 | Bug |",
        "|---|---|---|---:|---:|---:|---:|---:|---|---|",
        *us_rows,
        "",
        "## 3. Bảng truy vết Tiêu chí chấp nhận (126 AC)",
        "",
        "| AC | TC phủ | Kết quả L1 |",
        "|---|---|---|",
        *ac_rows,
        "",
        f"**AC phủ {ac_cov_total}/{len(all_acs)} ({round(ac_cov_total/len(all_acs)*100, 2) if all_acs else 0}%)**",
        "",
        "## 4. Kiểm tra 6 danh sách thiếu truy vết",
        "",
        f"1. **YC thiếu thiết kế ({len(yc_missing_design)}):** {', '.join(yc_missing_design) if yc_missing_design else 'Trống (0)'}",
        f"2. **YC chưa chạy ({len(yc_unexecuted)}):** {', '.join(yc_unexecuted) if yc_unexecuted else 'Trống (0)'}",
        f"3. **TC không truy về YC ({len(tc_no_yc)}):** {', '.join(tc_no_yc) if tc_no_yc else 'Trống (0)'}" + (" *(TC-000 là ca kiểm thử khói môi trường chung cho toàn hệ thống theo DOC-04, không gắn 1 YC cụ thể)*" if tc_no_yc == ["TC-000"] else ""),
        f"4. **Bug không truy về YC ({len(bug_no_yc)}):** {', '.join(bug_no_yc) if bug_no_yc else 'Trống (0)'}",
        f"5. **US không có YC hoặc không có TC ({len(us_missing)}):** {', '.join(us_missing) if us_missing else 'Trống (0)'}",
        f"6. **AC không có TC ({len(ac_uncovered)}):** {', '.join(ac_uncovered) if ac_uncovered else 'Trống (0)'}",
        "",
        "## 5. Cách chạy lại script",
        "",
        "```powershell",
        "python HoSo_N07/jira/tools/truy_vet.py --out HoSo_N07/nhap/CHUNG/B14_truy_vet.md",
        "```",
        "",
    ]

    content = "\n".join(md)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Wrote {args.out}")

    print(f"SUMMARY: US={len(us_map)}, YC={len(yc_map)}, AC={ac_cov_total}/{len(all_acs)}, TC={len(tc_map)}, BUG={len(bug_map)}")
    print(f"  1. YC thiếu thiết kế: {yc_missing_design}")
    print(f"  2. YC chưa chạy: {yc_unexecuted}")
    print(f"  3. TC không truy về YC: {tc_no_yc}")
    print(f"  4. Bug không truy về YC: {bug_no_yc}")
    print(f"  5. US thiếu YC/TC: {us_missing}")
    print(f"  6. AC không có TC: {ac_uncovered}")


if __name__ == "__main__":
    main()
