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
OUT_CSV = os.path.join(REPO_ROOT, "HoSo_N07", "jira", "aio_tests_cases_v3_verified.csv")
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


def clean_md(val: str) -> str:
    """Loại bỏ ký tự markdown thừa (**, `, - **, ---) để hiển thị sạch trên AIO Tests."""
    if not val:
        return ""
    val = re.sub(r"```[a-zA-Z0-9_-]*\n?", "", val)
    val = val.replace("```", "")
    val = re.sub(r"\*\*([^*]+)\*\*", r"\1", val)
    val = val.replace("**", "")
    val = val.replace("`", "")
    val = re.sub(r"^\s*[-•*]?\s*\*{2,}\s*", "", val)
    val = re.sub(r"\n\s*[-•*]\s*\*{2,}\s*$", "", val)
    val = re.sub(r"\n\s*---+\s*$", "", val)
    val = re.sub(r"\s*\*{2,}\s*$", "", val)
    val = re.sub(r"\n\s*[-•*]\s*$", "", val)
    # Loại bỏ dòng ghi chú lạc ('Lần chạy: ...', 'Lần sau ...') nếu có
    val = re.sub(r"\n\s*Lần\s+(?:chạy|sau)\b.*$", "", val, flags=re.IGNORECASE | re.DOTALL)
    return val.strip()


def normalize_step_and_data(step_txt: str):
    """Tách khối lệnh PowerShell/API dài ra khỏi Step để Step ngắn gọn, trả về (clean_step, extra_data)."""
    st = clean_md(step_txt)
    extra_data = ""

    # Nếu step chứa lệnh PowerShell Invoke-RestMethod / Set-Location / try { ... }
    if re.search(r"Invoke-RestMethod|Set-Location|npm run dev|\$body\s*=|try\s*\{", st):
        urls = re.findall(r"https?://[^\s'\"`}\)]+", st)
        methods = re.findall(r"-Method\s+(\w+)", st, re.IGNORECASE)
        method_str = methods[0].upper() if methods else "HTTP"
        if "Set-Location" in st or "npm run dev" in st:
            m_port = re.search(r"cổng\s+(\d+)", st)
            port_lbl = f" (cổng {m_port.group(1)})" if m_port else ""
            if "backend" in st.lower():
                clean_st = f"Khởi động dịch vụ Backend{port_lbl} theo lệnh trong cột Data."
            elif "webadmin" in st.lower():
                clean_st = f"Khởi động ứng dụng WebAdmin{port_lbl} theo lệnh trong cột Data."
            elif "webclient" in st.lower():
                clean_st = f"Khởi động ứng dụng WebClient{port_lbl} theo lệnh trong cột Data."
            else:
                clean_st = f"Khởi động dịch vụ hệ thống{port_lbl} theo lệnh trong cột Data."
            extra_data = st
        else:
            endpoints = []
            for u in urls:
                ep = re.sub(r"^https?://localhost:\d+", "", u)
                if ep and ep not in endpoints:
                    endpoints.append(ep)
            ep_str = ", ".join(endpoints[:3]) if endpoints else "API hệ thống"
            first_line = st.splitlines()[0].strip()
            if (
                first_line
                and not re.search(r"Invoke-RestMethod|\$|try\s*\{", first_line)
                and len(first_line) <= 120
                and first_line.lower() not in ("chạy:", "chạy lần lượt:", "cửa sổ 4, chạy:")
            ):
                prefix = first_line.rstrip(":")
                clean_st = f"{prefix} ({method_str} {ep_str}; chi tiết lệnh/payload trong cột Data)."
            else:
                clean_st = f"Gửi yêu cầu {method_str} tới {ep_str} theo lệnh/payload trong cột Data."
            extra_data = st
        st = clean_st

    return st, extra_data


CUSTOM_STEP_DATA = {
    "TC-301": [
        "Sản phẩm: [QA] Tồn kho & biến thể (http://localhost:5174).",
        "Biến thể: size L (300.000₫) và size XL (350.000₫).",
        "Dòng 300.000₫: tăng số lượng từ 1 lên 2 (tạm tính 950.000₫).",
        "",
    ],
}


