# HƯỚNG DẪN CẤU HÌNH JIRA CLOUD & BỘ LỌC JQL (GĐ7)

**Space:** Team-managed Scrum · **Key:** `OMNI` · **Thành viên:** Đăng (Admin/PO), Nguyên (Tester), Quân (Tester), Trường (Dev/Auto), Phan (Dev/Auto)

---

## 1. Cấu trúc Epic & Task (Khối 1–2)
Tạo 9 Epic:
1. `Static Review`
2. `Test Plan & Env`
3. `Auth & Catalog & Cart`
4. `Checkout & Voucher & VIP`
5. `Orders & Shipper`
6. `Admin Portal`
7. `Security & RBAC`
8. `Automation`
9. `Reporting`

## 2. Cấu hình Work Type Bug & Releases (Khối 3)
- Thêm custom field **Severity** (Dropdown: `Critical`, `Major`, `Medium`, `Minor`).
- Kéo trường **Environment** vào màn hình tạo/sửa Bug (ví dụ: `QA · build-1.0 · Chrome 13x / Windows 11`).
- Bật **Releases** và tạo version `build-1.0`, `build-1.1`.

## 3. Workflow Bug 15 trạng thái & 18 Transition (Khối 4–6)
> **Quan trọng:** KHÔNG tick *Allow transitions from any status*.

- **To Do (xám):** `NEW`, `ASSIGNED`, `REOPENED`, `NEED MORE INFO`, `DEFERRED`
- **In Progress (xanh dương):** `OPEN`, `FIXED`, `PENDING RETEST`, `RETEST`, `VERIFIED`
- **Done (xanh lá):** `CLOSED`, `DUPLICATE`, `REJECTED`, `NOT A BUG`, `WON'T FIX`

**18 Transitions:**
- Luồng chính: `NEW → ASSIGNED` (*Duyệt và giao Dev*) → `OPEN` (*Bắt đầu sửa*) → `FIXED` (*Đã sửa*) → `PENDING RETEST` (*Lên build test*) → `RETEST` (*Bắt đầu retest*) → `VERIFIED` (*Retest đạt*) → `CLOSED` (*Đóng lỗi*)
- Vòng lặp: `RETEST → REOPENED` (*Retest không đạt*), `CLOSED → REOPENED` (*Mở lại*), `REOPENED → ASSIGNED` (*Giao lại*)
- Nhánh rẽ từ `OPEN`: `NEED MORE INFO` (*Cần thêm thông tin*), `DEFERRED` (*Hoãn*), `DUPLICATE` (*Trùng lỗi*), `REJECTED` (*Từ chối*), `NOT A BUG` (*Không phải lỗi*), `WON'T FIX` (*Không sửa*)
- Quay lại: `NEED MORE INFO → OPEN` (*Đã bổ sung*), `DEFERRED → ASSIGNED` (*Đưa lại kế hoạch*)

**Rules bắt buộc:**
- Trên transition *Retest đạt* (`RETEST → VERIFIED`): thêm **Restrict** chặn người đã thực hiện `OPEN → FIXED` (Dev không tự retest).
- Trên transition *Retest không đạt* và *Mở lại*: thêm **Perform action** gắn label `reopened`.

## 4. Board 8 cột (Khối 7)
Cột: `To Do` | `ASSIGNED` | `In Progress` | `NEED MORE INFO` | `FIXED` | `RETEST` | `DEFERRED` | `Done` (không để trạng thái nào trong *Hidden statuses*).

## 5. 7 Bộ lọc JQL lưu & chia sẻ cho nhóm

```jql
-- F1: Chờ tôi retest
project = OMNI AND type = Bug AND status = "PENDING RETEST" AND assignee = currentUser()

-- F2: Critical/Major chưa xong
project = OMNI AND type = Bug AND statusCategory != Done AND Severity in (Critical, Major) ORDER BY created ASC

-- F3: Tìm trùng trước khi báo (thay từ khóa)
project = OMNI AND type = Bug AND summary ~ "voucher" AND statusCategory != Done

-- F4: Lỗi từng bị mở lại
project = OMNI AND type = Bug AND (status WAS "REOPENED" OR labels = reopened)

-- F5: Kết thúc mà không sửa
project = OMNI AND type = Bug AND status in (DUPLICATE, REJECTED, "NOT A BUG", "WON'T FIX")

-- F6: Sửa trong build-1.1
project = OMNI AND type = Bug AND fixVersion = "build-1.1"

-- F7: Lỗi theo module checkout
project = OMNI AND type = Bug AND labels = checkout
```

## 6. Dashboard Gadgets
- **Filter Results** (dùng bộ lọc `F2`)
- **Two Dimensional Filter Statistics** (`Severity × Status` và `Labels × Status`)
- **Pie Chart** theo `Labels` (module)
- **Created vs Resolved** (hoặc bảng thống kê theo Status)
