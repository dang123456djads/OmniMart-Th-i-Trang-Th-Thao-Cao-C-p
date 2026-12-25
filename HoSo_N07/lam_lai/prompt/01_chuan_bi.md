# 01. Chuẩn bị

**Ai:** mọi người làm phần B. Đăng làm thêm phần A. **Khi nào:** ngay bây giờ, không phải chờ ai.

## Phần A. Đăng chốt cấu hình với nhóm

Hỏi ý kiến nhóm rồi dán prompt này và trả lời từng câu.

```text
Đọc HoSo_N07/lam_lai/prompt/QUY_TAC_CHUNG.md và làm đúng các quy tắc trong đó.
Đọc prompt/cau_hinh.md và phần câu hỏi ở cuối 02_yeu_cau.md. Với mỗi ô còn CHƯA CHỐT, trừ ô Khoá space mới, hỏi tôi từng câu một:
nêu câu hỏi, đề xuất đang có, và các ca bị ảnh hưởng. Tôi trả lời thì ghi vào cau_hinh.md. Không tự chốt thay tôi.
Nhóm chốt khác đề xuất thì liệt kê thẻ nào trong KICH_BAN_NHOM_07.md và dòng nào trong chay/ket_qua_*.md phải sửa, của ai, chưa sửa ngay.
Xong hết thì ghi "Đã chốt cấu hình" vào cột Ghi chú ở dòng Bước 1 của chay/tien_do_Dang.md.
```

## Phần B. Mọi người chuẩn bị máy

**Bạn làm tay:**

1. Lấy bản mới nhất: `git pull --rebase --autostash`.
2. Tạo tệp khai báo tên, chạy đúng một dòng của mình tại thư mục gốc của project.

```powershell
Set-Content -Encoding UTF8 HoSo_N07\toi.local.md "HO_TEN: Đặng Hải Đăng"
```

```powershell
Set-Content -Encoding UTF8 HoSo_N07\toi.local.md "HO_TEN: Lê Quang Trường"
```

```powershell
Set-Content -Encoding UTF8 HoSo_N07\toi.local.md "HO_TEN: Hà Doãn Quân"
```

```powershell
Set-Content -Encoding UTF8 HoSo_N07\toi.local.md "HO_TEN: Trương Nguyễn Chí Nguyên"
```

```powershell
Set-Content -Encoding UTF8 HoSo_N07\toi.local.md "HO_TEN: Nguyễn Phan Anh"
```

3. Nối AI với Jira bằng tài khoản của chính bạn, chọn đúng cách của công cụ bạn dùng. Trình duyệt hỏi thì tự đăng nhập Atlassian và cho phép truy cập site nhom6dacntt. Không dán mật khẩu hay token vào khung chat.

   Ứng dụng Claude trên máy tính: vào Settings, Connectors, chọn Atlassian, bấm Connect.

   Claude Code dòng lệnh: chạy lệnh dưới tại thư mục gốc của project, mở Claude Code, gõ `/mcp`, chọn atlassian rồi đăng nhập.

```powershell
claude mcp add --transport http atlassian https://mcp.atlassian.com/v2/mcp
```

   VS Code với Copilot: tạo tệp `.vscode/mcp.json` có nội dung dưới, mở tệp và bấm Start phía trên dòng atlassian. Không đưa tệp này lên git.

```json
{
  "servers": {
    "atlassian": { "type": "http", "url": "https://mcp.atlassian.com/v2/mcp" }
  }
}
```

   Công cụ khác như Antigravity: thêm một MCP server với địa chỉ https://mcp.atlassian.com/v2/mcp trong phần cài đặt MCP. Không nối được thì dùng một trong ba cách trên.

Không cần cài hay chạy trang web, vì kết quả đã có sẵn.

```text
Đọc HoSo_N07/lam_lai/prompt/QUY_TAC_CHUNG.md và làm đúng các quy tắc trong đó.
1. Đọc HoSo_N07/toi.local.md, cho tôi biết tôi là ai, phụ trách cụm nào, bao nhiêu ca, bao nhiêu bug.
2. Kiểm tra tài khoản Jira đang kết nối có đúng là tôi không. Chỉ đọc, không tạo gì trên Jira.
3. Đúng thì sửa dòng Bước 1 trong chay/tien_do_<Tên>.md của tôi thành Xong và ghi ngày. Còn thiếu gì thì ghi Đang làm và ghi chỗ thiếu vào Ghi chú.
4. Báo tôi bước tiếp theo.
```

**Xong khi:** AI nhận đúng tên bạn và đúng tài khoản Jira. Đẩy lên git theo mục 5 của `README.md`.
