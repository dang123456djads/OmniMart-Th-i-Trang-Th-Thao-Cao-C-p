#!/usr/bin/env python3
"""
Đồng bộ kết quả thực thi lượt L1 (Lần chạy) và Bug từ Jira (OMNI)
sang AIO Tests Cycle L1 (OMNI-CY-4) qua AIO Tests Cloud REST API v1.

Bảo mật:
- KHÔNG lưu AIO_API_TOKEN vào tệp hay git.
- Đặt biến môi trường trước khi chạy:
    $env:AIO_API_TOKEN = "<token-lay-tu-AIO-Tests-My-Settings>"
  rồi chạy:
    python HoSo_N07/jira/tools/sync_aio_l1.py --refresh-jira --dry-run
    python HoSo_N07/jira/tools/sync_aio_l1.py --refresh-jira --apply
"""

import argparse
import getpass
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional, Tuple

AIO_BASE_URL = "https://tcms.aiojiraapps.com/aio-tcms/api/v1"
DEFAULT_PROJECT = "OMNI"
DEFAULT_CYCLE = "OMNI-CY-4"
JIRA_SITE = "nhom6dacntt.atlassian.net"
JIRA_FIELDS = "summary,description,status,assignee,parent,labels,issuelinks,customfield_10077,customfield_10078"

STATUS_MAP = {
    "Đạt": "Passed",
    "Không đạt": "Failed",
    "Bị chặn": "Blocked",
    "Không chạy được": "Not Run",
    "Bỏ qua": "Not Run",
}

FIVE_MEMBER_ACCOUNTS = {
    "Trường Lê Quang": "712020:ba63e6ba-cf74-47ea-a1e7-ab16f3607e72",
    "Hà Doãn Quân": "712020:dcb8e3e1-c408-4917-882c-6b96931de97f",
    "Chí Nguyên": "712020:fa251b1c-c51d-4104-a03c-beeddeeffffc",
    "Phan Anh Nguyễn": "712020:baa94501-6da2-4ec1-ab11-20e6481a5056",
    "Hải Đăng Đặng": "712020:c14afa79-fdbb-492d-9289-a72be2595030",
}


def resolve_five_member_owner(tc_code: str) -> Tuple[str, str]:
    """Phân công gốc đủ 5 thành viên (40 + 36 + 31 + 30 + 27 = 164 ca)."""
    m = re.match(r"TC-(\d+)$", tc_code)
    if not m:
        return "", ""
    n = int(m.group(1))
    if n == 0 or (101 <= n <= 139):
        name = "Trường Lê Quang"
    elif (311 <= n <= 325) or (401 <= n <= 420) or n == 530:
        name = "Hà Doãn Quân"
    elif (201 <= n <= 218) or (301 <= n <= 310) or n in (518, 529, 531):
        name = "Chí Nguyên"
    elif (601 <= n <= 615) or (701 <= n <= 715):
        name = "Phan Anh Nguyễn"
    elif (501 <= n <= 517) or (519 <= n <= 528):
        name = "Hải Đăng Đặng"
    else:
        return "", ""
    return name, FIVE_MEMBER_ACCOUNTS[name]

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
JIRA_DIR = os.path.dirname(SCRIPT_DIR)
SNAPSHOT_DIR = os.path.join(JIRA_DIR, "snapshot", "latest")
TWG_BIN = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "twg", "bin", "twg.exe")


def extract_tc_code(text: str) -> Optional[str]:
    m = re.search(r"\[(TC-\d+)\]", text or "")
    return m.group(1) if m else None


def adf_to_plain(node: Any) -> str:
    if node is None:
        return ""
    if isinstance(node, str):
        return node
    if isinstance(node, list):
        return " ".join(adf_to_plain(x) for x in node if x)
    if isinstance(node, dict):
        t = node.get("text", "")
        content = node.get("content", [])
        parts = [t] if t else []
        for c in content:
            s = adf_to_plain(c)
            if s:
                parts.append(s)
        return " ".join(parts)
    return ""


