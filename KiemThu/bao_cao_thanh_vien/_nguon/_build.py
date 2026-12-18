# -*- coding: utf-8 -*-
"""Sinh báo cáo HTML cho từng thành viên + Leader.
Chạy:  python KiemThu/bao_cao_thanh_vien/_nguon/_build.py   (từ thư mục gốc repo)
Nguồn: 04_MasterTestSuite.xlsx, LENH_GHI_KET_QUA_AIO.md, jira_snapshot.json (REST Jira, chỉ đọc),
       số liệu AIO đọc từ gadget Execution Distribution (ghi tay ở AIO_SNAPSHOT bên dưới).
"""
import json, re, os, html, datetime
from collections import Counter, defaultdict
import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.dirname(HERE)
KT = os.path.dirname(OUTDIR)                      # KiemThu
BTL = os.path.join(KT, "BTL_KiemThu_OmniMart")
REL = "../BTL_KiemThu_OmniMart/"                   # đường dẫn tương đối từ file HTML

GEN_TIME = "18/12/2026"
JIRA_TIME = "18/12/2026 11:38 (GMT+7)"
AIO_TIME = "18/12/2026 khoảng 11:40 (GMT+7)"
LOCAL_TIME = "17/12/2026 (junit_full_strict.xml + junit_fixed_rerun.xml)"
SITE = "https://nhom6dacntt.atlassian.net"
REPO = "https://github.com/dang123456djads/OmniMart-Th-i-Trang-Th-Thao-Cao-C-p"
AIO_CYCLE_URL = SITE + "/jira/apps/c26d62cc-e411-43f4-b971-d9426e75eb4c/96c07964-d01a-4cc4-99c6-96ded8340f06/?ac.project.id=10036&ac.page=cycle-details&ac.params=%7B%22cycleId%22%3A%2212%22%7D&ac.tab=cycle-execution"
DASH_URL = SITE + "/jira/dashboards/10002"

# Số liệu đọc trực tiếp trên gadget "AIO Tests - Execution Distribution", cycle OMNI-CY-3
AIO_SNAPSHOT = {
    "nguyen": dict(passed=53, failed=15, notrun=0, effort="6h 48m"),
    "quan":   dict(passed=59, failed=21, notrun=0, effort="8h"),
    "dang":   dict(passed=12, failed=10, notrun=0, effort="2h 12m"),
    "phan":   dict(passed=62, failed=26, notrun=0, effort="8h 48m"),
    "truong": dict(passed=19, failed=3,  notrun=0, effort="2h 12m"),
}

# ------------------------------------------------------------------ dữ liệu nguồn
def load_tcs():
    wb = openpyxl.load_workbook(os.path.join(BTL, "04_MasterTestSuite.xlsx"), data_only=True)
    out = []
    for ws in wb.worksheets:
        if not ws.title.startswith("TC_"):
            continue
        hdr = None
        for r in ws.iter_rows(values_only=True):
            if hdr is None:
                if any(isinstance(c, str) and c.strip() in ("Testcase ID", "TC ID") for c in r):
                    hdr = [(c or "").strip() if isinstance(c, str) else c for c in r]
                continue
            d = {h: ("" if r[j] is None else str(r[j]).strip()) for j, h in enumerate(hdr) if h}
            tid = d.get("Testcase ID") or d.get("TC ID")
            if not tid:
                continue
            d["id"] = tid
            d["sheet"] = ws.title
            if ws.title == "TC_RBAC":
                d["Test Summary"] = f"{d.get('Role','')} gọi {d.get('Method','')} {d.get('Endpoint','')} → mong đợi {d.get('Expected Status','')}"
                d["Expected Result"] = f"HTTP {d.get('Expected Status','')} – {d.get('Expected Rule / Reference','')}"
                d["Step"] = f"1. Lấy token vai trò {d.get('Role','')} ({d.get('Token Var','')})\n2. Gửi {d.get('Method','')} {d.get('Endpoint','')} body {d.get('Request Body','')}\n3. So sánh mã HTTP trả về"
                d["Test Data"] = d.get("Request Body", "")
                d["Pre-condition"] = "Backend :3000 chạy; đã nạp seed_qa.sql; token lấy bằng tài khoản QA"
                d["Technique"] = "Bảng quyết định (ma trận vai trò × endpoint)"
                d["Priority"] = "High"
            out.append(d)
    trace = [[("" if c is None else str(c)) for c in r] for r in wb["Traceability"].iter_rows(values_only=True)]
    auto = {}
    for r in wb["Auto_Traceability"].iter_rows(min_row=4, values_only=True):
        if r[0] and str(r[0]).startswith(("TC_", "WB_", "SMK_")):
            auto[str(r[0])] = dict(kind=str(r[3] or ""), node=str(r[4] or ""), rerun=str(r[6] or ""))
    return out, trace[1:], auto

TCS, TRACE, AUTO = load_tcs()
TC = {t["id"]: t for t in TCS}
JIRA = json.load(open(os.path.join(HERE, "jira_snapshot.json"), encoding="utf-8"))
ISSUE = {i["key"]: i for i in JIRA}
BUGS = [i for i in JIRA if i["type"] == "Bug"]

aio_txt = open(os.path.join(BTL, "07_Jira", "LENH_GHI_KET_QUA_AIO.md"), encoding="utf-8").read()
AIO_MAP = dict(re.findall(r"^((?:TC_|WB_|SMK_)[A-Z0-9_]+) → (OMNI-\d+)", aio_txt, re.M))
# Ánh xạ mã lỗi nội bộ (Axx) → Jira cho các dòng Excel còn ghi "Cần log Jira"
A_TO_OMNI = {"A12": "OMNI-50", "A13": "OMNI-51", "A14": "OMNI-49", "A15": "OMNI-52", "A26": "OMNI-55",
             "A29": "OMNI-53", "A18": "OMNI-58"}

def bug_of(tid):
    """Mã bug Jira cho 1 TC Fail. Trả (key, nguồn)."""
    if tid in AIO_MAP:
        return AIO_MAP[tid], "AIO"
    eb = TC.get(tid, {}).get("Bug ID", "")
    m = re.search(r"OMNI-\d+", eb)
    if m:
        return m.group(0), "Excel"
    m = re.search(r"\((A\d+)\)", eb)
    if m and m.group(1) in A_TO_OMNI:
        return A_TO_OMNI[m.group(1)], "Excel(Axx)→Jira"
    return None, ""

# ------------------------------------------------------------------ thành viên
PREFIX = {
    "nguyen": ["TC_AUTH", "TC_PROD", "TC_CART", "TC_CHAT", "TC_UI"],
    "quan": ["TC_CHK", "TC_VOU", "TC_ORD", "TC_SHP"],
    "dang": ["TC_ADM"],
    "truong": ["TC_SMOKE", "TC_WHITEBOX"],
    "phan": ["TC_SEC", "TC_RBAC", "TC_DB", "TC_NFR"],
}
JNAME = {"dang": "Hải Đăng Đặng", "nguyen": "Chí Nguyên", "quan": "Hà Doãn Quân",
         "truong": "Trường Lê Quang", "phan": "Phan Anh Nguyễn"}
BY_JNAME = {v: k for k, v in JNAME.items()}
# Người retest theo PHAN_CONG_JIRA.md mục 2 + người log bug mới (mục 3)
RETESTER = {}
for k in [10, 11, 12, 15, 16, 17, 58, 59]: RETESTER[f"OMNI-{k}"] = "phan"
for k in [18, 29, 26, 27, 28, 33, 34, 55, 56, 57]: RETESTER[f"OMNI-{k}"] = "nguyen"
for k in [13, 14, 23, 24, 19, 20, 21, 22, 30, 31, 32, 49, 50, 51, 52, 53, 54]: RETESTER[f"OMNI-{k}"] = "quan"

def member_tcs(mid):
    return [t for t in TCS if t["sheet"] in PREFIX[mid]]

def tc_bugs(tcs):
    s = set()
    for t in tcs:
        if t["Round 1"] == "Fail":
            b, _ = bug_of(t["id"])
            if b: s.add(b)
    return s

MOD_NAME = {"TC_AUTH": "Xác thực & tài khoản", "TC_PROD": "Sản phẩm & danh mục", "TC_CART": "Giỏ hàng",
            "TC_CHAT": "Chat CSKH", "TC_UI": "Giao diện & UX", "TC_CHK": "Checkout & VIP", "TC_VOU": "Voucher",
            "TC_ORD": "Đơn hàng & đánh giá", "TC_SHP": "Cổng Shipper", "TC_ADM": "Quản trị (WebAdmin)",
            "TC_SMOKE": "Smoke", "TC_WHITEBOX": "Hộp trắng (Jest)", "TC_SEC": "Bảo mật", "TC_RBAC": "Ma trận RBAC",
            "TC_DB": "Nhất quán UI–CSDL", "TC_NFR": "Phi chức năng"}