def _extract_inline_step_data(step_txt: str) -> str:
    """Trích dữ liệu cụ thể xuất hiện ngay trong câu mô tả của bước (tài khoản, từ khoá, size, số lượng, URL...)."""
    parts = []
    # Tài khoản email (/ mật khẩu), bỏ qua placeholder mẫu name@company.com
    m_cred = [
        c.rstrip(".,;:")
        for c in re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+(?:\s*/\s*\S+)?", step_txt)
        if not c.lower().startswith("name@company.com")
    ]
    if m_cred:
        parts.append("Tài khoản: " + ", ".join(dict.fromkeys(m_cred)))
    # Biến thể Size
    m_size = re.findall(r"\bSize\s+[A-Z0-9]+\b", step_txt, re.IGNORECASE)
    if m_size:
        parts.append("Biến thể: " + ", ".join(dict.fromkeys(m_size)))
    # Số lượng
    m_qty = re.search(r"(?:số lượng|SL)\s*(?:lên|=|:)?\s*(\d+)", step_txt, re.IGNORECASE)
    if m_qty:
        parts.append(f"Số lượng: {m_qty.group(1)}")
    # Đánh giá sao
    m_star = re.search(r"(\d+)\s*sao", step_txt, re.IGNORECASE)
    if m_star:
        parts.append(f"Số sao: {m_star.group(1)}")
    return "; ".join(parts)


def _score_step_for_data(step_txt: str, data_chunk: str, idx: int, total: int) -> int:
    """Tính điểm phù hợp giữa một đoạn dữ liệu kiểm thử và một bước cụ thể."""
    st_low = step_txt.lower()
    dt_low = data_chunk.lower()
    score = 0

    # Trùng token/từ khoá cụ thể giữa data và step
    tokens = set(re.findall(r"[a-z0-9_@.\-]+", dt_low))
    stopwords = {"và", "của", "cho", "với", "tại", "trên", "trong", "các", "một", "khi", "sau", "từ", "đến", "theo", "không", "http", "localhost"}
    meaningful = [t for t in tokens if len(t) >= 3 and t not in stopwords]
    overlap = sum(1 for t in meaningful if t in st_low)
    score += overlap * 5

    # Gợi ý hành động nhập / điền / áp dụng / tìm / tạo / sửa
    is_input_step = bool(re.search(r"\b(nhập|điền|áp dụng|tìm kiếm|chọn|sửa|cập nhật|tạo|gửi|tải lên|nâng cấp|đổi|đăng nhập)\b", st_low))
    if is_input_step:
        score += 4
    if re.search(r"dữ liệu trên|ô dữ liệu|nhập nhận xét|nhập ô|nhập mã|vào ô", st_low):
        score += 8

    # Nếu data là thông tin form / voucher / từ khoá / đánh giá mà bước chỉ là "Mở trang..." thì giảm điểm
    is_pure_nav = bool(re.match(r"^(?:mở|vào|truy cập|quay về|nhấn f5|tải lại|đăng xuất)\b", st_low)) and not is_input_step
    if is_pure_nav:
        score -= 6

    # Nếu data chứa biểu mẫu đăng ký (họ và tên / xác nhận mật khẩu) và bước là nhập ô biểu mẫu
    if ("họ và tên" in dt_low or "xác nhận" in dt_low) and ("họ và tên" in st_low or "nhập ô" in st_low):
        score += 18
    # Nếu data chứa email/mật khẩu (không phải form đăng ký) và bước là đăng nhập
    elif "@" in dt_low and "đăng nhập" in st_low:
        score += 10
    # Nếu data chứa từ khoá tìm kiếm và bước là tìm
    if ("từ khoá" in dt_low or "từ khóa" in dt_low) and ("tìm" in st_low or "search" in st_low):
        score += 12
    # Nếu data chứa voucher/mã và bước nhập/áp mã
    if ("mã " in dt_low or "voucher" in dt_low) and ("mã" in st_low or "voucher" in st_low or "áp" in st_low):
        score += 10
    # Nếu data chứa rating/comment và bước đánh giá
    if ("rating" in dt_low or "comment" in dt_low or "sao" in dt_low) and ("sao" in st_low or "nhận xét" in st_low or "đánh giá" in st_low):
        score += 10
    # Nếu data chứa gói VIP và bước nâng cấp
    if ("gói" in dt_low or "vip" in dt_low) and ("nâng cấp" in st_low or "vip" in st_low):
        score += 8

    # Bước bấm nút đơn thuần ("Bấm Tạo tài khoản", "Bấm thùng rác") ít nhận dữ liệu nhập trừ khi trùng token
    if re.match(r"^(?:bấm|nhấn)\s+[\"']?(?:tạo|lưu|gửi|xoá|xóa|thùng rác|nâng cấp|thanh toán)", st_low) and not re.search(r"nhập|điền|chọn", st_low):
        if overlap == 0:
            score -= 4

    return score


