# -*- coding: utf-8 -*-
"""Sinh 5 trang HTML hướng dẫn công việc Jira cho từng thành viên Nhóm 6.
Chạy:  python _build.py   (nội dung từng người nằm trong people.py)
"""
import html, json, os, re
from people import PEOPLE, SNAPSHOT_TIME, SITE

HERE = os.path.dirname(os.path.abspath(__file__))
E = html.escape

# ---------------------------------------------------------------- workflow
STATES = {
    # id: (label, x, y, category)
    "NEW": ("NEW", 11, 150, "todo"), "ASSIGNED": ("ASSIGNED", 151, 150, "todo"),
    "OPEN": ("OPEN", 291, 150, "prog"), "FIXED": ("FIXED", 431, 150, "prog"),
    "PR": ("PENDING RETEST", 571, 150, "prog"), "RETEST": ("RETEST", 711, 150, "prog"),
    "VERIFIED": ("VERIFIED", 851, 150, "prog"), "CLOSED": ("CLOSED", 991, 150, "done"),
    "REOPENED": ("REOPENED", 851, 30, "todo"),
    "NMI": ("NEED MORE INFO", 11, 310, "todo"), "DEF": ("DEFERRED", 151, 310, "todo"),
    "DUP": ("DUPLICATE", 431, 310, "done"), "REJ": ("REJECTED", 571, 310, "done"),
    "NAB": ("NOT A BUG", 711, 310, "done"), "WF": ("WON'T FIX", 851, 310, "done"),
}
W, H = 118, 44
# id, from, to, tên transition, ai bấm (mã người), path (None = auto)
TRANS = [
    ("t1", "NEW", "ASSIGNED", "Duyệt và giao Dev", "dang"),
    ("t2", "ASSIGNED", "OPEN", "Bắt đầu sửa", "truong phan"),
    ("t3", "OPEN", "FIXED", "Đã sửa", "truong phan"),
    ("t4", "FIXED", "PR", "Lên build test", "dang"),
    ("t5", "PR", "RETEST", "Bắt đầu retest", "nguyen quan phan"),
    ("t6", "RETEST", "VERIFIED", "Retest đạt", "nguyen quan phan"),
    ("t7", "VERIFIED", "CLOSED", "Đóng lỗi", "dang"),
    ("t8", "RETEST", "REOPENED", "Retest không đạt", "nguyen quan phan"),
    ("t9", "CLOSED", "REOPENED", "Mở lại", "dang"),
    ("t10", "REOPENED", "ASSIGNED", "Giao lại", "dang"),
    ("t11", "OPEN", "NMI", "Cần thêm thông tin", "truong phan"),
    ("t12", "OPEN", "DEF", "Hoãn", "dang"),
    ("t13", "OPEN", "DUP", "Trùng lỗi", "dang"),
    ("t14", "OPEN", "REJ", "Từ chối", "dang"),
    ("t15", "OPEN", "NAB", "Không phải lỗi", "dang"),
    ("t16", "OPEN", "WF", "Không sửa", "dang"),
    ("t17", "NMI", "OPEN", "Đã bổ sung", "nguyen quan phan"),
    ("t18", "DEF", "ASSIGNED", "Đưa lại kế hoạch", "dang"),
]
WHO_LABEL = {"dang": "Đăng (PO)", "truong phan": "Dev được giao (Trường / Phan)",
             "nguyen quan phan": "Tester báo lỗi (Nguyên / Quân / Phan)"}


def c(sid):
    _, x, y, _ = STATES[sid]
    return x + W / 2, y + H / 2


def path_for(tid, a, b):
    ax, ay = c(a); bx, by = c(b)
    if tid == "t8":   # RETEST -> REOPENED (lên trên)
        return f"M{ax},{ay-H/2} C{ax},{ay-70} {bx-40},{by+30} {bx-30},{by+H/2}"
    if tid == "t9":   # CLOSED -> REOPENED
        return f"M{ax},{ay-H/2} C{ax},{ay-60} {bx+80},{by} {bx+W/2},{by}"
    if tid == "t17":  # NMI -> OPEN (nét đứt, vòng về)
        return f"M{ax+20},{ay-H/2} C{ax+40},{250} {bx-60},{240} {bx-30},{by+H/2}"
    if tid == "t18":  # DEF -> ASSIGNED
        return f"M{ax-15},{ay-H/2} L{bx-15},{by+H/2}"
    if a == "OPEN" and b in ("NMI", "DEF", "DUP", "REJ", "NAB", "WF"):
        return f"M{ax},{ay+H/2} C{ax},{250} {bx},{240} {bx+ (10 if b=='DEF' else 0)},{by-H/2}"
    # đường thẳng ngang
    return f"M{ax+W/2},{ay} L{bx-W/2},{by}"