def query_jira_twg(base_jql: str) -> List[Dict[str, Any]]:
    if not os.path.exists(TWG_BIN):
        raise RuntimeError(f"Không tìm thấy twg CLI tại {TWG_BIN}")
    all_issues: List[Dict[str, Any]] = []
    seen = set()
    cursor_clause = ""
    while True:
        jql = f"({base_jql}){cursor_clause} ORDER BY key DESC"
        cmd = [
            TWG_BIN, "--mode", "user",
            "jira", "workitem", "query",
            "--site", JIRA_SITE,
            "--jql", jql,
            "--fields", JIRA_FIELDS,
            "--limit", "100",
            "-o", "json",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if res.returncode != 0:
            raise RuntimeError(f"Lỗi twg query ({jql}): {(res.stderr or res.stdout).strip()}")
        payload = json.loads(res.stdout)
        batch = payload.get("data", payload).get("issues", [])
        if not batch:
            break
        for it in batch:
            k = it.get("key")
            if k and k not in seen:
                seen.add(k)
                all_issues.append(it)
        if len(batch) < 100:
            break
        last_key = batch[-1].get("key")
        if not last_key:
            break
        cursor_clause = f" AND key < {last_key}"
    return all_issues


def load_jira_data(refresh: bool) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    if refresh:
        print("Đang kéo Lần chạy và Bug mới nhất từ Jira qua twg...")
        runs = query_jira_twg(f'project = {DEFAULT_PROJECT} AND type = "Lần chạy"')
        bugs = query_jira_twg(f'project = {DEFAULT_PROJECT} AND type = "Bug"')
        print(f"Đã kéo từ Jira: {len(runs)} Lần chạy, {len(bugs)} Bug.")
        return runs, bugs

    lc_path = os.path.join(SNAPSHOT_DIR, "lan_chay.json")
    bug_path = os.path.join(SNAPSHOT_DIR, "bug.json")
    with open(lc_path, "r", encoding="utf-8") as f:
        runs = json.load(f).get("issues", [])
    with open(bug_path, "r", encoding="utf-8") as f:
        bugs = json.load(f).get("issues", [])
    return runs, bugs


def build_sync_plan(
    runs: List[Dict[str, Any]],
    bugs: List[Dict[str, Any]],
) -> Dict[str, Dict[str, Any]]:
    tc_to_defects: Dict[str, List[str]] = {}
    for b in bugs:
        bug_key = b.get("key")
        if not bug_key:
            continue
        for lnk in b.get("issuelinks") or []:
            for side in ("inwardIssue", "outwardIssue"):
                other = lnk.get(side) or {}
                other_sum = (other.get("fields") or {}).get("summary", "")
                tc = extract_tc_code(other_sum)
                if tc:
                    tc_to_defects.setdefault(tc, [])
                    if bug_key not in tc_to_defects[tc]:
                        tc_to_defects[tc].append(bug_key)

    plan: Dict[str, Dict[str, Any]] = {}
    for r in runs:
        summary = r.get("summary", "")
        tc = extract_tc_code(summary)
        if not tc:
            parent_sum = ((r.get("parent") or {}).get("fields") or {}).get("summary", "")
            tc = extract_tc_code(parent_sum)
        if not tc:
            continue

        cf_res = r.get("customfield_10077")
        jira_res = cf_res.get("value") if isinstance(cf_res, dict) else (str(cf_res) if cf_res else "")
        aio_status = STATUS_MAP.get(jira_res, "Not Run")

        desc_txt = re.sub(r"\s+", " ", adf_to_plain(r.get("description"))).strip()
        if len(desc_txt) > 500:
            desc_txt = desc_txt[:497] + "..."

        assignee = (r.get("assignee") or {}).get("displayName", "")
        assignee_id = (r.get("assignee") or {}).get("accountId", "")
        plan[tc] = {
            "tc_code": tc,
            "run_jira_key": r.get("key"),
            "assignee": assignee,
            "assignee_id": assignee_id,
            "jira_status": jira_res or "(trống)",
            "aio_status": aio_status,
            "comment": f"[{r.get('key')}] {desc_txt}" if desc_txt else f"Synced from Jira {r.get('key')}",
            "defects": sorted(tc_to_defects.get(tc, [])),
        }

    return plan


def aio_request(
    method: str,
    path: str,
    token: str,
    body: Optional[Dict[str, Any]] = None,
    retries: int = 3,
) -> Tuple[int, Any]:
    url = AIO_BASE_URL.rstrip("/") + "/" + path.lstrip("/")
    headers = {
        "Authorization": f"AioAuth {token}",
        "Accept": "application/json",
    }
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")

    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                return resp.status, (json.loads(raw) if raw.strip() else {})
        except urllib.error.HTTPError as e:
            raw = e.read().decode("utf-8", errors="replace")
            if e.code == 429 and attempt < retries:
                wait_s = 15 * (attempt + 1)
                print(f"    [429 Rate Limit] chờ {wait_s}s rồi thử lại...", flush=True)
                time.sleep(wait_s)
                continue
            return e.code, raw
    return 429, "Too Many Requests"


def fetch_status_objects(project: str, token: str) -> Dict[str, Dict[str, Any]]:
    """Lấy danh sách PublicTestRunStatusTo (ID + name) từ cấu hình AIO Tests."""
    st, data = aio_request("GET", f"/project/{project}/config/testrun/status", token)
    if st != 200:
        raise RuntimeError(f"Không lấy được cấu hình testrun status (HTTP {st}): {str(data)[:250]}")
    items = data if isinstance(data, list) else data.get("items") or data.get("data") or []
    result: Dict[str, Dict[str, Any]] = {}
    for s in items:
        name = s.get("name") or s.get("statusName") or ""
        if name:
            result[name] = s
    return result


def fetch_cycle_runs(project: str, cycle: str, token: str) -> Dict[str, Dict[str, Any]]:
    """Phân trang lấy toàn bộ Test Run trong Cycle (startAt=0, 100, 200...)."""
    tc_map: Dict[str, Dict[str, Any]] = {}
    start_at = 0
    page_size = 100
    while True:
        path = f"/project/{project}/testcycle/{cycle}/testrun?startAt={start_at}&maxResults={page_size}"
        status, data = aio_request("GET", path, token)
        if status != 200:
            raise RuntimeError(f"GET cycle runs lỗi HTTP {status}: {str(data)[:300]}")

        items = data if isinstance(data, list) else data.get("items") or data.get("data") or []
        if not items:
            break

        for item in items:
            tc_obj = item.get("testCase") or item
            title = tc_obj.get("title") or item.get("title") or item.get("testCaseTitle") or ""
            tc_code = extract_tc_code(title)
            if not tc_code:
                continue
            tc_key = tc_obj.get("key") or item.get("testCaseKey") or tc_obj.get("ID")
            run_id = item.get("ID") or item.get("testRunId") or item.get("id")

            cur_status_obj = item.get("testRunStatus")
            cur_status = cur_status_obj.get("name", "") if isinstance(cur_status_obj, dict) else str(cur_status_obj or "")

            cur_defects: List[str] = []
            for d in (item.get("defects") or item.get("defectKeys") or []):
                if isinstance(d, str):
                    cur_defects.append(d)
                elif isinstance(d, dict):
                    dk = d.get("key") or d.get("jiraIssueKey") or d.get("issueKey")
                    if dk:
                        cur_defects.append(dk)

            cur_assigned = (
                item.get("assignedToID")
                or item.get("assignedTo")
                or (item.get("assignedToUser") or {}).get("accountId")
                or ""
            )
            if isinstance(cur_assigned, dict):
                cur_assigned = cur_assigned.get("accountId") or cur_assigned.get("ID") or ""

            tc_map[tc_code] = {
                "testCaseKey": tc_key,
                "testRunId": run_id,
                "title": title,
                "currentStatus": cur_status,
                "currentDefects": sorted(set(cur_defects)),
                "currentAssignedTo": str(cur_assigned or ""),
            }

        is_last = isinstance(data, dict) and data.get("isLast") is True
        if is_last or len(items) < page_size:
            break
        start_at += page_size
        time.sleep(0.5)

    return tc_map


def main() -> int:
    parser = argparse.ArgumentParser(description="Đồng bộ Lần chạy & Bug từ Jira sang AIO Tests Cycle L1")
    parser.add_argument("--project", default=DEFAULT_PROJECT, help="Khoá Jira project (mặc định: OMNI)")
    parser.add_argument("--cycle", default=DEFAULT_CYCLE, help="Khoá Cycle AIO Tests (mặc định: OMNI-CY-4)")
    parser.add_argument("--refresh-jira", action="store_true", help="Kéo dữ liệu mới nhất từ Jira bằng twg trước khi đồng bộ")
    parser.add_argument("--assignee", default="", help="Chỉ lọc đồng bộ theo tên hiển thị Assignee (tuỳ chọn)")
    parser.add_argument("--assign-5-members", action="store_true", help="(THỬ NGHIỆM) Gửi kèm assignedToID theo phân công cụm gốc 40/36/31/30/27. Lưu ý: đã kiểm 20/12/2026, endpoint POST .../testrun BỎ QUA trường này -> gán người phải làm trên UI AIO (Cycle -> Execution -> cột Assignee).")
    parser.add_argument("--force", action="store_true", help="Ghi đè kể cả ca đã khớp trạng thái và defect trên AIO Tests")
    parser.add_argument("--delay", type=float, default=1.1, help="Số giây nghỉ giữa mỗi lần gọi API ghi (mặc định: 1.1s để tránh 429)")
    parser.add_argument("--dry-run", action="store_true", help="Chỉ in kế hoạch đồng bộ, không gọi API ghi lên AIO Tests")
    parser.add_argument("--apply", action="store_true", help="Thực sự gọi AIO Tests REST API để cập nhật")
    args = parser.parse_args()

    if not args.dry_run and not args.apply:
        args.dry_run = True

    runs, bugs = load_jira_data(args.refresh_jira)
    plan = build_sync_plan(runs, bugs)

    if args.assign_5_members:
        for tc, item in plan.items():
            owner_name, owner_id = resolve_five_member_owner(tc)
            if owner_id:
                item["assignee"] = owner_name
                item["assignee_id"] = owner_id

    if args.assignee:
        needle = args.assignee.lower()
        plan = {k: v for k, v in plan.items() if needle in v["assignee"].lower()}

    by_status: Dict[str, int] = {}
    total_defects = 0
    for item in plan.values():
        by_status[item["aio_status"]] = by_status.get(item["aio_status"], 0) + 1
        total_defects += len(item["defects"])

    print(f"\n=== KẾ HOẠCH ĐỒNG BỘ SANG AIO TESTS ({args.project} / {args.cycle}) ===")
    print(f"Tổng số TC có Lần chạy trên Jira: {len(plan)}")
    print(f"Phân bổ trạng thái AIO: {by_status}")
    print(f"Tổng số liên kết Defect (Bug -> TC): {total_defects}")
    for tc in sorted(plan.keys()):
        it = plan[tc]
        if it["aio_status"] != "Passed" or it["defects"]:
            print(f"  {tc:7} | {it['run_jira_key']:8} | {it['assignee']:16} | {it['aio_status']:7} | Defects={it['defects']}")

    if args.dry_run:
        print("\n[DRY-RUN] Chưa ghi lên AIO Tests. Để thực thi thật, đặt $env:AIO_API_TOKEN rồi chạy lại với --apply.")
        return 0

    token = os.environ.get("AIO_API_TOKEN", "").strip()
    if not token:
        token = getpass.getpass("Nhập AIO Tests API Token (không hiển thị): ").strip()
    if not token:
        print("Lỗi: Chưa có AIO_API_TOKEN.")
        return 1

    print(f"\nĐang đọc cấu hình trạng thái Test Run trên {args.project}...")
    status_objs = fetch_status_objects(args.project, token)
    print("Các trạng thái AIO Tests hỗ trợ:", list(status_objs.keys()))

    print(f"Đang đọc toàn bộ Test Run hiện có trong Cycle {args.cycle} (có phân trang)...")
    cycle_runs = fetch_cycle_runs(args.project, args.cycle, token)
    print(f"Tìm thấy {len(cycle_runs)} ca trong Cycle {args.cycle}.")

    ok, unchanged, skipped, failed = 0, 0, 0, 0
    use_status_object = False  # POST .../testcase/{key}/testrun dùng chuỗi "Passed"/"Failed"; tự đổi sang object nếu API yêu cầu

    for tc in sorted(plan.keys()):
        it = plan[tc]
        target = cycle_runs.get(tc)
        if not target or not target.get("testCaseKey"):
            print(f"  SKIP {tc}: không tìm thấy trong Cycle {args.cycle}")
            skipped += 1
            continue

        # Bỏ qua nếu đã khớp hoàn toàn trạng thái, defect (và assignedTo nếu bật --assign-5-members)
        assignee_ok = (not args.assign_5_members) or (target.get("currentAssignedTo") == it.get("assignee_id"))
        if (
            not args.force
            and target["currentStatus"] == it["aio_status"]
            and set(it["defects"]).issubset(set(target["currentDefects"]))
            and assignee_ok
        ):
            unchanged += 1
            continue

        status_obj = status_objs.get(it["aio_status"])
        if not status_obj:
            print(f"  ERR  {tc}: không tìm thấy cấu hình trạng thái '{it['aio_status']}' trong {list(status_objs.keys())}")
            failed += 1
            continue

        def make_body(as_obj: bool) -> Dict[str, Any]:
            st_val: Any = (
                ({"ID": status_obj["ID"], "name": status_obj["name"]} if "ID" in status_obj else status_obj)
                if as_obj
                else it["aio_status"]
            )
            b: Dict[str, Any] = {"testRunStatus": st_val}
            if args.assign_5_members and it.get("assignee_id"):
                b["assignedToID"] = it["assignee_id"]
            if it["aio_status"] in ("Failed", "Blocked") and it["comment"]:
                b["comments"] = [it["comment"]]
            if it["defects"]:
                b["defectKeys"] = it["defects"]
            return b

        tc_key = target["testCaseKey"]
        path = f"/project/{args.project}/testcycle/{args.cycle}/testcase/{tc_key}/testrun?createNewRun=false"
        st, resp = aio_request("POST", path, token, make_body(use_status_object))

        # Tự nhận diện nếu endpoint cần PublicTestRunStatusTo object thay vì string
        if st == 400 and "PublicTestRunStatusTo" in str(resp) and not use_status_object:
            use_status_object = True
            st, resp = aio_request("POST", path, token, make_body(True))

        if st in (200, 201):
            ok += 1
            print(f"  OK   {tc} ({tc_key}) -> {it['aio_status']} | Defects={it['defects']}", flush=True)
        else:
            failed += 1
            print(f"  ERR  {tc} ({tc_key}): HTTP {st} {str(resp)[:260]}", flush=True)
            if ok == 0:
                print("\n[DỪNG SỚM] Lỗi ngay ca đầu tiên để tránh tốn quota/429. Hãy gửi dòng ERR ở trên để chỉnh khớp 100%.")
                return 1

        time.sleep(args.delay)

    print(f"\nHOÀN TẤT ĐỒNG BỘ AIO TESTS: cập nhật={ok}, đã khớp sẵn={unchanged}, bỏ qua={skipped}, lỗi={failed}.")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
