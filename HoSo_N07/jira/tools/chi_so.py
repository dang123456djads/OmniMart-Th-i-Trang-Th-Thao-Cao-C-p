#!/usr/bin/env python3
"""
B13 – Tính toán bộ chỉ số kiểm thử (DOC-05) từ snapshot Jira mới nhất.
Chỉ đọc tệp JSON trong HoSo_N07/jira/snapshot/latest/ (không gọi mạng).
"""

import json
import os
import re
from collections import Counter, defaultdict

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT_DIR = os.path.join(os.path.dirname(SCRIPT_DIR), "snapshot", "latest")


def load_issues(filename):
    path = os.path.join(SNAPSHOT_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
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


def extract_code(summary, prefix):
    m = re.search(rf"\[({prefix}-\d+)\]", summary or "")
    return m.group(1) if m else None


def cluster_from_labels(labels):
    for lb in labels or []:
        if re.fullmatch(r"c[1-7]", lb.lower()):
            return lb.upper()
    return "CHUNG"


def main():
    stories = load_issues("story.json")
    ycs = load_issues("yeu_cau.json")
    kbs = load_issues("kich_ban.json")
    tcs = load_issues("ca_kiem_thu.json")
    runs = load_issues("lan_chay.json")
    bugs = load_issues("bug.json")
    kbas = load_issues("kich_ban_tu_dong.json")
    wbs = load_issues("ham_hop_trang.json")
    sessions = load_issues("phien_kham_pha.json")
    risks = load_issues("rui_ro.json")

    # 1. Stories & ACs
    all_acs = set()
    us_to_acs = defaultdict(set)
    for st in stories:
        us_code = extract_code(st.get("summary", ""), "US")
        txt = adf_to_text(st.get("description"))
        acs = set(re.findall(r"US-\d+-AC\d+", txt))
        all_acs.update(acs)
        if us_code:
            us_to_acs[us_code].update(acs)

    # 2. TCs -> ACs covered, priority, cluster
    covered_acs = set()
    tc_to_us = defaultdict(set)
    tc_priority = {}
    tc_by_code = {}
    for tc in tcs:
        code = extract_code(tc.get("summary", ""), "TC")
        if not code:
            continue
        tc_by_code[code] = tc
        txt = adf_to_text(tc.get("description"))
        acs = set(re.findall(r"US-\d+-AC\d+", txt))
        covered_acs.update(acs)
        for ac in acs:
            us_code = ac.split("-AC")[0]
            tc_to_us[code].add(us_code)
        prio = (tc.get("customfield_10079") or {}).get("value", "")
        tc_priority[code] = prio

    # 3. Latest L1 run per TC
    run_by_tc = {}
    total_run_minutes = 0.0
    for r in runs:
        m = re.search(r"\[(TC-\d+)\]", r.get("summary", ""))
        if not m:
            p_sum = ((r.get("parent") or {}).get("fields") or {}).get("summary", "")
            m = re.search(r"\[(TC-\d+)\]", p_sum)
        dur = r.get("customfield_10078")
        if isinstance(dur, (int, float)):
            total_run_minutes += dur
        if not m:
            continue
        tc_code = m.group(1)
        res = (r.get("customfield_10077") or {}).get("value", "")
        # Keep most recent key if duplicate
        if tc_code not in run_by_tc:
            run_by_tc[tc_code] = res

    executed_statuses = {"Đạt", "Không đạt", "Bị chặn"}
    executed_tcs = {tc for tc, res in run_by_tc.items() if res in executed_statuses}
    passed_tcs = {tc for tc, res in run_by_tc.items() if res == "Đạt"}
    failed_tcs = {tc for tc, res in run_by_tc.items() if res == "Không đạt"}
    blocked_tcs = {tc for tc, res in run_by_tc.items() if res == "Bị chặn"}
    not_run_tcs = set(tc_by_code.keys()) - executed_tcs

    high_tcs = {tc for tc, p in tc_priority.items() if p == "Cao"}
    high_executed = high_tcs & executed_tcs

    us_with_failed_tc = set()
    for tc in failed_tcs:
        us_with_failed_tc.update(tc_to_us.get(tc, set()))

    # 4. Bugs & DSI
    invalid_statuses = {"DUPLICATE", "NOT A BUG", "REJECTED"}
    sev_weights = {"Nghiêm trọng": 4, "Cao": 3, "Trung bình": 2, "Thấp": 1}
    bug_by_sev = Counter()
    valid_bugs = []
    valid_by_cluster_sev = defaultdict(Counter)
    bug_status_cnt = Counter()
    weighted_sum = 0
    weighted_count = 0

    for b in bugs:
        st_name = (b.get("status") or {}).get("name", "")
        bug_status_cnt[st_name] += 1
        sev = (b.get("customfield_10076") or {}).get("value", "Chưa đặt")
        bug_by_sev[sev] += 1
        if st_name.upper() not in invalid_statuses:
            valid_bugs.append(b)
            cl = cluster_from_labels(b.get("labels"))
            valid_by_cluster_sev[cl][sev] += 1
            if sev in sev_weights:
                weighted_sum += sev_weights[sev]
                weighted_count += 1

    dsi = round(weighted_sum / weighted_count, 2) if weighted_count else 0.0

    # 5. Hours (Lần chạy + Phiên khám phá)
    session_minutes = 0.0
    for s in sessions:
        for cf_k in ("customfield_10082", "customfield_10083", "customfield_10078"):
            v = s.get(cf_k)
            if isinstance(v, (int, float)) and 10 <= v <= 300:
                session_minutes += v
                break
    total_hours = round((total_run_minutes + session_minutes) / 60.0, 2)

    # 6. KBA coverage
    kba_tcs = set()
    for kba in kbas:
        for lnk in kba.get("issuelinks") or []:
            for side in ("inwardIssue", "outwardIssue"):
                o = lnk.get(side) or {}
                c = extract_code((o.get("fields") or {}).get("summary", ""), "TC")
                if c:
                    kba_tcs.add(c)
        # Also parse description
        kba_tcs.update(re.findall(r"TC-\d+", adf_to_text(kba.get("description"))))
    kba_tcs &= set(tc_by_code.keys())

    # 7. White-box branch coverage (WB-F01..05)
    branch_covs = []
    for wb in wbs:
        # customfield_10097 or 10098
        bc = wb.get("customfield_10098")
        if isinstance(bc, (int, float)):
            branch_covs.append(bc)
    avg_branch_cov = round(sum(branch_covs) / len(branch_covs), 2) if branch_covs else 0.0

    # 8. YC count per cluster
    yc_by_cluster = Counter(cluster_from_labels(y.get("labels")) for y in ycs)

    # 9. KB technique -> Bug mapping
    kb_tech = {}
    for kb in kbs:
        c = extract_code(kb.get("summary", ""), "KB")
        raw = kb.get("customfield_10087") or []
        if isinstance(raw, dict):
            raw = [raw]
        techs = [x.get("value") for x in raw if isinstance(x, dict) and x.get("value")]
        if c:
            kb_tech[c] = techs or ["Khác"]
    tc_to_kb = {}
    for tc in tcs:
        c = extract_code(tc.get("summary", ""), "TC")
        for lnk in tc.get("issuelinks") or []:
            for side in ("inwardIssue", "outwardIssue"):
                o = lnk.get(side) or {}
                kc = extract_code((o.get("fields") or {}).get("summary", ""), "KB")
                if kc and c:
                    tc_to_kb[c] = kc
    bug_by_tech = Counter()
    for b in valid_bugs:
        techs = set()
        for lnk in b.get("issuelinks") or []:
            for side in ("inwardIssue", "outwardIssue"):
                o = lnk.get(side) or {}
                tc_c = extract_code((o.get("fields") or {}).get("summary", ""), "TC")
                if tc_c and tc_c in tc_to_kb:
                    techs.update(kb_tech.get(tc_to_kb[tc_c], ["Khác"]))
        if not techs:
            bug_by_tech["Khác / chưa gắn KB"] += 1
        else:
            for t in techs:
                bug_by_tech[t] += 1

    # Print full report
    ac_cov_pct = round(len(covered_acs & all_acs) / len(all_acs) * 100, 2) if all_acs else 0.0
    exec_pct = round(len(executed_tcs) / len(tc_by_code) * 100, 2) if tc_by_code else 0.0
    pass_pct = round(len(passed_tcs) / len(executed_tcs) * 100, 2) if executed_tcs else 0.0
    high_exec_pct = round(len(high_executed) / len(high_tcs) * 100, 2) if high_tcs else 0.0
    auto_pct = round(len(kba_tcs) / len(tc_by_code) * 100, 2) if tc_by_code else 0.0
    defect_density = round(len(valid_bugs) / len(ycs), 3) if ycs else 0.0
    bugs_per_hour = round(len(valid_bugs) / total_hours, 2) if total_hours else 0.0

    summary = {
        "us_total": len(stories),
        "ac_total": len(all_acs),
        "ac_covered": len(covered_acs & all_acs),
        "ac_cov_pct": ac_cov_pct,
        "us_with_failed_tc": len(us_with_failed_tc),
        "yc_total": len(ycs),
        "kb_total": len(kbs),
        "tc_total": len(tc_by_code),
        "tc_executed": len(executed_tcs),
        "tc_exec_pct": exec_pct,
        "tc_passed": len(passed_tcs),
        "tc_failed": len(failed_tcs),
        "tc_blocked": len(blocked_tcs),
        "tc_not_run": len(not_run_tcs),
        "pass_pct": pass_pct,
        "high_tc_total": len(high_tcs),
        "high_tc_executed": len(high_executed),
        "high_exec_pct": high_exec_pct,
        "bug_total": len(bugs),
        "bug_valid_open": len(valid_bugs),
        "bug_by_sev": dict(bug_by_sev),
        "bug_by_status": dict(bug_status_cnt),
        "defect_density_per_yc": defect_density,
        "run_minutes": total_run_minutes,
        "session_minutes": session_minutes,
        "total_hours_jira": total_hours,
        "bugs_per_hour": bugs_per_hour,
        "tc_with_kba": len(kba_tcs),
        "auto_pct": auto_pct,
        "avg_branch_cov_wb": avg_branch_cov,
        "dsi": dsi,
        "yc_by_cluster": dict(yc_by_cluster),
        "valid_by_cluster_sev": {k: dict(v) for k, v in sorted(valid_by_cluster_sev.items())},
        "bug_by_tech": dict(bug_by_tech),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