def workflow_svg(pid):
    out = ['<svg viewBox="0 0 1120 380" class="wf" role="img" aria-label="Sơ đồ workflow bug 15 trạng thái, 18 transition">',
           '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10z" fill="#9aa3b2"/></marker>'
           '<marker id="arm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10z" fill="#E4682F"/></marker></defs>']
    for tid, a, b, name, who in TRANS:
        if tid == "t10":
            ax, ay = c("REOPENED"); bx, by = c("ASSIGNED")
            d = f"M{ax-W/2},{ay} L{bx},{ay} L{bx},{by-H/2}"
        else:
            d = path_for(tid, a, b)
        mine = pid in who.split()
        dash = ' stroke-dasharray="5 4"' if tid in ("t17", "t18", "t10", "t9") else ""
        out.append(f'<path d="{d}" class="tr{" mine" if mine else ""}" marker-end="url(#{"arm" if mine else "ar"})"{dash}><title>{E(name)} – {E(WHO_LABEL[who])}</title></path>')
    for sid, (label, x, y, cat) in STATES.items():
        out.append(f'<g class="st {cat}"><rect x="{x}" y="{y}" width="{W}" height="{H}" rx="9"/>'
                   f'<text x="{x+W/2}" y="{y+H/2+4}" text-anchor="middle">{E(label)}</text></g>')
    # nhãn transition chính
    labels = [(220+0, 140, "Duyệt"), (360, 140, "Bắt đầu sửa"), (500, 140, "Đã sửa"), (640, 140, "Lên build"),
              (780, 140, "Bắt đầu retest"), (920, 140, "Retest đạt"), (1060, 140, "Đóng")]
    for x, y, t in labels:
        out.append(f'<text x="{x-70}" y="{y+5}" class="tl" text-anchor="middle">{E(t)}</text>')
    out.append('<text x="560" y="372" class="tl" text-anchor="middle">6 nhánh rẽ chỉ đi ra từ OPEN · nét đứt = quay lại</text>')
    out.append('</svg>')
    return "\n".join(out)


def trans_table(pid):
    rows = []
    for tid, a, b, name, who in TRANS:
        mine = pid in who.split()
        tag = "<span class='pill me'>Bạn bấm</span>" if mine else ""
        rows.append(f'<tr class="{"mine" if mine else ""}"><td><b>{E(name)}</b></td><td>{E(STATES[a][0])} → {E(STATES[b][0])}</td>'
                    f'<td>{E(WHO_LABEL[who])}</td><td>{tag}</td></tr>')
    return ('<div class="tw"><table class="tbl"><thead><tr><th>Nút (transition)</th><th>Từ → Đến</th><th>Ai bấm</th><th></th></tr></thead><tbody>'
            + "".join(rows) + "</tbody></table></div>")


# ---------------------------------------------------------------- team flow
FLOW = [
    ("1", "Chạy test, thấy lỗi", "Tester chạy test case, kết quả khác mong đợi → tìm trùng (F3) → tạo Bug ở NEW.", "nguyen quan phan", "NEW"),
    ("2", "Duyệt & giao", "PO đọc bug, đặt Priority, chọn Dev, bấm “Duyệt và giao Dev”.", "dang", "ASSIGNED"),
    ("3", "Nhận & sửa", "Dev bấm “Bắt đầu sửa”, sửa code trên nhánh fix/OMNI-xx, comment, bấm “Đã sửa”.", "truong phan", "OPEN → FIXED"),
    ("4", "Lên build", "PO gắn Fix version build-1.1, bấm “Lên build test”, đổi Assignee sang người retest.", "dang", "PENDING RETEST"),
    ("5", "Retest", "Người báo lỗi (không phải người sửa) chạy lại TC: đạt → VERIFIED, không đạt → REOPENED.", "nguyen quan phan", "RETEST → VERIFIED"),
    ("6", "Đóng", "PO kiểm tra comment bằng chứng rồi bấm “Đóng lỗi”.", "dang", "CLOSED"),
]