M = {}
M["dang"] = dict(
    file="1_Dang_Leader_Admin.html", short="Đăng", name="Đặng Hải Đăng", jira="Hải Đăng Đặng",
    role="Test Lead · Jira Admin · Product Owner; chạy 22 TC Quản trị (TC_ADM) trên AIO",
    scope=["Cấu hình Jira: workflow 15 trạng thái/18 transition, board, Releases, Epic, Sprint, 7 bộ lọc F1–F7, dashboard",
           "Duyệt bug NEW → ASSIGNED, đặt Priority; chuyển FIXED → PENDING RETEST; đóng VERIFIED → CLOSED; chốt các nhánh rẽ (DEFERRED, REJECTED, WON'T FIX, NOT A BUG)",
           "Viết Test Plan (OMNI-37), chạy 22 TC_ADM trong cycle OMNI-CY-3, dashboard/slide (OMNI-48)",
           "Owner nghiệp vụ SEC · DB · NFR · RBAC trong cột Tester của Excel (người review script của Phan)"],
    goal="Bảo đảm quy trình kiểm thử chạy đúng: bug có người duyệt/đóng, dữ liệu Jira–AIO–Excel khớp nhau, và phân hệ Quản trị (WebAdmin) được kiểm thử đủ 22 ca.",
    done=["22/22 TC_ADM có kết quả Passed/Failed trên AIO, ca Failed gắn đúng mã OMNI",
          "Mọi bug ở trạng thái chờ PO (NEW, FIXED, VERIFIED) đều đã được xử lý",
          "Dashboard 10002 hiển thị đủ số liệu của 5 thành viên",
          "Có Test Plan, workflow, bộ lọc và Release đúng như mô tả trong PHAN_CONG_JIRA.md"],
    context="Phân hệ Quản trị là nơi Admin khóa/mở tài khoản, quản lý sản phẩm, danh mục, voucher, đơn hàng và xem doanh thu. Lỗi ở đây ảnh hưởng trực tiếp tới dữ liệu của mọi khách hàng (ví dụ xóa sản phẩm làm mất dòng hàng của đơn cũ – OMNI-49). Vai trò PO/Lead cần thiết vì luật tách quyền của workflow: người sửa không được tự retest, và chỉ PO được đóng bug hoặc chốt nhánh không sửa.",
    business="admin",
    run=[("Chạy 22 TC_ADM tự động (Selenium + pytest API)",
          "cd KiemThu\\BTL_KiemThu_OmniMart\\autotest\npytest tests/admin/test_admin_flows.py --browser=chrome --headless --html=reports/dang_adm.html --self-contained-html",
          "Mở WebAdmin :5173 bằng tài khoản admin QA (dang@gmail.com – mật khẩu xem 03_MoiTruong.md, không ghi ở đây), thao tác qua Page Object trong pages/admin; các ca API gọi thẳng backend :3000 bằng token admin."),
         ("Ghi kết quả lên AIO", "AIO Tests → Cycles → OMNI-CY-3 → Execution → lọc TC_ADM",
          "Đặt Passed/Failed theo report; ca Failed bấm biểu tượng con bọ → gắn mã OMNI. Đã làm Add run (Run 2) để lấy Estimated effort 6 phút/ca → 2h 12m.")],
    progress=dict(done=["Cấu hình workflow, board, Release build-1.0/1.1/1.2, Sprint 1, 9 Epic, 14 Task",
                        "Duyệt 36 bug, đặt Priority; đóng OMNI-28 và OMNI-55; chốt REJECTED (OMNI-54), WON'T FIX (OMNI-56), NOT A BUG (OMNI-57), DEFERRED (OMNI-10, OMNI-51)",
                        "Ghi 22/22 TC_ADM trên AIO (12 Passed, 10 Failed) + Add run",
                        "Test Plan (OMNI-37 Done); dashboard 10002; slide Canva"],
                  doing=["OMNI-41 Chạy 17 TC chấp nhận (In Progress) – chưa thấy dữ liệu kết quả trong Excel",
                         "OMNI-48 Dashboard/TSR/slide (In Progress)"],
                  blocked=["Đóng OMNI-22 và OMNI-52: chờ Quân retest, mà bản sửa chưa có trên GitHub"],
                  todo=["Gộp nhánh fix/OMNI-28, fix/OMNI-55 vào main (hoặc ghi rõ build-1.1 = các nhánh này)",
                        "Cập nhật cột Bug ID trong Excel (còn 'Cần log Jira' dù bug đã có mã)",
                        "Chụp lại ảnh dashboard (đã đủ 280/280) đưa vào slide trang 18"]),
)
M["nguyen"] = dict(
    file="2_Nguyen_Tester_KhachHang.html", short="Nguyên", name="Chí Nguyên", jira="Chí Nguyên",
    role="Tester – phía Khách hàng (WebClient)",
    scope=["Thiết kế và review 68 TC: AUTH 18, PROD 14, CART 10, CHAT 8, UI 18",
           "Ghi kết quả 68 ca trên AIO cycle OMNI-CY-3",
           "Log bug mới phía khách hàng (OMNI-55, 56, 57) và retest bug của module mình (OMNI-28, OMNI-55)",
           "Scribe buổi review đặc tả (Q1–Q13, OMNI-35)"],
    goal="Xác nhận các luồng khách hàng trên WebClient (đăng nhập, xem/lọc sản phẩm, giỏ hàng, chat CSKH, giao diện responsive) chạy đúng đặc tả và mọi lỗi tìm thấy đều có bug Jira.",
    done=["68/68 TC có kết quả trên AIO, 15 ca Failed gắn mã OMNI",
          "Bug của module ở PENDING RETEST được retest, kết quả ghi bằng transition + comment",
          "Bug mới tự log có đủ trường (Severity, bước tái hiện, TC liên quan)"],
    context="Đây là phần khách hàng chạm vào đầu tiên. Lỗi đăng nhập (OMNI-29: email phân biệt hoa/thường, OMNI-18: tài khoản bị khóa vẫn gọi được API), giỏ hàng lộ sang tài khoản khác (OMNI-27) hay hiển thị phí ship sai (OMNI-28) làm khách mất niềm tin hoặc lộ dữ liệu.",
    business="client",
    run=[("Chạy các TC tự động phía khách hàng",
          "cd KiemThu\\BTL_KiemThu_OmniMart\\autotest\npytest tests/client/test_auth.py tests/client/test_catalog_cart.py tests/client/test_chat.py tests/client/test_ui_ux.py --browser=chrome --headless --html=reports/nguyen.html --self-contained-html",
          "Selenium mở WebClient :5174, đăng nhập bằng tài khoản QA (customer@, vip@, locked@…), assert theo Expected Result. Ca lỗi đã biết gắn xfail(strict=True): XFAIL = lỗi còn, XPASS = lỗi đã hết."),
         ("Ca thủ công (7 TC_UI)", "TC_UI_003, 006, 012, 014, 015, 016, 018",
          "Mở trang tương ứng trên Chrome, so với checklist trong Excel, chụp màn hình làm bằng chứng. Script chỉ kiểm phần đo được, kết luận cuối do tester."),
         ("Retest một bug", "pytest tests/client/test_catalog_cart.py -k TC_CART_010 --browser=chrome",
          "Checkout nhánh fix (ví dụ fix/OMNI-28), chạy lại TC liên quan, ghi comment: build, TC, kết quả, ảnh → RETEST → VERIFIED hoặc REOPENED.")],
    progress=dict(done=["Ghi 68/68 ca trên AIO (53 Passed, 15 Failed) + Add run (6h 48m)",
                        "Log OMNI-55, OMNI-56, OMNI-57",
                        "Retest và VERIFIED OMNI-28, OMNI-55 (cả hai đã CLOSED)",
                        "Bổ sung thông tin cho OMNI-57 (NEED MORE INFO → OPEN)",
                        "OMNI-35, OMNI-39 Done"],
                  doing=[], blocked=["Retest 7 bug OPEN còn lại (OMNI-18, 26, 27, 29, 33, 34 và OMNI-14 liên quan TC_CART_008): chờ Trường sửa"],
                  todo=["Phiên kiểm thử thăm dò Giỏ/Chat (PHAN_CONG mục 13) – chưa có charter",
                        "Daily report (thư mục 08_DailyReports mới có mẫu)"]),
)
M["quan"] = dict(
    file="3_Quan_Tester_NghiepVu.html", short="Quân", name="Hà Doãn Quân", jira="Hà Doãn Quân",
    role="Tester – Nghiệp vụ (Checkout, VIP, Voucher, Đơn hàng, Shipper)",
    scope=["Thiết kế và review 80 TC: CHK 24, VOU 26, ORD 18, SHP 12",
           "Ghi kết quả 80 ca trên AIO cycle OMNI-CY-3",
           "Log 6 bug mới (OMNI-49 → OMNI-54) và retest bug nghiệp vụ (OMNI-13, 14, 19–24, 30–32, 49–54)",
           "Review chéo đặc tả nghiệp vụ (OMNI-36); bằng chứng API trong 07_Jira/bang_chung_Quan"],
    goal="Xác nhận tiền được tính đúng (phí ship, giá VIP, voucher), đơn hàng đi đúng vòng đời pending → shipped → completed/cancelled và shipper chỉ xử lý được đơn hợp lệ.",
    done=["80/80 TC có kết quả trên AIO, 21 ca Failed gắn mã OMNI",
          "Bug nghiệp vụ ở PENDING RETEST được retest có bằng chứng",
          "Bug mới có đủ trường và bằng chứng response JSON"],
    context="Đây là phần dính tới tiền và tồn kho. Lỗi ở đây gây thiệt hại trực tiếp: đặt hàng không trừ tồn kho (OMNI-14), checkout nhận quantity âm (OMNI-13), voucher hết hạn sai múi giờ (OMNI-24), shipper claim được đơn đã hủy (OMNI-20).",
    business="order",
    run=[("Chạy các TC tự động nghiệp vụ",
          "cd KiemThu\\BTL_KiemThu_OmniMart\\autotest\npytest tests/client/test_checkout_orders.py tests/client/test_vouchers.py tests/admin/test_shipper_flows.py --browser=chrome --headless --html=reports/quan.html --self-contained-html",
          "Checkout/VIP/voucher chạy qua Selenium trên WebClient :5174 (dùng sản phẩm [QA] Biên ship 499.999/500.000/500.001); đơn hàng/shipper gọi API :3000 bằng token customer, admin, shipper, shipper2."),
         ("Reset dữ liệu trước mỗi vòng", "Supabase SQL Editor → chạy testdata/seed_qa.sql",
          "Voucher TODAY/EXPIRED tính theo ngày chạy; không reset sẽ fail giả (bài học của OMNI-54 bị REJECTED)."),
         ("Bằng chứng API", "07_Jira/bang_chung_Quan/XN_OMNI-xx.json",
          "Mỗi file ghi thời điểm chạy, build, request và response – đính kèm khi comment xác nhận tái hiện.")],
    progress=dict(done=["Ghi 80/80 ca trên AIO (59 Passed, 21 Failed) + Add run (8h)",
                        "Log OMNI-49, 50, 51, 52, 53, 54",
                        "18 file bằng chứng API (XN_OMNI-13 … 32, A12–A15, A29)",
                        "OMNI-36 Done; nhận retest OMNI-52 (PENDING RETEST → RETEST lúc 18/12 09:26)"],
                  doing=["OMNI-52 đang ở RETEST – chưa có kết quả VERIFIED/REOPENED",
                         "OMNI-40, 42, 43 In Progress"],
                  blocked=["Retest OMNI-22: Jira ở PENDING RETEST nhưng shipper.js trên main vẫn trả 442 → retest sẽ không đạt cho tới khi Phan đẩy bản sửa"],
                  todo=["Kết luận OMNI-52 (code trên main chưa có count: 'exact' → cần xác minh bản sửa ở đâu)",
                        "Phiên thăm dò Checkout/Voucher; daily report"]),
)
M["truong"] = dict(
    file="4_Truong_Dev_Automation.html", short="Trường", name="Lê Quang Trường", jira="Trường Lê Quang",
    role="Developer / Automation – phía Khách hàng; chạy Smoke + Hộp trắng trên AIO",
    scope=["Chạy và ghi 22 TC trên AIO: Smoke 8 (SMK_01–08), Hộp trắng 14 (WB_01–14)",
           "Viết script Selenium POM cho phía khách hàng (84 TC có tên Trường ở cột Tester Excel)",
           "Sửa bug phía khách hàng được giao (17 bug) trên nhánh fix/OMNI-<số>",
           "Dựng môi trường QA, seed_qa.sql, smoke (OMNI-38)"],
    goal="Có khung tự động ổn định để chạy lại nhanh mỗi build, và sửa được các bug phía khách hàng để Tester retest.",
    done=["Smoke 8/8 Pass trên build đang test (điều kiện vào vòng kiểm thử)",
          "14 ca hộp trắng chạy được bằng Jest, có báo cáo coverage",
          "Mỗi bug được giao: ASSIGNED → OPEN → FIXED có commit mã OMNI, hoặc có lý do chuyển nhánh"],
    context="Smoke là cửa vào của mọi vòng test: smoke fail thì không chạy tiếp. Hộp trắng kiểm từng nhánh của POST /vouchers/apply – nơi tính tiền giảm giá. Vai Dev cần thiết vì 17/36 bug được giao cho Trường, gồm 6 bug Critical.",
    business="auto",
    run=[("Smoke đầu mỗi build", "cd KiemThu\\BTL_KiemThu_OmniMart\\autotest\npytest -m smoke --browser=chrome --headless --html=reports/smoke_report.html --self-contained-html",
          "8 ca: trang chủ, đăng nhập, thêm giỏ, checkout COD, admin, CSKH, shipper, thủ kho. Cần cả 3 server (:3000, :5173, :5174)."),
         ("Hộp trắng (Jest + Supertest)", "cd OmniMart_BTL-main\\MobileApp\\backend\nnpx jest tests/vouchers.apply.test.js --coverage",
          "Mock Supabase, chạy 14 ca WB theo đường cơ sở và MC/DC. Kết quả lưu ở unit-tests/jest_output.txt và unit-tests/coverage."),
         ("Tương thích trình duyệt (TC_NFR_02)", "pytest -m smoke --browser=edge --headless\npytest -m smoke --browser=firefox --headless",
          "Chạy lại smoke trên Edge và Firefox.")],
    progress=dict(done=["Ghi 22/22 ca trên AIO (19 Passed, 3 Failed) + Add run (2h 12m)",
                        "Sửa OMNI-28 (nhánh fix/OMNI-28, commit 4d385af) và OMNI-55 (fix/OMNI-55, 0bb48d4) → cả hai CLOSED",
                        "Đưa 11 bug ASSIGNED → OPEN; chuyển OMNI-57 sang NEED MORE INFO",
                        "OMNI-38 Done"],
                  doing=["OMNI-45 Khung POM + Jest (In Progress)"],
                  blocked=[],
                  todo=["Sửa các bug OPEN còn lại: OMNI-11, 12, 13, 14 (Critical), 17, 18, 25, 26, 27, 29, 33, 34",
                        "Mở pull request gộp fix/OMNI-28 và fix/OMNI-55 vào main",
                        "Thử luật Restrict (chụp màn hình khi tự bấm Retest đạt) – PHAN_CONG mục 9"]),
)
M["phan"] = dict(
    file="5_Phan_Dev_BaoMat.html", short="Phan", name="Nguyễn Phan Anh", jira="Phan Anh Nguyễn",
    role="Developer / Automation – Quản trị + Bảo mật; chạy SEC, RBAC, DB, NFR trên AIO",
    scope=["Chạy và ghi 88 TC trên AIO: SEC 16, RBAC 58, DB 10, NFR 4",
           "Viết script API (pytest + requests) – 164 TC có tên Phan ở cột Tester Excel",
           "Sửa bug phía quản trị/bảo mật được giao (17 bug)",
           "Log bug bảo mật mới (OMNI-58, OMNI-59)"],
    goal="Chứng minh mỗi vai trò (guest, customer, admin, cskh, shipper, thukho) chỉ gọi được đúng API của mình, dữ liệu trên UI khớp CSDL, và sửa các lỗi phía quản trị.",
    done=["88/88 TC có kết quả trên AIO, ca Failed gắn mã OMNI",
          "Ma trận RBAC 58 ca chạy tự động từ api-tests/rbac.csv",
          "Bug được giao có commit sửa trên GitHub trước khi chuyển FIXED"],
    context="Lỗi phân quyền làm lộ dữ liệu: CSKH/Shipper/Thủ kho xem được doanh thu (OMNI-16), customer xem đơn của người khác (OMNI-11), đặt hàng bằng địa chỉ người khác (OMNI-12), checkout tin số tiền giảm từ client (OMNI-10). Đây là nhóm rủi ro cao nhất của hệ thống.",
    business="rbac",
    run=[("Ma trận RBAC 58 ca (pytest, đọc rbac.csv)",
          "cd KiemThu\\BTL_KiemThu_OmniMart\\autotest\npytest tests/api/test_rbac.py --html=reports/rbac.html --self-contained-html",
          "Mỗi dòng rbac.csv = 1 ca: lấy token theo vai trò, gọi endpoint, so mã HTTP với cột expected. Không dùng Newman (môn học chỉ dạy Selenium/pytest)."),
         ("Bảo mật, CSDL, phi chức năng",
          "pytest tests/api/test_security.py tests/api/test_db_consistency.py tests/api/test_nfr.py --html=reports/phan_api.html --self-contained-html",
          "Gửi request bị sửa (IDOR, giả mạo giá), truy vấn Supabase để đối chiếu dữ liệu, đo thời gian phản hồi."),
         ("Ghi kết quả AIO", "AIO Tests → OMNI-CY-3 → Execution → lọc TC_SEC / TC_RBAC / TC_DB / TC_NFR",
          "Theo danh sách trong 07_Jira/LENH_GHI_KET_QUA_AIO.md (62 Passed, 26 Failed), rồi Add run theo LENH_ADD_RUN_EFFORT.md.")],
    progress=dict(done=["Ghi đủ 88/88 ca trên AIO (62 Passed, 26 Failed), effort 8h 48m",
                        "Đưa 17 bug được giao ASSIGNED → OPEN; chuyển 10 bug sang DEFERRED (build-1.2) lúc 18/12 09:41",
                        "Chuyển OMNI-22 và OMNI-52 sang FIXED",
                        "Log OMNI-58, OMNI-59"],
                  doing=["OMNI-44, OMNI-46 In Progress"],
                  blocked=[],
                  todo=["Đẩy bản sửa OMNI-22 (shipper.js dòng 89 và 135 còn trả 442) và OMNI-52 (GET /admin/users chưa có count 'exact') lên GitHub",
                        "Sửa OMNI-49, 50, 53, 58 (OPEN)"]),
)
ORDER = ["dang", "nguyen", "quan", "truong", "phan"]
LEADER_FILE = "0_Leader_TongHop.html"

