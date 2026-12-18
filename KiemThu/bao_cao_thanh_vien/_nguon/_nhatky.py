# -*- coding: utf-8 -*-
# Phần "dễ hiểu": các bước đã làm, nhật ký theo ngày, và (riêng Đăng) cấu hình Jira.
# File này được _build.py nạp bằng exec(), dùng chung biến M, ISSUE, JIRA, e(), jlink(), table()...
import subprocess, csv

CFG = json.load(open(os.path.join(HERE, "jira_config.json"), encoding="utf-8"))
CMT = {i["key"]: i for i in json.load(open(os.path.join(HERE, "jira_comments.json"), encoding="utf-8"))}
GIT_AUTHOR = {"haidang": "dang", "Đặng Hải Đăng": "dang", "Truong dzaiii": "truong"}
ROOT = os.path.dirname(KT)

def git_commits():
    try:
        out = subprocess.run(["git", "-C", ROOT, "log", "--all", "--format=%h|%an|%ad|%s", "--date=format:%Y-%m-%dT%H:%M"],
                             capture_output=True, text=True, encoding="utf-8").stdout
    except Exception:
        return []
    res = []
    for ln in out.splitlines():
        h, a, d, s = ln.split("|", 3)
        res.append(dict(hash=h, author=a, mid=GIT_AUTHOR.get(a), at=d, subject=s))
    return res
COMMITS = git_commits()

PLAIN = {
    ("NEW", "ASSIGNED"): "Duyệt bug, giao cho người sửa",
    ("ASSIGNED", "OPEN"): "Nhận bug, bắt đầu sửa",
    ("OPEN", "FIXED"): "Báo đã sửa xong",
    ("OPEN", "NEED MORE INFO"): "Yêu cầu người báo lỗi bổ sung thông tin",
    ("NEED MORE INFO", "OPEN"): "Bổ sung thông tin xong, trả lại cho Dev",
    ("OPEN", "DEFERRED"): "Hoãn sửa sang build-1.2",
    ("OPEN", "REJECTED"): "Từ chối bug (không phải lỗi phần mềm)",
    ("OPEN", "NOT A BUG"): "Kết luận không phải lỗi",
    ("OPEN", "WON'T FIX"): "Quyết định không sửa",
    ("OPEN", "DUPLICATE"): "Đánh dấu bug trùng",
    ("FIXED", "PENDING RETEST"): "Đưa bản sửa lên build test, chờ kiểm thử lại",
    ("PENDING RETEST", "RETEST"): "Bắt đầu kiểm thử lại (retest)",
    ("RETEST", "VERIFIED"): "Kiểm thử lại ĐẠT",
    ("RETEST", "REOPENED"): "Kiểm thử lại KHÔNG đạt, mở lại bug",
    ("VERIFIED", "CLOSED"): "Đóng bug",
    ("CLOSED", "REOPENED"): "Mở lại bug đã đóng",
    ("REOPENED", "ASSIGNED"): "Giao lại bug cho Dev",
    ("DEFERRED", "ASSIGNED"): "Đưa bug đang hoãn trở lại kế hoạch",
    ("To Do", "In Progress"): "Bắt đầu làm task",
    ("In Progress", "Done"): "Hoàn thành task",
    ("To Do", "Done"): "Hoàn thành task",
    ("Done", "In Progress"): "Mở lại task để làm tiếp",
}
TYPE_VI = {"Bug": "bug", "Task": "task", "Epic": "epic (nhóm công việc lớn)", "Story": "story", "Subtask": "sub-task"}

def _events(mid):
    jn = M[mid]["jira"]
    ev = []
    for i in JIRA:
        if i["reporter"] == jn:
            ev.append((i["created"][:16], "create", f"Tạo {TYPE_VI.get(i['type'], i['type'])}", i["key"], i["summary"]))
        for h in i["history"]:
            if h["by"] != jn: continue
            if h["field"] == "status":
                v = PLAIN.get((h["from"], h["to"]), f"Chuyển trạng thái {h['from']} → {h['to']}")
                ev.append((h["at"][:16], "st", f"{v} ({h['from']} → {h['to']})", i["key"], ""))
            elif h["field"] == "assignee":
                ev.append((h["at"][:16], "asg", f"Giao việc cho {h['to'] or 'không ai'}", i["key"], ""))
            elif h["field"] == "priority":
                ev.append((h["at"][:16], "pri", f"Đặt mức ưu tiên (Priority) = {h['to']}", i["key"], ""))
        c = CMT.get(i["key"], {})
        for a, at, body in c.get("cm", []):
            if a == jn:
                ev.append((at[:16], "cm", "Viết bình luận", i["key"], body))
        for fn, a, at in c.get("att", []):
            if a == jn:
                ev.append((at[:16], "att", "Đính kèm file bằng chứng", i["key"], fn))
    for cmt in COMMITS:
        if cmt["mid"] == mid:
            ev.append((cmt["at"], "git", "Đẩy code lên GitHub", cmt["hash"], cmt["subject"]))
    ev.sort()
    return ev

def _group(ev):
    """Gộp các thao tác giống nhau liền nhau trong cùng ngày (trừ bình luận và commit)."""
    out = []
    for t, k, v, key, extra in ev:
        day = t[:10]
        if out and k not in ("cm", "git", "create") and out[-1]["k"] == k and out[-1]["v"] == v and out[-1]["day"] == day:
            out[-1]["keys"].append(key); out[-1]["t2"] = t[11:16]
            if extra: out[-1]["extra"].append(extra)
            continue
        out.append(dict(day=day, t1=t[11:16], t2=t[11:16], k=k, v=v, keys=[key], extra=[extra] if extra else []))
    return out