def distribute_data_to_steps(ext_id: str, steps: list, case_data: str, extra_datas: list) -> list:
    """Phân bổ dữ liệu kiểm thử (Data) về đúng bước sử dụng thay vì dồn hết vào Bước 1."""
    n = len(steps)
    if n == 0:
        return []
    if ext_id in CUSTOM_STEP_DATA and len(CUSTOM_STEP_DATA[ext_id]) == n:
        return CUSTOM_STEP_DATA[ext_id]

    cleaned_case_data = clean_md(case_data)
    if n == 1:
        parts = [p for p in (cleaned_case_data, extra_datas[0]) if p]
        return ["\n".join(parts)]

    per_step = [[] for _ in range(n)]
    for i, ex in enumerate(extra_datas):
        if ex:
            per_step[i].append(ex)

    # Phân bổ case_data vào đúng bước phù hợp nhất
    if cleaned_case_data:
        # Nếu case_data có nhiều dòng độc lập (hoặc các vế ngăn bởi '; ' khi không phải 1 form duy nhất)
        lines = [ln.strip() for ln in cleaned_case_data.splitlines() if ln.strip()]
        chunks = lines if len(lines) > 1 else [cleaned_case_data]

        for chunk in chunks:
            scores = [_score_step_for_data(steps[i], chunk, i, n) for i in range(n)]
            best_score = max(scores)
            # Gán cho bước phù hợp nhất (nếu nhiều bước cùng dùng, VD chọn Size L và chọn Size XL, chỉ gán cho các bước đạt điểm cao)
            best_idx = scores.index(best_score)
            per_step[best_idx].append(chunk)

    # Bổ sung dữ liệu inline cho các bước chưa có data nhưng trong câu Step có ghi rõ tài khoản / size / số lượng / số sao
    for i in range(n):
        if not per_step[i]:
            inline = _extract_inline_step_data(steps[i])
            if inline:
                per_step[i].append(inline)

    return ["\n".join(dict.fromkeys(items)) for items in per_step]


def infer_intermediate_expected(step_txt: str) -> str:
    """Sinh kết quả mong đợi cụ thể theo ngữ cảnh cho bước trung gian thay vì câu giữ chỗ chung chung."""
    low = step_txt.lower()
    m_url = re.search(r"(https?://[^\s,.;]+|/[a-z0-9_\-/:]+)", step_txt, re.IGNORECASE)
    target = m_url.group(1) if m_url else ""

    if "khởi động" in low:
        return "Dịch vụ khởi động thành công, lắng nghe đúng cổng và không phát sinh lỗi."
    if "đăng nhập" in low or "login" in low:
        return "Đăng nhập thành công, phiên làm việc được thiết lập đúng tài khoản kiểm thử."
    if "đăng xuất" in low or "logout" in low:
        return "Phiên đăng nhập hiện tại bị xoá và chuyển về màn hình đăng nhập."
    if low.startswith("mở ") or "truy cập" in low or "vào trang" in low or "vào /" in low:
        if target:
            return f"Trang {target} tải thành công và hiển thị đầy đủ giao diện sẵn sàng thao tác."
        return "Trang đích tải thành công và hiển thị đầy đủ giao diện sẵn sàng thao tác."
    if "tìm " in low or "lọc " in low or "tìm kiếm" in low:
        return "Hệ thống hiển thị danh sách kết quả khớp với từ khoá/điều kiện lọc."
    if "nhập " in low or "điền " in low or "sửa " in low or "cập nhật" in low:
        return "Các trường dữ liệu tiếp nhận đúng giá trị vừa nhập trên biểu mẫu."
    if "chọn " in low or "tăng " in low or "giảm " in low or "thêm vào giỏ" in low:
        return "Lựa chọn/thay đổi được cập nhật chính xác trên giao diện."
    if "bấm " in low or "nhấn " in low or "click" in low or "chuyển sang tab" in low:
        return "Hệ thống ghi nhận thao tác và chuyển trạng thái/hiển thị thành phần tương ứng."
    if "gửi yêu cầu" in low or "gọi " in low or "api" in low:
        return "Máy chủ tiếp nhận yêu cầu và trả về phản hồi HTTP theo đúng kịch bản."
    if "tải lại" in low or "reload" in low or "f5" in low:
        return "Trang tải lại hoàn tất và khôi phục đúng trạng thái dữ liệu hiện hành."
    if "quan sát" in low or "kiểm tra" in low or "xem " in low:
        return "Thông tin/trạng thái hiển thị rõ ràng, đủ dữ liệu để đối chiếu ở bước kết luận."
    return "Hệ thống phản hồi ổn định và sẵn sàng cho bước thao tác kế tiếp."


