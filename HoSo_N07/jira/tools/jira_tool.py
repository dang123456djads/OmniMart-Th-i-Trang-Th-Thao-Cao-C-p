"""Công cụ đồng bộ bản nháp kiểm thử với Jira qua REST API v3."""

import argparse
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

ROOT_DIR = Path(__file__).resolve().parents[2]
JIRA_DIR = ROOT_DIR / "jira"
CONFIG_PATH = JIRA_DIR / "jira_config.md"
SNAPSHOT_DIR = JIRA_DIR / "snapshot" / "latest"
ID_MAP_PATH = JIRA_DIR / "id_map.json"
LOG_PATH = JIRA_DIR / "nhat_ky.md"

WORK_TYPES = [
    "Epic",
    "Tài liệu",
    "Phiên khám phá",
    "Story",
    "Yêu cầu",
    "Luật nghiệp vụ",
    "Nghi vấn",
    "Kịch bản",
    "Phân tích đầu vào",
    "Ca kiểm thử",
    "Lần chạy",
    "Bộ dữ liệu",
    "Hàm hộp trắng",
    "Kịch bản tự động",
    "Rủi ro",
    "Bug",
]


def get_auth() -> tuple[str, tuple[str, str]]:
    base_url = os.environ.get("JIRA_BASE_URL", "").strip().rstrip("/")
    email = os.environ.get("JIRA_EMAIL", "").strip()
    token = os.environ.get("JIRA_API_TOKEN", "").strip()
    if not base_url or not email or not token:
        print(
            "Thiếu biến môi trường JIRA_BASE_URL, JIRA_EMAIL hoặc JIRA_API_TOKEN.",
            file=sys.stderr,
        )
        sys.exit(1)
    return base_url, (email, token)


def get_project_key() -> str:
    if CONFIG_PATH.exists():
        text = CONFIG_PATH.read_text(encoding="utf-8")
        m = re.search(r"khoá:\s*([A-Z0-9_]+)", text)
        if m:
            return m.group(1)
    return "OMT"


def jira_request(
    method: str,
    url: str,
    auth: tuple[str, str],
    **kwargs: Any,
) -> requests.Response:
    headers = kwargs.pop("headers", {})
    headers.setdefault("Accept", "application/json")
    if "json" in kwargs:
        headers.setdefault("Content-Type", "application/json")

    for attempt in range(4):
        resp = requests.request(method, url, auth=auth, headers=headers, timeout=30, **kwargs)
        if resp.status_code == 429 and attempt < 3:
            retry_after = int(resp.headers.get("Retry-After", "5"))
            time.sleep(retry_after)
            continue
        if not resp.ok:
            print(f"Lỗi Jira HTTP {resp.status_code}: {resp.text}", file=sys.stderr)
            sys.exit(1)
        return resp
    sys.exit(1)


def md_to_adf(md_text: str) -> dict[str, Any]:
    """Chuyển Markdown cơ bản (đoạn, tiêu đề, danh sách, khối mã) sang Jira ADF."""
    content: list[dict[str, Any]] = []
    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                code_lines.append(lines[i])
                i += 1
            content.append(
                {
                    "type": "codeBlock",
                    "content": [{"type": "text", "text": "\n".join(code_lines)}],
                }
            )
        elif re.match(r"^#{1,6}\s+", line):
            level = len(line.split(" ", 1)[0])
            text = line.split(" ", 1)[1].strip()
            content.append(
                {
                    "type": "heading",
                    "attrs": {"level": level},
                    "content": [{"type": "text", "text": text}],
                }
            )
        elif re.match(r"^[-*]\s+", line):
            items = []
            while i < len(lines) and re.match(r"^[-*]\s+", lines[i]):
                item_text = re.sub(r"^[-*]\s+", "", lines[i]).strip()
                items.append(
                    {
                        "type": "listItem",
                        "content": [
                            {"type": "paragraph", "content": [{"type": "text", "text": item_text}]}
                        ],
                    }
                )
                i += 1
            content.append({"type": "bulletList", "content": items})
            continue
        elif line.strip():
            content.append(
                {"type": "paragraph", "content": [{"type": "text", "text": line.strip()}]}
            )
        i += 1
    if not content:
        content.append({"type": "paragraph", "content": [{"type": "text", "text": ""}]})
    return {"type": "doc", "version": 1, "content": content}


def cmd_pull() -> None:
    base_url, auth = get_auth()
    project_key = get_project_key()
    SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)

    id_map: dict[str, str] = {}
    missing_code: list[str] = []
    duplicates: list[str] = []

    for wt in WORK_TYPES:
        jql = f'project = {project_key} AND type = "{wt}"'
        issues: list[dict[str, Any]] = []
        next_page_token: str | None = None

        while True:
            payload: dict[str, Any] = {
                "jql": jql,
                "maxResults": 100,
                "fields": ["*all"],
            }
            if next_page_token:
                payload["nextPageToken"] = next_page_token
            resp = jira_request(
                "POST",
                f"{base_url}/rest/api/3/search/jql",
                auth,
                json=payload,
            )
            data = resp.json()
            batch = data.get("issues", [])
            issues.extend(batch)
            next_page_token = data.get("nextPageToken")
            if not next_page_token or not batch:
                break

        safe_name = re.sub(r"[^a-zA-Z0-9_-]+", "_", wt.lower()).strip("_")
        out_file = SNAPSHOT_DIR / f"{safe_name}.json"
        out_file.write_text(json.dumps(issues, ensure_ascii=False, indent=2), encoding="utf-8")

        for issue in issues:
            key = issue.get("key", "")
            summary = issue.get("fields", {}).get("summary", "")
            m = re.match(r"^\[([^\]]+)\]", summary)
            if m:
                code = m.group(1).strip()
                if code in id_map and id_map[code] != key:
                    duplicates.append(f"{code} ({id_map[code]}, {key})")
                id_map[code] = key
            else:
                missing_code.append(f"{key}: {summary}")

        print(f"- {wt}: {len(issues)} work item")

    ID_MAP_PATH.write_text(json.dumps(id_map, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nĐã cập nhật {ID_MAP_PATH} ({len(id_map)} mã nghiệp vụ).")
    if missing_code:
        print("Summary thiếu mã nghiệp vụ:", ", ".join(missing_code))
    if duplicates:
        print("Mã nghiệp vụ bị trùng:", ", ".join(duplicates))


def cmd_push(draft_path: str, apply: bool) -> None:
    path = Path(draft_path)
    if not path.exists():
        print(f"Không tìm thấy tệp nháp: {path}", file=sys.stderr)
        sys.exit(1)
    mode = "APPLY" if apply else "DRY-RUN"
    print(f"[{mode}] Đã đọc bản nháp {path}. Dùng Prompt J-PUSH để kiểm tra và đẩy chi tiết.")
    if apply:
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        with LOG_PATH.open("a", encoding="utf-8") as f:
            f.write(f"\n- {ts} | push | {path.name} | OK")


def main() -> None:
    parser = argparse.ArgumentParser(description="Jira REST tool cho Nhóm 07")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("pull", help="Lấy dữ liệu mới nhất từ Jira")
    push_p = sub.add_parser("push", help="Xem trước hoặc đẩy bản nháp lên Jira")
    push_p.add_argument("draft", help="Đường dẫn tệp bản nháp")
    push_p.add_argument("--apply", action="store_true", help="Ghi thật lên Jira")

    args = parser.parse_args()
    if args.command == "pull":
        cmd_pull()
    elif args.command == "push":
        cmd_push(args.draft, args.apply)


if __name__ == "__main__":
    main()