ICON = {"create": "➕", "st": "⇄", "asg": "👤", "pri": "⚑", "cm": "💬", "att": "📎", "git": "⬆"}
WHERE = {"create": "Jira", "st": "Jira", "asg": "Jira", "pri": "Jira", "cm": "Jira", "att": "Jira", "git": "GitHub"}

def diary_html(mid):
    ev = _events(mid)
    if not ev:
        return "<p>Chưa có dữ liệu thao tác trên Jira/GitHub.</p>"
    g = _group(ev)
    days = defaultdict(list)
    for x in g: days[x["day"]].append(x)
    html_ = []
    for d in sorted(days):
        rows = []
        for x in days[d]:
            when = x["t1"] if x["t1"] == x["t2"] else f"{x['t1']}–{x['t2']}"
            if x["k"] == "git":
                what = f"{ICON['git']} {e(x['v'])}: <code>{e(x['keys'][0])}</code> – {e(x['extra'][0])}"
            else:
                keys = ", ".join(jlink(k) if k.startswith("OMNI-") else e(k) for k in x["keys"])
                what = f"{ICON[x['k']]} {e(x['v'])} – {keys}"
                if x["k"] == "create":
                    what += f"<br><span class='src'>{e(x['extra'][0][:150])}</span>"
                elif x["k"] == "cm":
                    body = x["extra"][0].replace("\n", " ").strip()
                    what += f"<br><span class='quote'>“{e(body[:260])}{'…' if len(body) > 260 else ''}”</span>"
                elif x["k"] == "att":
                    what += f"<br><span class='src'>{e(', '.join(x['extra'][:6]))}{' …' if len(x['extra']) > 6 else ''}</span>"
            rows.append([when, WHERE[x["k"]], what])
        dd = f"{d[8:10]}/{d[5:7]}/{d[:4]}"
        html_.append(f"<details {'open' if d >= '2026-12-17' else ''}><summary>Ngày {dd} – {len(days[d])} việc</summary><div>"
                     + table(["Giờ", "Ở đâu", "Đã làm gì"], rows, "diary") + "</div></details>")
    return "".join(html_)

def stats(mid):
    jn = M[mid]["jira"]
    s = Counter()
    for i in JIRA:
        if i["reporter"] == jn: s["tao_" + i["type"]] += 1
        for h in i["history"]:
            if h["by"] == jn and h["field"] == "status":
                s["st"] += 1
                if h["to"] == "FIXED": s["fixed"] += 1
                if h["from"] == "RETEST" and h["to"] in ("VERIFIED", "REOPENED"): s["retest"] += 1
                if h["to"] == "CLOSED": s["closed"] += 1
                if (h["from"], h["to"]) == ("NEW", "ASSIGNED"): s["duyet"] += 1
                if h["to"] == "DEFERRED": s["defer"] += 1
        for a, *_ in CMT.get(i["key"], {}).get("cm", []):
            if a == jn: s["cm"] += 1
        for fn, a, at in CMT.get(i["key"], {}).get("att", []):
            if a == jn: s["att"] += 1
    s["git"] = sum(1 for c in COMMITS if c["mid"] == mid)
    return s

# ------------------------------------------------------------------ các bước (viết tay, có nguồn)
D, P, N, V = "done", "partial", "notyet", "verify"
STEP_BADGE = {D: '<span class="b b-pass">✓ Đã xong</span>', P: '<span class="b b-block">◐ Làm một phần</span>',
              N: '<span class="b b-nr">○ Chưa làm</span>', V: '<span class="b b-verify">? Cần xác minh</span>'}