def parse_sections(text):
    """Extract structured sections from Vietnamese TC description (hỗ trợ cả dạng có ':', '.', hoặc xuống dòng ở C5/TC-000)."""
    sec = {"ac": "", "pre": "", "data": "", "steps": "", "expected": "", "post": ""}
    patterns = [
        ("ac", r"(?:^|\n)\s*(?:[-•*]\s*)?(?:\*\*)?(?:AC phủ|AC liên quan)(?:\*\*)?\s*(?:[:：.]|\n)"),
        ("pre", r"(?:^|\n)\s*(?:[-•*]\s*)?(?:\*\*)?Tiền điều kiện(?:\*\*)?\s*(?:[:：.]|\n)"),
        ("data", r"(?:^|\n)\s*(?:[-•*]\s*)?(?:\*\*)?Dữ liệu(?:\s*kiểm thử)?(?:\*\*)?\s*(?:[:：.]|\n)"),
        ("steps", r"(?:^|\n)\s*(?:[-•*]\s*)?(?:\*\*)?(?:Các bước|Bước(?:\s*thực hiện)?)(?:\*\*)?\s*(?:[:：.]|\n)"),
        ("expected", r"(?:^|\n)\s*(?:[-•*]\s*)?(?:\*\*)?Kết quả mong đợi(?:\*\*)?\s*(?:[:：.]|\n)"),
        ("post", r"(?:^|\n)\s*(?:[-•*]\s*)?(?:\*\*)?(?:Hậu điều kiện(?:\s*cần dọn)?|Nếu không đạt)(?:\*\*)?\s*(?:[:：.]|\n)"),
    ]
    combined = "|".join(f"(?P<{k}>{p})" for k, p in patterns)
    matches = list(re.finditer(combined, text, re.IGNORECASE))
    if not matches:
        return sec
    for idx, m in enumerate(matches):
        key = m.lastgroup
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        val = clean_md(text[start:end])
        if key == "post" and sec["post"]:
            sec["post"] = (sec["post"] + "\n" + val).strip()
        elif not sec[key]:
            sec[key] = val
    return sec


def split_steps(steps_text):
    """Tách các bước đánh số theo dòng (1. ...\\n2. ...) và cả dạng nằm cùng 1 dòng ở C6/C7 (1. ... 2. ... 3. ...)."""
    if not steps_text:
        return []
    lines = [clean_md(ln) for ln in steps_text.splitlines()]
    lines = [ln for ln in lines if ln and ln not in ("**", "-", "*")]

    # Gộp trước các bước đánh số theo dòng
    raw_steps = []
    cur = []
    for ln in lines:
        if re.match(r"^\d+[\.\)]\s+", ln):
            if cur:
                raw_steps.append("\n".join(cur))
            cur = [re.sub(r"^\d+[\.\)]\s+", "", ln)]
        else:
            if cur:
                cur.append(ln)
            else:
                cur = [ln]
    if cur:
        raw_steps.append("\n".join(cur))

    # Nếu chỉ có 1 đoạn nhưng bên trong có dạng inline " ... 2. ... 3. ..." (C6, C7) thì tách tiếp
    final_steps = []
    for st in raw_steps:
        if "\n" not in st and re.search(r"(?<=[.!?\"”])\s+2\.\s+", st):
            parts = re.split(r"(?<=[.!?\"”])\s+(?=\d+\.\s+)", st)
            for p in parts:
                p_clean = re.sub(r"^\d+\.\s+", "", p).strip()
                if p_clean:
                    final_steps.append(p_clean)
        else:
            final_steps.append(st.strip())

    return [s for s in final_steps if s]


# Tách thủ công chuẩn tuyệt đối cho các ca đặc thù có kết quả gộp không đánh nhãn "Bước k"
CUSTOM_STEP_EXPECTED = {
    "TC-301": [
        "Trang chi tiết sản phẩm hiển thị đầy đủ các biến thể size L (300.000₫) và size XL (350.000₫).",
        'Hiện toast "Đã thêm sản phẩm vào giỏ hàng!" sau mỗi lần thêm; badge giỏ hàng trên Navbar tăng lên 2.',
        "Hai biến thể tách thành 2 dòng riêng trên /cart; khi tăng SL dòng 300.000₫ lên 2, Tạm tính cập nhật thành 950.000₫ (badge giỏ = 3).",
        'Cả hai dòng sản phẩm bị xoá khỏi giỏ; màn hình hiển thị "Giỏ hàng của bạn trống" và nút Tiếp tục mua sắm (YC-301).',
    ],
}


