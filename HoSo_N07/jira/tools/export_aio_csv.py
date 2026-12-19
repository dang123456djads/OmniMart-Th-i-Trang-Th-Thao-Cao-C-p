"""
Export Jira 'Ca kiểm thử' work items from space OMNI into an AIO Tests compatible CSV file.
Usage:
  python HoSo_N07/jira/tools/export_aio_csv.py              # read local snapshot
  python HoSo_N07/jira/tools/export_aio_csv.py --fetch-all  # fetch all clusters via twg first
"""
import argparse
import csv
import json
import os
import re
import subprocess
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SNAPSHOT_PATH = os.path.join(REPO_ROOT, "HoSo_N07", "jira", "snapshot", "latest", "ca_kiem_thu.json")
OUT_CSV = os.path.join(REPO_ROOT, "HoSo_N07", "jira", "aio_tests_cases.csv")
TWG_BIN = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "twg", "bin", "twg.exe")
SITE = "nhom6dacntt.atlassian.net"
PROJECT = "OMNI"

CLUSTER_FOLDERS = {
    "c1": "C1 - Tài khoản & phân quyền",
    "c2": "C2 - Sản phẩm, danh mục, yêu thích",
    "c3": "C3 - Giỏ hàng & đặt hàng",
    "c4": "C4 - Voucher",
    "c5": "C5 - Vòng đời đơn hàng",
    "c6": "C6 - VIP",
    "c7": "C7 - Đánh giá & chat hỗ trợ",
}

PRIORITY_MAP = {
    "Cao": "High",
    "Trung bình": "Medium",
    "Thấp": "Low",
}

TYPE_MAP = {
    "Phi chức năng": "Performance",
    "Hồi quy": "Regression",
}

AUTO_MAP = {
    "Có": "To Be Automated",
    "Không": "Manual",
    "Chưa xét": "Manual",
}


def adf_to_text(node):
    if node is None:
        return ""
    if isinstance(node, str):
        return node
    if isinstance(node, list):
        return "".join(adf_to_text(x) for x in node)
    if not isinstance(node, dict):
        return str(node)

    ntype = node.get("type", "")
    if ntype == "text":
        return node.get("text", "")
    if ntype == "hardBreak":
        return "\n"
    if ntype == "codeBlock":
        return "\n" + "".join(adf_to_text(c) for c in node.get("content", [])) + "\n"
    if ntype in ("paragraph", "heading"):
        return "".join(adf_to_text(c) for c in node.get("content", [])) + "\n"
    if ntype == "listItem":
        inner = "".join(adf_to_text(c) for c in node.get("content", [])).strip()
        return "- " + inner.replace("\n", "\n  ") + "\n"
    if ntype in ("bulletList", "orderedList"):
        items = node.get("content", [])
        out = []
        for idx, it in enumerate(items, 1):
            inner = "".join(adf_to_text(c) for c in it.get("content", [])).strip()
            prefix = f"{idx}. " if ntype == "orderedList" else "- "
            out.append(prefix + inner)
        return "\n".join(out) + "\n"
    if "content" in node:
        return "".join(adf_to_text(c) for c in node.get("content", []))
    return ""


def get_field(issue, name):
    if name in issue and issue[name] is not None:
        return issue[name]
    return issue.get("fields", {}).get(name)


def opt_val(v):
    if isinstance(v, dict):
        return v.get("value") or v.get("name") or ""
    return str(v) if v is not None else ""