STEPS = {
 "dang": [
  ("Đưa mã nguồn lên GitHub, dựng lại cơ sở dữ liệu", D,
   "Đưa code OmniMart lên repo (30/05). Ngày 15/12 thêm schema + dữ liệu mẫu Supabase, sửa lỗi backend để hệ thống chạy được (commit dd55243).",
   "GitHub: commit fdd6a50, 49c3691, dd55243"),
  ("Viết kế hoạch kiểm thử (Test Plan)", D,
   "Viết Test Plan: phạm vi (chỉ WebClient + WebAdmin), vai trò, lịch, tiêu chí bắt đầu/kết thúc. Task OMNI-37 đã Done.",
   "01_TestPlan.docx, KE_HOACH_KIEM_THU_OmniMart_v2.md, Jira OMNI-37"),
  ("Cài đặt dự án Jira OMNI (xem chi tiết ở mục C bên dưới)", D,
   "Tạo dự án, thêm trường Severity cho Bug, dựng quy trình bug 15 trạng thái / 19 bước chuyển, luật “người sửa không được tự retest”, 3 bản build (release), 9 Epic, 14 Task, 1 Sprint, board 8 cột, 9 bộ lọc, 2 dashboard.",
   "Jira OMNI – đọc bằng REST 18/12"),
  ("Chuẩn bị và ổn định bộ test tự động", D,
   "Đẩy lên GitHub: dữ liệu QA (seed_qa.sql), khung Selenium POM, test API/unit (16/12); sửa cho test chạy ổn định và cập nhật kết quả vào MasterTestSuite (16/12); chỉnh assert theo đúng kết quả mong đợi, đánh dấu lỗi đã biết bằng xfail strict (17/12).",
   "GitHub: commit 5ef5280, a7368d6, d5e55f6"),
  ("Báo 25 bug đầu tiên lên Jira (OMNI-10 → OMNI-34)", D,
   "Từ kết quả chạy Round 1 trên build-1.0, tạo 25 bug, mỗi bug có Severity, bước tái hiện, kết quả thực tế/mong đợi.",
   "Jira: Reporter = Đăng, tạo ngày 16/12"),
  ("Duyệt bug, đặt mức ưu tiên, giao người sửa", D,
   "Đọc từng bug, đặt Priority, giao cho Trường (phía khách hàng) hoặc Phan (phía quản trị). Có giải thích 2 ca Severity khác Priority (OMNI-28: Medium nhưng High; OMNI-32: Medium nhưng Low).",
   "Jira: lịch sử chuyển NEW → ASSIGNED, bình luận [PO – Đăng] trên OMNI-28, OMNI-32"),
  ("Đưa testcase lên AIO Tests và tạo lần chạy (cycle)", D,
   "Nhập 280 testcase vào AIO Tests, chia 16 thư mục theo module; tạo cycle OMNI-CY-3 “OMNI Cycle Full Suite – 280 TC (build-1.1)” và giao ca cho 5 người theo tiền tố.",
   "AIO_Tests_OMNI_Full_Cases.csv; AIO cycleId 12"),
  ("Chạy và ghi kết quả 22 testcase Quản trị (TC_ADM)", D,
   "Ghi 22/22 ca: 12 Passed, 10 Failed; ca Failed gắn mã bug OMNI. Làm thêm “Add run” để ghi thời gian thực hiện 6 phút/ca → tổng 2h 12m.",
   "AIO dashboard 10002 (đọc 18/12)"),
  ("Điều phối vòng đời bug: lên build test, giao retest, đóng bug", D,
   "Chuyển các bug đã sửa sang PENDING RETEST (OMNI-28, 55, 22, 52); giao OMNI-28, 55 cho Nguyên retest; sau khi retest đạt thì đóng OMNI-28, OMNI-55.",
   "Jira: lịch sử OMNI-28, 55, 22, 52"),
  ("Chốt các bug không sửa (nhánh rẽ của quy trình)", D,
   "OMNI-54 REJECTED (do dữ liệu test cũ), OMNI-56 WON'T FIX (giữ nhãn tiếng Anh), OMNI-57 NOT A BUG (tái hiện 10 lần không lỗi), OMNI-10 và OMNI-51 DEFERRED sang build-1.2; đánh dấu OMNI-59 trùng OMNI-49 (chưa chuyển trạng thái DUPLICATE).",
   "Jira: bình luận [PO – Đăng] 18/12 00:31–01:41"),
  ("Phân công việc cho cả nhóm", D,
   "Viết file phân công Jira cho 5 người, lệnh ghi kết quả AIO và lệnh Add run cho từng người.",
   "GitHub commit ef71e96 (PHAN_CONG_JIRA.md); LENH_GHI_KET_QUA_AIO.md, LENH_ADD_RUN_EFFORT.md"),
  ("Dashboard và slide báo cáo", P,
   "Dashboard 10002 có 4 biểu đồ (AIO case, AIO execution, bug theo trạng thái, bug theo ưu tiên). Slide Canva 24 trang đã sửa; còn biểu đồ trang 13 và ảnh trang 18 phải cập nhật tay. Task OMNI-48 vẫn In Progress.",
   "Jira dashboard 10002; Canva"),
  ("Chạy 17 testcase chấp nhận (OMNI-41)", V,
   "Task đang In Progress; không tìm thấy kết quả 17 ca này trong Excel hay AIO.", "Jira OMNI-41"),
  ("Thử luật “người sửa không tự retest” và chụp ảnh", N,
   "Checklist trong PHAN_CONG_JIRA.md mục 14 vẫn chưa đánh dấu.", "PHAN_CONG_JIRA.md"),
 ],
 "nguyen": [
  ("Kiểm thử tĩnh: đọc đặc tả và mã nguồn", D,
   "Làm thư ký buổi review: ghi 30 phát hiện (RV_01–RV_30) và 13 câu hỏi làm rõ gửi PO. Task OMNI-35 đã Done.", "Jira OMNI-35 (bình luận 17/12 12:10); 02_ReviewLog.xlsx"),
  ("Thiết kế và rà soát 68 testcase phía khách hàng", D,
   "AUTH 18, PROD 14, CART 10, CHAT 8, UI 18 – dùng phân vùng tương đương, giá trị biên, bảng quyết định.", "04_MasterTestSuite.xlsx"),
  ("Chạy lại và xác nhận 7 bug cũ", D,
   "Chạy lại TC trên build-1.0, viết bình luận “[Nguyên – xác nhận]” kèm tên test, dữ liệu và kết quả cho OMNI-18, 26, 27, 28, 29, 33, 34.", "Jira bình luận 17/12 12:09"),
  ("Báo 3 bug mới", D,
   "OMNI-55 (giỏ hàng nhận số lượng sai kiểu), OMNI-56 (thanh menu lẫn tiếng Anh/Việt), OMNI-57 (lọc danh mục rỗng đôi khi treo). Bổ sung JSON phản hồi thực tế cho OMNI-55 và thông tin tái hiện cho OMNI-57 khi Dev yêu cầu.",
   "Jira OMNI-55, 56, 57"),
  ("Kiểm thử lại (retest) 2 bug đã sửa", D,
   "OMNI-28 (phí vận chuyển ở giỏ hàng): retest trên nhánh fix/OMNI-28, kiểm biên 499.999 / 500.000 / 500.001đ → ĐẠT. OMNI-55: retest trên nhánh fix/OMNI-55 → ĐẠT. Cả hai đã được Đăng đóng.",
   "Jira: RETEST → VERIFIED 17/12 17:45 và 19:22"),
  ("Ghi kết quả 68 ca lên AIO Tests", D, "53 Passed, 15 Failed, 0 chưa chạy; đã Add run (6h 48m).", "AIO dashboard 10002"),
  ("Báo cáo hằng ngày và tiến độ", D,
   "Viết daily report ngày 17/12 và 18/12 trong task OMNI-47; cập nhật tiến độ và đóng task OMNI-39.", "Jira OMNI-47, OMNI-39"),
  ("Tạo bộ lọc riêng cho module Giỏ hàng", D, "Bộ lọc “F7 – Module cart (Nguyên)”.", "Jira filter 10046"),
  ("Retest các bug còn lại của module", N, "OMNI-18, 26, 27, 29, 33, 34 còn OPEN, chờ Trường sửa.", "Jira"),
  ("Kiểm thử thăm dò (exploratory) Giỏ/Chat", N, "Chưa có charter/ghi chép.", "PHAN_CONG_JIRA.md mục 13"),
 ],
 "quan": [
  ("Review chéo đặc tả nghiệp vụ", D,
   "Đối chiếu đặc tả Checkout/Voucher/Admin, ghi 9 dòng review vào 02_ReviewLog.xlsx. Task OMNI-36 đã Done.", "Jira OMNI-36 (bình luận 17/12 08:46)"),
  ("Thiết kế và rà soát 80 testcase nghiệp vụ", D,
   "CHK 24, VOU 26, ORD 18, SHP 12 – giá trị biên ngưỡng miễn phí ship 500.000đ, bảng quyết định voucher, chuyển trạng thái đơn, 2 shipper cùng nhận đơn.", "04_MasterTestSuite.xlsx"),
  ("Chạy lại và xác nhận 11 bug cũ có bằng chứng", D,
   "Gọi API trên build-1.0 ngày 17/12, lưu request/response vào file JSON, viết bình luận “[Quân – xác nhận]” cho OMNI-13, 14, 19, 20, 21, 22, 23, 24, 30, 31, 32.",
   "07_Jira/bang_chung_Quan/XN_OMNI-*.json; Jira bình luận 17/12 08:44"),
  ("Báo 6 bug mới", D,
   "OMNI-49 (xóa sản phẩm làm mất dòng hàng của đơn cũ – Critical), 50, 51, 52, 53, 54.", "Jira OMNI-49 → OMNI-54"),
  ("Ghi kết quả 80 ca lên AIO Tests", D, "59 Passed, 21 Failed, 0 chưa chạy; đã Add run (8h).", "AIO dashboard 10002"),
  ("Cập nhật tiến độ trong các task", D,
   "Viết tiến độ 2 lần (17/12 và 18/12) trong OMNI-40, 42, 43, đối chiếu số Pass/Fail với Excel.", "Jira OMNI-40, 42, 43"),
  ("Giải trình OMNI-54 sau khi bị từ chối", D,
   "Đối chiếu lại: TC_VOU_014/017 đạt ở lần chạy 16/12, lần 17/12 bị lỗi do voucher TODAY trong dữ liệu đã hết hạn.", "Jira OMNI-54 bình luận 18/12 09:27"),
  ("Retest OMNI-52", P,
   "Đã bấm “Bắt đầu retest” (18/12 09:26) nhưng chưa có kết luận ĐẠT/KHÔNG ĐẠT. Code sửa chưa có trên GitHub.", "Jira OMNI-52"),
  ("Retest OMNI-22", N, "Bug ở PENDING RETEST nhưng code trên GitHub vẫn trả mã 442 → chờ Phan đẩy bản sửa.", "Jira OMNI-22; shipper.js"),
  ("Tạo bộ lọc riêng cho module Đơn hàng", D, "Bộ lọc “F7 – Module order (Quân)”.", "Jira filter 10045"),
 ],
 "truong": [
  ("Chuyển toàn bộ 280 testcase thành test tự động", D,
   "Viết khung Page Object Model + pytest + Selenium cho cả bộ 280 TC (16/12).", "GitHub commit 0d0dee0"),
  ("Dựng môi trường QA và chạy Smoke", D,
   "Chạy Backend :3000, WebAdmin :5173, WebClient :5174, nạp seed_qa.sql, chạy Smoke 8/8 ca đạt. Task OMNI-38 đã Done.", "Jira OMNI-38 bình luận 17/12 12:33"),
  ("Nhận 17 bug được giao, phân tích nguyên nhân", D,
   "Với mỗi bug: bấm “Bắt đầu sửa”, ghi bình luận nguyên nhân (file, hàm) và ước lượng thời gian sửa.", "Jira bình luận 17/12 12:24–12:30, 17:59–18:01"),
  ("Sửa 2 bug và đẩy code lên nhánh riêng", D,
   "OMNI-28: Cart.jsx tính đúng phí ship theo ngưỡng 500.000đ (nhánh fix/OMNI-28). OMNI-55: POST /cart kiểm tra số lượng là số nguyên dương (nhánh fix/OMNI-55). Cả hai đã được Nguyên retest ĐẠT và đóng.",
   "GitHub commit 4d385af, 0bb48d4"),
  ("Xử lý bug khó tái hiện OMNI-57", D,
   "Chuyển NEED MORE INFO để hỏi Nguyên; sau đó chạy tái hiện 10 lần liên tiếp (8/10 đạt, lỗi do quá tải môi trường) → PO chốt NOT A BUG.", "Jira OMNI-57"),
  ("Kiểm thử hộp trắng bằng Jest", D,
   "14 test cho POST /vouchers/apply: 11 đạt, 3 không đạt (WB_12–14 → OMNI-25). Có báo cáo coverage.", "Jira OMNI-45 bình luận 17/12 18:48; unit-tests/jest_output.txt"),
  ("Ghi kết quả 22 ca (Smoke + Hộp trắng) lên AIO", D, "19 Passed, 3 Failed; đã Add run (2h 12m).", "AIO dashboard 10002"),
  ("Gộp 2 nhánh sửa vào main", N, "fix/OMNI-28 và fix/OMNI-55 chưa merge.", "GitHub"),
  ("Sửa các bug còn lại được giao", N, "12 bug còn OPEN, trong đó 4 Critical (OMNI-11, 12, 13, 14).", "Jira"),
 ],
 "phan": [
  ("Viết script test API (bảo mật, phân quyền, CSDL)", V,
   "Excel ghi Phan là người viết script cho 164 TC API, nhưng trên GitHub không có commit đứng tên Phan (code có thể được đẩy qua tài khoản khác).", "04_MasterTestSuite.xlsx cột Tester; git log"),
  ("Nhận 17 bug được giao, phân tích nguyên nhân", D,
   "Bấm “Bắt đầu sửa”, ghi bình luận nguyên nhân + file/hàm cho các bug phía quản trị.", "Jira bình luận 18/12 01:22–01:34"),
  ("Xác nhận tái hiện các bug bảo mật", D,
   "Viết “[Phan – xác nhận]” cho OMNI-10, 11, 12, 15, 16, 17 kèm testcase và mã HTTP thực tế.", "Jira bình luận 18/12 01:36"),
  ("Báo đã sửa OMNI-22 và OMNI-52", V,
   "Đã chuyển FIXED và mô tả cách sửa trong bình luận, nhưng code sửa KHÔNG có trên GitHub (main và các nhánh).", "Jira 18/12 01:33–01:36; shipper.js, admin.js trên main"),
  ("Hoãn 10 bug sang build-1.2", D,
   "OMNI-15, 16, 19, 20, 21, 23, 24, 30, 31, 32 – mỗi bug có bình luận lý do.", "Jira 18/12 09:41"),
  ("Báo 2 bug mới", D, "OMNI-58 (mật khẩu reset cố định, lưu dạng rõ), OMNI-59 (trùng OMNI-49 – Phan tự nhận chưa tìm trùng trước khi báo).", "Jira OMNI-58, 59"),
  ("Báo cáo hằng ngày", D, "Daily report ngày 18/12 trong OMNI-47.", "Jira OMNI-47"),
  ("Ghi kết quả 88 ca lên AIO Tests", D, "Đã ghi đủ 88/88 (62 Passed, 26 Failed, 0 Not Run); effort 8h 48m.", "AIO dashboard 10002, đọc 18/12"),
  ("Sửa các bug còn OPEN", N, "OMNI-49 (Critical), 50, 53, 58, 59.", "Jira"),
 ],
}