def team_flow(pid):
    cards = []
    for n, t, d, who, st in FLOW:
        mine = pid in who.split()
        cards.append(f'<div class="fc{" mine" if mine else ""}"><div class="fn">{n}</div><div class="ft">{E(t)}</div>'
                     f'<div class="fs">{E(st)}</div><p>{E(d)}</p><div class="fw">{E(WHO_LABEL[who])}</div>'
                     f'{"<span class=pill me>Bạn</span>" if mine else ""}</div>')
    return '<div class="flow">' + '<div class="arrow">›</div>'.join(cards) + "</div>"


# ---------------------------------------------------------------- render
STATUS_BADGE = {"done": ("Đã xong", "b-done"), "now": ("Làm ngay", "b-now"), "wait": ("Chờ người khác", "b-wait"),
                "later": ("Cuối Sprint", "b-later")}
STATE_CLASS = lambda s: ("s-done" if s in ("CLOSED", "DUPLICATE", "REJECTED", "NOT A BUG", "WON'T FIX", "Done")
                         else "s-todo" if s in ("NEW", "ASSIGNED", "REOPENED", "NEED MORE INFO", "DEFERRED", "To Do")
                         else "s-prog")


def md(s):
    """Rất nhỏ: `code`, **đậm**, [text](url)."""
    s = E(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    return s


def render_step(i, st, pid):
    label, cls = STATUS_BADGE[st["status"]]
    parts = [f'<details class="step {st["status"]}" id="b{i}"{" open" if st["status"] == "now" else ""}>',
             f'<summary><span class="sn">{i}</span><span class="stt">{md(st["title"])}</span><span class="badge {cls}">{label}</span></summary>',
             '<div class="sb">']
    if st.get("why"):
        parts.append(f'<p class="why"><b>Vì sao:</b> {md(st["why"])}</p>')
    if st.get("where"):
        parts.append(f'<div class="where"><span>Mở ở đâu</span><div>{md(st["where"])}</div></div>')
    if st.get("do"):
        parts.append('<ol class="do">' + "".join(f"<li>{md(x)}</li>" for x in st["do"]) + "</ol>")
    if st.get("table"):
        head, rows = st["table"]
        parts.append('<div class="tw"><table class="tbl"><thead><tr>' + "".join(f"<th>{md(h)}</th>" for h in head) + "</tr></thead><tbody>"
                     + "".join("<tr>" + "".join(f"<td>{md(str(c_))}</td>" for c_ in r) + "</tr>" for r in rows) + "</tbody></table></div>")
    if st.get("code"):
        title, body = st["code"]
        parts.append(f'<div class="copy code"><div class="ch"><span>{md(title)}</span><button type="button" class="cp">Sao chép</button></div><pre>{E(body)}</pre></div>')
    for w in st.get("write", []):
        title, body = w
        parts.append(f'<div class="copy"><div class="ch"><span>{md(title)}</span><button type="button" class="cp">Sao chép</button></div><pre>{E(body)}</pre></div>')
    if st.get("note"):
        parts.append(f'<p class="note">{md(st["note"])}</p>')
    if st.get("done"):
        parts.append(f'<p class="ok"><b>Xong khi:</b> {md(st["done"])}</p>')
    parts.append("</div></details>")
    return "\n".join(parts)


def render_places(places):
    out = ['<div class="places">']
    for name, icon, desc, how, url in places:
        link = f'<a class="go" href="{E(url)}" target="_blank" rel="noopener">Mở ↗</a>' if url else ""
        out.append(f'<div class="pl"><div class="pi">{icon}</div><div><div class="pn">{E(name)} {link}</div>'
                   f'<p>{md(desc)}</p><p class="ph">{md(how)}</p></div></div>')
    out.append("</div>")
    return "\n".join(out)


def render_issues(issues):
    rows = []
    for key, title, status, role, nxt in issues:
        rows.append(f'<tr><td><a href="{SITE}/browse/{key}" target="_blank" rel="noopener"><b>{key}</b></a></td><td>{md(title)}</td>'
                    f'<td><span class="sx {STATE_CLASS(status)}">{E(status)}</span></td><td>{md(role)}</td><td>{md(nxt)}</td></tr>')
    return ('<div class="tw"><table class="tbl iss"><thead><tr><th>Mã</th><th>Nội dung</th><th>Trạng thái</th><th>Vai bạn</th><th>Việc tiếp theo</th></tr></thead><tbody>'
            + "".join(rows) + "</tbody></table></div>")


def nav(pid):
    items = []
    for p in PEOPLE:
        cls = "on" if p["id"] == pid else ""
        items.append(f'<a class="{cls}" href="{p["file"]}">{E(p["short"])}</a>')
    return "".join(items)


CSS = open(os.path.join(HERE, "style.css"), encoding="utf-8").read()
JS = open(os.path.join(HERE, "app.js"), encoding="utf-8").read()


def page(p):
    pid = p["id"]
    steps = "\n".join(render_step(i + 1, s, pid) for i, s in enumerate(p["steps"]))
    n_now = sum(1 for s in p["steps"] if s["status"] == "now")
    n_done = sum(1 for s in p["steps"] if s["status"] == "done")
    n_wait = sum(1 for s in p["steps"] if s["status"] in ("wait", "later"))
    check = "".join(f'<label class="ck"><input type="checkbox" data-k="{pid}-{i}"><span>{md(x)}</span></label>' for i, x in enumerate(p["evidence"]))
    faq = "".join(f'<details class="faq"><summary>{md(q)}</summary><p>{md(a)}</p></details>' for q, a in p["faq"])
    chips = "".join(f"<span class='chip'>{E(m)}</span>" for m in p["modules"])
    toc = [("vai", "1. Bạn là ai trong nhóm"), ("luong", "2. Luồng làm việc chung"), ("mo", "3. Mở Jira ra thế nào"),
           ("wf", "4. Workflow: nút nào của bạn"), ("viec", "5. Việc cần làm, theo thứ tự"), ("issue", "6. Issue của bạn (17/12)"),
           ("nop", "7. Bằng chứng phải nộp"), ("hoi", "8. Hỏi nhanh")]
    toc_html = "".join(f'<a href="#{a}">{E(t)}</a>' for a, t in toc)
    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(p['name'])} – Hướng dẫn công việc Jira · Nhóm 6 OmniMart</title>