def fetch_all_tcs():
    fields = ",".join([
        "summary", "description", "status", "assignee", "parent", "labels",
        "issuelinks", "created", "issuetype",
        "customfield_10079", "customfield_10089", "customfield_10090",
    ])
    queries = [f'project = {PROJECT} AND type = "Ca kiểm thử" AND labels = {lb}' for lb in CLUSTER_FOLDERS]
    queries.append(f'project = {PROJECT} AND type = "Ca kiểm thử" AND labels is EMPTY')

    by_key = {}
    for q in queries:
        cmd = [
            TWG_BIN, "--mode", "user",
            "jira", "workitem", "query",
            "--jql", q,
            "--site", SITE,
            "--fields", fields,
            "--limit", "100",
            "-o", "json",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if res.returncode != 0:
            print(f"WARN query failed ({q}): {res.stderr.strip()}", file=sys.stderr)
            continue
        payload = json.loads(res.stdout)
        for iss in payload.get("data", {}).get("issues", []):
            by_key[iss["key"]] = iss

    issues = list(by_key.values())
    os.makedirs(os.path.dirname(SNAPSHOT_PATH), exist_ok=True)
    with open(SNAPSHOT_PATH, "w", encoding="utf-8") as f:
        json.dump({"project": PROJECT, "site": SITE, "work_type": "Ca kiểm thử", "count": len(issues), "issues": issues}, f, ensure_ascii=False, indent=2)
    return issues


def parse_sections(text):
    """Extract structured sections from Vietnamese TC description."""
    sec = {"ac": "", "pre": "", "data": "", "steps": "", "expected": "", "post": ""}
    # Normalize bullet prefixes
    patterns = [
        ("ac", r"(?:AC phủ|AC liên quan)\s*[:：]"),
        ("pre", r"Tiền điều kiện\s*[:：]"),
        ("data", r"Dữ liệu(?:\s*kiểm thử)?\s*[:：]"),
        ("steps", r"(?:Các bước|Bước(?:\s*thực hiện)?)\s*[:：]"),
        ("expected", r"Kết quả mong đợi\s*[:：]"),
        ("post", r"Hậu điều kiện(?:\s*cần dọn)?\s*[:：]"),
    ]
    combined = "|".join(f"(?P<{k}>{p})" for k, p in patterns)
    matches = list(re.finditer(combined, text, re.IGNORECASE))
    if not matches:
        return sec
    for idx, m in enumerate(matches):
        key = m.lastgroup
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        val = text[start:end].strip()
        val = re.sub(r"\n\s*[-•*]\s*$", "", val).strip()
        if not sec[key]:
            sec[key] = val
    return sec


def split_steps(steps_text):
    if not steps_text:
        return []
    # Split numbered lines like "1. ...", "2. ..."
    lines = [ln.strip() for ln in steps_text.splitlines() if ln.strip()]
    steps = []
    cur = []
    for ln in lines:
        if re.match(r"^\d+[\.\)]\s+", ln):
            if cur:
                steps.append("\n".join(cur))
            cur = [re.sub(r"^\d+[\.\)]\s+", "", ln)]
        else:
            if cur:
                cur.append(ln)
            else:
                cur = [ln]
    if cur:
        steps.append("\n".join(cur))
    return steps


def tc_sort_key(issue):
    summ = get_field(issue, "summary") or ""
    m = re.match(r"^\[TC-(\d+)\]", summ.strip())
    return (0, int(m.group(1))) if m else (1, issue.get("key", ""))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fetch-all", action="store_true", help="Fetch all Ca kiểm thử per cluster from Jira first")
    parser.add_argument("--out", default=OUT_CSV, help="Output CSV path")
    parser.add_argument("--only-multi-step", action="store_true", help="Only export cases with >1 step (to re-import failed batch without duplicating 1-step cases)")
    args = parser.parse_args()

    if args.fetch_all:
        issues = fetch_all_tcs()
    else:
        with open(SNAPSHOT_PATH, "r", encoding="utf-8") as f:
            issues = json.load(f).get("issues", [])

    issues.sort(key=tc_sort_key)

    headers = [
        "Existing case ID",
        "Title",
        "Description",
        "Pre-condition",
        "Folder",
        "Priority",
        "Status",
        "Type",
        "Automation Status",
        "Tags",
        "Requirements",
        "Step",
        "Data",
        "Expected Result",
    ]

    exported_cases = 0
    row_count = 0
    with open(args.out, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)

        for iss in issues:
            key = iss.get("key", "")
            summary = (get_field(iss, "summary") or "").strip()
            raw_desc = adf_to_text(get_field(iss, "description")).strip()
            sec = parse_sections(raw_desc)

            steps = split_steps(sec["steps"])
            if not steps:
                steps = [raw_desc or summary]

            if args.only_multi_step and len(steps) <= 1:
                continue

            labels = get_field(iss, "labels") or []
            folder = "Chung"
            for lb in labels:
                if lb.lower() in CLUSTER_FOLDERS:
                    folder = CLUSTER_FOLDERS[lb.lower()]
                    break
            if folder == "Chung":
                m_c = re.match(r"^\[TC-(\d)\d\d\]", summary)
                if m_c and f"c{m_c.group(1)}" in CLUSTER_FOLDERS:
                    folder = CLUSTER_FOLDERS[f"c{m_c.group(1)}"]

            loai_ca = opt_val(get_field(iss, "customfield_10089"))
            uu_tien = opt_val(get_field(iss, "customfield_10079"))
            tu_dong = opt_val(get_field(iss, "customfield_10090"))

            priority = PRIORITY_MAP.get(uu_tien, "Medium")
            tc_type = TYPE_MAP.get(loai_ca, "Functional")
            auto_status = AUTO_MAP.get(tu_dong, "Manual")

            tags = list(labels)
            if loai_ca:
                tags.append(loai_ca)
            tags.append(key)
            tags_str = ", ".join(dict.fromkeys(t for t in tags if t))

            reqs = []
            for lk in get_field(iss, "issuelinks") or []:
                for side in ("inwardIssue", "outwardIssue"):
                    tgt = lk.get(side)
                    if not tgt:
                        continue
                    tkey = tgt.get("key", "")
                    tsum = tgt.get("fields", {}).get("summary", "") or ""
                    ttype = tgt.get("fields", {}).get("issuetype", {}).get("name", "") or ""
                    if ttype in ("Story", "Yêu cầu") or re.match(r"^\[(US|YC)-", tsum):
                        if tkey and tkey not in reqs:
                            reqs.append(tkey)
            reqs_str = ", ".join(reqs)

            desc_parts = []
            if sec["ac"]:
                desc_parts.append(f"AC phủ: {sec['ac']}")
            if sec["post"]:
                desc_parts.append(f"Hậu điều kiện: {sec['post']}")
            desc_parts.append(f"Jira Key: {key}")
            desc_short = "\n".join(desc_parts) if any(sec.values()) else raw_desc

            m_tc = re.match(r"^\[(TC-\d+)\]", summary)
            ext_id = m_tc.group(1) if m_tc else key
            final_expected = (sec["expected"] or "").strip() or "Hệ thống phản hồi đúng yêu cầu đặc tả (xem Description)."

            exported_cases += 1
            for s_idx, step_txt in enumerate(steps):
                is_first = (s_idx == 0)
                is_last = (s_idx == len(steps) - 1)
                step_expected = final_expected if is_last else "Bước thực hiện thành công, chuyển sang bước tiếp theo."
                row = [
                    ext_id if is_first else "",
                    summary if is_first else "",
                    desc_short if is_first else "",
                    sec["pre"] if is_first else "",
                    folder if is_first else "",
                    priority if is_first else "",
                    "Published" if is_first else "",
                    tc_type if is_first else "",
                    auto_status if is_first else "",
                    tags_str if is_first else "",
                    reqs_str if is_first else "",
                    step_txt,
                    sec["data"] if is_first else "",
                    step_expected,
                ]
                writer.writerow(row)
                row_count += 1

    print(f"EXPORTED {exported_cases} test cases ({row_count} CSV rows) -> {args.out}")


if __name__ == "__main__":
    main()