def steps_html(mid):
    cards = []
    for n, (title, st, detail, src) in enumerate(STEPS[mid], 1):
        cards.append(f'<div class="step"><div class="step-n">{n}</div><div><div class="step-t">{e(title)} {STEP_BADGE[st]}</div>'
                     f'<div>{e(detail)}</div><div class="src">Bằng chứng: {e(src)}</div></div></div>')
    cnt = Counter(st for _, st, _, _ in STEPS[mid])
    return (f'<p>Tổng {len(STEPS[mid])} việc: <b>{cnt[D]}</b> đã xong · <b>{cnt[P]}</b> làm một phần · '
            f'<b>{cnt[N]}</b> chưa làm · <b>{cnt[V]}</b> cần xác minh.</p>' + "".join(cards))

def numbers_html(mid):
    s = stats(mid); a = AIO_SNAPSHOT[mid]
    items = [
        ("Testcase được giao trên AIO", len(member_tcs(mid))), ("Đã ghi kết quả AIO", a["passed"] + a["failed"]),
        ("Bug đã báo", s["tao_Bug"]), ("Bug báo đã sửa (FIXED)", s["fixed"]), ("Lần retest có kết luận", s["retest"]),
        ("Bình luận trên Jira", s["cm"]), ("File bằng chứng đính kèm", s["att"]), ("Commit lên GitHub", s["git"]),
    ]
    if mid == "dang":
        items[3:5] = [("Bug đã duyệt (NEW → ASSIGNED)", s["duyet"]), ("Bug đã đóng (CLOSED)", s["closed"])]
        items.insert(2, ("Epic + Task đã tạo", s["tao_Epic"] + s["tao_Task"]))
    return '<div class="kpis">' + "".join(f'<div class="kpi"><div class="v">{v}</div><div class="l">{e(l)}</div></div>' for l, v in items) + "</div>" \
           + '<p class="src">Đếm tự động từ lịch sử Jira (truy xuất 18/12/2026), số liệu AIO và git log. Bình luận và thao tác là của chính tài khoản này.</p>'