<style>{CSS}</style></head>
<body style="--accent:{p['color']}">
<header class="top"><div class="brand">Nhóm 6 · INT1401 · Kiểm thử OmniMart</div><nav class="people">{nav(pid)}</nav></header>
<section class="hero">
  <div class="av">{E(p['initial'])}</div>
  <div class="hx">
    <div class="eyebrow">Hướng dẫn công việc trên Jira OMNI</div>
    <h1>{E(p['name'])}</h1>
    <div class="role">{E(p['role'])}</div>
    <div class="chips">{chips}</div>
    <p class="lead">{md(p['summary'])}</p>
  </div>
  <div class="kpi"><div><b>{n_done}</b><span>bước đã xong</span></div><div class="hot"><b>{n_now}</b><span>làm ngay</span></div><div><b>{n_wait}</b><span>chờ / cuối Sprint</span></div></div>
</section>
<div class="wrap">
<aside class="toc"><div class="tt">Mục lục</div>{toc_html}<div class="prog"><div class="pt">Bằng chứng đã có</div><div class="bar"><i id="pbar"></i></div><div id="ptxt" class="pv">0/0</div></div></aside>
<main>
<section id="vai"><h2>1. Bạn là ai trong nhóm</h2>
<div class="two"><div class="card"><h3>Việc chính</h3><ul>{''.join(f'<li>{md(x)}</li>' for x in p['duties'])}</ul></div>
<div class="card"><h3>Không được làm</h3><ul class="no">{''.join(f'<li>{md(x)}</li>' for x in p['donts'])}</ul></div></div>
<p class="note">{md(p['grading'])}</p></section>

<section id="luong"><h2>2. Luồng làm việc chung của cả nhóm</h2>
<p>Một bug đi qua 6 bước và 3 kiểu người. Ô có viền màu là chỗ bạn tham gia.</p>
{team_flow(pid)}
<p class="note">Quy tắc tách quyền: <b>người bấm “Đã sửa” không được bấm “Retest đạt”</b>. Jira tự chặn nút này (luật Restrict trên workflow), nên người sửa và người retest luôn là hai người khác nhau.</p>
</section>