def map_expected_to_steps(ext_id: str, steps: list, expected_text: str) -> list:
    """Phân bổ Expected Result về đúng từng bước nếu có nhãn 'Bước k:' / 'Sau bước k:' / '(k)'."""
    n = len(steps)
    if n == 0:
        return []
    if ext_id in CUSTOM_STEP_EXPECTED and len(CUSTOM_STEP_EXPECTED[ext_id]) == n:
        return CUSTOM_STEP_EXPECTED[ext_id]

    exp = clean_md(expected_text) or "Hệ thống phản hồi đúng yêu cầu đặc tả (xem Description)."
    if n == 1:
        return [exp]

    per_step = [[] for _ in range(n)]
    unassigned = []
    matched_any = False

    # Trường hợp 1: Các dòng bắt đầu bằng "- Bước k:" / "- Sau bước k:" / "Bước k ..."
    exp_lines = [ln.strip() for ln in exp.splitlines() if ln.strip()]
    for ln in exp_lines:
        m = re.match(
            r"^(?:[-•*]\s*)?(?:Sau\s+)?Bước\s+(\d+)(?:\s*(?:và|,|&)\s*(?:bước\s*)?(\d+))?(?:\s*[:：,\-]\s*|\s+)(.+)$",
            ln,
            re.IGNORECASE,
        )
        if m:
            matched_any = True
            i1 = int(m.group(1)) - 1
            i2 = int(m.group(2)) - 1 if m.group(2) else None
            content = m.group(3).strip()
            if 0 <= i1 < n:
                per_step[i1].append(content)
            if i2 is not None and 0 <= i2 < n:
                per_step[i2].append(content)
            elif i1 >= n:
                unassigned.append(ln)
        else:
            unassigned.append(ln)

    # Trường hợp 2: Dạng "(1) ...; (2) ...; (3) ..."
    if not matched_any and re.search(r"\(1\)\s+", exp) and re.search(r"\(2\)\s+", exp):
        parts = re.split(r";\s*(?=\(\d+\)\s+)", exp)
        for p in parts:
            m2 = re.match(r"^\((\d+)\)\s*(.+)$", p.strip())
            if m2:
                idx = int(m2.group(1)) - 1
                if 0 <= idx < n:
                    per_step[idx].append(m2.group(2).strip())
                    matched_any = True
        if matched_any:
            unassigned = []

    if matched_any:
        if unassigned:
            per_step[-1].extend(unassigned)
        return [
            "\n".join(items) if items else infer_intermediate_expected(steps[i])
            for i, items in enumerate(per_step)
        ]

    # Mặc định nếu kết quả mô tả tổng thể cho bước cuối: các bước trung gian sinh kỳ vọng theo ngữ cảnh hành động
    return [
        exp if i == n - 1 else infer_intermediate_expected(steps[i])
        for i in range(n)
    ]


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

            norm_steps = []
            extra_datas = []
            for raw_st in steps:
                st_clean, ex_data = normalize_step_and_data(raw_st)
                norm_steps.append(st_clean)
                extra_datas.append(ex_data)

            step_datas = distribute_data_to_steps(ext_id, norm_steps, sec["data"], extra_datas)
            step_expecteds = map_expected_to_steps(ext_id, norm_steps, sec["expected"])

            exported_cases += 1
            for s_idx, step_txt in enumerate(norm_steps):
                is_first = (s_idx == 0)
                step_expected = step_expecteds[s_idx]
                row = [
                    ext_id if is_first else "",
                    summary if is_first else "",
                    desc_short if is_first else "",
                    clean_md(sec["pre"]) if is_first else "",
                    folder if is_first else "",
                    priority if is_first else "",
                    "Published" if is_first else "",
                    tc_type if is_first else "",
                    auto_status if is_first else "",
                    tags_str if is_first else "",
                    reqs_str if is_first else "",
                    step_txt,
                    step_datas[s_idx],
                    step_expected,
                ]
                writer.writerow(row)
                row_count += 1

    print(f"EXPORTED {exported_cases} test cases ({row_count} CSV rows) -> {args.out}")


if __name__ == "__main__":
    main()