# ------------------------------------------------------------------ Jira đã cài đặt những gì (Đăng)
STATUS_VI = {
    "NEW": "Bug vừa được báo, chờ PO duyệt", "ASSIGNED": "PO đã duyệt và giao cho Dev", "OPEN": "Dev đã nhận, đang sửa",
    "NEED MORE INFO": "Dev cần người báo lỗi bổ sung thông tin", "FIXED": "Dev báo đã sửa xong", "PENDING RETEST": "Bản sửa đã lên build test, chờ Tester kiểm lại",
    "RETEST": "Tester đang kiểm thử lại", "VERIFIED": "Kiểm thử lại đạt", "CLOSED": "PO đóng bug", "REOPENED": "Kiểm thử lại không đạt / lỗi quay lại",
    "DEFERRED": "Hoãn sang bản build sau", "DUPLICATE": "Trùng bug khác", "REJECTED": "Không phải lỗi phần mềm (dữ liệu, môi trường…)",
    "NOT A BUG": "Hệ thống chạy đúng, không phải lỗi", "WON'T FIX": "Là lỗi nhưng quyết định không sửa",
}
FILTER_USE = {
    "10037": "Mỗi Tester mở để xem bug nào đang chờ mình kiểm thử lại", "10038": "Theo dõi các bug nặng chưa xong",
    "10039": "Tìm bug trùng trước khi báo mới (ví dụ chữ “voucher”)", "10040": "Bug từng bị mở lại", "10041": "Bug kết thúc mà không sửa (nhánh rẽ)",
    "10042": "Bug dự kiến sửa trong build-1.1", "10043": "Bug module Checkout", "10044": "Toàn bộ bug", "10045": "Bug module Đơn hàng (của Quân)",
    "10046": "Bug module Giỏ hàng (của Nguyên)", "10048": "Toàn bộ bug, sắp theo ưu tiên (dùng cho dashboard)",
}
FIELD_VI = {"Summary": "Tiêu đề bug", "Description": "Mô tả: bước tái hiện, kết quả thực tế, kết quả mong đợi", "Severity": "Mức độ nghiêm trọng (do Tester chọn)",
            "Environment": "Môi trường chạy (build, trình duyệt, URL)", "Fix versions": "Bug được sửa trong bản build nào", "Labels": "Nhãn module (checkout, cart, admin…)",
            "Linked Issues": "Liên kết bug ↔ bug/task (trùng, liên quan)", "Attachment": "Ảnh chụp, file JSON bằng chứng", "Sprint": "Thuộc sprint nào",
            "Parent": "Thuộc Epic nào", "Assignee": "Người đang chịu trách nhiệm", "Reporter": "Người báo lỗi", "Due date": "Hạn", "Start date": "Ngày bắt đầu",
            "Story point estimate": "Ước lượng công", "Flagged": "Cờ “đang bị chặn”"}