# ------------------------------------------------------------------ HTML helpers
e = lambda s: html.escape(str(s or ""))

def code_link(path, label=None):
    return f'<a href="{e(REL + path)}"><code>{e(label or path)}</code></a>'

def jlink(key):
    return f'<a href="{SITE}/browse/{key}" class="jk">{key}</a>'

def res_badge(r):
    r = (r or "").lower()
    if r in ("pass", "passed"): return '<span class="b b-pass">✓ Passed</span>'
    if r in ("fail", "failed"): return '<span class="b b-fail">✗ Failed</span>'
    if r in ("blocked",): return '<span class="b b-block">! Blocked</span>'
    if r in ("verify", "cần xác minh"): return '<span class="b b-verify">? Cần xác minh</span>'
    return '<span class="b b-nr">○ Not Run</span>'

STATUS_CLS = {"CLOSED": "done", "VERIFIED": "done", "OPEN": "open", "ASSIGNED": "open", "NEW": "open",
              "DEFERRED": "defer", "PENDING RETEST": "wait", "RETEST": "wait", "FIXED": "wait",
              "REJECTED": "end", "WON'T FIX": "end", "NOT A BUG": "end", "DUPLICATE": "end", "NEED MORE INFO": "wait",
              "Done": "done", "In Progress": "wait", "To Do": "open"}
STATUS_ICON = {"done": "✓", "open": "●", "defer": "⏸", "wait": "⟳", "end": "■"}
def st_badge(s):
    c = STATUS_CLS.get(s, "open")
    return f'<span class="b b-st-{c}">{STATUS_ICON[c]} {e(s)}</span>'

SEV_ICON = {"Critical": "▲▲", "Major": "▲", "Medium": "◆", "Minor": "▽"}
def sev_badge(s):
    return f'<span class="b b-sev-{(s or "na").lower()}">{SEV_ICON.get(s, "")} {e(s or "—")}</span>'

def bar(parts, total=None):
    """parts: list of (label, value, cls). Thanh tiến độ ngang có chú thích chữ."""
    total = total or sum(v for _, v, _ in parts) or 1
    segs = "".join(f'<span class="seg {c}" style="width:{v*100/total:.2f}%" title="{e(l)}: {v}"></span>' for l, v, c in parts if v)
    legend = " · ".join(f'<span class="lg {c}"></span>{e(l)} <b>{v}</b>' for l, v, c in parts)
    return f'<div class="bar">{segs}</div><div class="legend">{legend}</div>'

def hbars(rows, maxv=None, unit=""):
    """Biểu đồ cột ngang SVG-free (HTML/CSS)."""
    maxv = maxv or max([v for _, v, _ in rows] + [1])
    out = ['<div class="hb">']
    for label, v, cls in rows:
        out.append(f'<div class="hb-r"><span class="hb-l">{e(label)}</span><span class="hb-t"><span class="hb-f {cls}" style="width:{v*100/maxv:.1f}%"></span></span><span class="hb-v">{v}{unit}</span></div>')
    out.append("</div>")
    return "".join(out)

def table(head, rows, cls=""):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def nl(s):
    return "<br>".join(e(x) for x in str(s or "").split("\n"))