<section id="mo"><h2>3. Mở Jira ra thế nào</h2>
<ol class="do big">
<li>Vào <a href="{SITE}" target="_blank" rel="noopener">{SITE.replace('https://','')}</a> và đăng nhập bằng <b>tài khoản của chính bạn</b> (email đã được mời vào nhóm). Không dùng chung tài khoản: cô chấm theo tên người trong lịch sử issue.</li>
<li>Thanh bên trái → <b>Spaces</b> (hoặc Projects) → chọn <b>OMNI</b>. Nếu chưa thấy, mở thẳng link Board ở dưới.</li>
<li>Các chỗ bạn sẽ dùng:</li></ol>
{render_places(p['places'])}
<div class="card how"><h3>Thao tác gốc, dùng ở mọi bước</h3>
<div class="three">
<div><h4>Chuyển trạng thái một bug</h4><ol><li>Mở bug (bấm mã OMNI-xx).</li><li>Bấm nút trạng thái ngay dưới tiêu đề (ví dụ <code>OPEN ▾</code>).</li><li>Chọn đúng <b>tên nút</b> (ví dụ “Đã sửa”). Chỉ hiện các nút hợp lệ từ trạng thái hiện tại.</li><li>Viết comment giải thích ngay sau đó.</li></ol></div>
<div><h4>Viết comment</h4><ol><li>Kéo xuống cuối bug → ô <b>Add a comment</b>.</li><li>Dán mẫu ở mục 5, sửa phần trong &lt;…&gt;.</li><li>Kéo thả ảnh/JSON vào ô comment để đính kèm.</li><li>Bấm <b>Save</b>.</li></ol></div>
<div><h4>Sửa một trường</h4><ol><li>Cột phải của bug: <b>Assignee, Priority, Severity, Labels, Fix versions, Sprint, Parent</b>.</li><li>Bấm vào giá trị → chọn → tự lưu.</li><li>Mọi thay đổi ghi vào tab <b>History</b> kèm tên bạn.</li></ol></div>
</div></div>
</section>

<section id="wf"><h2>4. Workflow 15 trạng thái: nút nào là của bạn</h2>
<p>Mũi tên <span class="mk">màu cam</span> là nút bạn bấm. Rê chuột lên mũi tên để xem tên nút. Xám = To Do, xanh dương = In Progress, xanh lá = Done.</p>
<div class="svgbox">{workflow_svg(pid)}</div>
<details class="faq"><summary>Xem bảng đủ 18 nút và ai bấm</summary>{trans_table(pid)}</details>
</section>

<section id="viec"><h2>5. Việc cần làm, theo thứ tự</h2>
<p>Bấm vào từng bước để mở. Bước <span class="badge b-now">Làm ngay</span> đang mở sẵn. Trạng thái tính đến {E(SNAPSHOT_TIME)}.</p>
<div class="filt"><button data-f="all" class="on">Tất cả</button><button data-f="now">Làm ngay</button><button data-f="wait">Chờ</button><button data-f="done">Đã xong</button></div>
{steps}
</section>

<section id="issue"><h2>6. Issue của bạn trên Jira</h2>
<p>Lấy trực tiếp từ Jira lúc {E(SNAPSHOT_TIME)}. Bấm mã để mở bug.</p>
{render_issues(p['issues'])}
</section>

<section id="nop"><h2>7. Bằng chứng phải nộp</h2>
<p>Tick khi đã chụp xong. Trình duyệt tự nhớ, mở lại vẫn còn. Ảnh lưu vào <code>07_Jira/bang_chung_{E(p['folder'])}/</code>.</p>
<div class="cks">{check}</div>
</section>

<section id="hoi"><h2>8. Hỏi nhanh</h2>{faq}</section>
<footer>Sinh từ <code>07_Jira/huong_dan_html/_build.py</code> theo <code>PHAN_CONG_JIRA.md</code> và Jira OMNI. Sửa nội dung trong <code>people.py</code> rồi chạy lại.</footer>
</main></div>
<script>{JS}</script>
</body></html>"""


if __name__ == "__main__":
    for p in PEOPLE:
        with open(os.path.join(HERE, p["file"]), "w", encoding="utf-8") as f:
            f.write(page(p))
        print("wrote", p["file"])