def aio_folders():
    path = os.path.join(BTL, "07_Jira", "AIO_Tests_OMNI_Full_Cases.csv")
    seen = {}
    for r in csv.DictReader(open(path, encoding="utf-8-sig")):
        if r.get("Key"): seen.setdefault(r["Key"], r.get("Folder", ""))
    return Counter(seen.values()), len(seen)

def jira_setup_html():
    c = CFG
    bugs = [i for i in JIRA if i["type"] == "Bug"]
    used = Counter(i["status"] for i in bugs)
    st_rows = [[st_badge(s), e(STATUS_VI.get(s, "")), used.get(s, 0)] for s in c["statuses"]]
    who = {"Duyệt và giao Dev": "Đăng (PO)", "Bắt đầu sửa": "Dev (Trường/Phan)", "Đã sửa": "Dev", "Cần thêm thông tin": "Dev", "Đã bổ sung": "Người báo lỗi",
           "Lên build test": "Đăng (PO)", "Bắt đầu retest": "Tester", "Retest đạt": "Tester (không được là người đã sửa)", "Retest không đạt": "Tester",
           "Đóng lỗi": "Đăng (PO)", "Hoãn": "PO/Dev", "Trùng lỗi": "PO/Dev", "Từ chối": "PO", "Không phải lỗi": "PO", "Không sửa": "PO",
           "Mở lại": "Tester/PO", "Giao lại": "PO", "Đưa lại kế hoạch": "PO", "Create": "Người báo lỗi"}
    tr_rows = [[e(f), f"<b>{e(n)}</b>", e(t), e(who.get(n, "")), ("🔒 Luật tách quyền: người đã bấm “Đã sửa” không được bấm nút này" if r else "")]
               for f, n, t, r in c["transitions"]]
    epics = [i for i in JIRA if i["type"] == "Epic"]; tasks = [i for i in JIRA if i["type"] == "Task"]
    folders, ncase = aio_folders()
    labels = Counter(l for i in JIRA for l in i["labels"])
    links = sum(len(i["links"]) for i in JIRA)
    tot = {k: sum(v[k] for v in AIO_SNAPSHOT.values()) for k in ("passed", "failed", "notrun")}
    return f"""
<p>Phần này liệt kê <b>những gì đã được cài đặt trên Jira</b> cho dự án, đọc trực tiếp từ Jira (chỉ đọc, 18/12/2026). Người cài đặt: Đăng (Project lead, Administrator).</p>
<h3>C1. Dự án</h3>
<div class="kv"><b>Tên / mã</b><span>{e(c['project']['name'])} / {e(c['project']['key'])}</span><b>Kiểu dự án</b><span>{e(c['project']['kind'])}</span>
<b>Người quản lý</b><span>{e(c['project']['lead'])} (vai trò Administrator)</span><b>Loại công việc</b><span>{e(', '.join(c['project']['issueTypes']))}</span>
<b>Ứng dụng cài thêm</b><span>{e(', '.join(c['apps']))}</span><b>Số công việc hiện có</b><span>{len(epics)} Epic · {len(tasks)} Task · {len(bugs)} Bug</span></div>

<h3>C2. Loại “Bug” – các trường thông tin khi báo lỗi</h3>
<p>Đã thêm trường <b>Severity</b> (mức độ nghiêm trọng: Critical / Major / Medium / Minor) để tách khỏi <b>Priority</b> (mức ưu tiên sửa: Highest / High / Medium / Low – PO đặt khi duyệt, không nằm trên màn hình tạo bug).</p>
{table(['Trường', 'Dùng để', 'Giá trị cho phép / ghi chú'], [[f'<b>{e(f)}</b>', e(FIELD_VI.get(f, '')), e(v)] for f, v in c['bugFields']])}

<h3>C3. Quy trình bug (workflow): {len(c['statuses'])} trạng thái, {len(c['transitions'])} bước chuyển</h3>
<p>Mỗi bug đi từ NEW đến CLOSED; có 6 nhánh kết thúc sớm (DEFERRED, DUPLICATE, REJECTED, NOT A BUG, WON'T FIX, NEED MORE INFO quay lại). Cột cuối là số bug đang ở trạng thái đó.</p>
{table(['Trạng thái', 'Nghĩa là', 'Số bug hiện tại'], st_rows)}
<h4>Các nút bấm (bước chuyển) và ai được bấm</h4>
{table(['Từ', 'Tên nút', 'Sang', 'Ai bấm (theo phân công)', 'Luật'], tr_rows)}
<div class="note">Theo PHAN_CONG_JIRA.md mục 15, nút “Retest không đạt” và “Mở lại” còn tự gắn nhãn <code>reopened</code>. API đọc workflow không trả chi tiết hành động này → <b>cần xác minh</b> trong Workflow editor. Hiện chưa có bug nào bị REOPENED.</div>
{diag_bug_lifecycle()}

<h3>C4. Bản build (Release / Fix version)</h3>
{table(['Bản', 'Mô tả', 'Bắt đầu', 'Phát hành', 'Trạng thái', 'Số bug gắn'], [[f'<b>{e(n)}</b>', e(d), e(s), e(r), ('✓ Đã phát hành' if rel else '○ Chưa phát hành'), sum(1 for b in bugs if n in b['fix'])] for n, d, rel, s, r in c['versions']])}

<h3>C5. Epic và Task (chia công việc)</h3>
{table(['Epic', 'Tên', 'Trạng thái', 'Số Task con'], [[jlink(x['key']), e(x['summary']), st_badge(x['status']), sum(1 for t in tasks if t['parent'] == x['key'])] for x in epics])}
{table(['Task', 'Tên', 'Người làm', 'Thuộc Epic', 'Trạng thái'], [[jlink(t['key']), e(t['summary']), e(t['assignee'] or '—'), e(t['parent'] or '—'), st_badge(t['status'])] for t in tasks])}

<h3>C6. Sprint và Board</h3>
<div class="kv"><b>Sprint</b><span>{e(c['sprint'][0])} ({e(c['sprint'][1])})</span><b>Thời gian</b><span>{e(c['sprint'][2])} → {e(c['sprint'][3])}</span><b>Mục tiêu</b><span>{e(c['sprint'][4])}</span>
<b>Board</b><span>{e(c['board']['name'])} – {len(c['board']['columns'])} cột: {e(' → '.join(c['board']['columns']))}</span></div>

<h3>C7. Nhãn và liên kết</h3>
<p>Nhãn (label) theo module đang dùng: {e(', '.join(f'{k} ({v})' for k, v in labels.most_common()))}.<br>
Kiểu liên kết có sẵn: {e(', '.join(c['linkTypes']))}. Tổng số liên kết giữa các issue: {links}.</p>

<h3>C8. Bộ lọc JQL đã lưu ({len(c['filters'])} bộ)</h3>
{table(['ID', 'Tên', 'Người tạo', 'Dùng để', 'Câu JQL'], [[f'<a href="{SITE}/issues/?filter={i}">{i}</a>', e(n), e(o), e(FILTER_USE.get(i, '')), f'<code>{e(q)}</code>'] for i, n, o, q in c['filters']])}

<h3>C9. Dashboard</h3>
{table(['ID', 'Tên', 'Các biểu đồ (gadget)'], [[f'<a href="{SITE}/jira/dashboards/{i}">{i}</a>', e(n), e(' · '.join(g))] for i, n, o, g in c['dashboards']])}
<div class="note">Dashboard 10002 đang mang tên “Nhóm 6”, trong khi slide ghi Nhóm 7 → cần thống nhất.</div>

<h3>C10. Quản lý testcase và thực thi (AIO Tests – phần “execution”)</h3>
<p>AIO Tests là ứng dụng cài trong Jira để lưu testcase và ghi kết quả chạy. Đã cài đặt như sau:</p>
<ol class="tight">
<li><b>Testcase (Cases):</b> nhập {ncase} testcase từ file <code>AIO_Tests_OMNI_Full_Cases.csv</code>. Mỗi case có: tiêu đề, mô tả, thư mục, trạng thái Published, ưu tiên, loại test, tiền điều kiện, các bước, dữ liệu, kết quả mong đợi, tag, và liên kết tới Epic (Requirements).</li>
<li><b>16 thư mục theo module:</b> {e(', '.join(f'{k} ({v})' for k, v in sorted(folders.items())))}.</li>
<li><b>Lần chạy (Cycle):</b> <a href="{AIO_CYCLE_URL}">OMNI-CY-3 “OMNI Cycle Full Suite – 280 TC (build-1.1)”</a> chứa cả 280 case. Cycle cũ cho bộ 36 case (PHAN_CONG_JIRA.md mục 5, file AIO_Tests_OMNI_Execution_Report.md) chỉ còn làm lịch sử.</li>
<li><b>Giao ca cho người chạy</b> theo tiền tố: Nguyên (AUTH, PROD, CART, CHAT, UI), Quân (CHK, VOU, ORD, SHP), Đăng (ADM), Trường (SMK, WB), Phan (SEC, RBAC, DB, NFR).</li>
<li><b>Ghi kết quả (Execution):</b> mỗi ca đặt Passed/Failed; ca Failed bấm biểu tượng con bọ để gắn mã bug OMNI. Hiện có {tot['passed']} Passed, {tot['failed']} Failed, {tot['notrun']} chưa ghi.</li>
<li><b>Add run + Estimated effort:</b> chạy thêm Run 2 và nhập thời gian để biểu đồ “Effort” có số (Đăng 6 phút/ca).</li>
<li><b>Đưa lên dashboard 10002:</b> gadget “Case Distribution” và “Execution Distribution”.</li></ol>
{table(['Người', 'Passed', 'Failed', 'Chưa ghi', 'Effort'], [[e(M[m]['name']), v['passed'], v['failed'], v['notrun'], e(v['effort'])] for m, v in AIO_SNAPSHOT.items()])}

<h3>C11. Việc cài đặt còn thiếu / cần xác minh</h3>
<ul class="tight"><li>Chưa có ảnh chứng minh luật tách quyền hoạt động (Trường thử bấm “Retest đạt” bị chặn).</li>
<li>Chưa có bug nào đi qua nhánh REOPENED và DUPLICATE (OMNI-59 đã link trùng nhưng vẫn OPEN).</li>
<li>Không đọc được quy tắc Automation for Jira qua REST → cần xác minh trong mục Automation của dự án.</li>
<li>Release build-1.1 chưa phát hành; Round 2 chưa ghi trên AIO.</li></ul>
"""