# ------------------------------------------------------------------ SVG flow diagrams
def flow(nodes, edges, w, h, title):
    """nodes: {id: (x, y, w, h, text, kind)}; kind: start|proc|dec|err|end|ext
    edges: (from, to, label, via) – via: list of (x,y) điểm gấp khúc (tùy chọn)."""
    fill = {"start": ("#e6f0ff", "#2457c5"), "proc": ("#ffffff", "#4b5563"), "dec": ("#fff7e0", "#a16207"),
            "err": ("#fde8e8", "#b42318"), "end": ("#e7f6ec", "#157f3b"), "ext": ("#f1effa", "#5b3fb5")}
    def anchor(n, tx, ty):
        x, y, ww, hh = n[:4]
        cx, cy = x + ww / 2, y + hh / 2
        dx, dy = tx - cx, ty - cy
        if dx == 0 and dy == 0: return cx, cy
        sx = (ww / 2) / abs(dx) if dx else 1e9
        sy = (hh / 2) / abs(dy) if dy else 1e9
        s = min(sx, sy)
        return cx + dx * s, cy + dy * s
    out = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{e(title)}" class="flow">',
           '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="#374151"/></marker></defs>']
    for a, b, label, *via in edges:
        via = via[0] if via else []
        na, nb = nodes[a], nodes[b]
        ca = (na[0] + na[2] / 2, na[1] + na[3] / 2); cb = (nb[0] + nb[2] / 2, nb[1] + nb[3] / 2)
        p1 = anchor(na, *(via[0] if via else cb)); p2 = anchor(nb, *(via[-1] if via else ca))
        pts = [p1] + list(via) + [p2]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        dash = ' stroke-dasharray="5 4"' if label and label.startswith("~") else ""
        lab = label.lstrip("~") if label else ""
        out.append(f'<path d="{d}" fill="none" stroke="#374151" stroke-width="1.6" marker-end="url(#ah)"{dash}/>')
        if lab:
            mx, my = (pts[len(pts)//2 - 1][0] + pts[len(pts)//2][0]) / 2, (pts[len(pts)//2 - 1][1] + pts[len(pts)//2][1]) / 2
            tw = 7 * len(lab) + 10
            out.append(f'<rect x="{mx - tw/2:.1f}" y="{my - 10:.1f}" width="{tw}" height="18" rx="4" fill="#fff" stroke="#d1d5db"/>'
                       f'<text x="{mx:.1f}" y="{my + 3:.1f}" text-anchor="middle" class="el">{e(lab)}</text>')
    for nid, (x, y, ww, hh, text, kind) in nodes.items():
        f, s = fill[kind]
        if kind == "dec":
            cx, cy = x + ww / 2, y + hh / 2
            out.append(f'<polygon points="{cx},{y} {x+ww},{cy} {cx},{y+hh} {x},{cy}" fill="{f}" stroke="{s}" stroke-width="1.8"/>')
        else:
            rx = 22 if kind in ("start", "end") else 6
            out.append(f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="1.8"/>')
        lines = text.split("\n")
        y0 = y + hh / 2 - (len(lines) - 1) * 8 + 4
        for i, ln in enumerate(lines):
            wt = ' font-weight="600"' if i == 0 else ""
            out.append(f'<text x="{x + ww/2}" y="{y0 + i*16:.1f}" text-anchor="middle" class="nt"{wt}>{e(ln)}</text>')
    out.append("</svg>")
    legend = ('<div class="flow-key"><span class="k start">Bắt đầu</span><span class="k proc">Bước xử lý</span>'
              '<span class="k dec">◇ Điểm quyết định</span><span class="k err">Nhánh lỗi</span><span class="k end">Kết thúc đạt</span>'
              '<span class="k ext">Hệ thống/công cụ</span><span class="k">- - - đường đứt: nhánh phụ</span></div>')
    return f'<figure class="fig">{"".join(out)}<figcaption>{e(title)}</figcaption>{legend}</figure>'

def diag_bug_lifecycle():
    N = {
        "tc": (10, 20, 150, 50, "TC Failed\n(pytest/AIO)", "start"),
        "f3": (200, 20, 150, 50, "Tìm trùng (F3)\ntrước khi log", "proc"),
        "dup": (200, 110, 150, 50, "Đã có bug?", "dec"),
        "link": (10, 110, 150, 50, "Gắn mã OMNI cũ\nvào run AIO", "end"),
        "new": (390, 20, 140, 50, "NEW\nTester log bug", "proc"),
        "asg": (570, 20, 150, 50, "ASSIGNED\nĐăng duyệt, Priority", "proc"),
        "open": (760, 20, 140, 50, "OPEN\nDev nhận", "proc"),
        "br": (760, 120, 140, 60, "Sửa ngay?", "dec"),
        "side": (560, 120, 170, 60, "DEFERRED / REJECTED\nWON'T FIX / NOT A BUG\nDUPLICATE (PO chốt)", "err"),
        "nmi": (930, 120, 130, 50, "NEED MORE\nINFO", "err"),
        "fix": (760, 220, 140, 50, "FIXED\ncommit fix/OMNI-x", "proc"),
        "pr": (560, 220, 170, 50, "PENDING RETEST\nĐăng đưa sang", "proc"),
        "rt": (370, 220, 160, 50, "RETEST\nTester chạy lại TC", "proc"),
        "ok": (370, 310, 160, 60, "Đạt?", "dec"),
        "reo": (580, 315, 150, 50, "REOPENED\nlabel reopened", "err"),
        "ver": (190, 315, 140, 50, "VERIFIED", "proc"),
        "cl": (10, 315, 140, 50, "CLOSED\nĐăng đóng", "end"),
    }
    E = [("tc", "f3", ""), ("f3", "dup", ""), ("dup", "link", "Có"), ("dup", "new", "Chưa", [(445, 135)]),
         ("new", "asg", ""), ("asg", "open", ""), ("open", "br", ""), ("br", "fix", "Có"), ("br", "side", "Không"),
         ("br", "nmi", "Thiếu tin"), ("nmi", "open", "~Bổ sung", [(995, 45)]), ("fix", "pr", ""), ("pr", "rt", ""),
         ("rt", "ok", ""), ("ok", "ver", "Đạt"), ("ok", "reo", "Không"), ("reo", "open", "~Sửa lại", [(830, 340)]), ("ver", "cl", "")]
    return flow(N, E, 1070, 390, "Luồng bug: phát hiện → Jira → sửa → retest → đóng (workflow OMNI 15 trạng thái; người sửa không được tự retest)")

def diag_system():
    N = {
        "t1": (10, 140, 150, 70, "Selenium POM (UI)\nđiều khiển\ntrình duyệt", "start"),
        "c": (230, 30, 170, 60, "WebClient :5174\nReact + Vite (khách)", "ext"),
        "a": (230, 150, 170, 60, "WebAdmin :5173\nAdmin/CSKH/Thủ kho", "ext"),
        "s": (230, 270, 170, 60, "Shipper\n(gọi API /shipper)", "ext"),
        "api": (490, 120, 210, 110, "Backend Express :3000\nauthMiddleware(role)\nroutes: auth, cart, checkout,\nvouchers, orders, admin, shipper", "proc"),
        "db": (790, 120, 190, 110, "Supabase (PostgreSQL)\n17 bảng, trigger, RLS\nseed_qa.sql reset", "ext"),
        "t2": (790, 300, 190, 50, "pytest + requests (API)", "start"),
        "t3": (790, 20, 190, 50, "Jest + Supertest (unit)", "start"),
    }
    E = [("c", "api", "REST + JWT"), ("a", "api", "REST + JWT"), ("s", "api", "REST + JWT"), ("api", "db", "supabase-js"),
         ("t1", "c", "~UI"), ("t1", "a", "~UI"), ("t2", "api", "~gọi trực tiếp"), ("t2", "db", "~đối chiếu"), ("t3", "api", "~mock DB")]
    return flow(N, E, 1000, 370, "Luồng dữ liệu WebClient/WebAdmin → API → CSDL và điểm cắm của từng công cụ kiểm thử (Mobile App không nằm trong phạm vi)")

def diag_business(kind):
    if kind == "client":
        N = {"g": (10, 30, 130, 50, "Khách mở\nWebClient", "start"), "l": (180, 30, 140, 50, "Đăng nhập\nTC_AUTH", "proc"),
             "lk": (180, 130, 140, 60, "Tài khoản\nhợp lệ?", "dec"), "le": (10, 140, 140, 50, "Báo lỗi / 403\nOMNI-29, 18", "err"),
             "p": (370, 30, 150, 50, "Xem/lọc SP\nTC_PROD", "proc"), "vip": (370, 130, 150, 60, "VIP còn hạn?", "dec"),
             "pv": (560, 130, 140, 50, "Hiện giá VIP\nOMNI-26", "err"), "c": (560, 30, 150, 50, "Giỏ hàng\nTC_CART", "proc"),
             "ck": (750, 30, 150, 60, "Số lượng hợp lệ,\ncòn hàng?", "dec"), "ce": (750, 140, 150, 50, "Lỗi giỏ\nOMNI-55, 14, 27, 28", "err"),
             "ch": (940, 30, 130, 50, "Sang Checkout\n(phần của Quân)", "end"), "chat": (370, 240, 150, 50, "Chat CSKH\nTC_CHAT", "proc"),
             "ui": (560, 240, 150, 50, "Giao diện 390/768px\nTC_UI", "proc")}
        E = [("g", "l", ""), ("l", "lk", ""), ("lk", "le", "Không"), ("lk", "p", "Có", [(345, 160), (345, 55)]), ("p", "vip", ""), ("vip", "pv", "Hết hạn"),
             ("p", "c", ""), ("c", "ck", ""), ("ck", "ce", "Không"), ("ck", "ch", "Có"), ("p", "chat", "~"), ("chat", "ui", "~")]
        return flow(N, E, 1080, 310, "Luồng nghiệp vụ phía khách hàng mà Nguyên phụ trách, kèm nhánh lỗi đã gặp")
    if kind == "order":
        N = {"ck": (10, 40, 140, 50, "Checkout\nTC_CHK", "start"), "ship": (190, 30, 150, 70, "Tạm tính\n≥ 500.000đ?", "dec"),
             "f0": (190, 140, 150, 40, "Phí ship 0đ", "proc"), "f30": (380, 40, 130, 40, "Phí ship 30.000đ", "proc"),
             "v": (380, 130, 140, 60, "Voucher\nhợp lệ?", "dec"), "ve": (380, 230, 150, 50, "400 / sai múi giờ\nOMNI-23, 24, 25", "err"),
             "o": (570, 130, 140, 50, "Tạo đơn pending\ntrừ tồn kho", "proc"), "oe": (570, 230, 150, 50, "Không trừ tồn\nOMNI-13, 14", "err"),
             "cl": (760, 30, 140, 50, "Shipper claim\nTC_SHP", "proc"), "cv": (760, 130, 150, 60, "Đơn pending &\nchưa ai claim?", "dec"),
             "ce": (760, 230, 150, 50, "Claim đơn hủy\nOMNI-20, 22", "err"), "sh": (950, 30, 120, 50, "shipped", "proc"),
             "co": (950, 130, 120, 50, "completed\n+ doanh thu", "end"), "coe": (950, 230, 120, 50, "OMNI-21, 19", "err")}
        E = [("ck", "ship", ""), ("ship", "f0", "Có"), ("ship", "f30", "Không"), ("f30", "v", ""), ("f0", "v", ""), ("v", "ve", "Không"),
             ("v", "o", "Có"), ("o", "oe", "~lỗi"), ("o", "cl", "", [(735, 155), (735, 55)]), ("cl", "cv", ""), ("cv", "ce", "Không"),
             ("cv", "sh", "Có", [(930, 160), (930, 55)]), ("sh", "co", ""), ("co", "coe", "~lỗi")]
        return flow(N, E, 1080, 300, "Luồng tiền và vòng đời đơn hàng mà Quân phụ trách (biên 499.999/500.000đ, voucher, tồn kho, shipper)")
    if kind == "admin":
        N = {"lg": (10, 40, 140, 50, "Admin đăng nhập\nWebAdmin", "start"), "r": (190, 30, 150, 70, "Role = admin?", "dec"),
             "re": (190, 140, 150, 50, "403 – OMNI-16\n(CSKH xem doanh thu)", "err"), "u": (390, 10, 160, 45, "Quản lý user\nTC_ADM_002–010", "proc"),
             "p": (390, 70, 160, 45, "Sản phẩm/danh mục\nTC_ADM_011–017", "proc"), "vo": (390, 130, 160, 45, "Voucher\nTC_ADM_018–019", "proc"),
             "od": (390, 190, 160, 45, "Đơn hàng, quên MK\nTC_ADM_020–022", "proc"), "chk": (600, 80, 150, 70, "Dữ liệu cũ\ncòn nguyên?", "dec"),
             "ok": (800, 30, 150, 50, "Ghi AIO Passed", "end"), "bad": (800, 140, 160, 60, "Failed → gắn bug\nOMNI-30,31,32,49,52,53", "err")}
        E = [("lg", "r", ""), ("r", "re", "Không"), ("r", "u", "Có"), ("r", "p", ""), ("r", "vo", ""), ("r", "od", ""),
             ("u", "chk", ""), ("p", "chk", ""), ("vo", "chk", ""), ("od", "chk", ""), ("chk", "ok", "Đúng"), ("chk", "bad", "Sai")]
        return flow(N, E, 980, 250, "Luồng kiểm thử phân hệ Quản trị (22 TC_ADM) do Đăng chạy")
    if kind == "auto":
        N = {"b": (10, 40, 130, 50, "Build mới\n(git tag)", "start"), "sm": (180, 40, 140, 50, "pytest -m smoke\n8 ca", "proc"),
             "sd": (360, 30, 130, 70, "8/8 Pass?", "dec"), "bl": (355, 120, 150, 50, "Dừng vòng test\nlog bug Blocker", "err"),
             "full": (540, 40, 150, 50, "Chạy full suite\n+ Jest hộp trắng", "proc"), "xf": (730, 30, 150, 70, "Ca có\nxfail(strict)?", "dec"),
             "x1": (920, 20, 150, 50, "XFAIL = lỗi còn\nXPASS = đã hết", "proc"), "x2": (920, 100, 150, 50, "PASS/FAIL\ntheo assert", "proc"),
             "rp": (730, 170, 150, 50, "report HTML\n+ ảnh screens/", "end"), "fx": (540, 175, 150, 50, "Dev sửa nhánh\nfix/OMNI-x", "ext")}
        E = [("b", "sm", ""), ("sm", "sd", ""), ("sd", "bl", "Không"), ("sd", "full", "Có"), ("full", "xf", ""), ("xf", "x1", "Có"),
             ("xf", "x2", "Không"), ("x1", "rp", "", [(1080, 45), (1080, 195)]), ("x2", "rp", ""), ("rp", "fx", "~Fail → sửa"), ("fx", "b", "~build mới", [(75, 212)])]
        return flow(N, E, 1095, 240, "Luồng chạy tự động mỗi build (Smoke → full suite → report) và vòng sửa lỗi của Trường")
    if kind == "rbac":
        N = {"csv": (10, 40, 150, 50, "rbac.csv\n58 dòng", "start"), "tk": (200, 40, 150, 50, "Lấy token\ntheo vai trò", "proc"),
             "rq": (390, 40, 150, 50, "Gọi endpoint\n(method, body)", "proc"), "cmp": (580, 30, 160, 70, "HTTP thực tế\n= mong đợi?", "dec"),
             "ok": (790, 20, 140, 45, "Passed", "end"), "bad": (790, 100, 160, 55, "Failed → OMNI-11,\n15, 16, 17", "err"),
             "sec": (200, 160, 170, 50, "TC_SEC: sửa request\n(IDOR, giả giá)", "proc"), "db": (420, 160, 170, 50, "TC_DB: truy vấn\nSupabase đối chiếu", "proc"),
             "aio": (640, 180, 160, 50, "Ghi AIO\n(88/88 đã ghi)", "proc")}
        E = [("csv", "tk", ""), ("tk", "rq", ""), ("rq", "cmp", ""), ("cmp", "ok", "Có"), ("cmp", "bad", "Không"),
             ("sec", "db", "~"), ("db", "aio", "~"), ("ok", "aio", "", [(985, 42), (985, 205)]), ("bad", "aio", "")]
        return flow(N, E, 1000, 250, "Luồng kiểm thử phân quyền dữ liệu-hướng (data-driven) và bảo mật của Phan")
    return ""

def diag_process():
    N = {"r": (10, 40, 140, 50, "Review đặc tả\nQ1–Q13", "start"), "p": (180, 40, 130, 50, "Test Plan\nOMNI-37", "proc"),
         "d": (340, 40, 150, 50, "Thiết kế 280 TC\n04_MasterTestSuite", "proc"), "e": (520, 40, 140, 50, "Môi trường QA\nseed_qa.sql", "proc"),
         "s": (690, 30, 130, 70, "Smoke 8/8?", "dec"), "x": (860, 40, 140, 50, "Round 1\npytest 280 TC", "proc"),
         "a": (860, 230, 140, 50, "Ghi AIO\nOMNI-CY-3", "proc"), "j": (690, 230, 140, 50, "Bug Jira\n36 bug", "proc"),
         "f": (520, 230, 140, 50, "Sửa build-1.1\n(fix/OMNI-x)", "ext"), "rt": (340, 230, 150, 50, "Retest + hồi quy\nRound 2", "proc"),
         "dash": (180, 230, 130, 50, "Dashboard\n10002", "end"), "stop": (680, 140, 150, 40, "Dừng, log Blocker", "err")}
    E = [("r", "p", ""), ("p", "d", ""), ("d", "e", ""), ("e", "s", ""), ("s", "x", "Đạt"), ("s", "stop", "Không"),
         ("x", "a", ""), ("a", "j", "Failed"), ("j", "f", ""), ("f", "rt", ""), ("rt", "dash", ""), ("rt", "a", "~Round 2 (chưa chạy)", [(415, 310), (930, 310)])]
    return flow(N, E, 1010, 330, "Quy trình kiểm thử tổng thể của nhóm (Round 2 trên build-1.1 chưa thực hiện tại thời điểm chốt số liệu)")

# ------------------------------------------------------------------ CSS
CSS = r"""
:root{--ink:#1b2232;--mut:#5b6474;--line:#d9dee7;--bg:#f6f7f9;--acc:#c4501b;--card:#fff}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:15px/1.55 "Segoe UI",Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg)}
a{color:#1d4ed8}a:focus{outline:2px solid #1d4ed8;outline-offset:2px}
code{font:13px Consolas,"Courier New",monospace;background:#eef0f4;padding:1px 4px;border-radius:3px}
pre{background:#1e2430;color:#e8ecf3;padding:12px 14px;border-radius:6px;overflow:auto;font:13px/1.5 Consolas,monospace;white-space:pre-wrap}
header.top{background:#1b2232;color:#fff;padding:14px 28px}
header.top h1{margin:0;font-size:22px}header.top .sub{color:#c9d1de;font-size:13px;margin-top:4px}
nav.members{display:flex;flex-wrap:wrap;gap:6px;padding:10px 28px;background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:5}
nav.members a{padding:5px 11px;border:1px solid var(--line);border-radius:16px;text-decoration:none;color:var(--ink);font-size:13px}
nav.members a.cur{background:var(--ink);color:#fff;border-color:var(--ink)}
.wrap{display:grid;grid-template-columns:240px 1fr;gap:24px;max-width:1360px;margin:0 auto;padding:20px 28px}
aside.toc{position:sticky;top:56px;align-self:start;background:#fff;border:1px solid var(--line);border-radius:8px;padding:12px 14px;font-size:13.5px;max-height:calc(100vh - 80px);overflow:auto}
aside.toc b{display:block;margin-bottom:6px}aside.toc a{display:block;padding:3px 0;text-decoration:none;color:var(--ink)}
aside.toc a:hover{color:var(--acc)}
main section{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:18px 22px;margin-bottom:18px}
main h2{margin:0 0 12px;font-size:20px;border-left:5px solid var(--acc);padding-left:10px}
main h3{font-size:16px;margin:18px 0 8px}
.meta{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:8px;font-size:13px;background:#fff8f3;border:1px solid #f1d6c6;border-radius:8px;padding:10px 14px;margin-bottom:18px}
.meta div b{display:block;color:var(--mut);font-weight:600;font-size:12px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:10px 0}
.kpi{border:1px solid var(--line);border-radius:8px;padding:10px 12px;background:#fbfcfd}
.kpi .v{font-size:26px;font-weight:700}.kpi .l{font-size:12.5px;color:var(--mut)}
.tw{overflow:auto;margin:8px 0}
table{border-collapse:collapse;width:100%;font-size:13.5px}
th,td{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
th{background:#eef1f5;font-weight:600;position:sticky;top:0}
tbody tr:nth-child(even){background:#fafbfc}
.b{display:inline-block;padding:1px 8px;border-radius:10px;font-size:12px;font-weight:600;white-space:nowrap;border:1px solid}
.b-pass{background:#e7f6ec;color:#0f5f2c;border-color:#8fd0a6}.b-fail{background:#fde8e8;color:#8f1d14;border-color:#f0a8a2}
.b-nr{background:#eef0f3;color:#3d4554;border-color:#c3c8d0}.b-block{background:#fff1db;color:#7a4b00;border-color:#f0c77a}
.b-verify{background:#fff7d6;color:#6b5200;border-color:#e6cf6b}
.b-st-done{background:#e7f6ec;color:#0f5f2c;border-color:#8fd0a6}.b-st-open{background:#e6efff;color:#173f9e;border-color:#9db8ef}
.b-st-defer{background:#f1effa;color:#45308f;border-color:#b9aee6}.b-st-wait{background:#fff1db;color:#7a4b00;border-color:#f0c77a}
.b-st-end{background:#eef0f3;color:#3d4554;border-color:#c3c8d0}
.b-sev-critical{background:#8f1d14;color:#fff;border-color:#8f1d14}.b-sev-major{background:#fde8e8;color:#8f1d14;border-color:#f0a8a2}
.b-sev-medium{background:#fff1db;color:#7a4b00;border-color:#f0c77a}.b-sev-minor{background:#eef0f3;color:#3d4554;border-color:#c3c8d0}
.bar{display:flex;height:18px;border-radius:9px;overflow:hidden;border:1px solid #c3c8d0;background:#f1f2f4}
.seg{display:block;height:100%}.seg.pass,.lg.pass,.hb-f.pass{background:#2f9e5b}.seg.fail,.lg.fail,.hb-f.fail{background:#d64545;background-image:repeating-linear-gradient(45deg,transparent 0 4px,rgba(255,255,255,.35) 4px 6px)}
.seg.nr,.lg.nr,.hb-f.nr{background:#9aa3b2}.seg.wait,.lg.wait,.hb-f.wait{background:#e0a32e}.seg.defer,.lg.defer,.hb-f.defer{background:#7b61c9}
.seg.end,.lg.end,.hb-f.end{background:#6b7280}.seg.open,.lg.open,.hb-f.open{background:#3b6fd8}.hb-f.crit{background:#8f1d14}.hb-f.maj{background:#d64545}.hb-f.med{background:#e0a32e}.hb-f.min{background:#9aa3b2}
.legend{font-size:12.5px;color:var(--mut);margin:4px 0 10px}.lg{display:inline-block;width:11px;height:11px;border-radius:2px;margin:0 4px 0 8px;vertical-align:-1px}
.hb-r{display:grid;grid-template-columns:170px 1fr 48px;gap:8px;align-items:center;font-size:13px;margin:3px 0}
.hb-t{background:#eef0f3;border-radius:4px;height:14px;display:block}.hb-f{display:block;height:100%;border-radius:4px}.hb-v{font-weight:700}
.note{border-left:4px solid #e0a32e;background:#fff8e8;padding:8px 12px;border-radius:4px;margin:10px 0;font-size:14px}
.warn{border-left:4px solid #b42318;background:#fdecec;padding:8px 12px;border-radius:4px;margin:10px 0;font-size:14px}
.ok{border-left:4px solid #157f3b;background:#ecf8f0;padding:8px 12px;border-radius:4px;margin:10px 0;font-size:14px}
details{border:1px solid var(--line);border-radius:6px;margin:6px 0;background:#fff}
details>summary{cursor:pointer;padding:7px 10px;font-weight:600;font-size:13.5px;list-style-position:inside}
details>div{padding:4px 12px 10px}
.kv{display:grid;grid-template-columns:150px 1fr;gap:4px 10px;font-size:13.5px}.kv b{color:var(--mut)}
.fig{margin:10px 0;padding:10px;border:1px solid var(--line);border-radius:8px;background:#fcfcfd}
.flow{width:100%;height:auto;max-height:520px}.flow .nt{font:12.5px "Segoe UI",Arial,sans-serif;fill:#1b2232}.flow .el{font:11.5px "Segoe UI",Arial,sans-serif;fill:#1b2232}
figcaption{font-size:13px;color:var(--mut);margin-top:6px}
.flow-key{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px;font-size:11.5px}.flow-key .k{border:1.5px solid #4b5563;border-radius:4px;padding:1px 6px;background:#fff}
.flow-key .start{background:#e6f0ff;border-color:#2457c5}.flow-key .dec{background:#fff7e0;border-color:#a16207}.flow-key .err{background:#fde8e8;border-color:#b42318}
.flow-key .end{background:#e7f6ec;border-color:#157f3b}.flow-key .ext{background:#f1effa;border-color:#5b3fb5}
ul.tight{margin:4px 0;padding-left:20px}ul.tight li{margin:2px 0}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}
.col{border:1px solid var(--line);border-radius:8px;padding:10px 12px}.col h4{margin:0 0 6px;font-size:14px}
.tl{border-left:2px solid var(--line);margin:6px 0 6px 6px;padding-left:12px;font-size:13px}.tl div{margin:2px 0}
footer{max-width:1360px;margin:0 auto 30px;padding:0 28px;color:var(--mut);font-size:12.5px}
.src{font-size:12.5px;color:var(--mut)}
@media (max-width:900px){.wrap{grid-template-columns:1fr}aside.toc{position:static;max-height:none}}
@media print{
  body{background:#fff;font-size:11.5pt}nav.members,aside.toc{display:none}.wrap{display:block;padding:0}
  header.top{background:#fff;color:#000;border-bottom:2px solid #000;padding:6px 0}header.top .sub{color:#333}
  main section{border:none;padding:0;margin:0 0 14px;page-break-inside:auto}main h2{page-break-after:avoid}
  details{border:none}details>summary{list-style:none}details>div{display:block!important;padding:0 0 6px 10px}
  th{position:static}.tw{overflow:visible}a{color:#000;text-decoration:none}
  pre{background:#f3f3f3;color:#000;border:1px solid #bbb}.fig{page-break-inside:avoid}
  .seg,.lg,.hb-f,.b{-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
"""
JS = "window.addEventListener('beforeprint',()=>document.querySelectorAll('details').forEach(d=>d.open=true));"

def page(fname, title, subtitle, toc, body, cur):
    nav = [f'<a href="{LEADER_FILE}" class="{"cur" if cur == "leader" else ""}">★ Leader – Tổng hợp</a>']
    for mid in ORDER:
        m = M[mid]
        nav.append(f'<a href="{m["file"]}" class="{"cur" if cur == mid else ""}">{e(m["short"])}</a>')
    toc_html = "".join(f'<a href="#{i}">{e(t)}</a>' for i, t in toc)
    meta = (f'<div class="meta"><div><b>Ngày tạo báo cáo</b>{GEN_TIME}</div><div><b>Chốt số liệu Jira</b>{JIRA_TIME}</div>'
            f'<div><b>Chốt số liệu AIO (OMNI-CY-3)</b>{AIO_TIME}</div><div><b>Kết quả chạy tự động</b>{LOCAL_TIME}</div>'
            f'<div><b>Nguồn</b>Repo (main @ ef71e96), Excel 04_MasterTestSuite, Jira OMNI (REST, chỉ đọc), AIO dashboard 10002</div></div>')
    doc = f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><style>{CSS}</style></head><body>
<header class="top"><h1>{e(title)}</h1><div class="sub">{e(subtitle)}</div></header>
<nav class="members" aria-label="Chuyển báo cáo">{''.join(nav)}</nav>
<div class="wrap"><aside class="toc" aria-label="Mục lục"><b>Mục lục</b>{toc_html}</aside><main>{meta}{body}</main></div>
<footer>Báo cáo sinh tự động từ <code>KiemThu/bao_cao_thanh_vien/_nguon/_build.py</code>. Không chứa mật khẩu hay khóa bí mật. Dữ liệu Jira/AIO phản ánh trạng thái tại thời điểm chốt ghi ở đầu trang; mọi thay đổi sau đó cần chạy lại script.</footer>
<script>{JS}</script></body></html>"""
    open(os.path.join(OUTDIR, fname), "w", encoding="utf-8").write(doc)

# ------------------------------------------------------------------ phần dùng chung
def waiting_on(b):
    s = b["status"]; rt = RETESTER.get(b["key"])
    rtn = M[rt]["short"] if rt else "người phụ trách module (cần xác minh)"
    asg = b["assignee"] or "—"
    return {
        "NEW": "Đăng duyệt → ASSIGNED", "ASSIGNED": f"{asg} bấm ASSIGNED → OPEN", "OPEN": f"{asg} sửa và chuyển FIXED",
        "NEED MORE INFO": "Người báo lỗi bổ sung thông tin", "FIXED": "Đăng chuyển PENDING RETEST",
        "PENDING RETEST": f"{rtn} retest", "RETEST": f"{rtn} kết luận VERIFIED/REOPENED", "VERIFIED": "Đăng đóng CLOSED",
        "DEFERRED": "Hoãn sang build-1.2 – PO theo dõi", "CLOSED": "Đã kết thúc", "REJECTED": "Đã kết thúc (không phải lỗi phần mềm)",
        "WON'T FIX": "Đã kết thúc (PO quyết không sửa)", "NOT A BUG": "Đã kết thúc", "DUPLICATE": "Đã kết thúc (trùng)",
    }.get(s, "Cần xác minh")

CODE_CHECK = {
    "OMNI-22": ("warn", "Jira ở PENDING RETEST nhưng <code>OmniMart_BTL-main/MobileApp/backend/src/routes/shipper.js</code> trên main (dòng 89, 135) vẫn <code>res.status(442)</code>; GitHub không có nhánh fix/OMNI-22. Retest lúc này sẽ không đạt."),
    "OMNI-52": ("warn", "Jira ở RETEST (Quân nhận 18/12 09:26) nhưng <code>GET /admin/users</code> trong <code>routes/admin.js</code> (dòng 147–159) chưa có <code>count: 'exact'</code>; GitHub không có nhánh fix/OMNI-52. Cần xác minh bản sửa nằm ở đâu."),
    "OMNI-28": ("note", "Bản sửa có trên nhánh <code>origin/fix/OMNI-28</code> (commit 4d385af, 17/12 12:31) nhưng <b>chưa gộp vào main</b>: <code>WebClient/src/pages/Cart.jsx</code> trên main vẫn hiện “Miễn phí”."),
    "OMNI-55": ("note", "Bản sửa có trên nhánh <code>origin/fix/OMNI-55</code> (commit 0bb48d4, 17/12 13:35) nhưng <b>chưa gộp vào main</b>: <code>routes/cart.js</code> trên main vẫn cộng <code>existed.quantity + quantity</code> không ép kiểu."),
}

def bug_detail(b):
    hist = "".join(f'<div>{e(h["at"][:16].replace("T", " "))} · <b>{e(h["by"])}</b> · {e(h["field"])}: {e(h["from"] or "∅")} → {e(h["to"])}</div>'
                   for h in reversed(b["history"]))
    links = ", ".join(e(l) for l in b["links"]) or "—"
    tcs = ", ".join(sorted({t["id"] for t in TCS if t["Round 1"] == "Fail" and bug_of(t["id"])[0] == b["key"]})) or "—"
    chk = CODE_CHECK.get(b["key"])
    chk_html = f'<div class="{chk[0]}"><b>Đối chiếu mã nguồn:</b> {chk[1]}</div>' if chk else ""
    rt = RETESTER.get(b["key"])
    return f"""<details><summary>{b['key']} – {e(b['summary'])}</summary><div>
<div class="kv"><b>Severity / Priority</b><span>{sev_badge(b['severity'])} / {e(b['priority'])}</span>
<b>Trạng thái</b><span>{st_badge(b['status'])} · Fix version: {e(', '.join(b['fix']) or '—')}</span>
<b>Assignee / Reporter</b><span>{e(b['assignee'] or '—')} / {e(b['reporter'])}</span>
<b>Người retest</b><span>{e(M[rt]['short']) if rt else 'Chưa phân công rõ – cần xác minh'}</span>
<b>Đang chờ</b><span>{e(waiting_on(b))}</span>
<b>TC Failed gắn bug</b><span>{e(tcs)}</span><b>Liên kết</b><span>{links}</span>
<b>Mô tả (tái hiện, thực tế, mong đợi)</b><span>{nl(b['desc'])}</span></div>{chk_html}
<b>Lịch sử trạng thái</b><div class="tl">{hist or '<div>Chưa có thay đổi</div>'}</div>
<div class="src">Nguồn: {jlink(b['key'])} – truy xuất {JIRA_TIME}</div></div></details>"""

def bug_table(bugs):
    rows = [[jlink(b["key"]), e(b["summary"][:95]), sev_badge(b["severity"]), e(b["priority"]), st_badge(b["status"]),
             e(b["assignee"] or "—"), e(waiting_on(b))] for b in bugs]
    return table(["Jira", "Tiêu đề", "Severity", "Priority", "Trạng thái", "Assignee", "Đang chờ"], rows)

def tc_section(tcs, mid):
    snap = AIO_SNAPSHOT[mid]
    local = Counter(t["Round 1"] for t in tcs)
    rows = []
    for t in tcs:
        b, src = bug_of(t["id"]) if t["Round 1"] == "Fail" else (None, "")
        aio = t["Round 1"]
        a = AUTO.get(t["id"], {})
        rows.append([f'<b>{e(t["id"])}</b>', e(t.get("Test Summary", "")[:110]), e(t.get("Priority", "")), e(a.get("kind", "")),
                     res_badge(t["Round 1"]), res_badge(aio), (jlink(b) + (f' <span class="src">({src})</span>' if src != "AIO" else "")) if b else "—"])
    note = ""
    note = (f'<div class="ok">Tổng trên AIO ({snap["passed"]} Passed, {snap["failed"]} Failed, {snap["notrun"]} Not Run) khớp với kết quả tự động '
                f'({local["Pass"]} Pass, {local["Fail"]} Fail). Kết quả từng ca trên AIO là <b>suy ra</b> từ danh sách ghi trong LENH_GHI_KET_QUA_AIO.md/Excel và tổng khớp; '
                f'chưa đối chiếu từng dòng trong tab Execution.</div>')
    head = ["Mã TC", "Tên", "Ưu tiên", "Loại", "Kết quả tự động (17/12)", "AIO OMNI-CY-3", "Bug"]
    details = []
    for t in tcs:
        a = AUTO.get(t["id"], {})
        details.append(f"""<details><summary>{e(t['id'])} · {e(t.get('Test Summary',''))} · {res_badge(t['Round 1'])}</summary><div><div class="kv">
<b>Yêu cầu (Req)</b><span>{e(t.get('Req ID','') or '—')}</span><b>Kỹ thuật</b><span>{e(t.get('Technique',''))} · {e(t.get('Level / Type',''))}</span>
<b>Mục tiêu</b><span>{nl(t.get('Description','') or t.get('Expected Rule / Reference',''))}</span>
<b>Tiền điều kiện</b><span>{nl(t.get('Pre-condition',''))}</span><b>Dữ liệu</b><span>{nl(t.get('Test Data',''))}</span>
<b>Các bước</b><span>{nl(t.get('Step',''))}</span><b>Kết quả mong đợi</b><span>{nl(t.get('Expected Result',''))}</span>
<b>Script</b><span><code>{e(a.get('node','') or '—')}</code></span><b>Cột Tester (Excel)</b><span>{e(t.get('Tester',''))}</span>
<b>Ghi chú Excel</b><span>{nl(t.get('Note',''))}</span></div></div></details>""")
    return note + table(head, rows) + "<h3>Chi tiết từng test case (bấm để mở)</h3>" + "".join(details)

def evidence_for(tcs):
    screens = sorted(os.listdir(os.path.join(BTL, "autotest", "reports", "screens")))
    ids = {t["id"] for t in tcs}
    hit = [s for s in screens if any(i in s for i in ids)]
    return hit

# ------------------------------------------------------------------ trang thành viên
def build_member(mid):
    m = M[mid]; tcs = member_tcs(mid); snap = AIO_SNAPSHOT[mid]
    local = Counter(t["Round 1"] for t in tcs)
    jn = m["jira"]
    related = {b["key"] for b in BUGS if b["assignee"] == jn or b["reporter"] == jn or RETESTER.get(b["key"]) == mid}
    related |= tc_bugs(tcs)
    rb = sorted([ISSUE[k] for k in related if k in ISSUE], key=lambda b: int(b["key"].split("-")[1]))
    tasks = [i for i in JIRA if i["type"] == "Task" and i["assignee"] == jn]
    mods = Counter(t["sheet"] for t in tcs)
    toc = [("s1", "1. Tổng quan"), ("s2", "2. Bối cảnh & yêu cầu"), ("s3", "3. Thiết kế kiểm thử"), ("s4", "4. Cách thực hiện"),
           ("s5", "5. Kết quả & bằng chứng"), ("s6", "6. Bug & xử lý"), ("s7", "7. Sơ đồ luồng"), ("s8", "8. Tiến độ & việc tiếp theo"),
           ("s9", "9. Nguồn tham chiếu")]
    pre_toc, pre_html = story_sections(mid)
    toc = pre_toc + toc
    B = [pre_html, '<div class="divider">PHẦN CHI TIẾT KỸ THUẬT (dành cho người cần tra cứu sâu)</div>']
    # 1
    total = len(tcs)
    B.append(f"""<section id="s1"><h2>1. Tổng quan</h2>
<div class="kv"><b>Thành viên</b><span>{e(m['name'])} (tài khoản Jira: {e(jn)})</span><b>Vai trò</b><span>{e(m['role'])}</span></div>
<h3>Phạm vi phụ trách</h3><ul class="tight">{''.join(f'<li>{e(x)}</li>' for x in m['scope'])}</ul>
<h3>Mục tiêu</h3><p>{e(m['goal'])}</p>
<h3>Tiêu chí hoàn thành</h3><ul class="tight">{''.join(f'<li>{e(x)}</li>' for x in m['done'])}</ul>
<div class="kpis"><div class="kpi"><div class="v">{total}</div><div class="l">TC được giao trên AIO</div></div>
<div class="kpi"><div class="v">{snap['passed'] + snap['failed']}/{total}</div><div class="l">đã ghi kết quả AIO</div></div>
<div class="kpi"><div class="v">{local['Fail']}</div><div class="l">TC Fail (tự động 17/12)</div></div>
<div class="kpi"><div class="v">{len(rb)}</div><div class="l">bug Jira liên quan</div></div>
<div class="kpi"><div class="v">{snap['effort']}</div><div class="l">Est. effort trên AIO</div></div></div>
<b>Tiến độ ghi kết quả AIO</b>{bar([('Passed', snap['passed'], 'pass'), ('Failed', snap['failed'], 'fail'), ('Not Run', snap['notrun'], 'nr')], total)}
</section>""")
    # 2
    reqs = sorted({t.get("Req ID", "") for t in tcs if t.get("Req ID")})
    req_rows = [[e(r[0]), e(r[1]), e(r[4]), e(r[5])] for r in TRACE if r[0] in reqs]
    B.append(f"""<section id="s2"><h2>2. Bối cảnh và yêu cầu</h2><p>{e(m['context'])}</p>
<h3>Module và loại kiểm thử</h3>{table(['Module', 'Tên', 'Số TC'], [[e(k), e(MOD_NAME.get(k, k)), v] for k, v in mods.items()])}
<h3>Yêu cầu được phủ ({len(req_rows)} yêu cầu, theo sheet Traceability)</h3>{table(['Req ID', 'Mô tả', 'Số TC phủ', 'Trạng thái phủ'], req_rows) if req_rows else '<p>Các TC của phần này không gắn Req ID trong Excel (RBAC/hộp trắng dùng tham chiếu riêng).</p>'}
<h3>Task Jira của thành viên</h3>{table(['Jira', 'Task', 'Epic', 'Trạng thái'], [[jlink(t['key']), e(t['summary']), e((t['parent'] or '') + ' ' + (t['parentSummary'] or '')), st_badge(t['status'])] for t in tasks]) if tasks else '<p>Không có Task Jira gán trực tiếp.</p>'}
<p class="src">Vì sao cần: các yêu cầu trên là đầu vào của TC; TC Failed sinh bug Jira ở mục 6, và bug được theo dõi tới khi đóng (sơ đồ mục 7).</p></section>""")
    # 3
    tech = Counter((t.get("Technique") or "—") for t in tcs)
    prio = Counter((t.get("Priority") or "—") for t in tcs)
    B.append(f"""<section id="s3"><h2>3. Thiết kế kiểm thử</h2>
<div class="cols"><div class="col"><h4>Kỹ thuật thiết kế</h4>{hbars([(k, v, 'open') for k, v in tech.most_common(8)])}</div>
<div class="col"><h4>Mức ưu tiên</h4>{hbars([(k, v, 'wait') for k, v in prio.most_common()])}</div></div>
<p>Trường hợp biên, âm và phân quyền nằm trong cột <i>Kỹ thuật</i> (BVA, EP không hợp lệ, bảng quyết định, ma trận vai trò). Mở từng TC bên dưới để xem tiền điều kiện, dữ liệu, các bước và kết quả mong đợi đầy đủ.</p>
{tc_section(tcs, mid)}</section>""")
    # 4
    runs = "".join(f"<h3>{e(t)}</h3><pre>{e(c)}</pre><p>{e(x)}</p>" for t, c, x in m["run"])
    B.append(f"""<section id="s4"><h2>4. Cách thực hiện</h2>
<h3>Môi trường</h3><ul class="tight"><li>Build: <b>build-1.0</b> (Round 1); cycle AIO tên “OMNI Cycle Full Suite – 280 TC (build-1.1)” nhưng kết quả ghi vào là của lần chạy 17/12 trên main.</li>
<li>Backend <code>http://localhost:3000</code> · WebAdmin <code>http://localhost:5173</code> · WebClient <code>http://localhost:5174</code> · CSDL Supabase QA.</li>
<li>Tài khoản QA (10 tài khoản theo vai trò) và cách dựng môi trường: {code_link('03_MoiTruong.md')}. Báo cáo không ghi mật khẩu.</li>
<li>Reset dữ liệu: chạy {code_link('testdata/seed_qa.sql')} trong Supabase SQL Editor trước mỗi vòng; dữ liệu tester tự tạo dùng tiền tố <code>TEST_</code> để được dọn.</li></ul>
<h3>Khởi động hệ thống (3 terminal)</h3><pre>cd OmniMart_BTL-main\\MobileApp\\backend &amp;&amp; npm run dev
cd OmniMart_BTL-main\\WebAdmin &amp;&amp; npm run dev -- --port 5173 --strictPort
cd OmniMart_BTL-main\\WebClient &amp;&amp; npm run dev -- --port 5174 --strictPort</pre>
{runs}
<h3>Luồng từ đầu đến khi xác nhận kết quả</h3><ol><li>Reset dữ liệu bằng seed_qa.sql, khởi động 3 server.</li><li>Chạy smoke (8 ca); chỉ tiếp tục khi 8/8 Pass.</li>
<li>Chạy lệnh pytest/Jest của phần mình, lưu report HTML trong <code>autotest/reports</code>; ảnh lỗi tự lưu ở <code>reports/screens</code>.</li>
<li>Đối chiếu từng ca với Expected Result; ca Fail tìm bug trùng bằng bộ lọc F3 trước khi log.</li>
<li>Ghi Passed/Failed trên AIO cycle OMNI-CY-3, gắn mã OMNI cho ca Failed; Add run để có effort.</li></ol>
<div class="note">Assertion: test chỉ Pass khi kết quả thực tế khớp Expected Result. Lỗi đã biết đánh dấu <code>xfail(strict=True)</code> và được tính là Fail trong Excel/AIO.</div></section>""")
    # 5
    ev = evidence_for(tcs)
    ev_html = ", ".join(f'<a href="{REL}autotest/reports/screens/{e(s)}">{e(s[:60])}</a>' for s in ev[:40]) or "Không có ảnh chụp tự động cho nhóm TC này (ảnh chỉ chụp khi ca UI fail)."
    extra = ""
    if mid == "quan":
        extra = "<h3>Bằng chứng API của Quân</h3><ul class='tight'>" + "".join(
            f'<li><a href="{REL}07_Jira/bang_chung_Quan/{e(f)}">{e(f)}</a></li>' for f in sorted(os.listdir(os.path.join(BTL, "07_Jira", "bang_chung_Quan")))) + "</ul>"
    if mid == "truong":
        extra = (f"<h3>Hộp trắng</h3><p>{code_link('unit-tests/jest_output.txt')}: 14 test, 11 Pass, 3 Fail (WB_12–14, OMNI-25). "
                 f"Coverage: {code_link('unit-tests/coverage/lcov-report/index.html', 'unit-tests/coverage')} – toàn file <code>vouchers.js</code> 32,9% lệnh / 30,5% nhánh.</p>"
                 "<div class='note'>Slide ghi “100% nhánh (18/18)”: con số này chỉ đúng nếu tính riêng hàm apply; báo cáo coverage của Jest đo cả file. <b>Cần xác minh</b> và ghi rõ phạm vi trước khi trình bày.</div>")
    B.append(f"""<section id="s5"><h2>5. Kết quả và bằng chứng</h2>
<div class="kv"><b>Kết quả tự động</b><span>{local['Pass']} Pass, {local['Fail']} Fail / {total} – lần chạy {LOCAL_TIME}; người chạy: script do Trường/Phan viết, chạy trên máy nhóm</span>
<b>Kết quả AIO</b><span>{snap['passed']} Passed, {snap['failed']} Failed, {snap['notrun']} Not Run – cycle OMNI-CY-3, người ghi: {e(m['name'])}; số lần chạy: Run 1{'' if snap['effort'] == '0m' else ' + Run 2 (Add run, chép kết quả)'}</span>
<b>Đã xác nhận</b><span>Tổng số trên AIO (đọc gadget), trạng thái Jira (REST), kết quả pytest trong Excel/junit.</span>
<b>Suy ra / chưa kiểm chứng</b><span>Kết quả từng ca trên AIO (chỉ có tổng); ca thủ công chưa có ảnh riêng ngoài thư mục screens.</span></div>
<h3>Report và log</h3><ul class="tight"><li>{code_link('autotest/reports/full_report_strict.html')} – report HTML đầy đủ lần chạy 17/12</li>
<li>{code_link('autotest/reports/full_strict_console.txt')} – log console (33 failed, 204 passed, 54 xfailed trên 291 node)</li>
<li>{code_link('autotest/reports/junit_full_strict.xml')}, {code_link('autotest/reports/junit_fixed_rerun.xml')}</li>
<li>AIO: <a href="{AIO_CYCLE_URL}">cycle OMNI-CY-3 – tab Execution</a> · <a href="{DASH_URL}">dashboard 10002</a></li></ul>
<h3>Ảnh chụp liên quan ({len(ev)} file)</h3><p class="src">{ev_html}</p>{extra}</section>""")
    # 6
    B.append(f"""<section id="s6"><h2>6. Bug và xử lý</h2>
<p>Gồm bug do {e(m['short'])} báo, được giao sửa, phải retest, hoặc gắn với TC của phần này. Tổng: <b>{len(rb)}</b>.</p>
{bug_table(rb)}<h3>Chi tiết, lịch sử và việc đang chờ</h3>{''.join(bug_detail(b) for b in rb)}
<div class="note">Retest chỉ được ghi là “đã làm” khi Jira có transition PENDING RETEST → RETEST → VERIFIED/REOPENED của người retest. Báo cáo này không suy diễn retest từ bất kỳ nguồn nào khác.</div></section>""")
    # 7
    B.append(f"""<section id="s7"><h2>7. Sơ đồ luồng</h2>{diag_business(m['business'])}
<p>Sơ đồ trên cho thấy phần việc của {e(m['short'])} nằm ở đâu trong luồng chung và các điểm quyết định nơi lỗi đã xuất hiện (ô đỏ ghi mã bug).</p>
{diag_bug_lifecycle()}<p>Mọi ca Failed đi theo luồng này. Điểm quyết định quan trọng: tìm trùng trước khi log, PO chốt nhánh không sửa, và luật Restrict ngăn người sửa tự retest.</p>
{diag_system()}<p>Phạm vi kiểm thử chỉ gồm WebClient và WebAdmin (và API phục vụ hai web này). Ứng dụng Mobile không được kiểm thử.</p></section>""")
    # 8
    pg = m["progress"]
    col = lambda t, xs, cls: f'<div class="col"><h4>{t}</h4><ul class="tight">{"".join(f"<li>{e(x)}</li>" for x in xs) or "<li>—</li>"}</ul></div>'
    B.append(f"""<section id="s8"><h2>8. Tiến độ và việc tiếp theo</h2><div class="cols">
{col('✓ Đã hoàn thành', pg['done'], 'pass')}{col('⟳ Đang làm', pg['doing'], 'wait')}{col('⛔ Bị chặn', pg['blocked'], 'fail')}{col('○ Chưa bắt đầu / cần làm', pg['todo'], 'nr')}</div>
<h3>Phụ thuộc</h3>{dep_table(mid)}</section>""")
    # 9
    B.append(f"""<section id="s9"><h2>9. Nguồn tham chiếu</h2><ul class="tight">
<li>{code_link('04_MasterTestSuite.xlsx')} – sheet {', '.join(PREFIX[mid])}, Traceability, Auto_Traceability</li>
<li>{code_link('07_Jira/PHAN_CONG_JIRA.md')} – phân công, vòng đời sửa lỗi, nhánh rẽ</li>
<li>{code_link('07_Jira/LENH_GHI_KET_QUA_AIO.md')}, {code_link('07_Jira/LENH_ADD_RUN_EFFORT.md')}</li>
<li>{code_link('03_MoiTruong.md')}, {code_link('testdata/seed_qa.sql')}, {code_link('autotest/README.md')}, {code_link('autotest/DOI_CHIEU_TC_AUTOMATION.md')}</li>
<li>Jira dự án OMNI: <a href="{SITE}/jira/software/projects/OMNI/boards/37">board</a>, <a href="{DASH_URL}">dashboard 10002</a> – truy xuất {JIRA_TIME}; bản lưu {'<a href="_nguon/jira_snapshot.json">_nguon/jira_snapshot.json</a>'}</li>
<li>AIO Tests cycle OMNI-CY-3 (cycleId 12) – gadget Execution Distribution, đọc {AIO_TIME}</li>
<li>GitHub: <a href="{REPO}">repo</a>, nhánh main @ ef71e96; nhánh fix/OMNI-28, fix/OMNI-55</li></ul></section>""")
    page(m["file"], f"Báo cáo thành viên – {m['name']}", m["role"], toc, "".join(B), mid)

DEPS = [
    ("quan", "phan", "Retest OMNI-22, OMNI-52", "Phan đẩy bản sửa lên GitHub và Đăng xác nhận build"),
    ("nguyen", "truong", "Retest 7 bug phía khách hàng còn OPEN", "Trường chuyển FIXED kèm commit fix/OMNI-x"),
    ("quan", "truong", "Retest OMNI-13, 14 (Critical)", "Trường sửa checkout/tồn kho"),
    ("dang", "quan", "Đóng OMNI-22, OMNI-52", "Quân chuyển VERIFIED"),
    ("phan", "dang", "Review script SEC/DB/NFR/RBAC (Đăng là owner)", "Đăng ghi nhận review trong daily report"),
    ("truong", "dang", "Gộp fix/OMNI-28, fix/OMNI-55 vào main", "Đăng/Lead duyệt pull request"),
    ("nguyen", "quan", "TC_CART_008 gắn OMNI-14 (bug nghiệp vụ)", "Kết quả sửa OMNI-14"),
]
def dep_table(mid):
    rows = [[e(M[a]["short"]), e(M[b]["short"]), e(w), e(c)] for a, b, w, c in DEPS if mid in (a, b)]
    return table(["Ai chờ", "Chờ ai", "Việc", "Điều kiện để gỡ"], rows) if rows else "<p>Không có phụ thuộc mở.</p>"

# ------------------------------------------------------------------ trang Leader
def build_leader():
    toc = [("l1", "1. Mục tiêu, phạm vi, kiến trúc"), ("l2", "2. Thành viên & phân công"), ("l3", "3. Yêu cầu → TC → kết quả → bug"),
           ("l4", "4. Tình trạng testcase"), ("l5", "5. Tình trạng bug"), ("l6", "6. Tiến độ, điểm nghẽn, rủi ro"),
           ("l7", "7. Đã / chưa kiểm thử"), ("l8", "8. Quyết định & điểm lệch dữ liệu"), ("l9", "9. Sơ đồ quy trình"),
           ("l10", "10. Việc ưu tiên tiếp theo"), ("l11", "11. Nguồn tham chiếu")]
    toc = [("l0", "0. Ai đã làm được gì (dễ hiểu)")] + toc
    B = [leader_who_did_what()]
    loc = Counter(t["Round 1"] for t in TCS)
    aio_p = sum(v["passed"] for v in AIO_SNAPSHOT.values()); aio_f = sum(v["failed"] for v in AIO_SNAPSHOT.values()); aio_n = sum(v["notrun"] for v in AIO_SNAPSHOT.values())
    bst = Counter(b["status"] for b in BUGS)
    B.append(f"""<section id="l1"><h2>1. Mục tiêu, phạm vi và kiến trúc</h2>
<p><b>Mục tiêu:</b> kiểm thử hệ thống thương mại điện tử OmniMart (thời trang thể thao) cho học phần INT1401, tạo đủ đầu ra theo yêu cầu giảng viên: <b>Testcase, Requirement, Bug</b> (testcase và bug quản lý trên Jira), <b>Autotest</b> (repository + report) và <b>Dashboard</b>.</p>
<p><b>Phạm vi đã thống nhất:</b> WebClient và WebAdmin, cùng API backend phục vụ hai web này. <b>Không</b> kiểm thử ứng dụng Mobile (React Native/Expo). Công cụ tự động: Selenium + pytest (UI), pytest + requests (API, gồm ma trận RBAC), Jest (hộp trắng). Không dùng Newman.</p>
<div class="kpis"><div class="kpi"><div class="v">280</div><div class="l">testcase (200 Master + 8 Smoke + 58 RBAC + 14 hộp trắng)</div></div>
<div class="kpi"><div class="v">{len(TRACE)}</div><div class="l">yêu cầu trong Traceability</div></div>
<div class="kpi"><div class="v">{loc['Pass']}/{loc['Fail']}</div><div class="l">Pass/Fail tự động (17/12)</div></div>
<div class="kpi"><div class="v">{aio_p + aio_f}/280</div><div class="l">đã ghi trên AIO</div></div>
<div class="kpi"><div class="v">{len(BUGS)}</div><div class="l">bug Jira</div></div>
<div class="kpi"><div class="v">{bst['CLOSED']}</div><div class="l">bug CLOSED</div></div></div>
{diag_system()}</section>""")
    rows = []
    for mid in ORDER:
        m = M[mid]; s = AIO_SNAPSHOT[mid]; t = member_tcs(mid)
        nb_rep = sum(1 for b in BUGS if b["reporter"] == m["jira"]); nb_asg = sum(1 for b in BUGS if b["assignee"] == m["jira"])
        rows.append([f'<a href="{m["file"]}">{e(m["name"])}</a>', e(m["role"]), e(", ".join(PREFIX[mid])), len(t),
                     f'{s["passed"]}/{s["failed"]}/{s["notrun"]}', e(s["effort"]), nb_rep, nb_asg])
    B.append(f"""<section id="l2"><h2>2. Thành viên, vai trò và ma trận phân công</h2>
{table(['Thành viên', 'Vai trò', 'TC chạy trên AIO', 'Số TC', 'AIO Passed/Failed/Not Run', 'Effort', 'Bug báo', 'Bug được giao'], rows)}
<div class="note">Có hai cách “gán người” cho TC: cột <b>Tester</b> trong Excel ghi người viết script + người review (Trường 84, Phan 164, thủ công 10…), còn <b>AIO</b> gán người chạy/ghi kết quả theo tiền tố module (bảng trên). Báo cáo thành viên dùng cách gán của AIO.</div>
<h3>Ma trận module × người</h3>{table(['Module', 'Viết script (Excel)', 'Ghi kết quả AIO', 'Retest bug'], module_matrix())}</section>""")
    # 3 req matrix
    rrows = []
    for r in TRACE:
        if not r[0]: continue
        ids = [x.strip() for x in r[3].split(",") if x.strip()]
        ts = [TC[i] for i in ids if i in TC]
        p = sum(1 for t in ts if t["Round 1"] == "Pass"); f = sum(1 for t in ts if t["Round 1"] == "Fail")
        bs = sorted({bug_of(t["id"])[0] for t in ts if t["Round 1"] == "Fail" and bug_of(t["id"])[0]}, key=lambda k: int(k.split("-")[1]))
        verdict = res_badge("pass") if f == 0 and p else (res_badge("fail") if f else res_badge("nr"))
        rrows.append([f"<b>{e(r[0])}</b>", e(r[1]), len(ts), p, f, verdict, " ".join(jlink(b) for b in bs) or "—"])
    B.append(f"""<section id="l3"><h2>3. Ma trận yêu cầu → testcase → kết quả → bug</h2>
<p>Lấy từ sheet Traceability (yêu cầu → TC) ghép với kết quả tự động 17/12 và mã bug Jira. Yêu cầu có ít nhất 1 TC Fail được đánh dấu Failed.</p>
{table(['Req', 'Mô tả', 'TC', 'Pass', 'Fail', 'Kết luận', 'Bug Jira'], rrows)}
<p class="src">RBAC (58) và hộp trắng (14) không gắn Req ID trong Traceability; chúng truy vết qua <code>api-tests/rbac.csv</code> và nhánh của <code>POST /vouchers/apply</code>.</p></section>""")
    # 4
    mod = defaultdict(Counter)
    for t in TCS: mod[t["sheet"]][t["Round 1"]] += 1
    mrows = "".join(f'<div class="hb-r"><span class="hb-l">{e(MOD_NAME.get(k, k))}</span><span class="hb-t" style="display:flex">'
                    f'<span class="hb-f pass" style="width:{v["Pass"]*100/58:.1f}%;border-radius:4px 0 0 4px"></span><span class="hb-f fail" style="width:{v["Fail"]*100/58:.1f}%;border-radius:0 4px 4px 0"></span></span>'
                    f'<span class="hb-v">{v["Pass"]}/{v["Fail"]}</span></div>' for k, v in sorted(mod.items(), key=lambda x: -sum(x[1].values())))
    prow = "".join(f'<h3>{e(M[mid]["name"])}</h3>' + bar([("Passed", AIO_SNAPSHOT[mid]["passed"], "pass"), ("Failed", AIO_SNAPSHOT[mid]["failed"], "fail"), ("Not Run", AIO_SNAPSHOT[mid]["notrun"], "nr")]) for mid in ORDER)
    B.append(f"""<section id="l4"><h2>4. Tình trạng testcase</h2>
<h3>Toàn bộ trên AIO (OMNI-CY-3)</h3>{bar([('Passed', aio_p, 'pass'), ('Failed', aio_f, 'fail'), ('Not Run', aio_n, 'nr')])}
<h3>Kết quả tự động 17/12 (280 TC)</h3>{bar([('Pass', loc['Pass'], 'pass'), ('Fail', loc['Fail'], 'fail')])}
<div class="note">Hai thanh khớp nhau: AIO đã ghi đủ 280/280 ca (205 Passed, 75 Failed). Không có ca Blocked.</div>
<h3>Theo thành viên (AIO)</h3>{prow}
<h3>Theo module (Pass / Fail tự động)</h3><div class="hb">{mrows}</div>
<div class="legend"><span class="lg pass"></span>Pass <span class="lg fail"></span>Fail (sọc chéo)</div></section>""")
    # 5
    sev = Counter(b["severity"] for b in BUGS); pri = Counter(b["priority"] for b in BUGS); asg = Counter(b["assignee"] or "—" for b in BUGS)
    sev_rows = [(k, sev[k], c) for k, c in [("Critical", "crit"), ("Major", "maj"), ("Medium", "med"), ("Minor", "min")]]
    st_rows = [(k, v, STATUS_CLS.get(k, "open")) for k, v in bst.most_common()]
    waiting = [b for b in BUGS if b["status"] in ("NEW", "FIXED", "PENDING RETEST", "RETEST", "VERIFIED", "NEED MORE INFO")]
    crit_open = [b for b in BUGS if b["severity"] in ("Critical",) and b["status"] in ("OPEN", "ASSIGNED", "NEW")]
    B.append(f"""<section id="l5"><h2>5. Tình trạng bug ({len(BUGS)} bug)</h2><div class="cols">
<div class="col"><h4>Theo Severity</h4>{hbars(sev_rows)}</div><div class="col"><h4>Theo trạng thái</h4>{hbars(st_rows)}</div>
<div class="col"><h4>Theo Priority</h4>{hbars([(k, v, 'wait') for k, v in pri.most_common()])}</div><div class="col"><h4>Theo Assignee</h4>{hbars([(k, v, 'open') for k, v in asg.most_common()])}</div></div>
<h3>Bug đang chờ duyệt / retest / đóng</h3>{bug_table(waiting) if waiting else '<p>Không có.</p>'}
<h3>Bug Critical chưa sửa</h3>{bug_table(crit_open)}
<h3>Toàn bộ bug</h3>{bug_table(BUGS)}<h3>Chi tiết từng bug</h3>{''.join(bug_detail(b) for b in BUGS)}</section>""")
    # 6
    B.append(f"""<section id="l6"><h2>6. Tiến độ thực tế, điểm nghẽn, phụ thuộc, rủi ro</h2>
<h3>Task Jira</h3>{table(['Jira', 'Task', 'Assignee', 'Trạng thái'], [[jlink(t['key']), e(t['summary']), e(t['assignee'] or '—'), st_badge(t['status'])] for t in JIRA if t['type'] in ('Task', 'Epic')])}
<h3>Điểm nghẽn</h3><ul class="tight">

<li><b>Retest không thể đạt:</b> OMNI-22 (PENDING RETEST) và OMNI-52 (RETEST) không có bản sửa trên GitHub.</li>
<li><b>Bản sửa chưa vào main:</b> OMNI-28, OMNI-55 đã CLOSED nhưng code sửa chỉ nằm ở nhánh fix/…; build-1.1 chưa được định nghĩa bằng tag/commit.</li>
<li><b>8 bug Critical:</b> 6 OPEN (OMNI-11, 12, 13, 14, 49, 59-trùng 49), 2 DEFERRED (OMNI-10, 15). Không có bug Critical nào đã sửa.</li></ul>
<h3>Phụ thuộc giữa thành viên</h3>{table(['Ai chờ', 'Chờ ai', 'Việc', 'Điều kiện'], [[e(M[a]['short']), e(M[b]['short']), e(w), e(c)] for a, b, w, c in DEPS])}
<h3>Rủi ro</h3>{table(['Rủi ro', 'Ảnh hưởng', 'Đề xuất'], [
 ['Bug Critical bảo mật/tiền chưa sửa (IDOR, giả giá, tồn kho)', 'Không đạt tiêu chí phát hành; kết luận NO-GO cho build-1.0', 'Nêu rõ trong báo cáo; giữ DEFERRED có lý do'],
 ['Jira báo CLOSED nhưng main chưa có code sửa', 'Giảng viên chạy lại test trên main sẽ vẫn Fail', 'Gộp nhánh fix hoặc ghi chú “sửa trên nhánh”'],
 ['Dữ liệu ngày giờ (voucher TODAY/EXPIRED)', 'Fail giả nếu không reset seed (OMNI-54 REJECTED)', 'Chạy seed_qa.sql trước mỗi vòng'],
 ['Kết quả AIO là chép từ pytest, không phải chạy độc lập', 'Có thể bị hỏi “ai chạy thật”', 'Trình bày rõ: pytest là nguồn, AIO là nơi quản lý thực thi'],
 ['Số liệu coverage trên slide (100% nhánh) khác báo cáo Jest (30,5% nhánh toàn file)', 'Mâu thuẫn khi trình bày', 'Ghi rõ phạm vi đo']])}</section>""")
    # 7
    B.append(f"""<section id="l7"><h2>7. Những gì đã và chưa kiểm thử</h2><div class="cols">
<div class="col"><h4>✓ Đã kiểm thử (có bằng chứng)</h4><ul class="tight"><li>200 TC Master qua 13 module WebClient/WebAdmin (Selenium + API)</li><li>Smoke 8 ca</li>
<li>Ma trận RBAC 58 ca (pytest đọc rbac.csv)</li><li>Hộp trắng 14 ca Jest cho POST /vouchers/apply</li><li>Retest 2 bug (OMNI-28, OMNI-55) có transition trên Jira</li></ul></div>
<div class="col"><h4>○ Chưa kiểm thử / chưa có bằng chứng</h4><ul class="tight"><li><b>Mobile App</b> – ngoài phạm vi, không tính là đã test</li>
<li>Round 2 / Round 3 (cột trong Excel trống), hồi quy build-1.1</li><li>17 TC chấp nhận (OMNI-41) – không thấy kết quả trong Excel: <b>Chưa có dữ liệu</b></li>
<li>Kiểm thử thăm dò (≥ 3 charter) – không có file</li><li>Daily report – chỉ có mẫu, dù OMNI-47 ở Done</li>
<li>Tương thích Edge/Firefox (TC_NFR_02) – AIO chưa ghi; report riêng cho 2 trình duyệt: <b>Chưa có dữ liệu</b></li></ul></div></div></section>""")
    # 8
    B.append(f"""<section id="l8"><h2>8. Quyết định, thay đổi phạm vi và điểm lệch dữ liệu</h2>
<h3>Quyết định đã ghi nhận</h3>{table(['Quyết định', 'Nguồn'], [
 ['Phạm vi chỉ WebClient + WebAdmin, không test Mobile', 'PHAN_CONG_JIRA.md (đầu file)'],
 ['Bỏ Newman, chạy RBAC bằng pytest (môn chỉ học Selenium)', 'Quyết định nhóm 18/12; tests/api/test_rbac.py'],
 ['Mở rộng AIO từ 36 ca (OMNI-CY-1) lên 280 ca (OMNI-CY-3)', 'AIO_Tests_OMNI_Full_Cases.csv, cycleId 12'],
 ['22 TC_ADM chuyển cho Đăng chạy trên AIO (kế hoạch cũ: Quân)', 'LENH_GHI_KET_QUA_AIO.md'],
 ['12 bug DEFERRED sang build-1.2', 'Jira, chuyển lúc 18/12 01:05–09:41'],
 ['OMNI-54 REJECTED (dữ liệu seed hết hạn), OMNI-56 WON\'T FIX, OMNI-57 NOT A BUG, OMNI-59 trùng OMNI-49', 'Jira history']])}
<h3>Điểm lệch giữa các nguồn (cần nhóm xác nhận)</h3>{table(['#', 'Điểm lệch', 'Nguồn A', 'Nguồn B', 'Cần làm'], DISCREPANCIES)}</section>""")
    B.append(f"""<section id="l9"><h2>9. Sơ đồ quy trình và luồng kiểm thử</h2>{diag_process()}
<p>Đi từ review đặc tả đến dashboard. Nhánh “Round 2” vẽ đứt vì chưa thực hiện. Smoke là cổng: không đạt 8/8 thì dừng vòng.</p>{diag_bug_lifecycle()}
<p>Vòng đời bug dùng chung cho cả nhóm. Hiện có 2 bug đi hết tới CLOSED (OMNI-28, OMNI-55); 3 bug kết thúc ở nhánh rẽ (OMNI-54 REJECTED, OMNI-56 WON'T FIX, OMNI-57 NOT A BUG); 12 bug DEFERRED sang build-1.2; OMNI-59 đã liên kết “duplicates OMNI-49” nhưng vẫn ở OPEN, chưa chuyển DUPLICATE.</p></section>""")
    pr = [
        ["1", "Phan", "Đẩy bản sửa OMNI-22, OMNI-52 lên GitHub (nhánh fix/OMNI-22, fix/OMNI-52)", "shipper.js trả 404; /admin/users có total đúng"],
        ["2", "Quân", "Retest OMNI-22, OMNI-52 trên nhánh sửa", "Transition RETEST → VERIFIED/REOPENED + comment"],
        ["3", "Đăng", "Gộp fix/OMNI-28, fix/OMNI-55 (và 22, 52) vào main, gắn tag build-1.1", "main chứa code sửa; tag tồn tại"],
        ["4", "Đăng", "Cập nhật cột Bug ID Excel (10 dòng còn ‘Cần log Jira’)", "Excel khớp Jira"],
        ["5", "Trường", "Sửa bug Critical OPEN: OMNI-11, 12, 13, 14", "FIXED có commit"],
        ["6", "Đăng", "Chụp lại dashboard 10002 cho slide trang 18; sửa biểu đồ slide trang 13", "Ảnh mới có 280/280"],
        ["7", "Cả nhóm", "Daily report, charter thăm dò (nếu còn thời gian)", "File trong 08_DailyReports"],
    ]
    B.append(f"""<section id="l10"><h2>10. Việc ưu tiên tiếp theo</h2>{table(['#', 'Người', 'Việc', 'Điều kiện hoàn tất'], pr)}</section>""")
    B.append(f"""<section id="l11"><h2>11. Nguồn tham chiếu</h2><ul class="tight">
<li>{code_link('04_MasterTestSuite.xlsx')} (Summary, Traceability, 16 sheet TC_*, Auto_Traceability)</li>
<li>{code_link('07_Jira/PHAN_CONG_JIRA.md')}, {code_link('07_Jira/LENH_GHI_KET_QUA_AIO.md')}, {code_link('07_Jira/LENH_ADD_RUN_EFFORT.md')}, {code_link('07_Jira/AIO_Tests_OMNI_Execution_Report.md')}</li>
<li>{code_link('03_MoiTruong.md')}, {code_link('autotest/README.md')}, {code_link('autotest/DOI_CHIEU_TC_AUTOMATION.md')}, {code_link('autotest/reports/full_report_strict.html')}</li>
<li>{code_link('unit-tests/jest_output.txt')}, {code_link('api-tests/rbac.csv')}, {code_link('07_Jira/bang_chung_Quan', '07_Jira/bang_chung_Quan/')}</li>
<li>Jira OMNI qua REST <code>/rest/api/3/search/jql</code> (59 issue: 9 Epic, 14 Task, 36 Bug) – {JIRA_TIME}; bản lưu <a href="_nguon/jira_snapshot.json">_nguon/jira_snapshot.json</a></li>
<li>AIO gadget Execution Distribution, cycle OMNI-CY-3 – {AIO_TIME}</li><li>GitHub <a href="{REPO}">{e(REPO)}</a>: main @ ef71e96, origin/fix/OMNI-28 (4d385af), origin/fix/OMNI-55 (0bb48d4)</li></ul></section>""")
    page(LEADER_FILE, "Báo cáo tổng hợp cho Leader – Kiểm thử OmniMart (Nhóm 7)",
         "INT1401 · Toàn bộ dự án từ mục tiêu, yêu cầu, thiết kế, thực hiện, kết quả đến tồn đọng", toc, "".join(B), "leader")

def module_matrix():
    rows = []
    for mid in ORDER:
        for p in PREFIX[mid]:
            ts = [t for t in TCS if t["sheet"] == p]
            writers = Counter(t.get("Tester", "").split(" /")[0] for t in ts)
            bugs = tc_bugs(ts)
            rts = sorted({M[RETESTER[b]]["short"] for b in bugs if b in RETESTER})
            rows.append([f"{e(p)} – {e(MOD_NAME.get(p, p))}", e(", ".join(f"{k} {v}" for k, v in writers.most_common())), e(M[mid]["short"]), e(", ".join(rts) or "—")])
    return rows

DISCREPANCIES = [
    ["1", "OMNI-22 ở PENDING RETEST", "Jira: Phan chuyển FIXED 18/12 01:33", "shipper.js trên main vẫn trả 442; không có nhánh fix", "Phan đẩy code; Đăng không đóng tới khi có retest"],
    ["2", "OMNI-52 ở RETEST", "Jira: Phan FIXED 18/12 01:36", "admin.js GET /users chưa có count 'exact'", "Phan xác nhận bản sửa nằm ở đâu"],
    ["3", "OMNI-28, OMNI-55 CLOSED", "Jira: VERIFIED → CLOSED", "Code sửa chỉ trên origin/fix/OMNI-28, fix/OMNI-55, chưa vào main", "Gộp vào main"],
    ["4", "Người chạy TC_ADM", "PHAN_CONG mục 5: Quân", "AIO: Đăng 22 ca; Task OMNI-43 (TC ADM) vẫn gán Quân", "Cập nhật PHAN_CONG hoặc ghi chú"],
    ["5", "Công cụ RBAC", "Excel Note/Task OMNI-44: “Newman”", "Thực tế: pytest tests/api/test_rbac.py", "Sửa mô tả Task/Excel"],
    ["6", "Cột Bug ID Excel", "Excel: 10 dòng “Cần log Jira”", "Jira đã có OMNI-49–53, 55, 56, 58, 59", "Cập nhật Excel"],
    ["7", "Daily report", "Jira OMNI-47 Done", "08_DailyReports chỉ có DailyReport_Template.md", "Bổ sung hoặc mở lại task"],
    ["8", "Smoke & hộp trắng", "Excel cột Tester: “Đăng (Auto)”, “Đăng (Jest+Auto)”", "AIO và PHAN_CONG: Trường", "Thống nhất người phụ trách"],
    ["9", "Coverage hộp trắng", "Slide: 100% nhánh (18/18)", "jest_output: 30,5% nhánh toàn vouchers.js", "Ghi rõ phạm vi đo"],
    ["10", "Tên nhóm", "Slide/báo cáo: Nhóm 7", "Tiêu đề dashboard Jira: “Nhóm 6”", "Đổi tên dashboard nếu cần"],
    ["11", "Báo cáo AIO cũ", "AIO_Tests_OMNI_Execution_Report.md: 36 ca, 10 Pass/26 Fail (OMNI-CY-1)", "Hiện dùng OMNI-CY-3 280 ca", "Ghi chú file cũ là lịch sử"],
    ["12", "OMNI-25 không có người retest", "PHAN_CONG mục 2 không liệt kê", "Bug gắn WB_12–14 (Trường) và TC voucher (Quân)", "Đăng chỉ định người retest"],
]

exec(open(os.path.join(HERE, "_nhatky.py"), encoding="utf-8").read())

if __name__ == "__main__":
    build_leader()
    for mid in ORDER:
        build_member(mid)
    print("OK:", LEADER_FILE, *[M[m]["file"] for m in ORDER])