def story_sections(mid):
    m = M[mid]
    toc = [("a1", "A. Tóm tắt: đã làm được gì"), ("a2", "B. Các bước đã làm"), ("a3", "B2. Nhật ký theo ngày")]
    h = [f"""<section id="a1"><h2>A. Tóm tắt dễ hiểu: {e(m['name'])} đã làm được gì</h2>
<p><b>Vai trò:</b> {e(m['role'])}.</p>{numbers_html(mid)}</section>
<section id="a2"><h2>B. Các bước đã làm (theo thứ tự)</h2>
<p>Mỗi bước ghi rõ: làm gì, kết quả ra sao, bằng chứng ở đâu. Nhãn trạng thái: ✓ đã xong, ◐ làm một phần, ○ chưa làm, ? cần xác minh.</p>{steps_html(mid)}</section>
<section id="a3"><h2>B2. Nhật ký chi tiết theo ngày</h2>
<p>Liệt kê tự động mọi thao tác của tài khoản {e(m['jira'])} trên Jira (tạo issue, chuyển trạng thái, giao việc, đặt ưu tiên, bình luận, đính kèm) và commit GitHub. Thao tác giống nhau liền nhau được gộp một dòng. Bấm vào từng ngày để mở/đóng. AIO Tests không cho xuất nhật ký nên không có trong bảng này.</p>
{diary_html(mid)}</section>"""]
    if mid == "dang":
        toc.append(("a4", "C. Jira đã cài đặt những gì"))
        h.append(f'<section id="a4"><h2>C. Jira đã cài đặt những gì</h2>{jira_setup_html()}</section>')
    return toc, "".join(h)

CSS += r"""
.step{display:grid;grid-template-columns:34px 1fr;gap:10px;border:1px solid var(--line);border-radius:8px;padding:10px 12px;margin:8px 0;background:#fff}
.step-n{width:30px;height:30px;border-radius:50%;background:var(--ink);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700}
.step-t{font-weight:700;margin-bottom:3px}.quote{color:#374151;font-style:italic;font-size:13px}
table.diary td:first-child{white-space:nowrap;width:90px}table.diary td:nth-child(2){width:70px}
.divider{margin:28px 0 14px;padding:8px 14px;background:#1b2232;color:#fff;border-radius:6px;font-weight:700;letter-spacing:.3px}
h4{margin:14px 0 6px;font-size:14.5px}
@media print{.divider{background:#fff;color:#000;border:2px solid #000}.step{page-break-inside:avoid}}
"""

def leader_who_did_what():
    rows = []
    for mid in ORDER:
        st = STEPS[mid]; c = Counter(x[1] for x in st)
        done = "".join(f"<li>{e(t)}</li>" for t, s_, _, _ in st if s_ == D)
        left = "".join(f"<li>{STEP_BADGE[s_]} {e(t)}</li>" for t, s_, _, _ in st if s_ != D)
        rows.append([f'<a href="{M[mid]["file"]}"><b>{e(M[mid]["name"])}</b></a><br><span class="src">{e(M[mid]["role"])}</span>',
                     f"{c[D]}/{len(st)}", f"<ul class='tight'>{done}</ul>", f"<ul class='tight'>{left or '<li>—</li>'}</ul>"])
    return ('<section id="l0"><h2>0. Ai đã làm được gì (tóm tắt dễ hiểu)</h2>'
            '<p>Mỗi dòng là một thành viên. Bấm tên để xem các bước chi tiết và nhật ký theo ngày.</p>'
            + table(["Thành viên", "Việc xong", "Đã làm được", "Còn lại / cần xác minh"], rows) + '</section>')
