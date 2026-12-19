# Sổ tay thực hiện Hồ sơ kiểm thử INT1401 – Nhóm 07 – OmniMart

> Phiên bản 3.0 · cập nhật 2026-12-19.
> Sổ tay này hướng dẫn **từng thao tác**: lệnh PowerShell và prompt AI đều **dán nguyên văn**, không phải sửa biến.
> Kết quả của hồ sơ ghi vào **Jira**. Không dùng tệp Excel/Word của bộ mẫu (chỉ để tham khảo).

---

## Mục lục

**PHẦN A – BẮT ĐẦU Ở ĐÂY**
- [A1. Bức tranh trong 1 phút](#a1-bức-tranh-trong-1-phút)
- [A2. Lộ trình và ai làm gì](#a2-lộ-trình-và-ai-làm-gì)
- [A3. Ba quy ước giúp prompt dán được nguyên văn](#a3-ba-quy-ước-giúp-prompt-dán-được-nguyên-văn)
- [A4. Năm prompt dùng chung (dùng ở mọi bước)](#a4-năm-prompt-dùng-chung-dùng-ở-mọi-bước)

**PHẦN B – GIAI ĐOẠN 0: DỰNG THƯ MỤC, MÔI TRƯỜNG, JIRA**
- [G0.1 Trưởng nhóm tạo thư mục làm việc chung](#g01-trưởng-nhóm-tạo-thư-mục-làm-việc-chung)
- [G0.2 Mỗi thành viên lấy thư mục về máy](#g02-mỗi-thành-viên-lấy-thư-mục-về-máy)
- [G0.3 Mỗi thành viên dựng CSDL Supabase riêng](#g03-mỗi-thành-viên-dựng-csdl-supabase-riêng)
- [G0.4 Chạy hệ thống OmniMart](#g04-chạy-hệ-thống-omnimart)
- [G0.5 Buổi chốt cấu hình nhóm (30 phút)](#g05-buổi-chốt-cấu-hình-nhóm-30-phút)
- [G0.6 Dựng Jira](#g06-dựng-jira)
- [G0.7 Kết nối AI agent với Jira](#g07-kết-nối-ai-agent-với-jira)
- [G0.8 Thay đổi cấu hình giữa kỳ](#g08-thay-đổi-cấu-hình-giữa-kỳ)

**PHẦN C – CÁC BƯỚC LÀM HỒ SƠ (B1 → B16)**
- [B1](#b1-thông-tin-hệ-thống-epic-cụm-nhật-ký-quyết-định) · [B2](#b2-khám-phá-hệ-thống-và-đặc-tả-yêu-cầu) · [B3](#b3-kế-hoạch-kiểm-thử-và-rủi-ro) · [B4](#b4-kịch-bản-kiểm-thử) · [B5](#b5-phân-tích-đầu-vào-bảng-quyết-định-chuyển-trạng-thái) · [B6](#b6-ca-kiểm-thử-hộp-đen) · [B7](#b7-hộp-trắng-bằng-jest) · [B8](#b8-dữ-liệu-kiểm-thử) · [B9](#b9-thủ-tục-chạy) · [B10](#b10-thực-thi-lượt-l1) · [B11](#b11-báo-cáo-lỗi) · [B12](#b12-kiểm-thử-tự-động-selenium-python-page-object) · [B13](#b13-chỉ-số-và-cập-nhật-rủi-ro) · [B14](#b14-ma-trận-truy-vết) · [B15](#b15-báo-cáo-tổng-kết) · [B16](#b16-rà-soát-cuối)

**PHẦN D – THAM CHIẾU**
- [D1. Quyết định đã chốt và căn cứ](#d1-quyết-định-đã-chốt-và-căn-cứ)
- [D2. Hệ thống OmniMart: phạm vi, endpoint, luật nghiệp vụ](#d2-hệ-thống-omnimart-phạm-vi-endpoint-luật-nghiệp-vụ)
- [D3. Mô hình dữ liệu Jira](#d3-mô-hình-dữ-liệu-jira)
- [D4. Khó khăn khi dùng Jira](#d4-khó-khăn-khi-dùng-jira)
- [D5. Quy tắc chung cho AI (QUY TẮC CHUNG)](#d5-quy-tắc-chung-cho-ai-quy-tắc-chung)
- [D6. Danh sách giá trị chọn](#d6-danh-sách-giá-trị-chọn)
- [D7. Giả thuyết kiểm thử rút ra từ mã nguồn](#d7-giả-thuyết-kiểm-thử-rút-ra-từ-mã-nguồn)
- [D8. Xử lý sự cố thường gặp](#d8-xử-lý-sự-cố-thường-gặp)
- [D9. Cổng rà soát cuối](#d9-cổng-rà-soát-cuối)

---

# PHẦN A – BẮT ĐẦU Ở ĐÂY

## A1. Bức tranh trong 1 phút

- **Kiểm thử cái gì:** OmniMart – web khách hàng (WebClient), web quản trị + cổng shipper (WebAdmin), và backend API mà hai web gọi. **Không** kiểm thử Mobile App.
- **Ra sản phẩm gì:** yêu cầu (YC), user story (US), kế hoạch, kịch bản, ca kiểm thử, kết quả chạy, báo cáo lỗi, kiểm thử tự động (Selenium Python + Jest hộp trắng), chỉ số, ma trận truy vết, báo cáo tổng kết.
- **Ghi ở đâu:** **Jira** (mỗi loại sản phẩm là một loại work item – [D3](#d3-mô-hình-dữ-liệu-jira)). Mã tự động để trong thư mục làm việc (git).
- **Làm bằng cách nào:** mỗi bước có **prompt soạn** → AI viết **bản nháp** trong `HoSo_N07/nhap/` → **người khác rà soát** (Prompt R) → **đẩy lên Jira** (Prompt J-PUSH, bạn bấm đồng ý).
- **Không làm:** không sửa lỗi, không chạy lại sau sửa (chỉ một lượt chạy L1).

Sơ đồ:

```text
GIAI ĐOẠN 0 (1–2 ngày)          GIAI ĐOẠN 1 (phân tích)     GIAI ĐOẠN 2 (thiết kế)              GIAI ĐOẠN 3 (thực thi)          GIAI ĐOẠN 4 (kết thúc)
G0.1 thư mục chung              B1 thông tin, Epic cụm      B4 kịch bản                         B9 thủ tục                      B13 chỉ số
G0.2 lấy về máy                 B2 khám phá, YC, US, đặc tả B5 phân tích đầu vào                B10 chạy L1                     B14 truy vết
G0.3 Supabase riêng             B3 kế hoạch + rủi ro        B6 ca kiểm thử                      B11 báo lỗi                     B15 tổng kết
G0.4 chạy hệ thống                                          B7 hộp trắng (Jest)                 B12 Selenium (chạy lặp)         B16 rà soát cuối
G0.5 chốt cấu hình nhóm                                     B8 dữ liệu
G0.6 dựng Jira                                              B12 Selenium (viết mã)
G0.7 nối AI ↔ Jira
G0.8 đổi cấu hình (khi cần)
```

## A2. Lộ trình và ai làm gì

Phân công dưới đây là **đề xuất**, nhóm chốt ở [G0.5](#g05-buổi-chốt-cấu-hình-nhóm-30-phút) bằng cách sửa tệp `HoSo_N07/cau_hinh_nhom.md`.

| Thành viên | Cụm đứng tên (đề xuất) | Việc thêm |
|---|---|---|
| Đặng Hải Đăng (trưởng nhóm, chủ space Jira) | C5 Vòng đời đơn hàng | G0.1, G0.5, G0.6–G0.7 (dựng và quản trị Jira), B3, B16 |
| Lê Quang Trường (Test Lead) | C1 Tài khoản & phân quyền | B9, B11 (duyệt lỗi), B15 |
| Trương Nguyễn Chí Nguyên | C3 Giỏ hàng & đặt hàng | B1, B2d (chủ biên đặc tả, kiểm US toàn nhóm), B14 |
| Hà Doãn Quân | C2 Sản phẩm, danh mục, yêu thích; C4 Voucher | B12 Selenium |
| Nguyễn Phan Anh | C6 VIP, C7 Đánh giá & chat hỗ trợ | B7 hộp trắng, B13 chỉ số |

| Bước | Ai | Bắt đầu khi | Xong khi |
|---|---|---|---|
| G0.1 | Trưởng nhóm | Ngay | Thư mục `Kiem-thu-N07` có trên GitHub |
| G0.2–G0.4 | Mọi người | Sau G0.1 | Đăng nhập được `customer@gmail.com` trên web của chính mình |
| G0.5 | Cả nhóm (họp) | Sau G0.2 | `cau_hinh_nhom.md` không còn ô `CHƯA CHỐT` |
| G0.6–G0.7 | Đăng (chủ space) (+ Trường) | Sau G0.5 | Prompt J-PRE báo "ĐỦ ĐIỀU KIỆN" |
| G0.8 | Đăng (Trường rà soát) | Mỗi khi sửa cấu hình sau G0.5 | Jira và sổ tay khớp cấu hình mới; nhóm đã được báo |
| B1 | Nguyên | Sau G0.7 | Epic C1–C7, DOC-00, DOC-01 có trên Jira |
| B2 | Mỗi người – cụm mình (B2a–B2c); Nguyên gộp (B2d) | Sau B1 | YC và Story của cụm (theo backlog `cau_hinh_nhom.md` mục 9.2) có trên Jira; tổng ≥ 30 YC |
| B3 | Đăng | Sau B2 | DOC-03 Kế hoạch + RR có trên Jira |
| B4 → B6 | Mỗi người – cụm mình | Sau B3 | TC của cụm có trên Jira; tổng ≥ 60 TC |
| B7 | Phan Anh | Sau B3 | WB-F có số đo phủ thật |
| B8 | Mỗi người – cụm mình | Sau B6 | DL liên kết TC |
| B9 | Trường | Sau B8 | DOC-04 Thủ tục |
| B10 | Mọi người chạy ca được giao | Sau B9 | Mọi TC có Lần chạy L1 |
| B11 | Người phát hiện; Trường duyệt | Trong/sau B10 | Mọi ca Không đạt có Bug (hoặc lý do) |
| B12 | Quân | Viết mã sau B6; chạy lặp sau G0.4 | KBA có số lần chạy/đạt thật |
| B13 → B16 | Phan Anh (B13), Nguyên (B14), Trường (B15), Đăng (B16) | Sau B10–B12 | D9 đạt hết |

Cân bằng tải: mỗi người 1–2 cụm + 2–3 việc thêm. Đăng giữ việc "cửa vào – cửa ra" (dựng Jira, kế hoạch, rà soát cuối); Trường là Test Lead (thủ tục chạy, duyệt lỗi, tổng kết) nên chỉ đứng tên C1; Nguyên chỉ có 1 cụm nên nhận thêm các bước tổng hợp tài liệu (B1, B2d, B14). Số User Story theo backlog (`cau_hinh_nhom.md` mục 9): Trường 5, Quân 8 (nhiều Story nhỏ), Nguyên 4, Đăng 6, Phan Anh 6.

## A3. Ba quy ước giúp prompt dán được nguyên văn

Prompt trong sổ tay **không có chỗ phải sửa**. AI tự lấy thông tin từ 3 nơi:

**1. `HoSo_N07/toi.local.md` – bạn là ai** (mỗi người một tệp trên máy mình, không đẩy lên git). Tạo ở G0.2.

**2. `HoSo_N07/cau_hinh_nhom.md` – cấu hình chung của nhóm** (cụm, dải mã, ngày, bộ hàm, ngưỡng). Chốt ở G0.5. `HoSo_N07/jira/jira_config.md` – cấu hình Jira, chốt ở G0.6.

**3. Đầu mỗi bản nháp có khối trạng thái**, AI đọc để biết việc gì đang chờ:

```text
---
buoc: B4
cum: C3
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: CHO_RA_SOAT      # NHAP → CHO_RA_SOAT → (CAN_SUA → CHO_RA_SOAT) → DAT → DA_DAY_JIRA
nguoi_ra_soat:
---
```

Bản nháp đặt ở `HoSo_N07/nhap/<Cụm>/<Bước>_<tên>.md` (VD `HoSo_N07/nhap/C3/B4_kich_ban.md`); việc chung của nhóm đặt ở `HoSo_N07/nhap/CHUNG/`.

**Hệ mã nghiệp vụ theo cụm** (không bao giờ trùng giữa các người, không phải đánh số lại):

| Cụm | YC | LN | NV | KB | PT | TC | DL | BUG |
|---|---|---|---|---|---|---|---|---|
| C1 | YC-101… | LN-101… | NV-101… | KB-101… | PT-101… | TC-101… | DL-101… | BUG-101… |
| C2 | YC-201… | … | … | … | … | TC-201… | … | BUG-201… |
| C3…C7 | YC-301… → YC-701… | | | | | TC-301… → TC-701… | | BUG-301… → BUG-701… |
| Chung | — | — | — | — | — | TC-000 (khởi động) | DL-001… | — |

Mã khác: user story `US-101…` theo dải cụm giống YC (C3 → `US-301`, `US-302`…), phiên khám phá `P-C3-1`, kịch bản tự động `KBA-01…`, hàm hộp trắng `WB-F01…`, rủi ro `RR-01…`, tài liệu `DOC-00…`. Summary trên Jira luôn bắt đầu bằng mã trong ngoặc vuông, VD `[TC-312] Đặt hàng tổng sau VIP 500.000đ được miễn phí ship`. Lỗi trong bản nháp ghi mã tạm `BUG-3??`; J-PUSH cấp số thật khi đẩy (tránh hai người trùng số).

**Đồng bộ với nhóm** – chạy sau mỗi lần AI viết/sửa bản nháp (trong thư mục `Kiem-thu-N07`):

```powershell
git pull --rebase
git add HoSo_N07
git commit -m "Cap nhat ban nhap"
git push
```

## A4. Năm prompt dùng chung (dùng ở mọi bước)

### Prompt 00 – Tôi nên làm gì tiếp?

Dùng bất cứ lúc nào không biết bước tiếp theo.

```text
Đọc testing-deliverables-workflow-v2.md (phần A2, A3, PHẦN C), HoSo_N07/toi.local.md, HoSo_N07/cau_hinh_nhom.md,
khối trạng thái đầu mọi tệp trong HoSo_N07/nhap/ và (nếu có) HoSo_N07/jira/snapshot/latest/.
Cho tôi biết:
1. Tôi là ai, đứng tên cụm nào, có việc thêm gì.
2. Bước nào của tôi đã xong (có bản nháp DA_DAY_JIRA hoặc dữ liệu đã có trên Jira), bước nào đang dở.
3. Bản nháp nào của người khác đang CHO_RA_SOAT mà tôi có thể rà soát.
4. Bản nháp nào của tôi đang CAN_SUA hoặc DAT (chờ đẩy Jira).
5. Việc tiếp theo tôi nên làm: tên bước + tên prompt trong sổ tay + điều kiện chờ (nếu bước trước chưa xong thì nói rõ chờ ai).
Chỉ đọc, không sửa tệp nào. Trả lời ngắn gọn bằng tiếng Việt.
```

### Prompt R – Rà soát bản nháp của người khác

```text
Đọc HoSo_N07/toi.local.md (tôi là người rà soát) và QUY TẮC CHUNG ở mục D5 của testing-deliverables-workflow-v2.md.
Tìm trong HoSo_N07/nhap/ mọi bản nháp có trang_thai: CHO_RA_SOAT và nguoi_viet KHÁC tôi. Nếu có nhiều, liệt kê và rà
bản cũ nhất trước. Với bản nháp đó:
1. Đọc mục "Xong khi" và "Nghiệm thu" của bước tương ứng (trường buoc) trong testing-deliverables-workflow-v2.md.
2. Kiểm từng mục theo 5 tiêu chí: (1) đúng căn cứ, không bịa – mở lại nguồn được trích (file:dòng, README, CNPM) để xác nhận;
   (2) rõ ràng, người khác làm lại được; (3) không trùng (kể cả với dữ liệu trong HoSo_N07/jira/snapshot/latest/);
   (4) đủ biên, ngoại lệ, luồng thay thế, phân quyền; (5) đúng khuôn, đúng hệ mã A3, giá trị chọn đúng D6, truy vết được về YC.
3. Kiểm phạm vi: không có nội dung Mobile App (mục D2).
4. Ghi kết quả vào tệp cùng thư mục, cùng tên thêm hậu tố _ra_soat.md: bảng | Mã | Tiêu chí | Vấn đề | Đề xuất sửa |
   Phải sửa/Nên sửa |, cuối cùng kết luận DAT hoặc CAN_SUA.
5. Chỉ sửa khối trạng thái của bản nháp: trang_thai = DAT hoặc CAN_SUA; nguoi_ra_soat = tên tôi. KHÔNG sửa nội dung.
```

### Prompt S – Sửa bản nháp theo góp ý

```text
Đọc HoSo_N07/toi.local.md và QUY TẮC CHUNG (mục D5 của testing-deliverables-workflow-v2.md).
Tìm trong HoSo_N07/nhap/ bản nháp có nguoi_viet là tôi và trang_thai: CAN_SUA. Với từng bản:
1. Đọc tệp _ra_soat.md tương ứng. Sửa mọi mục "Phải sửa"; với mục "Nên sửa" thì sửa hoặc ghi lý do không sửa ngay dưới mục đó
   trong tệp _ra_soat.md.
2. Cuối bản nháp thêm mục "Lịch sử sửa" (ngày, nội dung sửa).
3. Đặt trang_thai = CHO_RA_SOAT.
Báo lại danh sách thay đổi.
```

### Prompt J-PULL – Lấy dữ liệu mới nhất từ Jira

```text
Đọc HoSo_N07/jira/jira_config.md và mục D3 của testing-deliverables-workflow-v2.md. Chỉ dùng thao tác ĐỌC trên Jira.
Với MỌI work type trong D3, chạy JQL: project = <khoá space trong jira_config.md> AND type = "<tên work type>"
và lấy: khoá, Summary, Description, Status, Assignee, Parent, Labels, các trường tuỳ chỉnh liệt kê trong jira_config.md,
liên kết (issuelinks), tên tệp đính kèm, ngày tạo.
Ghi đè thư mục HoSo_N07/jira/snapshot/latest/ (mỗi work type một tệp JSON) và cập nhật HoSo_N07/jira/id_map.json
(mã nghiệp vụ trong ngoặc vuông của Summary → khoá Jira).
Báo: số work item mỗi loại; Summary thiếu mã nghiệp vụ; mã nghiệp vụ bị trùng.
```

### Prompt J-PUSH – Đẩy bản nháp đã duyệt lên Jira

```text
Đọc HoSo_N07/toi.local.md, HoSo_N07/jira/jira_config.md, mục D3 và D5 của testing-deliverables-workflow-v2.md.
1. Chạy Prompt J-PULL (chỉ đọc) để có dữ liệu Jira mới nhất.
2. Tìm trong HoSo_N07/nhap/ các bản nháp có trang_thai: DAT và (nguoi_viet là tôi HOẶC cum thuộc cụm tôi đứng tên).
3. Với các bản đó, lập BẢN XEM TRƯỚC: | Hành động (tạo/sửa/liên kết/đính kèm/chuyển trạng thái) | Mã nghiệp vụ | Work type |
   Summary | Trường = giá trị | Parent | Liên kết tới | Tệp đính kèm |. Mã đã có trên Jira → hành động "sửa", không tạo trùng.
   Mã tạm dạng BUG-3?? → cấp số tiếp theo chưa dùng trong cụm (theo id_map.json).
   Đếm tổng số thao tác.
4. DỪNG và hỏi tôi: "Đồng ý thực hiện N thao tác trên space <khoá>?". Chỉ làm tiếp khi tôi trả lời đồng ý trong khung chat.
5. Thực hiện theo thứ tự: tạo/sửa work item → cập nhật id_map.json → liên kết → đính kèm → chuyển trạng thái.
   Nội dung dài đưa vào Description theo khuôn của bước; bảng phải hiển thị được trên Jira (nếu không chuyển được bảng thì dùng danh sách).
6. Ghi mỗi thao tác vào HoSo_N07/jira/nhat_ky.md (thời gian, người, thao tác, mã, khoá, kết quả).
7. Đặt trang_thai = DA_DAY_JIRA cho bản nháp đã đẩy xong; thay mã tạm bằng mã thật trong bản nháp.
8. Lỗi 401/403/404/trường không tồn tại/giá trị không hợp lệ/429: dừng, báo nguyên văn thông báo lỗi, không tự đổi cấu hình.
Không xoá work item. Không ghi token ra tệp.
```

---

# PHẦN B – GIAI ĐOẠN 0: DỰNG THƯ MỤC, MÔI TRƯỜNG, JIRA

## G0.1 Trưởng nhóm tạo thư mục làm việc chung

**Ai:** Đặng Hải Đăng. **Một lần.**

**Bước 1 – Tạo repo trống trên GitHub** (trên web): github.com → **New repository** → tên `Kiem-thu-N07` → chọn **Private** → **không** tick README/.gitignore → Create. Vào **Settings → Collaborators** mời 4 thành viên. Chép địa chỉ dạng `https://github.com/<tài-khoản>/Kiem-thu-N07.git`.

**Bước 2 – Tạo thư mục sạch từ thư mục hiện tại** (PowerShell). Lệnh chỉ chép các phần cần, bỏ `node_modules`, `.env`, tài liệu cũ, skill AI cũ:

```powershell
$SRC = "$HOME\Desktop\Kiểm Thử\GitClone\Kiểm thử version 2"
$DST = "$HOME\Desktop\Kiem-thu-N07"
New-Item -ItemType Directory -Force $DST | Out-Null
robocopy "$SRC\OmniMart_BTL-main" "$DST\OmniMart_BTL-main" /E /XD node_modules .expo dist build coverage /XF .env /NFL /NDL /NJH
robocopy "$SRC\SlideLyThuyet" "$DST\SlideLyThuyet" /E /NFL /NDL /NJH
robocopy "$SRC\input-materials" "$DST\input-materials" /E /NFL /NDL /NJH
Copy-Item "$SRC\testing-deliverables-workflow-v2.md" $DST
Set-Location $DST
Get-ChildItem
```

Kết quả mong đợi: thấy 3 thư mục `OmniMart_BTL-main`, `SlideLyThuyet`, `input-materials` và tệp `testing-deliverables-workflow-v2.md`. **Không** chép `.agents/`, `.copilot-tracking/`, `docs/`, `qa-knowledge/`, `BAO_CAO_TONG_HOP_…md` (tài liệu cũ, AI sẽ đọc nhầm).

**Bước 3 – Tạo `.gitignore`:**

```powershell
@'
node_modules/
.venv/
__pycache__/
.pytest_cache/
.env
.env.*
!.env.example
coverage/
dist/
.expo/
HoSo_N07/toi.local.md
HoSo_N07/jira/snapshot/
HoSo_N07/jira/id_map.json
HoSo_N07/kichban_tu_dong/selenium/bao_cao/
'@ | Set-Content -Encoding UTF8 .gitignore
```

**Bước 4 – Mở thư mục bằng AI agent và dán Prompt G0 (tạo khung hồ sơ):**

Mở VS Code: `code .` (hoặc mở Claude Code trong thư mục này). Dán:

```text
Bạn đang ở thư mục gốc Kiem-thu-N07. Đọc testing-deliverables-workflow-v2.md, đặc biệt A2, A3, G0.5, G0.6 và D3.
Tạo đúng các thư mục và tệp sau (không tạo gì khác, không sửa mã OmniMart):
1. Thư mục: HoSo_N07/nhap/CHUNG, HoSo_N07/nhap/C1 … HoSo_N07/nhap/C7, HoSo_N07/jira/tools, HoSo_N07/jira/snapshot,
   HoSo_N07/bang_chung, HoSo_N07/kichban_tu_dong/selenium. Mỗi thư mục rỗng đặt tệp .gitkeep.
2. HoSo_N07/cau_hinh_nhom.md: chép NGUYÊN VĂN khối mẫu "cau_hinh_nhom.md" trong mục G0.5.
3. HoSo_N07/jira/jira_config.md: chép NGUYÊN VĂN khối mẫu "jira_config.md" trong mục G0.6.
4. HoSo_N07/jira/nhat_ky.md: chỉ có dòng tiêu đề "# Nhật ký ghi Jira".
5. HoSo_N07/README.md: 10 dòng giải thích các thư mục trên và nhắc đọc testing-deliverables-workflow-v2.md phần A.
Sau đó liệt kê cây thư mục HoSo_N07.
```

**Bước 5 – Đẩy lên GitHub** (thay địa chỉ repo ở dòng `git remote add` bằng địa chỉ đã chép ở Bước 1):

```powershell
git init -b main
git add .
git commit -m "Khoi tao thu muc ho so kiem thu N07"
git remote add origin https://github.com/<tài-khoản>/Kiem-thu-N07.git
git push -u origin main
```

**Xong khi:** trang GitHub của repo thấy `HoSo_N07/`, `OmniMart_BTL-main/`, `testing-deliverables-workflow-v2.md`, **không** thấy `.env`, `node_modules`.

## G0.2 Mỗi thành viên lấy thư mục về máy

**Ai:** cả 5 người (trưởng nhóm bỏ qua lệnh clone).

**Bước 1 – Kiểm tra phần mềm:**

```powershell
git --version
node -v
npm -v
python --version
```

Yêu cầu: Node **≥ 20.19** (Vite 8 của WebClient/WebAdmin cần; khuyên Node 22 LTS), Python **≥ 3.10**, có Chrome hoặc Edge. Thiếu gì cài từ trang chính thức (nodejs.org, python.org – tick "Add python.exe to PATH").

**Bước 2 – Lấy repo** (địa chỉ repo do trưởng nhóm gửi):

```powershell
Set-Location "$HOME\Desktop"
git clone https://github.com/<tài-khoản>/Kiem-thu-N07.git
Set-Location Kiem-thu-N07
```

**Bước 3 – Khai báo bạn là ai.** Chạy **đúng một dòng** của bạn:

```powershell
Set-Content -Encoding UTF8 HoSo_N07\toi.local.md "HO_TEN: Đặng Hải Đăng"
```
```powershell
Set-Content -Encoding UTF8 HoSo_N07\toi.local.md "HO_TEN: Lê Quang Trường"
```
```powershell
Set-Content -Encoding UTF8 HoSo_N07\toi.local.md "HO_TEN: Trương Nguyễn Chí Nguyên"
```
```powershell
Set-Content -Encoding UTF8 HoSo_N07\toi.local.md "HO_TEN: Hà Doãn Quân"
```
```powershell
Set-Content -Encoding UTF8 HoSo_N07\toi.local.md "HO_TEN: Nguyễn Phan Anh"
```

**Bước 4 – Kiểm tra AI agent đọc được:** mở agent trong thư mục `Kiem-thu-N07` và dán [Prompt 00](#prompt-00--tôi-nên-làm-gì-tiếp). Agent phải nói đúng tên bạn.

## G0.3 Mỗi thành viên dựng CSDL Supabase riêng

**Vì sao mỗi người một CSDL:** tệp `seed_qa.sql` **xoá sạch đơn hàng, giỏ, đánh giá** mỗi lần chạy. Dùng chung một CSDL thì người này reset sẽ xoá dữ liệu người khác đang test. Gói Free của Supabase cho mỗi tài khoản tạo 2 project.

**Bước 1 – Tạo project:** supabase.com → đăng nhập → **New project** → tên `omnimart-test-<tên bạn>` → đặt mật khẩu CSDL (tự giữ) → Region gần nhất (Singapore) → Create. Chờ project sẵn sàng.

**Bước 2 – Tạo bảng và dữ liệu.** Mỗi lệnh dưới đây **chép nội dung một tệp SQL vào clipboard**; sau mỗi lệnh, vào Supabase → **SQL Editor** → **New query** → dán (Ctrl+V) → **Run**. Làm đúng thứ tự:

```powershell
Get-Content -Raw -Encoding UTF8 "OmniMart_BTL-main\MobileApp\backend\supabase\migrations\20261215000000_init_schema.sql" | Set-Clipboard
```
```powershell
Get-Content -Raw -Encoding UTF8 "OmniMart_BTL-main\MobileApp\backend\supabase\seed.sql" | Set-Clipboard
```
```powershell
Get-Content -Raw -Encoding UTF8 "OmniMart_BTL-main\MobileApp\backend\supabase\seed_qa.sql" | Set-Clipboard
```

Kết quả mong đợi: mỗi lần Run báo "Success". Phần cuối `seed_qa.sql` (mục 8 "Kiểm tra nhanh") in bảng kết quả để đối chiếu với cột ghi chú bên phải.

**Bước 2b – Cấp quyền bảng cho backend** (bắt buộc với project Supabase mới: migration không có lệnh GRANT, thiếu bước này backend nhận lỗi "permission denied" và đăng nhập báo "User not found"). Dán vào SQL Editor → Run:

```sql
grant usage on schema public to service_role;
grant all on all tables in schema public to service_role;
grant all on all sequences in schema public to service_role;
grant execute on all functions in schema public to service_role;
alter default privileges in schema public grant all on tables to service_role;
alter default privileges in schema public grant all on sequences to service_role;
```

Chỉ cấp cho `service_role` (khoá backend dùng); không cấp cho `anon`/`authenticated`.

**Bước 3 – Tạo tệp `.env` cho backend:**

```powershell
Copy-Item "OmniMart_BTL-main\MobileApp\backend\.env.example" "OmniMart_BTL-main\MobileApp\backend\.env"
notepad "OmniMart_BTL-main\MobileApp\backend\.env"
```

Điền trong Notepad rồi lưu:
- `SUPABASE_URL` = Supabase → **Project Settings → API** → Project URL.
- `SUPABASE_KEY` = khoá **service_role** (bí mật) ở cùng trang – **không** dùng anon key (ghi chú trong `.env.example`).
- `JWT_SECRET` = một chuỗi dài ngẫu nhiên. Tạo bằng: `[Convert]::ToBase64String((1..48 | ForEach-Object {Get-Random -Max 256}))`
- `PORT=3000` giữ nguyên.

`.env` **không bao giờ** đẩy lên git (đã có trong `.gitignore`), không dán vào prompt, không chụp màn hình.

**Reset dữ liệu trước mỗi buổi chạy kiểm thử:** chạy lại lệnh chép `seed_qa.sql` ở Bước 2 rồi Run trong SQL Editor.

## G0.4 Chạy hệ thống OmniMart

Mở **3 cửa sổ PowerShell**, mỗi cửa sổ `cd` vào thư mục `Kiem-thu-N07` rồi chạy một khối. Lần đầu cần `npm install` (vài phút); các lần sau bỏ dòng `npm install`.

Cửa sổ 1 – Backend (cổng 3000):

```powershell
Set-Location OmniMart_BTL-main\MobileApp\backend
npm install
npm run dev
```

Cửa sổ 2 – WebAdmin (cổng 5173). Cờ `--strictPort` để cổng **luôn cố định** (Vite mặc định tự đổi cổng nếu bị chiếm):

```powershell
Set-Location OmniMart_BTL-main\WebAdmin
npm install
npm run dev -- --port 5173 --strictPort
```

Cửa sổ 3 – WebClient (cổng 5174):

```powershell
Set-Location OmniMart_BTL-main\WebClient
npm install
npm run dev -- --port 5174 --strictPort
```

**Kiểm tra (TC-000 khởi động)** – mở cửa sổ thứ 4:

```powershell
Invoke-RestMethod http://localhost:3000/home | Out-Null; "Backend OK"
$body = @{ email = "customer@gmail.com"; password = "123456" } | ConvertTo-Json
$r = Invoke-RestMethod -Method Post -Uri http://localhost:3000/auth/login -ContentType "application/json" -Body $body
"Dang nhap API OK, vai tro: " + $r.user.role
Start-Process http://localhost:5174
Start-Process http://localhost:5173
```

Mong đợi: in "Backend OK", "Dang nhap API OK, vai tro: customer"; trình duyệt mở 2 trang. Đăng nhập thử `customer@gmail.com` / `123456` ở trang 5174 và `dang@gmail.com` / `123456` ở trang 5173. Lỗi → xem [D8](#d8-xử-lý-sự-cố-thường-gặp).

## G0.5 Buổi chốt cấu hình nhóm (30 phút)

**Ai:** cả nhóm, trưởng nhóm sửa tệp `HoSo_N07/cau_hinh_nhom.md` trong lúc họp rồi đẩy git. Mọi ô `CHƯA CHỐT` phải được thay bằng giá trị. Mẫu dưới đây đã điền sẵn **đề xuất** – đồng ý thì giữ nguyên, không đồng ý thì sửa.

```markdown
# Cấu hình nhóm 07 – OmniMart

## 1. Thành viên và cụm
| Họ tên | Cụm đứng tên | Việc thêm |
|---|---|---|
| Đặng Hải Đăng | C5 | Trưởng nhóm, chủ space Jira (G0.6–G0.7); B3, B16 |
| Lê Quang Trường | C1 | Test Lead; B9; duyệt lỗi B11; B15 |
| Trương Nguyễn Chí Nguyên | C3 | B1; chủ biên đặc tả B2d; B14 |
| Hà Doãn Quân | C2, C4 | Selenium B12 |
| Nguyễn Phan Anh | C6, C7 | Hộp trắng B7; chỉ số B13 |

## 2. Cụm chức năng (phạm vi: trang web + endpoint – xem mục D2 sổ tay)
| Cụm | Tên | Phạm vi |
|---|---|---|
| C1 | Tài khoản & phân quyền | Đăng nhập, đăng ký, hồ sơ, ảnh đại diện (/auth, /user/profile, /user/upload-avatar); quản lý người dùng, khoá, đổi vai (/admin/users); chặn customer vào WebAdmin |
| C2 | Sản phẩm, danh mục, yêu thích | Trang chủ, chi tiết, danh mục, yêu thích (/home, /products, /favorites); quản trị sản phẩm/biến thể/danh mục (/admin/products, /admin/variants, /admin/categories) |
| C3 | Giỏ hàng & đặt hàng | Giỏ hàng (localStorage), trang thanh toán, địa chỉ, phí ship, đặt hàng (/addresses, /checkout) |
| C4 | Voucher | /vouchers/list, /vouchers/apply, quản trị voucher (/admin/vouchers) |
| C5 | Vòng đời đơn hàng | Lịch sử/chi tiết/huỷ đơn (/orders), quản trị đơn và dashboard (/admin/orders, /admin/dashboard), cổng shipper (/shipper/*) |
| C6 | VIP | Nâng VIP (/user/upgrade-vip), giá VIP trên trang sản phẩm và thanh toán |
| C7 | Đánh giá & chat hỗ trợ | /reviews, /chat/support/* |

## 3. Kỳ kiểm thử
- Ngày bắt đầu: CHƯA CHỐT
- Ngày nộp: CHƯA CHỐT
- Mốc: B3 xong trước CHƯA CHỐT · B6 xong trước CHƯA CHỐT · B10 xong trước CHƯA CHỐT

## 4. Mức tin cậy của yêu cầu
- README / Báo cáo CNPM ghi rõ → Có tài liệu
- Chỉ đọc được từ mã nguồn → Phỏng đoán
- Đã quan sát trên hệ thống chạy ≥ 1 lần → Suy ra từ hành vi
- Đã thử lặp có chủ đích ≥ 2 lần → Đã kiểm chứng

## 5. Tiêu chuẩn của kế hoạch
- Bắt đầu chạy: TC-000 đạt và DOC-03 Kế hoạch đã được cả nhóm duyệt
- Tạm dừng: TC-000 không đạt, hoặc > 30% số ca đã chạy là Bị chặn
- Hoàn thành: 100% ca ưu tiên Cao đã chạy; ≥ 95% tổng ca đã chạy; 100% ca Không đạt có Bug hoặc lý do; mọi Bug Nghiêm trọng có bằng chứng và được Test Lead xác nhận; phủ nhánh trung bình bộ hàm ≥ 80%

## 6. Bộ hàm hộp trắng (Jest)
| Mã | Hàm | Tệp |
|---|---|---|
| WB-F01 | POST /vouchers/apply | MobileApp/backend/src/routes/vouchers.js |
| WB-F02 | POST /checkout | MobileApp/backend/src/routes/checkout.js |
| WB-F03 | PUT /shipper/orders/:id/claim | MobileApp/backend/src/routes/shipper.js |
| WB-F04 | PUT /shipper/orders/:id/complete | MobileApp/backend/src/routes/shipper.js |
| WB-F05 | PUT /orders/:id/status | MobileApp/backend/src/routes/orders.js |

## 7. Selenium
- Ngôn ngữ: Python + pytest + Selenium WebDriver, mẫu Page Object
- Trình duyệt chạy: Chrome
- Số lần chạy lặp mỗi kịch bản để kết luận ổn định: 5
- Báo cáo: --junitxml (không thêm plugin)

## 8. Giờ làm ngoài thời gian chạy (tính chỉ số lỗi/giờ)
- Tổng giờ ước lượng ngoài sổ Jira: CHƯA CHỐT (điền ở B13)

## 9. User Story (bắt buộc theo yêu cầu giảng viên)

### 9.1 Quy tắc
- Tổ chức: Epic = cụm C1–C7 (đơn vị phân công); Story = một mục tiêu của một vai (hoặc một nhóm vai có cùng quyền, VD "admin/thủ kho"),
  Parent = Epic cụm. Không tạo Story theo vai ("Admin") hay theo thuộc tính chất lượng ("Bảo mật").
- Mẫu câu: "Là <vai>, tôi muốn <hành động trên web>, để <lợi ích>"
- Tiêu chí chấp nhận (AC): 3–6 AC mỗi Story, dạng Cho trước/Khi/Thì, đánh mã <mã US>-AC<n> (VD US-303-AC2), mỗi AC trích YC-xxx hoặc LN-xxx.
  Mỗi Story phải có: ≥ 1 AC luồng chính; ≥ 1 AC biên/lỗi; ≥ 1 AC phân quyền (vai không được phép hoặc chưa đăng nhập bị chặn).
- Mỗi YC loại Chức năng, Luật nghiệp vụ, Giao diện, Bảo mật và phân quyền thuộc ≥ 1 Story; YC Phi chức năng gắn vào Story hoặc để riêng.
- Backlog 9.2 là điểm xuất phát rút từ mã nguồn. Ở B2c được: sửa câu chữ, gộp, tách, thêm, bỏ – mỗi thay đổi ghi lý do. Không viết Story
  cho chức năng ở 9.3.
- Story point: không dùng (nhóm kiểm thử, không phát triển).

### 9.2 Backlog Story ban đầu (28 Story)
| Epic | Mã | Story (Là … tôi muốn …) | Trang / endpoint | Giả thuyết D7 |
|---|---|---|---|---|
| C1 | US-101 | Khách đăng ký tài khoản | /signup · POST /auth/register | H-12, H-13 |
| C1 | US-102 | Người dùng đăng nhập WebClient/WebAdmin; tài khoản bị khoá bị chặn | /login · POST /auth/login | H-17 |
| C1 | US-103 | Customer cập nhật hồ sơ và ảnh đại diện | /profile · PUT /user/profile, POST /user/upload-avatar | |
| C1 | US-104 | Admin tìm, khoá/mở, đổi vai người dùng | /admin/users · /admin/users/:id/toggle-active, /role | |
| C1 | US-105 | Nhân viên chỉ vào được chức năng đúng vai; customer bị chặn khỏi WebAdmin | Sidebar.jsx:27-43 · App.jsx allowedRoles · authMiddleware | |
| C2 | US-201 | Khách duyệt trang chủ và danh mục | /, /categories · GET /home | |
| C2 | US-202 | Khách xem chi tiết sản phẩm, biến thể, tồn kho, đánh giá | /product/:id · GET /products/:id, GET /reviews/:id | H-15 |
| C2 | US-203 | Customer xem danh sách yêu thích | /profile (tab yêu thích) · GET /favorites | |
| C2 | US-204 | Admin/thủ kho quản lý sản phẩm và biến thể | /admin/products · /admin/products*, /admin/variants/:id | |
| C2 | US-205 | Admin/thủ kho xem và thêm danh mục | /admin/categories · GET/POST /admin/categories | |
| C3 | US-301 | Khách quản lý giỏ hàng | /cart · localStorage omnimart_cart | H-18 |
| C3 | US-302 | Khách chọn hoặc thêm địa chỉ giao hàng | /checkout · GET/POST /addresses | |
| C3 | US-303 | Khách thấy đúng phí ship và tổng tiền | /checkout · Checkout.jsx:85 | H-01, H-04 |
| C3 | US-304 | Khách đặt hàng thành công hoặc bị từ chối đúng lý do | /checkout · POST /checkout | H-03 |
| C4 | US-401 | Khách xem voucher khả dụng | /vouchers · GET /vouchers/list | |
| C4 | US-402 | Khách áp voucher khi thanh toán | /checkout · POST /vouchers/apply | H-02, H-16 |
| C4 | US-403 | Admin tạo và xoá voucher | /admin/vouchers · /admin/vouchers* | H-10 |
| C5 | US-501 | Khách xem lịch sử và chi tiết đơn | /orders, /orders/:id · GET /orders* | |
| C5 | US-502 | Khách huỷ đơn pending/paid | /orders, /profile · PUT /orders/:id/status | |
| C5 | US-503 | Admin/CSKH/thủ kho xem và đổi trạng thái đơn | /admin/orders · PUT /admin/orders/:id/status | H-09 |
| C5 | US-504 | Shipper nhận đơn chờ giao | /admin/shipper · PUT /shipper/orders/:id/claim | H-05, H-07, H-08 |
| C5 | US-505 | Shipper hoàn tất đơn đang giao | /admin/shipper · PUT /shipper/orders/:id/complete | H-06 |
| C5 | US-506 | Nhân viên xem dashboard tổng quan | /admin · GET /admin/dashboard | |
| C6 | US-601 | Customer nâng cấp VIP | /profile · POST /user/upgrade-vip | H-11 |
| C6 | US-602 | VIP thấy giá và ưu đãi VIP; VIP hết hạn thì không | /special-offers, /product/:id · SpecialOffers.jsx:25 | |
| C6 | US-603 | VIP được tính giá VIP khi thanh toán | /checkout | |
| C7 | US-701 | Khách đánh giá sản phẩm từ chi tiết đơn | /orders/:id · POST /reviews | H-14 |
| C7 | US-702 | Khách chat với bộ phận hỗ trợ | FloatingChat.jsx · /chat/support/messages/:id, /send | |
| C7 | US-703 | CSKH/admin trả lời chat hỗ trợ | /admin/chat · /chat/support/sessions, /send | |

### 9.3 Không viết Story (web không dùng – xem D1 Q1)
Thêm/bỏ yêu thích (/favorites/toggle); quên mật khẩu (/auth/forgot-password, /admin/password-requests/*); seller/shop (/seller/*,
/admin/shops*); chat theo sản phẩm (/chat/messages/:productId, /chat/send, /chat/list); giỏ hàng lưu server (/cart/*); khách xác nhận nhận
hàng (POST /orders/:id/complete); sửa/xoá địa chỉ và sửa/xoá danh mục (web không có chức năng).
```

Chốt xong, trưởng nhóm đẩy git (lệnh "Đồng bộ với nhóm" ở A3); mọi người `git pull`.

## G0.6 Dựng Jira

**Ai:** Đặng Hải Đăng (chủ space, quản trị), Lê Quang Trường hỗ trợ. Tên menu Jira có thể khác đôi chút theo phiên bản giao diện.

**Bước 1 – Site và space:**
1. Vào atlassian.com → tạo site Jira gói **Free** (nếu nhóm chưa có). Site có dạng `https://<tên>.atlassian.net`.
2. **Create space** (project) → mẫu **Kanban** hoặc **Scrum** → loại **team-managed** → tên `OmniMart Kiểm thử N07`, khoá `OMT` (hoặc khoá khác nhóm muốn – ghi vào `jira_config.md`).
3. **Invite** 4 thành viên còn lại bằng email của họ.
4. **Space settings → Access**: đặt Lê Quang Trường vai **Administrator** (Test Lead cần chuyển trạng thái Bug, đặt Priority); 3 người còn lại vai **Member**.

**Bước 2 – Tạo loại work item và trường.** Vào **Space settings → Work types**. Bấm **Add work type** để tạo lần lượt các loại ở cột "Work type" của bảng [D3](#d3-mô-hình-dữ-liệu-jira) (Epic, Bug, Subtask có sẵn – không tạo lại; **Story** có sẵn ở mẫu Scrum, nếu space dựng bằng mẫu Kanban mà không thấy Story thì bấm **Add work type** tạo loại tên `Story`). Với từng loại, kéo các trường ở cột "Trường riêng" từ panel bên phải vào (tạo trường mới khi chưa có: loại **Dropdown** thì nhập đúng danh sách giá trị ở [D6](#d6-danh-sách-giá-trị-chọn); loại **Number** cho số). Với Bug: thêm **Severity** (Dropdown), **Tần suất tái hiện** (Dropdown), **Environment**, **Labels**.

**Bước 3 – Workflow Bug** (theo slide Bài 6): **Space settings → Work types → Bug → Edit workflow**. Nhóm không sửa lỗi, nên đề xuất workflow rút gọn chỉ gồm các trạng thái dùng được:

| Trạng thái | Nhóm | Ý nghĩa trong dự án này |
|---|---|---|
| NEW | To Do | Tester vừa tạo |
| NEED MORE INFO | To Do | Test Lead cần bổ sung bước/bằng chứng |
| CONFIRMED | To Do | Test Lead đã xác nhận là lỗi hợp lệ (trạng thái cuối kỳ của lỗi hợp lệ) |
| DUPLICATE | Done | Trùng lỗi khác |
| NOT A BUG | Done | Không phải lỗi (VD căn cứ là YC Phỏng đoán) |
| REJECTED | Done | Báo cáo không hợp lệ |

Transition: NEW → NEED MORE INFO; NEED MORE INFO → NEW; NEW → CONFIRMED; NEW → DUPLICATE; NEW → NOT A BUG; NEW → REJECTED. **Không** tick "Allow transitions from any status". Lưu workflow **chỉ cho Bug**. Nếu nhóm đã dựng sẵn workflow 15 trạng thái ở buổi thực hành, có thể giữ: ghi vào `jira_config.md` trạng thái nào thay cho CONFIRMED (VD ASSIGNED).

**Bước 4 – Board:** Board → **⋯ → Configure columns** → kéo mọi trạng thái đang dùng vào cột, không để trạng thái nào ở Hidden.

**Bước 5 – Điền `HoSo_N07/jira/jira_config.md`.** Mẫu điền sẵn đề xuất; chỉ phải sửa các ô `CHƯA CHỐT` và những chỗ khác với cái bạn đã dựng thật:

```markdown
# Cấu hình Jira – Nhóm 07

## A. Truy cập
- Site: CHƯA CHỐT (dạng https://<tên>.atlassian.net)
- Space: OmniMart Kiểm thử N07 · khoá: OMT · team-managed · Kanban
- Chủ space (quản trị): Đặng Hải Đăng · Administrator thêm: Lê Quang Trường (Test Lead)
- Thành viên ↔ tên hiển thị Jira: CHƯA CHỐT (bảng: Họ tên | Tên hiển thị Jira | Vai: Test Lead/Tester)
- Đưa MSSV, email, điện thoại lên Jira: Không
- Kênh ghi: connector Atlassian (mục G0.7 cách 1)
- Mức xác nhận trước khi ghi: mỗi lần chạy J-PUSH

## B. Work type và trường (tên đúng như trên Jira)
- Dùng nguyên tên ở bảng D3 của sổ tay: Có
- Severity: Nghiêm trọng, Cao, Trung bình, Thấp, Đề xuất cải tiến
- Workflow Bug: NEW, NEED MORE INFO, CONFIRMED, DUPLICATE, NOT A BUG, REJECTED · trạng thái cuối của lỗi hợp lệ: CONFIRMED
- Priority cho Bug: có dùng, Test Lead (Lê Quang Trường) đặt sau khi CONFIRMED
- Labels loại lỗi: functional, validation, ui, compatibility, crash, missing
- Labels cụm: c1, c2, c3, c4, c5, c6, c7
- Loại liên kết: relates to (mọi truy vết), blocks (Bug chặn TC), duplicates (Bug trùng)
- Fix versions: không dùng
- Định dạng Environment: commit <7 ký tự> · <Chrome xxx> · <Windows 11>

## C. Nội dung và nộp bài
- Ngôn ngữ: tiếng Việt có dấu; Summary bắt đầu bằng [mã nghiệp vụ]
- Đính kèm: người tạo work item đính kèm; video > 20 MB để link Google Drive trong Description
- Tài liệu dài: work item loại "Tài liệu"
- Bộ lọc JQL lưu: "Lỗi đang mở", "Lỗi Nghiêm trọng", "Lỗi không hợp lệ", "Ca Không đạt L1"
- Dashboard: Filter Results (Lỗi đang mở), Two Dimensional Filter Statistics (Severity × Status), Pie chart (Bug theo label cụm)
- Yêu cầu nộp của giảng viên: CHƯA CHỐT (hỏi GV: chỉ link Jira, hay cần xuất tệp)
- Dùng ứng dụng quản lý kiểm thử Marketplace: Không
```

**Bước 6 – Kiểm tra cấu hình bằng AI (Prompt J-PRE)** – sau khi làm G0.7:

```text
Đọc HoSo_N07/jira/jira_config.md và mục D3 của testing-deliverables-workflow-v2.md.
1. Liệt kê mọi ô còn ghi "CHƯA CHỐT" trong jira_config.md (trừ "Yêu cầu nộp của giảng viên").
2. Chỉ ĐỌC Jira: space tồn tại với đúng khoá; từng work type trong D3 tồn tại đúng tên; từng trường riêng tồn tại đúng tên,
   đúng kiểu, đúng danh sách giá trị; workflow Bug có đúng các trạng thái ghi trong jira_config.md. Không tạo/sửa gì.
3. Kết luận "ĐỦ ĐIỀU KIỆN" hoặc "CHƯA ĐỦ" kèm bảng | Hạng mục | Mong đợi | Thực tế trên Jira | Việc cần làm |.
```

**Xong khi:** J-PRE báo ĐỦ ĐIỀU KIỆN. Chạy lại J-PRE mỗi khi bảng D3 hoặc `jira_config.md` thay đổi (xem G0.8).

## G0.7 Kết nối AI agent với Jira

Chỉ người sẽ chạy J-PULL/J-PUSH cần làm (tối thiểu Đăng, Trường, Nguyên; khuyên tất cả). AI **không** nhận mật khẩu hay token qua khung chat – bạn tự đăng nhập/tự đặt.

**Cách 1 (khuyên dùng) – connector Atlassian chính thức (MCP, địa chỉ `https://mcp.atlassian.com/v2/mcp`):**

- Claude Code (dòng lệnh), chạy trong thư mục `Kiem-thu-N07`:

```powershell
claude mcp add --transport http atlassian https://mcp.atlassian.com/v2/mcp
```

  Sau đó mở Claude Code, gõ `/mcp`, chọn `atlassian` → đăng nhập Atlassian trên trình duyệt → cho phép truy cập site của nhóm.
- Ứng dụng Claude desktop: **Settings → Connectors → Atlassian → Connect**.
- VS Code + GitHub Copilot: tạo tệp `.vscode/mcp.json` với nội dung dưới, mở tệp và bấm **Start** phía trên server, đăng nhập khi trình duyệt hỏi:

```json
{
  "servers": {
    "atlassian": { "type": "http", "url": "https://mcp.atlassian.com/v2/mcp" }
  }
}
```

**Cách 2 – script REST với API token** (khi không dùng được cách 1): tạo token tại trang quản lý tài khoản Atlassian (**Security → API tokens → Create API token**), rồi đặt biến môi trường **trên máy của bạn** (không ghi vào tệp trong repo):

```powershell
[Environment]::SetEnvironmentVariable("JIRA_BASE_URL", "https://<tên>.atlassian.net", "User")
[Environment]::SetEnvironmentVariable("JIRA_EMAIL", "<email đăng nhập Jira>", "User")
$t = Read-Host "Dan API token" -AsSecureString
[Environment]::SetEnvironmentVariable("JIRA_API_TOKEN", [Runtime.InteropServices.Marshal]::PtrToStringBSTR([Runtime.InteropServices.Marshal]::SecureStringToBSTR($t)), "User")
```

Đóng và mở lại PowerShell/VS Code. Sửa dòng "Kênh ghi" trong `jira_config.md` thành `script REST`, rồi dán Prompt J-TOOL:

```text
Đọc HoSo_N07/jira/jira_config.md và mục D3 của testing-deliverables-workflow-v2.md. Viết công cụ Python trong
HoSo_N07/jira/tools/ (chỉ dùng thư viện requests; tạo requirements.txt):
1. Đọc JIRA_BASE_URL, JIRA_EMAIL, JIRA_API_TOKEN từ biến môi trường; không in, không ghi token ra tệp/log.
2. Lệnh "python jira_tool.py pull": làm đúng việc của Prompt J-PULL.
3. Lệnh "python jira_tool.py push <tệp nháp>": mặc định chỉ in bản xem trước (dry-run); chỉ ghi thật khi thêm cờ --apply.
   Chuyển Markdown (đoạn, danh sách, bảng, khối mã) sang định dạng ADF của Jira.
4. Tạo/sửa work item, liên kết, đính kèm, chuyển trạng thái qua transition có sẵn; lỗi 429 chờ theo Retry-After tối đa 3 lần;
   lỗi khác dừng và in nguyên văn.
5. Ghi HoSo_N07/jira/nhat_ky.md và HoSo_N07/jira/id_map.json.
Chỉ chạy thử "pull". Không chạy --apply.
```

**Xong khi:** dán Prompt J-PULL chạy được (thư mục `HoSo_N07/jira/snapshot/latest/` có tệp JSON, dù rỗng).

## G0.8 Thay đổi cấu hình giữa kỳ

**Ai:** Đặng Hải Đăng (chủ space, trưởng nhóm); người rà soát: Lê Quang Trường. **Khi nào:** mỗi khi sửa `HoSo_N07/cau_hinh_nhom.md` hoặc `HoSo_N07/jira/jira_config.md` **sau** buổi chốt G0.5 (VD đổi phân công, thêm User Story theo yêu cầu giảng viên, thêm work type/trường Jira).

Vì sao cần bước riêng: đổi cấu hình giữa kỳ kéo theo việc trên Jira (Assignee của Epic, DOC-00, DOC-01, work type mới) mà sửa tệp không tự làm; và người khác chỉ biết khi được báo.

**Bước 1 – Sửa tệp cấu hình** (bằng tay hoặc nhờ AI), **chưa** đẩy git.

**Bước 2 – Prompt CFG (phân tích ảnh hưởng, soạn thông báo):**

```text
Đọc HoSo_N07/toi.local.md, QUY TẮC CHUNG (mục D5), các mục A2, D1, D3 của testing-deliverables-workflow-v2.md. Chạy Prompt J-PULL (chỉ đọc).
Chạy "git diff HEAD -- HoSo_N07/cau_hinh_nhom.md HoSo_N07/jira/jira_config.md" để lấy thay đổi chưa đẩy (không có gì thì dừng và báo).
Viết HoSo_N07/nhap/CHUNG/G08_thay_doi_cau_hinh_<yyyy-mm-dd>.md (khối trạng thái buoc G0.8, cum CHUNG, nguoi_viet tôi,
trang_thai CHO_RA_SOAT) gồm:
1. Bảng thay đổi | Tệp | Mục | Trước | Sau | Lý do (hỏi tôi nếu không suy ra được) |.
2. Đối chiếu với sổ tay: bảng A2 và khối mẫu ở G0.5/G0.6 có khớp tệp cấu hình không; chỗ lệch → ghi "Sổ tay cần sửa", không tự sửa sổ tay.
3. Ảnh hưởng trên Jira (dựa trên snapshot), mỗi dòng là thao tác cho J-PUSH: Epic đổi người đứng tên → sửa Assignee Epic; DOC-01 → sửa bảng
   phân công; DOC-00 → thêm dòng quyết định mới (mã Q tiếp theo, nội dung, ngày). Work item chưa có trên Jira thì ghi "không cần".
4. Việc làm tay trên giao diện Jira (AI không làm được – D4 K-03): so cột "Work type" và "Trường riêng" của D3 với snapshot; liệt kê
   work type/trường/giá trị Dropdown còn thiếu, kèm đường đi menu (Space settings → Work types → …) và người làm (chủ space).
5. Ảnh hưởng tới bản nháp: bản nháp nào trong HoSo_N07/nhap/ có nguoi_viet/cum bị đổi người, hoặc có nội dung trái cấu hình mới → liệt kê,
   đề xuất người nhận lại và việc cần sửa. Không sửa bản nháp.
6. Tin nhắn thông báo cho nhóm (để tôi tự gửi trong nhóm chat, ≤ 10 dòng): thay đổi gì, ai bị ảnh hưởng, mỗi người phải làm gì
   (git pull; chạy Prompt 00), hạn.
Cuối tệp: tự kiểm + câu hỏi cần chốt.
```

**Bước 3 – Rà soát và đẩy:** Trường chạy Prompt R → khi DAT, Đăng chạy **Prompt J-PUSH** (đẩy các thao tác ở mục 3) → đồng bộ git (lệnh ở A3).

**Bước 4 – Bạn làm tay trên Jira** (chỉ khi mục 4 của bản nháp có việc): làm từng dòng theo đường đi menu ghi trong bản nháp – cách tạo work type/trường như G0.6 Bước 2. Ví dụ thêm User Story: **Space settings → Work types → Add work type** → tên `Story` (bỏ qua nếu đã có) → kéo trường **Ưu tiên kiểm thử** vào → Save.

**Bước 5 – Chạy lại Prompt J-PRE** (G0.6 Bước 6). Không cần nếu mục 4 trống.

**Bước 6 – Thông báo:** gửi tin nhắn ở mục 6 vào nhóm chat (bạn tự gửi). Mọi người chạy:

```powershell
git pull --rebase
```

rồi dán **Prompt 00** để biết việc của mình sau thay đổi.

**Xong khi:** bản nháp G0.8 ở trạng thái DA_DAY_JIRA; J-PRE báo ĐỦ ĐIỀU KIỆN (nếu có việc Jira); tin nhắn đã gửi; mục "Sổ tay cần sửa" trống.

---

# PHẦN C – CÁC BƯỚC LÀM HỒ SƠ (B1 → B16)

Mỗi bước gồm: **Ai · Khi nào · Bạn làm tay · Prompt soạn (dán nguyên văn) · Sau prompt · Xong khi**.
"Sau prompt" luôn là vòng: **đồng bộ git** → người khác chạy **Prompt R** → (nếu CAN_SUA) bạn chạy **Prompt S** → lặp → khi DAT bạn chạy **Prompt J-PUSH** → **đồng bộ git**.

## B1. Thông tin hệ thống, Epic cụm, nhật ký quyết định

**Ai:** Trương Nguyễn Chí Nguyên. **Khi nào:** sau G0.7.

**Prompt B1:**

```text
Đọc HoSo_N07/toi.local.md, HoSo_N07/cau_hinh_nhom.md, HoSo_N07/jira/jira_config.md, OmniMart_BTL-main/README.md và các mục
D1, D2, D5 của testing-deliverables-workflow-v2.md. Chạy "git -C OmniMart_BTL-main log -1 --format=%h" (nếu thư mục không có
lịch sử git riêng thì chạy "git log -1 --format=%h" ở thư mục gốc) để lấy mã phiên bản.
Viết bản nháp HoSo_N07/nhap/CHUNG/B1_thong_tin.md, đầu tệp có khối trạng thái (buoc: B1, cum: CHUNG, nguoi_viet: tôi,
trang_thai: CHO_RA_SOAT). Nội dung gồm 9 work item:
1. 7 Epic "[C1] <tên cụm>" … "[C7] <tên cụm>": Description = phạm vi trong cau_hinh_nhom.md mục 2; Assignee = người đứng tên
   (mục 1); Labels = c1…c7.
2. Tài liệu "[DOC-01] Thông tin hệ thống và phân công", Description gồm các mục: Hệ thống và phiên bản (OmniMart, commit) ·
   Nguồn (repo của nhóm, đường dẫn GitHub trong README nếu có) · Phạm vi tổng quát (web có, Mobile App không – D1 Q1) ·
   Môi trường (Windows, trình duyệt Chrome, mỗi thành viên một CSDL Supabase riêng dựng từ migration + seed.sql + seed_qa.sql) ·
   Công cụ (Selenium WebDriver Python + pytest; Jest + supertest đo phủ; Jira) · Bảng phân công (Họ tên | Cụm | Dải mã theo A3 |
   Việc thêm). Không ghi MSSV, email, điện thoại.
3. Tài liệu "[DOC-00] Nhật ký quyết định": bảng | Mã | Nội dung | Quyết định | Ngày | gồm Q1–Q6 ở D1 và các quyết định trong
   cau_hinh_nhom.md (mục 3–7).
Định dạng mỗi work item: Work type | Summary | Trường = giá trị | Parent | Labels | Description.
Cuối tệp: bảng tự kiểm (mỗi Epic có Assignee; DOC-01 đủ 6 mục) + câu hỏi cần chốt (nếu có).
```

**Sau prompt:** vòng chuẩn (người rà soát: Đăng).
**Xong khi:** trên Jira có 7 Epic, DOC-00, DOC-01.

## B2. Khám phá hệ thống và đặc tả yêu cầu

**Ai:** mỗi người cho cụm mình đứng tên (B2a → B2b → B2c); Nguyên làm thêm B2d. **Khi nào:** sau B1. **Cần:** hệ thống đang chạy (G0.4), đã reset dữ liệu.

### B2a – Soạn hiến chương phiên khám phá

```text
Đọc HoSo_N07/toi.local.md và HoSo_N07/cau_hinh_nhom.md để biết tôi đứng tên những cụm nào. Áp dụng QUY TẮC CHUNG (mục D5
của testing-deliverables-workflow-v2.md). Với TỪNG cụm của tôi:
1. Đọc OmniMart_BTL-main/README.md, phần liên quan trong OmniMart_BTL-main/BaoCao_OmniMart_CNPM.docx, các tệp route backend và
   trang web của cụm (phạm vi trong cau_hinh_nhom.md mục 2 và bảng endpoint ở D2), MobileApp/backend/supabase/seed_qa.sql,
   các giả thuyết của cụm ở D7.
2. Liệt kê chức năng của cụm: từ README/CNPM ghi "Có tài liệu", chỉ từ mã ghi "Phỏng đoán"; mỗi dòng kèm file:dòng hoặc mục tài liệu.
   Bỏ chức năng chỉ có trên Mobile App và chức năng ở cau_hinh_nhom.md mục 9.3. Ghi chức năng thuộc Story nào trong backlog mục 9.2;
   hai phiên khám phá cộng lại phải chạm tới mọi Story của cụm.
3. Soạn 2 hiến chương phiên khám phá, mỗi phiên 45–60 phút, mã P-<cụm>-1, P-<cụm>-2: Mục tiêu · Trang/URL cần mở (http://localhost:5174
   hoặc http://localhost:5173) · Tài khoản seed dùng (email/123456) · Dữ liệu seed dùng · 8–12 ý tưởng thử cụ thể (biên, sai định dạng,
   sai vai, sai trạng thái, giả thuyết D7) · Điều cần ghi lại.
4. Tạo sẵn tệp ghi chép trống HoSo_N07/nhap/<cụm>/B2a_ghi_chep_P-<cụm>-<n>.md với bảng | Giờ | Thao tác | Quan sát | Nghi vấn |
   Ảnh (tên tệp trong HoSo_N07/bang_chung/) | và khối trạng thái trang_thai: NHAP.
Ghi hiến chương vào HoSo_N07/nhap/<cụm>/B2a_hien_chuong.md (khối trạng thái: buoc B2a, trang_thai: NHAP).
```

**Bạn làm tay** (phần AI không làm thay – chính bạn ngồi dùng thử web):

Prompt B2a chỉ **soạn kế hoạch** (hiến chương) và **tạo tệp ghi chép trống**. Việc "khám phá" thật là bạn mở web và thử, vì yêu cầu ghi "Suy ra từ hành vi" phải dựa trên điều **người** đã nhìn thấy trên hệ thống chạy. Với mỗi phiên `P-<cụm>-<n>`:

1. **Chuẩn bị (5 phút):** chạy hệ thống (G0.4), reset dữ liệu bằng `seed_qa.sql` (G0.3 Bước 2), mở tệp `HoSo_N07/nhap/<cụm>/B2a_hien_chuong.md` và tệp ghi chép `B2a_ghi_chep_P-<cụm>-<n>.md` cạnh trình duyệt. Hẹn giờ 45–60 phút.
2. **Thử (trong thời lượng):** mở đúng URL, đăng nhập đúng tài khoản seed ghi trong hiến chương, lần lượt làm từng "ý tưởng thử" (VD nhập số lượng 0, áp voucher hết hạn, dùng tài khoản customer vào trang admin…). Thấy điều gì lạ thì được thử thêm ngoài danh sách.
3. **Ghi ngay sau mỗi thao tác** – mỗi quan sát **một dòng** trong bảng của tệp ghi chép:

   | Giờ | Thao tác | Quan sát | Nghi vấn | Ảnh |
   |---|---|---|---|---|
   | 14:05 | Giỏ có SP [QA] 500.000đ, mở /checkout | Phí ship hiển thị 0đ | – | P-C3-1_01.png |
   | 14:09 | Áp mã TODAY sau khi đổi giờ máy sang hôm sau | Vẫn được giảm giá | Hạn voucher kiểm theo giờ máy hay server? | P-C3-1_02.png |

   - *Thao tác*: bạn đã làm gì, cụ thể đến giá trị nhập. *Quan sát*: hệ thống phản hồi gì (thông báo, số tiền, URL) – ghi đúng điều thấy, **không** ghi "bình thường"/"đúng". *Nghi vấn*: chỗ bạn thấy lạ hoặc chưa chắc là đúng hay sai (B2b sẽ biến thành NV).
4. **Chụp ảnh** khi có quan sát đáng chú ý: Win+Shift+S → lưu vào `HoSo_N07/bang_chung/` với tên `P-<cụm>-<n>_<số thứ tự>.png` (VD `P-C3-1_01.png`) và ghi tên tệp vào cột Ảnh.
5. **Kết thúc phiên:** ghi dòng cuối "Thời lượng thực tế: … phút" (giữ `trang_thai: NHAP` – tệp ghi chép không qua rà soát, bản B2b sinh ra từ nó mới được rà soát), chạy lệnh "Đồng bộ với nhóm" (A3).

Vì sao AI không điền: ghi chép là **bằng chứng** nhóm đã thật sự quan sát hệ thống; nếu AI tự viết thì YC suy ra sẽ là bịa (vi phạm D5). Xong cả 2 phiên mới chạy Prompt B2b.

### B2b – Chuyển ghi chép thành YC, LN, NV

```text
Đọc HoSo_N07/toi.local.md, HoSo_N07/cau_hinh_nhom.md (mục 4 – mức tin cậy) và QUY TẮC CHUNG (mục D5 của
testing-deliverables-workflow-v2.md). Với TỪNG cụm tôi đứng tên, đọc hiến chương và mọi tệp ghi chép
HoSo_N07/nhap/<cụm>/B2a_ghi_chep_*.md, cùng các nguồn đã trích trong B2a_hien_chuong.md.
Viết HoSo_N07/nhap/<cụm>/B2b_yeu_cau.md (khối trạng thái: buoc B2b, cum <cụm>, nguoi_viet tôi, trang_thai CHO_RA_SOAT) gồm:
1. Yêu cầu: mã theo dải của cụm (A3, VD C3 → YC-301, YC-302…). Mỗi YC: Summary "[YC-xxx] <phát biểu ngắn>"; trường Loại YC,
   Mức tin cậy, Ưu tiên kiểm thử (giá trị D6); Parent = Epic cụm; Assignee = tôi; Description theo khuôn:
   Phát biểu (một hành vi kiểm chứng được, chủ ngữ là vai) · Luật nghiệp vụ kèm theo (ngưỡng, điều kiện cụ thể) ·
   Cách nhóm biết (Quan sát P-xx-n dòng k / README mục … / CNPM mục … / file:dòng) · Điểm còn nghi vấn.
   Mức tin cậy theo cau_hinh_nhom.md mục 4, không nâng mức khi ghi chép không có quan sát.
   Mỗi Story của cụm trong cau_hinh_nhom.md mục 9.2 cần ≥ 1 YC "Bảo mật và phân quyền" (vai nào bị chặn, bị chặn ra sao) để B2c
   viết được AC phân quyền; Story không có căn cứ thì ghi vào câu hỏi cần chốt. Nếu cụm phù hợp, có YC "Phi chức năng" có ngưỡng đo được
   và cách đo; không có căn cứ chọn ngưỡng thì ghi vào câu hỏi cần chốt, không tự đặt.
2. Luật nghiệp vụ LN-xxx: Description = Luật · Phép thử đã làm · Số lần thử lại (trường) · YC liên quan.
3. Nghi vấn NV-xxx: Điểm chưa rõ · Vì sao (VD mã và hành vi khác nhau) · Cách xử lý · Ảnh hưởng · YC liên quan.
4. Phiên khám phá P-xx-n: cập nhật Description = hiến chương + thời lượng thực tế + phát hiện chính + YC/NV sinh ra; trường Ngày,
   Thời lượng phút.
5. Liên kết cần tạo: YC relates to P; LN relates to YC; NV relates to YC.
Cuối tệp: thống kê (số YC theo loại, mức tin cậy, ưu tiên) + tự kiểm + câu hỏi cần chốt.
```

### B2c – Viết User Story của cụm (sau khi B2b của cụm đã DAT)

**Vì sao đặt ở đây:** user story (US) mô tả **ai cần gì, để làm gì** – là cách nhìn của người dùng gom các YC lại. Phải có YC trước (B2b) thì tiêu chí chấp nhận của US mới có căn cứ; và phải có US trước B3 (kế hoạch nêu phạm vi theo US) và B4 (mỗi kịch bản bám vào một US). Vì vậy US nằm giữa B2b và bước gộp đặc tả B2d.

**Quan hệ:** Epic (cụm) → US → YC (tiêu chí chấp nhận) → KB → TC. Trên Jira, US là work type **Story**, Parent = Epic cụm; YC vẫn có Parent = Epic, nối với US bằng liên kết `relates to` (Jira team-managed không cho YC làm con của Story).

```text
Đọc HoSo_N07/toi.local.md, HoSo_N07/cau_hinh_nhom.md (mục 1, 2, 9) và QUY TẮC CHUNG (mục D5 của testing-deliverables-workflow-v2.md).
Với TỪNG cụm tôi đứng tên, đọc HoSo_N07/nhap/<cụm>/B2b_yeu_cau.md (trang_thai DAT hoặc DA_DAY_JIRA), B2a_hien_chuong.md, các tệp
B2a_ghi_chep_*.md, và snapshot Jira (Yêu cầu, Story) nếu đã có.
Viết HoSo_N07/nhap/<cụm>/B2c_user_story.md (khối trạng thái: buoc B2c, cum <cụm>, nguoi_viet tôi, trang_thai CHO_RA_SOAT) gồm:
1. Lấy các Story của cụm trong backlog cau_hinh_nhom.md mục 9.2 làm điểm xuất phát. Đối chiếu với YC của cụm:
   - Story có YC làm căn cứ → giữ (được sửa câu chữ cho đúng hành vi quan sát).
   - Nhóm YC không thuộc Story nào trong backlog → đề xuất Story mới (mã tiếp theo trong dải cụm).
   - Story quá lớn (> 6 AC) → tách; hai Story cùng mục tiêu → gộp; Story không có YC nào → đề xuất bỏ hoặc ghi "Câu hỏi cần chốt".
   - Ghi bảng | Mã backlog | Quyết định (Giữ/Sửa/Tách/Gộp/Thêm/Bỏ) | Lý do |. KHÔNG viết Story cho chức năng ở mục 9.3.
   Vai chỉ lấy trong: khách chưa đăng nhập, customer, VIP, admin, cskh, thukho, shipper (một vai hoặc một nhóm vai có cùng quyền).
2. Mỗi US: work type Story; Summary "[US-xxx] Là <vai>, tôi muốn <hành động>" (mã theo backlog / dải cụm, A3); Parent = Epic cụm;
   Assignee = tôi; trường Ưu tiên kiểm thử (D6 – lấy mức cao nhất của các YC trong US); Labels = nhãn cụm. Description theo khuôn:
   Câu chuyện ("Là <vai>, tôi muốn <hành động trên web>, để <lợi ích>") ·
   Tiêu chí chấp nhận: 3–6 AC, mã <mã US>-AC<n> (VD US-303-AC2), mỗi AC dạng "Cho trước <tình trạng> – Khi <thao tác> – Thì <kết quả
   quan sát được>", cuối AC ghi căn cứ "(YC-xxx / LN-xxx)"; mức tin cậy Phỏng đoán thì ghi thêm "(Phỏng đoán – NV-xxx)".
   Bắt buộc có: ≥ 1 AC luồng chính; ≥ 1 AC biên/lỗi; ≥ 1 AC phân quyền (vai không được phép hoặc chưa đăng nhập bị chặn ra sao) ·
   Trang/endpoint (theo backlog 9.2) · Ngoài phạm vi (phần ở mục 9.3 hoặc chỉ có trên Mobile App) · Nghi vấn liên quan (NV-xxx) ·
   Nguồn (Quan sát P-xx-n / README / CNPM / file:dòng).
3. Tiêu chí chấp nhận CHỈ được viết lại từ YC/LN đã có, không thêm hành vi mới. Thiếu YC để làm AC bắt buộc (nhất là AC phân quyền) →
   ghi vào "Câu hỏi cần chốt" kèm gợi ý YC cần bổ sung ở B2b, không tự tạo YC.
4. Kiểm INVEST từng US (Độc lập, Thương lượng được, Có giá trị, Ước lượng được, Nhỏ, Kiểm thử được) – ghi Đạt/Chưa đạt + lý do.
5. Liên kết cần tạo: US relates to từng YC trong tiêu chí chấp nhận; US relates to P (phiên khám phá sinh ra US).
6. Bảng phủ YC → US: mọi YC loại Chức năng, Luật nghiệp vụ, Giao diện, Bảo mật và phân quyền phải thuộc ≥ 1 US; YC Phi chức năng
   gắn vào US nếu hợp, không thì ghi "để riêng". YC không thuộc US nào ghi lý do.
Cuối tệp: thống kê (số US, số AC, số YC được phủ / tổng YC của cụm) + bảng quyết định backlog + tự kiểm + câu hỏi cần chốt.
```

**Sau prompt:** vòng chuẩn (người rà soát kiểm thêm: mỗi AC có mã YC/LN thật, không thêm hành vi; mỗi Story có đủ 3 loại AC bắt buộc; quyết định Tách/Gộp/Thêm/Bỏ có lý do). Đẩy Jira sau khi YC của cụm đã đẩy (B2b) để J-PUSH liên kết được.

### B2d – Gộp đặc tả toàn nhóm (Nguyên làm, sau khi mọi cụm có B2b và B2c đã DAT)

```text
Đọc QUY TẮC CHUNG (mục D5 của testing-deliverables-workflow-v2.md), HoSo_N07/cau_hinh_nhom.md (mục 9) và mọi tệp
HoSo_N07/nhap/C*/B2b_yeu_cau.md, HoSo_N07/nhap/C*/B2c_user_story.md có trang_thai DAT hoặc DA_DAY_JIRA (và snapshot Jira nếu đã đẩy).
1. Kiểm toàn nhóm: tổng YC ≥ 30; ≥ 3 YC Phi chức năng có ngưỡng đo được; cụm nào cũng có YC; mỗi vai (admin, cskh, shipper, thukho,
   customer, VIP) có ≥ 1 YC Bảo mật và phân quyền; YC trùng ý giữa các cụm.
   Kiểm User Story theo cau_hinh_nhom.md mục 9: mọi Story trong backlog 9.2 đã được Giữ/Sửa/Tách/Gộp/Bỏ có lý do; không Story nào thuộc
   mục 9.3; mỗi vai (khách chưa đăng nhập, customer, VIP, admin, cskh, thukho, shipper) có ≥ 1 Story; mỗi Story có 3–6 AC, đủ AC luồng
   chính, biên/lỗi, phân quyền; mỗi AC trích YC/LN tồn tại; YC bắt buộc (mục 9.1) đều thuộc ≥ 1 Story; Story trùng ý giữa các cụm.
   Thiếu ở đâu thì liệt kê, ghi cụm phải bổ sung; KHÔNG tự viết YC hay US thay cụm khác.
2. Viết HoSo_N07/nhap/CHUNG/B2d_dac_ta.md (khối trạng thái buoc B2d, cum CHUNG, trang_thai CHO_RA_SOAT): Tài liệu
   "[DOC-02] Đặc tả yêu cầu v1.0", Description gồm: Giới thiệu và cơ sở (hệ thống, phiên bản, nguồn thông tin) · Cách dựng đặc tả
   (bảng Nguồn | Nội dung | Mức tin cậy | YC suy ra; danh sách phiên khám phá) · Vai người dùng (Vai | Quyền | Cụm | Tài khoản test seed) ·
   Cụm và phân công · Danh sách User Story (bảng Epic | US | Vai | Số AC | YC thuộc US) + bảng thay đổi so với backlog 9.2 ·
   Thống kê YC theo cụm/loại/mức tin cậy/ưu tiên + danh sách mã YC ưu tiên Cao · Phạm vi loại trừ Mobile App ·
   Lịch sử phiên bản (1.0, ngày, người).
3. Ghi kết quả kiểm ở mục 1 vào cuối tệp, mục "Việc các cụm phải bổ sung".
```

**Sau prompt:** vòng chuẩn cho từng tệp. **Xong khi:** Jira có ≥ 30 YC, mọi Story của backlog (sau quyết định B2c) liên kết tới YC, DOC-02; mục "Việc các cụm phải bổ sung" trống.

## B3. Kế hoạch kiểm thử và rủi ro

**Ai:** Đặng Hải Đăng. **Khi nào:** sau B2. **Phải xong và được duyệt trước khi bất kỳ ai làm B6.**

```text
Chạy Prompt J-PULL. Đọc HoSo_N07/toi.local.md, HoSo_N07/cau_hinh_nhom.md (mục 3, 5, 6, 7), snapshot Jira (Yêu cầu, Story, Nghi vấn, Epic,
DOC-00, DOC-01, DOC-02), các mục D1, D2, D5 của testing-deliverables-workflow-v2.md và slide
SlideLyThuyet/TaiLieuPDF/Bai2_Ke_hoach_kiem_thu.pptx.pdf.
Viết HoSo_N07/nhap/CHUNG/B3_ke_hoach.md (khối trạng thái buoc B3, cum CHUNG, trang_thai CHO_RA_SOAT) gồm:
A. Tài liệu "[DOC-03] Kế hoạch kiểm thử v1.0", Description đủ 17 mục:
 1 Mục tiêu – các câu hỏi kiểm thử phải trả lời (VD "luồng đặt hàng trên web có tính đúng tổng tiền theo VIP, phí ship, voucher không");
   không viết "để tìm lỗi".
 2 Phạm vi sẽ kiểm – bảng Cụm | User Story (mã US, lấy từ Jira) | Dải YC (lấy từ Jira) | Mức | Người.
 3 Phạm vi không kiểm – bảng Phần | Lý do | Rủi ro | Cách làm nếu có thêm thời gian; bắt buộc có: Mobile App; từng endpoint chỉ mobile (D2);
   kiểm thử lại/hồi quy sau sửa lỗi (D1 Q4); hiệu năng tải lớn; tương thích nhiều trình duyệt; thanh toán thật.
 4 Mức kiểm thử – chức năng, hệ thống, chấp nhận trên web; đơn vị (hộp trắng Jest) cho bộ hàm ở cau_hinh_nhom.md mục 6.
 5 Kỹ thuật hộp đen – bảng Kỹ thuật | Áp cho điều kiện nào của OmniMart (biên 500.000 phí ship, biên giá VIP, bảng quyết định voucher,
   chuyển trạng thái đơn, phân quyền theo vai) | Số ca dự kiến.
 6 Kỹ thuật hộp trắng – CFG, V(G), đường cơ bản, phủ câu lệnh/nhánh, MC/DC; Jest --coverage; bộ hàm và ngưỡng phủ từ cau_hinh_nhom.md.
 7 Môi trường · 8 Dữ liệu (seed_qa.sql, tiền tố TEST_, mỗi người một CSDL) · 9 Công cụ (Selenium Python + pytest, Jest, Jira).
 10 Bắt đầu · 11 Tạm dừng và tiếp tục · 12 Hoàn thành – chép đúng cau_hinh_nhom.md mục 5, ghi rõ mẫu số của mọi tỷ lệ.
 13 Phân công và lịch – bảng Bước | Việc | Từ | Đến | Người | Đầu ra trên Jira (theo A2 và mốc ở cau_hinh_nhom.md mục 3).
 14 Rủi ro – danh sách mã RR (chi tiết ở phần B). 15 Sản phẩm – danh sách work type/Tài liệu trên Jira (D3).
 16 Phê duyệt – Người lập, Người rà soát, ngày (để trống chữ ký). 17 Lịch sử phiên bản.
B. Rủi ro RR-01…: ít nhất 7, thuộc ít nhất 4 loại (D6). Mỗi RR: trường Loại rủi ro, Khả năng (1–5), Ảnh hưởng (1–5), Điểm rủi ro =
   Khả năng × Ảnh hưởng; Description = Rủi ro · Căn cứ chấm điểm · Phòng ngừa · Xử lý nếu xảy ra · Người theo dõi. Bắt buộc có:
   Supabase gói free bị tạm dừng; lỡ chạy seed_qa.sql lên CSDL thật; người viết mã tự kiểm phần mình (đối chiếu danh sách thành viên
   trong BaoCao_OmniMart_CNPM.docx); Selenium dễ vỡ vì giao diện ít id; nộp bài chỉ bằng Jira (D4 K-14); thiếu thời gian; giới hạn
   gói Jira Free.
Cuối tệp: tự kiểm 17 mục + câu hỏi cần chốt.
```

**Sau prompt:** vòng chuẩn; người rà soát: cả nhóm đọc DOC-03 bản nháp (mỗi người kiểm mục 2, 3, 13 phần cụm mình) – Đăng chạy Prompt S gom góp ý. **Xong khi:** DOC-03 và RR trên Jira; nhóm nhắn "duyệt kế hoạch" trong nhóm chat và Đăng ghi ngày duyệt vào mục 16.

## B4. Kịch bản kiểm thử

**Ai:** mỗi người – cụm mình. **Khi nào:** sau B3 được duyệt.

```text
Chạy Prompt J-PULL. Đọc HoSo_N07/toi.local.md, HoSo_N07/cau_hinh_nhom.md, QUY TẮC CHUNG (mục D5 của
testing-deliverables-workflow-v2.md), snapshot Jira: Story, Yêu cầu, Luật nghiệp vụ, Nghi vấn của các cụm tôi đứng tên; DOC-03 mục 5;
mục D7; slide SlideLyThuyet/TaiLieuPDF/Bai3_Phuong_phap_va_Ky_thuat_kiem_thu_TLU_Master.pdf.
Với TỪNG cụm của tôi, viết HoSo_N07/nhap/<cụm>/B4_kich_ban.md (khối trạng thái buoc B4, trang_thai CHO_RA_SOAT):
1. Kịch bản KB-xxx (dải mã của cụm): mỗi KB là một tình huống nghiệp vụ thật, xuất phát từ một User Story (thường mỗi tiêu chí
   chấp nhận AC của US sinh ≥ 1 KB). Summary "[KB-xxx] <tình huống>"; Parent = Epic cụm;
   trường Kỹ thuật (một hoặc nhiều giá trị D6), Số ca dự kiến, Ưu tiên kiểm thử; Description = Tình huống · Vai · US và tiêu chí
   chấp nhận liên quan (US-xxx AC-n) · YC liên quan · Lý do chọn kỹ thuật.
2. Chọn kỹ thuật: miền số/ngưỡng → Lớp tương đương và giá trị biên; tổ hợp điều kiện → Bảng quyết định; vòng đời (đơn hàng, VIP,
   voucher còn/hết hạn, tài khoản khoá) → Chuyển trạng thái; giả thuyết D7 → Đoán lỗi; vùng còn mơ hồ → Kiểm thử khám phá.
3. Số ca dự kiến tính từ phân tích (VD 2 biên × 3 điểm = 6), ghi cách tính.
4. Liên kết: KB relates to US và từng YC.
5. Bảng phủ YC → KB: mọi YC của cụm phải có ít nhất 1 KB, YC không có KB ghi lý do.
   Bảng phủ US → tiêu chí chấp nhận → KB: mọi tiêu chí chấp nhận của mọi US phải có ít nhất 1 KB.
Cuối tệp: tổng số ca dự kiến của cụm + tự kiểm.
```

**Xong khi:** mọi YC và mọi tiêu chí chấp nhận của US trong cụm có KB trên Jira.

## B5. Phân tích đầu vào, bảng quyết định, chuyển trạng thái

**Ai:** mỗi người – cụm mình. **Khi nào:** sau B4.

```text
Chạy Prompt J-PULL. Đọc HoSo_N07/toi.local.md, HoSo_N07/cau_hinh_nhom.md, QUY TẮC CHUNG (mục D5), snapshot Jira: Yêu cầu, Luật
nghiệp vụ, Kịch bản của các cụm tôi đứng tên; mã liên quan (mục D2 bảng luật nghiệp vụ: Checkout.jsx:85, checkout.js, vouchers.js,
shipper.js, orders.js, admin.js, CHECK trong migration); MobileApp/backend/supabase/seed_qa.sql.
Với TỪNG cụm của tôi, viết HoSo_N07/nhap/<cụm>/B5_phan_tich.md (khối trạng thái buoc B5, trang_thai CHO_RA_SOAT):
1. Phân tích đầu vào PT-xxx cho mỗi điều kiện đầu vào quan trọng: Summary "[PT-xxx] <điều kiện>"; Description = Điều kiện ·
   Miền hợp lệ (đơn vị, bước nhảy – tiền VND bước 1) · Lớp hợp lệ · Lớp không hợp lệ (mỗi lớp một dòng: rỗng, sai kiểu, âm, quá lớn…) ·
   Giá trị biên (3 điểm mỗi biên: dưới, tại, trên) · Giá trị đại diện · Ca tương ứng (để trống, điền ở B6). Liên kết PT relates to YC.
   Dùng dữ liệu biên có sẵn trong seed_qa.sql khi có (sản phẩm [QA] 499.999/500.000/500.001, voucher MIN300, CAP50, TODAY, tồn kho 0/1/100).
2. Với KB dùng Bảng quyết định: bảng điều kiện × luật đầy đủ → bảng sau gộp luật, ghi số luật trước/sau và lý do gộp; ghi vào
   Description của KB đó (hành động "sửa" KB).
3. Với KB dùng Chuyển trạng thái: bảng Trạng thái × Sự kiện → Trạng thái đích hoặc "không hợp lệ" cho đơn hàng (pending, paid, shipped,
   completed, cancelled) với sự kiện của customer (huỷ), admin/cskh/thukho (đổi trạng thái), shipper (nhận, hoàn tất). Không có sự kiện
   "xác nhận nhận hàng" của customer (chỉ mobile). Chuyển mà mã cho phép nhưng CNPM không mô tả → thêm NV mới, không kết luận lỗi.
   Mục tiêu phủ: mọi chuyển hợp lệ + các chuyển không hợp lệ quan trọng.
4. Chỗ ngưỡng chỉ có ở giao diện (phí ship – Checkout.jsx:85) đánh dấu để B6 tạo ca kiểm cả giao diện và đơn lưu ở server.
Cuối tệp: tự kiểm.
```

**Xong khi:** mỗi điều kiện đầu vào quan trọng có PT; KB loại BQĐ/CTT có bảng.

## B6. Ca kiểm thử hộp đen

**Ai:** mỗi người – cụm mình. **Khi nào:** sau B5 **và** DOC-03 đã duyệt.

```text
Chạy Prompt J-PULL. Đọc HoSo_N07/toi.local.md, HoSo_N07/cau_hinh_nhom.md, QUY TẮC CHUNG (mục D5), snapshot Jira: Yêu cầu, Luật nghiệp vụ,
Kịch bản, Phân tích đầu vào, Ca kiểm thử đã có của các cụm tôi đứng tên; MobileApp/backend/supabase/seed_qa.sql;
WebClient/src/App.jsx, WebClient/src/pages/*.jsx, WebAdmin/src/App.jsx, WebAdmin/src/pages/*.jsx (tên trang, URL, nhãn nút, ô nhập);
slide SlideLyThuyet/TaiLieuPDF/Bai4,5_Moi_truong_kiem_thu_Test_case_TLU_Master.pdf.
Với TỪNG cụm của tôi, viết HoSo_N07/nhap/<cụm>/B6_ca_kiem_thu.md (khối trạng thái buoc B6, trang_thai CHO_RA_SOAT):
1. Mỗi giá trị trong PT và mỗi luật/chuyển trong bảng của KB → ít nhất 1 ca. Mỗi lớp không hợp lệ một ca riêng.
   Thêm ca luồng chính, luồng thay thế, ngoại lệ, phân quyền (vai được phép / không được phép / chưa đăng nhập).
2. Mã TC theo dải của cụm, nối tiếp số lớn nhất đã có trên Jira. Summary "[TC-xxx] <động từ + đối tượng + điều kiện>"; Parent = Epic cụm;
   trường Loại ca, Ưu tiên kiểm thử, Tự động hoá được (D6); Description theo khuôn:
   AC phủ (mã AC của Story, VD "US-303-AC2"; lấy qua KB của ca) ·
   Tiền điều kiện (đã chạy seed_qa.sql; tài khoản email/123456; trạng thái dữ liệu) · Dữ liệu (giá trị cụ thể) ·
   Bước (đánh số; ghi URL đầy đủ http://localhost:5174/... hoặc http://localhost:5173/..., nút, ô nhập đúng như trên giao diện) ·
   Kết quả mong đợi (quan sát được: thông báo, số tiền, trạng thái đơn, URL; kèm căn cứ YC/LN) · Hậu điều kiện cần dọn.
3. Kết quả mong đợi lấy từ YC/LN, KHÔNG lấy theo hành vi hiện tại của mã. YC Phỏng đoán → thêm "(căn cứ Phỏng đoán – NV-xxx)".
4. "Tự động hoá được = Có" cho ca: luồng ổn định, lặp nhiều, kết quả thấy trên giao diện. Ca cần gọi API trực tiếp (VD D7 H-01)
   ghi rõ lệnh PowerShell Invoke-RestMethod đầy đủ trong Bước, Tự động hoá được = Không.
5. Liên kết: TC relates to KB, YC, PT, Story. Cập nhật mục "Ca tương ứng" của PT (hành động "sửa" PT).
6. Bảng phủ: PT/luật/chuyển → TC; AC → TC (mọi AC của mọi Story trong cụm có ≥ 1 TC; AC phân quyền có ca riêng cho vai bị chặn).
Cuối tệp: số TC của cụm + tự kiểm. Toàn nhóm cần ≥ 60 TC.
```

**Xong khi:** TC của cụm trên Jira; Prompt 00 của trưởng nhóm cho thấy tổng ≥ 60 TC.

## B7. Hộp trắng bằng Jest

**Ai:** Nguyễn Phan Anh. **Khi nào:** sau B3 (song song B4–B6).

**Bạn làm tay trước (một lần):**

```powershell
Set-Location OmniMart_BTL-main\MobileApp\backend
npm install
npx jest
```

Mong đợi: Jest chạy `tests/vouchers.apply.test.js` và in kết quả (một số ca WB_12–WB_14 có thể thất bại – đó là phát hiện, không sửa).

```text
Đọc HoSo_N07/cau_hinh_nhom.md mục 6 (bộ hàm), QUY TẮC CHUNG (mục D5 của testing-deliverables-workflow-v2.md), snapshot Jira (Yêu cầu
liên quan), mã OmniMart_BTL-main/MobileApp/backend/src/routes/*.js, test có sẵn OmniMart_BTL-main/MobileApp/backend/tests/vouchers.apply.test.js,
slide SlideLyThuyet/TaiLieuPDF/Bai3_Phuong_phap_va_Ky_thuat_kiem_thu_TLU_Master.pdf.
Với TỪNG hàm trong bộ hàm:
1. Xác định dòng đầu–cuối của handler. Đánh số nút theo dòng mã, vẽ CFG dạng Mermaid; đếm N, E, P (số nút quyết định);
   tính V(G) = E − N + 2 và V(G) = P + 1, nêu cách đếm điều kiện ghép; hai cách lệch thì giải thích.
2. Liệt kê V(G) đường cơ bản: đầu vào, mock Supabase trả gì, kết quả mong đợi theo YC (không theo mã).
3. Quyết định ghép (VD "!code || !subtotal") → thêm ca MC/DC.
4. Viết test Jest trong OmniMart_BTL-main/MobileApp/backend/tests/<tên tệp route>.wb.test.js theo đúng cách mock của
   vouchers.apply.test.js; tên ca "WB-Fxx-yy ...". KHÔNG sửa mã sản phẩm.
5. Chạy trong OmniMart_BTL-main/MobileApp/backend:
   npx jest --coverage --coverageReporters=text --coverageReporters=html
   Chép nguyên văn bảng coverage (text). Ghi % câu lệnh, % nhánh của từng tệp; số theo từng hàm đọc trong coverage/lcov-report/<tệp>.html
   (dòng/nhánh chưa phủ) và nêu cách tính. Không ước lượng.
6. Ca thất bại vì hệ thống làm khác đặc tả → mục "Đề xuất báo lỗi" (YC vi phạm, ca, thông báo lỗi Jest) cho B11.
Viết HoSo_N07/nhap/CHUNG/B7_hop_trang.md (khối trạng thái buoc B7, cum CHUNG, trang_thai CHO_RA_SOAT): mỗi hàm một work item
"Hàm hộp trắng" Summary "[WB-Fxx] <hàm>", trường N, E, V(G), Số đường cơ bản, % câu lệnh, % nhánh; Description = Vị trí mã · CFG ·
Bảng đường cơ bản → ca · Đường chưa phủ và lý do · Công cụ (Jest phiên bản theo "npx jest --version") · Lệnh chạy · Đầu ra coverage;
liên kết relates to YC; đính kèm tệp nén coverage/lcov-report (tạo bằng
Compress-Archive -Path coverage/lcov-report -DestinationPath ../../../HoSo_N07/bang_chung/coverage_lcov.zip -Force).
```

**Xong khi:** mỗi WB-F có số đo phủ thật và tệp báo cáo đính kèm trên Jira.

## B8. Dữ liệu kiểm thử

**Ai:** mỗi người – cụm mình. **Khi nào:** sau B6.

```text
Chạy Prompt J-PULL. Đọc HoSo_N07/toi.local.md, HoSo_N07/cau_hinh_nhom.md, QUY TẮC CHUNG (mục D5), MobileApp/backend/supabase/seed_qa.sql,
seed.sql, migration init_schema.sql, snapshot Jira: Ca kiểm thử và Bộ dữ liệu đã có.
Với TỪNG cụm của tôi, viết HoSo_N07/nhap/<cụm>/B8_du_lieu.md (khối trạng thái buoc B8, trang_thai CHO_RA_SOAT):
1. Gom nhu cầu dữ liệu từ Tiền điều kiện/Dữ liệu của mọi TC của cụm. Bộ dữ liệu đã có trên Jira (của cụm khác hoặc DL-001… chung)
   thì dùng lại, chỉ thêm liên kết; chưa có thì tạo DL-xxx theo dải cụm.
2. Mỗi DL: Summary "[DL-xxx] <tên>"; trường Phải dọn, Riêng tư (D6); Description = Dùng cho ca · Bảng/màn hình · Nội dung (giá trị cụ thể) ·
   Cách tạo (khối và số dòng trong seed_qa.sql, hoặc thao tác tay với tiền tố TEST_) · Cách dọn (chạy lại seed_qa.sql / xoá bản ghi TEST_) ·
   Phụ thuộc thời gian (VD VIP +30 ngày, voucher TODAY hết hạn 23:59:59 giờ Việt Nam → chạy lại seed trước buổi chạy).
3. Liên kết DL relates to TC.
4. TC cần dữ liệu mà seed chưa có → mục "Thiếu dữ liệu" kèm cách tạo đề xuất; KHÔNG sửa seed_qa.sql.
```

**Xong khi:** mọi TC liên kết ít nhất một DL hoặc ghi rõ dữ liệu trong Description.

## B9. Thủ tục chạy

**Ai:** Lê Quang Trường. **Khi nào:** sau B8 của mọi cụm.

```text
Chạy Prompt J-PULL. Đọc HoSo_N07/cau_hinh_nhom.md, QUY TẮC CHUNG (mục D5), snapshot Jira: Ca kiểm thử, Bộ dữ liệu, DOC-03 (mục 10–11).
Viết HoSo_N07/nhap/CHUNG/B9_thu_tuc.md (khối trạng thái buoc B9, cum CHUNG, trang_thai CHO_RA_SOAT):
1. Tài liệu "[DOC-04] Thủ tục kiểm thử lượt L1", Description = bảng | Bước | Nhóm ca | Mã ca | Việc làm trước | Bộ DL | Ước lượng phút |
   Tay/Tự động | Người chạy | Việc dọn | Ghi chú |:
   - Bước 1: TC-000 khởi động (mục G0.4) – "Không đạt thì dừng cả lượt". Bước 2: reset dữ liệu bằng seed_qa.sql trên CSDL của người chạy.
   - Sau đó: smoke (ca ưu tiên Cao luồng chính mỗi cụm) → chi tiết theo cụm (ca làm hỏng dữ liệu để cuối nhóm) → phân quyền → ca gọi API.
   - Người chạy: mặc định là người đứng tên cụm; nếu một người có > 40% tổng số ca thì chia bớt cho người ít ca nhất, tránh để người viết
     mã (theo CNPM) chạy phần mình viết khi có thể.
   - Ước lượng phút theo số bước của ca (khoảng 1 phút/bước + 2 phút ghi chép).
2. Thêm work item Ca kiểm thử TC-000 (nếu chưa có) với các bước ở G0.4.
3. Danh sách gán: | TC | Người chạy | (để B10 tạo phiếu theo người).
Cuối tệp: tổng thời gian dự kiến theo người + tự kiểm.
```

**Xong khi:** DOC-04 trên Jira.

## B10. Thực thi lượt L1

**Ai:** mọi người – các ca DOC-04 giao cho mình. **Khi nào:** sau B9. **AI không chạy thay, không điền kết quả.**

**Chuẩn bị một lần trên AIO Tests (Đăng hoặc Trường làm trước khi nhóm chạy B10):** vào **AIO Tests → Cycles → Create Cycle** tạo 1 Cycle tên **`L1 - Thực thi toàn hệ thống OmniMart`** và thêm toàn bộ Test Case đã import vào Cycle `L1`.

**Bạn làm tay trước mỗi buổi chạy:** chạy hệ thống (G0.4), reset dữ liệu (G0.3 Bước 2, lệnh chép `seed_qa.sql`), chạy TC-000.

### B10a – Tạo phiếu chạy của tôi

```text
Chạy Prompt J-PULL. Đọc HoSo_N07/toi.local.md, snapshot Jira: DOC-04, DOC-01, Ca kiểm thử, Bộ dữ liệu. Lấy commit bằng
"git log -1 --format=%h" và phiên bản Chrome bằng lệnh PowerShell
(Get-Item "C:\Program Files\Google\Chrome\Application\chrome.exe").VersionInfo.ProductVersion (nếu lỗi thì để trống cho tôi điền).
Tạo HoSo_N07/nhap/<cụm đầu tiên của tôi>/B10_phieu_L1_<họ tên không dấu, nối gạch dưới>.md (khối trạng thái buoc B10, trang_thai NHAP)
cho các ca DOC-04 giao cho tôi, đúng thứ tự DOC-04. Mỗi ca gồm: mã + Summary, Bước và Kết quả mong đợi (chép nguyên từ Jira), rồi các ô
TRỐNG để tôi điền:
- Ngày giờ chạy:
- Kết quả thực tế quan sát được:
- Kết quả chạy (Đạt / Không đạt / Bị chặn / Không chạy được / Bỏ qua):
- Đã cập nhật AIO Tests Cycle L1 (Có / Chưa – ánh xạ: Đạt=Passed, Không đạt=Failed, Bị chặn=Blocked, Không chạy được/Bỏ qua=Not Run):
- Ảnh: HoSo_N07/bang_chung/TC-xxx-L1.png
- Thời gian (phút):
- Ghi chú (số lần thử lặp, nghi vấn):
Environment điền sẵn theo định dạng trong jira_config.md. KHÔNG điền kết quả.
```

**Bạn làm tay:** chạy từng ca đúng các bước, điền phiếu, chụp ảnh (bắt buộc với Không đạt/Bị chặn; Win+Shift+S rồi lưu đúng tên). Song song với điền phiếu, mở **AIO Tests → Cycles → L1** trên Jira để cập nhật ngay trạng thái thực thi của ca đó (`Passed` / `Failed` / `Blocked` / `Not Run`), dán kết quả thực tế vào *Actual Result / Comment*, đính kèm ảnh bằng chứng (nếu Không đạt/Bị chặn), rồi ghi `Có` vào ô cập nhật AIO Tests. Ca Không đạt: thử lặp 2–3 lần để biết tần suất, ghi vào Ghi chú. Điền xong đổi `trang_thai: CHO_RA_SOAT` (hoặc `DAT` theo thống nhất nhóm) và đồng bộ git.

### B10b – Kiểm tra phiếu (người rà soát chạy Prompt R), rồi tác giả chạy prompt này

```text
Đọc HoSo_N07/toi.local.md và QUY TẮC CHUNG (mục D5). Với phiếu chạy của tôi có trang_thai DAT trong HoSo_N07/nhap/*/B10_phieu_L1_*.md:
1. Kiểm lại: mọi ca có ngày giờ; kết quả thực tế là mô tả quan sát (không phải "như mong đợi"); kết quả chạy đúng 5 giá trị; ca Không đạt/
   Bị chặn có ảnh tồn tại đúng tên trong HoSo_N07/bang_chung/; thời gian là số; kiểm tra ô "Đã cập nhật AIO Tests Cycle L1" (nếu đang ghi "Chưa" thì nhắc chạy bước B10c ngay sau khi đẩy Jira). Thiếu trường bắt buộc thì báo tôi, dừng.
2. Ca có thực tế khác mong đợi nhưng ghi Đạt (hoặc ngược lại) → báo tôi xác nhận, dừng.
3. Chuyển phiếu thành bản nháp đẩy Jira HoSo_N07/nhap/<cụm>/B10_lan_chay_<họ tên>.md (khối trạng thái buoc B10, trang_thai DAT):
   mỗi ca một sub-task "Lần chạy" dưới TC: Summary "[L1][TC-xxx] <Summary TC>"; trường Kết quả chạy, Thời gian chạy phút, Environment;
   Assignee = tôi; Description = Ngày giờ · Kết quả thực tế · Ghi chú; đính kèm ảnh. Không sửa nội dung tôi đã ghi.
4. Thống kê Đạt/Không đạt/Bị chặn/Không chạy được/Bỏ qua để đối chiếu khớp với Cycle L1 trên AIO Tests.
Sau đó nhắc tôi chạy Prompt J-PUSH.
```

### B10c – Đồng bộ kết quả thực thi L1 và Bug sang AIO Tests Cycle `L1` (mọi thành viên chạy sau B10b / B11)

```text
Đọc HoSo_N07/toi.local.md và HoSo_N07/jira/jira_config.md. Chạy Prompt J-PULL (hoặc đọc phiếu B10_phieu_L1_<tên tôi>.md / B10_lan_chay_<tên tôi>.md và danh sách Bug đã đẩy trên Jira trong HoSo_N07/jira/snapshot/latest/lan_chay.json, bug.json) để lấy toàn bộ các Lần chạy L1 và Bug của tôi.
Mở trình duyệt vào Jira space OMNI (https://nhom6dacntt.atlassian.net) → mục AIO Tests → Cycles → chọn Cycle "L1 - Thực thi toàn hệ thống OmniMart" (OMNI-CY-4). Nếu chưa đăng nhập thì dừng hỏi tôi đăng nhập trước.
Với TỪNG ca kiểm thử [TC-xxx] thuộc phần của tôi trong Cycle L1:
1. Cập nhật trạng thái thực thi theo ánh xạ: Đạt → Passed · Không đạt → Failed · Bị chặn → Blocked · Không chạy được / Bỏ qua → Not Run.
2. Với các ca Failed / Blocked: ghi ngắn gọn kết quả thực tế quan sát được vào ô Comment / Actual Result của Run 1.
3. Với các ca Failed đã có Bug trên Jira (B11): bấm Add Defect (tab gắn Jira issue có sẵn) và gắn đúng khoá Bug OMNI-xxx tương ứng với [TC-xxx] đó (không tạo Bug trùng mới).
4. Kiểm tra lại báo cáo Execution Summary và mục Defects của Cycle OMNI-CY-4 xem số lượng Passed / Failed / Blocked / Defects đã tăng khớp với dữ liệu Jira của tôi.
5. Cập nhật ô "Đã cập nhật AIO Tests Cycle L1" thành "Có" trong phiếu HoSo_N07/nhap/<cụm>/B10_phieu_L1_*.md của tôi.
Báo lại: số ca đã cập nhật theo từng trạng thái, danh sách khoá Bug đã gắn Defect, và ca nào bị thiếu/lỗi (nếu có).
```

**Xong khi:** mọi TC được giao có sub-task Lần chạy L1 trên Jira và kết quả thực thi đã được cập nhật đầy đủ vào Cycle `L1` (`OMNI-CY-4`) trên AIO Tests.

## B11. Báo cáo lỗi

**Ai:** người phát hiện viết; Lê Quang Trường rà soát và xác nhận trên Jira. **Khi nào:** ngay sau B10b của mỗi người.

```text
Chạy Prompt J-PULL. Đọc HoSo_N07/toi.local.md, HoSo_N07/jira/jira_config.md, QUY TẮC CHUNG (mục D5), slide
SlideLyThuyet/TaiLieuPDF/Bai6_Tieu_chuan_hoan_thanh_Theo_doi_Bao_cao_loi_TLU_Master_v5.pdf (phần báo cáo lỗi), snapshot Jira:
Lần chạy do tôi chạy có Kết quả chạy = Không đạt, Ca kiểm thử, Yêu cầu, Bug đã có; ảnh trong HoSo_N07/bang_chung/; và (nếu tôi là
Nguyễn Phan Anh) mục "Đề xuất báo lỗi" trong HoSo_N07/nhap/CHUNG/B7_hop_trang.md.
Viết HoSo_N07/nhap/<cụm của YC bị vi phạm>/B11_bug_<họ tên không dấu>.md (khối trạng thái buoc B11, trang_thai CHO_RA_SOAT):
1. Với mỗi ca Không đạt: tìm YC bị vi phạm. YC có Mức tin cậy = Phỏng đoán → KHÔNG tạo Bug; đưa vào mục "Cần xác nhận trước khi báo lỗi"
   kèm câu hỏi và đề xuất NV mới.
2. Tìm trên snapshot Bug trùng (cùng YC + cùng hành vi). Trùng → chỉ thêm liên kết TC mới vào Bug cũ (hành động "sửa").
3. Gộp các ca Không đạt cùng nguyên nhân thành 1 Bug. Mã tạm "BUG-<số cụm>??" (J-PUSH cấp số).
4. Mỗi Bug: Summary "[BUG-x??] <Nơi> – <hành vi sai> – <điều kiện>"; trường Severity (giá trị trong jira_config.md, kèm 1 câu lý do theo tác
   động), Tần suất tái hiện (theo số lần thử lặp ghi trong Lần chạy), Environment (chép từ Lần chạy); Labels = 1 nhãn loại lỗi + 1 nhãn cụm
   (jira_config.md); Priority để trống; Description = Tiền điều kiện (tài khoản, DL) · Bước tái hiện (tối thiểu, đánh số) · Kết quả thực tế ·
   Kết quả mong đợi và căn cứ (YC-xxx, LN-xxx) · Ghi chú (nếu nghi vị trí mã thì ghi "nghi ngờ file:dòng"); đính kèm ảnh TC-xxx-L1.png
   (đổi tên bản sao thành BUG-x??.png khi đẩy).
5. Liên kết: Bug relates to TC, YC, Lần chạy; Bug blocks TC nếu lỗi làm ca khác Bị chặn.
6. Không đề xuất sửa lỗi, không lập kế hoạch kiểm lại.
```

**Sau khi đẩy:**
- Trường mở từng Bug mới trên Jira, chuyển NEW → CONFIRMED / NEED MORE INFO / DUPLICATE / NOT A BUG / REJECTED và đặt Priority.
- **Đồng bộ lên AIO Tests:** Sau khi đẩy Bug lên Jira, chạy lại **Prompt B10c** (hoặc mở tay từng ca `Failed` trong **AIO Tests → Cycles → `OMNI-CY-4`** → bấm **Add Defect** → gắn khoá Bug `OMNI-xxx`) để báo cáo & mục **Defects** trên AIO Tests phản ánh đầy đủ lỗi.

**Xong khi:** mọi Lần chạy Không đạt liên kết tới Bug (trên cả Jira và AIO Tests Cycle `L1`), hoặc có NV ghi lý do.

## B12. Kiểm thử tự động Selenium (Python, Page Object)

**Ai:** Hà Doãn Quân. **Khi nào:** viết mã sau B6; chạy lặp khi hệ thống chạy ổn định.

**Công cụ:** Python 3 + `selenium` 4.x (Selenium Manager tự tải driver) + `pytest`; báo cáo `--junitxml`. **Mẫu thiết kế bắt buộc: Page Object Model.**

**Hiện trạng locator** (đã quét mã): WebClient có 17 thuộc tính `id`, WebAdmin 18; **không có** `name` hay `data-testid`; phần lớn là style nội dòng. Locator chủ yếu dựa vào `id` (nếu có), `placeholder`, `type`, văn bản nút/nhãn (XPath theo văn bản), URL – vì vậy mọi locator phải tập trung trong lớp trang.

**10 quy tắc Page Object**

| # | Quy tắc | Đúng | Sai |
|---|---|---|---|
| P1 | Mỗi trang/route là một lớp trong `pages/`; phần dùng chung là component trong `pages/components/` | `CheckoutPage` cho `/checkout`; `Navbar`, `Toast`, `Sidebar` | Một lớp "AppPage" cho mọi trang |
| P2 | Mọi lớp kế thừa `BasePage` (driver, base_url, chờ tường minh, open, click, type, text_of, current_path) | `class LoginPage(BasePage)` | Mỗi lớp tự viết hàm chờ |
| P3 | Locator là hằng tuple đầu lớp, khai báo một lần, có chú thích nguồn JSX:dòng | `EMAIL = (By.CSS_SELECTOR, "input[type='email']")  # Login.jsx:NN` | Locator nằm trong test |
| P4 | Test không gọi `find_element`, không import `By`, `WebDriverWait` | `login_page.login(email, mk)` | `driver.find_element(...)` trong `tests/` |
| P5 | Hàm lớp trang là hành động nghiệp vụ | `add_to_cart(qty)`, `apply_voucher(code)` | `click_button_3()` |
| P6 | Hàm chuyển trang trả về trang đích; hàm đọc trả về giá trị | `place_order()` → `OrderDetailPage`; `get_total()` → `int` | Trả WebElement |
| P7 | Không assert trong lớp trang | assert trong test | assert trong `pages/` |
| P8 | Chỉ chờ tường minh trong `BasePage`; implicit wait = 0; không `time.sleep` | `self.wait_visible(self.TOTAL)` | `time.sleep(2)` |
| P9 | Chuyển "500.000₫" → 500000 trong `utils/money.py`/lớp trang | `parse_vnd()` | Cắt chuỗi trong test |
| P10 | Đăng nhập theo vai, dọn localStorage là fixture trong `conftest.py` dùng lớp trang; dữ liệu từ `data/*.csv` | fixture `logged_in_customer` | Lặp bước đăng nhập trong từng test |

**Bản đồ route → lớp** (route thật trong `WebClient/src/App.jsx`, `WebAdmin/src/App.jsx`; chỉ tạo lớp cho trang KBA dùng):

| Ứng dụng | Route | Tệp JSX | Lớp |
|---|---|---|---|
| WebClient | `/login` | `pages/Login.jsx` | `pages/client/login_page.py` · `LoginPage` |
| WebClient | `/signup` | `pages/SignUp.jsx` | `pages/client/signup_page.py` · `SignUpPage` |
| WebClient | `/` | `pages/StoreHome.jsx` | `pages/client/home_page.py` · `HomePage` |
| WebClient | `/product/:id` | `pages/ProductDetail.jsx` | `pages/client/product_detail_page.py` · `ProductDetailPage` |
| WebClient | `/cart` | `pages/Cart.jsx` | `pages/client/cart_page.py` · `CartPage` |
| WebClient | `/checkout` | `pages/Checkout.jsx` | `pages/client/checkout_page.py` · `CheckoutPage` |
| WebClient | `/orders`, `/orders/:id` | `pages/OrderHistory.jsx`, `pages/OrderDetail.jsx` | `order_history_page.py`, `order_detail_page.py` |
| WebClient | `/profile` | `pages/Profile.jsx` | `pages/client/profile_page.py` · `ProfilePage` |
| WebClient | `/vouchers` | `pages/Vouchers.jsx` | `pages/client/vouchers_page.py` · `VouchersPage` |
| WebClient | chung | `components/Navbar.jsx`, `components/Toast.jsx` | `pages/components/navbar.py`, `toast.py` |
| WebAdmin | `/login` | `pages/Login.jsx` | `pages/admin/admin_login_page.py` · `AdminLoginPage` |
| WebAdmin | `/admin/orders` | `pages/Orders.jsx` | `pages/admin/orders_page.py` · `AdminOrdersPage` |
| WebAdmin | `/admin/vouchers` | `pages/Vouchers.jsx` | `pages/admin/vouchers_page.py` · `AdminVouchersPage` |
| WebAdmin | `/admin/users` | `pages/Users.jsx` | `pages/admin/users_page.py` · `AdminUsersPage` |
| WebAdmin | `/admin/shipper` | `pages/ShipperPortal.jsx` | `pages/admin/shipper_portal_page.py` · `ShipperPortalPage` |
| WebAdmin | chung | `components/Sidebar.jsx` | `pages/components/sidebar.py` |

**Cấu trúc thư mục:**

```text
HoSo_N07/kichban_tu_dong/selenium/
├── README.md            # cài đặt, biến môi trường, lệnh chạy, quy tắc P1–P10
├── requirements.txt     # selenium, pytest (phiên bản cố định)
├── pytest.ini           # testpaths = tests; markers: smoke, client, admin, kba01…
├── conftest.py          # fixture driver, fixture trang, đăng nhập theo vai, dọn localStorage, chụp ảnh khi lỗi
├── pages/
│   ├── base_page.py
│   ├── components/      # navbar.py, toast.py, sidebar.py
│   ├── client/
│   └── admin/
├── utils/               # config.py, money.py, data_loader.py
├── data/                # tai_khoan.csv, bien_phi_ship.csv, voucher.csv
├── tests/               # test_kba01_….py … (chỉ gọi fixture + Page Object + assert)
├── tools/tong_hop.py    # đọc bao_cao/*.xml → số lần chạy/đạt/thời gian theo KBA
└── bao_cao/             # ket_qua_<n>.xml, anh_loi/ (không đẩy git)
```

### B12a – Thiết kế

```text
Chạy Prompt J-PULL. Đọc HoSo_N07/cau_hinh_nhom.md mục 7, QUY TẮC CHUNG (mục D5) và mục B12 của testing-deliverables-workflow-v2.md
(10 quy tắc, bản đồ route → lớp, cấu trúc thư mục). Đọc snapshot Jira: Ca kiểm thử có Tự động hoá được = Có, Bộ dữ liệu. Đọc mã giao diện:
WebClient/src/App.jsx, WebClient/src/pages/*.jsx, WebClient/src/components/*.jsx, WebClient/src/context/AuthContext.jsx,
WebClient/src/context/CartContext.jsx, WebClient/src/api/client.js, WebAdmin/src/App.jsx, WebAdmin/src/pages/*.jsx, WebAdmin/src/components/Sidebar.jsx.
Viết HoSo_N07/nhap/CHUNG/B12a_thiet_ke.md (khối trạng thái buoc B12a, cum CHUNG, trang_thai CHO_RA_SOAT):
1. Chọn 6–10 ca: đăng nhập theo vai, thêm vào giỏ, đặt hàng quanh biên 499.999/500.000/500.001, áp voucher hợp lệ/hết hạn/dưới min_order,
   huỷ đơn pending, customer bị chặn khi vào WebAdmin, shipper nhận đơn. Bảng chọn/loại kèm lý do. Gom thành KBA-01… (một KBA = một tệp test,
   tham số hoá nhiều ca bằng @pytest.mark.parametrize đọc CSV).
2. Bảng lớp Page Object (chỉ lớp được dùng): với mỗi lớp – locator (tên hằng | By | giá trị | nguồn tệp JSX:dòng) theo thứ tự ưu tiên
   id → placeholder/type → văn bản nút/nhãn (XPath) → cấu trúc DOM (ghi rủi ro dễ vỡ); hàm nghiệp vụ (tên | tham số | trả về | locator dùng).
   KHÔNG đề xuất sửa mã sản phẩm để thêm id.
3. Mỗi KBA: tiền điều kiện (seed_qa.sql đã chạy, fixture đăng nhập), luồng gọi Page Object (VD LoginPage.login → HomePage.open_product →
   ProductDetailPage.add_to_cart → CartPage.go_to_checkout → CheckoutPage.get_shipping_fee), assert cụ thể lấy từ Kết quả mong đợi của TC,
   bước dọn.
4. Nội dung data/*.csv (cột, các dòng).
Cuối tệp: tự kiểm (mỗi locator có nguồn JSX:dòng mở ra đúng; không lớp thừa).
```

### B12b – Viết mã (sau khi B12a DAT)

```text
Đọc HoSo_N07/nhap/CHUNG/B12a_thiet_ke.md, HoSo_N07/cau_hinh_nhom.md mục 7, mục B12 của testing-deliverables-workflow-v2.md.
Tạo dự án trong HoSo_N07/kichban_tu_dong/selenium/ đúng cấu trúc thư mục ở B12:
1. requirements.txt: selenium>=4.20, pytest>=8 (không thêm thư viện khác). pytest.ini: testpaths = tests; markers smoke, client, admin,
   kba01…kbaNN; addopts = -ra.
2. utils/config.py đọc biến môi trường: BROWSER (chrome mặc định | edge), HEADLESS (1 = ẩn), CLIENT_URL (mặc định http://localhost:5174),
   ADMIN_URL (mặc định http://localhost:5173), TIMEOUT (mặc định 10 giây). utils/money.py: parse_vnd("1.234.567₫") → 1234567.
   utils/data_loader.py: đọc CSV utf-8 thành list dict.
3. pages/base_page.py – BasePage(driver, base_url, timeout): open(path), wait_visible(loc), wait_clickable(loc), click(loc), type(loc, text)
   (xoá rồi nhập), text_of(loc), is_visible(loc) (không ném lỗi), current_path(), wait_url_contains(s). Chỉ WebDriverWait + expected_conditions.
4. Lớp trang/component đúng B12a: kế thừa BasePage; locator hằng đầu lớp kèm "# Tệp.jsx:dòng"; hàm chuyển trang trả về lớp trang đích;
   hàm đọc trả về giá trị Python; không assert; không trả WebElement.
5. conftest.py: fixture driver (scope function, Selenium Manager, implicit wait 0, cửa sổ 1366x900); fixture client_url, admin_url;
   fixture trang; fixture logged_in_customer, logged_in_vip, logged_in_admin, logged_in_shipper (dùng LoginPage/AdminLoginPage, tài khoản từ
   data/tai_khoan.csv); sau mỗi ca xoá localStorage (omnimart_token, omnimart_user, omnimart_cart) và cookie; hook pytest_runtest_makereport
   lưu ảnh bao_cao/anh_loi/<tên ca>.png khi ca lỗi.
6. tests/test_kbaXX_<tên>.py: tên hàm chứa mã TC (VD test_TC_312_mien_phi_ship_500000); marker KBA và cụm; dữ liệu qua data_loader;
   chỉ dùng fixture + Page Object + assert; assert theo Kết quả mong đợi của TC (không theo hành vi hiện tại); ca có Bug đã biết vẫn
   assert theo mong đợi, ghi mã Bug trong docstring.
7. tools/tong_hop.py: đọc mọi bao_cao/ket_qua_*.xml, in bảng theo KBA (theo marker hoặc tên tệp): số lần chạy, số lần đạt, thời gian
   trung bình (giây), danh sách lần lỗi + thông báo.
8. README.md: mục cài đặt, chạy, chạy lặp, quy tắc P1–P10, cách thêm trang mới (đúng các lệnh ở phần "Lệnh chạy" của B12 trong sổ tay).
9. Chỉ chạy "python -m pytest --collect-only -q" để kiểm mã nạp được. Không chạy test thật.
Báo danh sách tệp đã tạo + đầu ra collect-only.
```

**Lệnh chạy** (Quân chạy, khi hệ thống đang chạy và vừa reset dữ liệu), trong thư mục `Kiem-thu-N07`:

```powershell
Set-Location HoSo_N07\kichban_tu_dong\selenium
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest -v --junitxml=bao_cao/ket_qua_1.xml
```

Chạy lặp 5 lần (mỗi lần trước khi chạy nên reset dữ liệu nếu kịch bản làm thay đổi dữ liệu):

```powershell
1..5 | ForEach-Object { python -m pytest -q --junitxml="bao_cao/ket_qua_$_.xml" }
python tools/tong_hop.py
```

**Đẩy tự động kết quả JUnit XML sang AIO Tests (`OMNI-CY-5` – `B12 - Selenium Automation`) ngay sau khi chạy:** đặt token lấy từ *AIO Tests → My Settings → API Token* vào biến môi trường (không lưu vào tệp hay Git), rồi chạy `curl.exe`:

```powershell
$env:AIO_API_TOKEN = "YzM3YzQ1ZmYtZDhiOC00ODcxLWI3NTMtNGU1MDMxZjdjOWY1LjFiZWNhZWI1LWFiN2YtNDNmZi1hNjdkLWY2MTA1OGZkYjU1OA=="
curl.exe -X POST "https://tcms.aiojiraapps.com/aio-tcms/api/v1/project/OMNI/testcycle/OMNI-CY-5/import/results?type=JUnit" `
  -H "Authorization: AioAuth $env:AIO_API_TOKEN" `
  -H "Accept: application/json" `
  -F "file=@bao_cao/ket_qua_1.xml" `
  -F "createNewRun=true" `
  -F "addCaseToCycle=true" `
  -F "createCase=true"
```

*(Đổi `createNewRun=false` nếu muốn ghi đè lần chạy hiện tại thay vì tạo thêm Run mới; nếu chạy lặp 5 lần có thể ghép vào cuối vòng lặp `ForEach-Object` để cập nhật trạng thái lên AIO Tests ngay sau mỗi lần chạy.)*

Nếu PowerShell chặn `Activate.ps1`: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` rồi chạy lại.

### B12d – Kiểm tra tuân thủ Page Object (người khác Quân chạy)

```text
Đọc mục B12 của testing-deliverables-workflow-v2.md (quy tắc P1–P10, bản đồ route → lớp) và HoSo_N07/nhap/CHUNG/B12a_thiet_ke.md.
Rà mã trong HoSo_N07/kichban_tu_dong/selenium/ (chỉ đọc, không sửa):
1. Tìm chuỗi, mỗi mục phải ra 0 kết quả: trong tests/ – "find_element", "import By", "from selenium.webdriver.common.by", "WebDriverWait",
   "time.sleep"; trong pages/ và utils/ – "assert ", "time.sleep"; mọi tệp – implicitly_wait khác 0; chuỗi giống token/mật khẩu ngoài 123456.
2. Đọc mã: mọi lớp trong pages/client, pages/admin, pages/components kế thừa BasePage; locator chỉ là hằng đầu lớp, có chú thích JSX:dòng và
   mở tệp JSX thấy đúng; hàm chuyển trang trả về lớp trang đích; không hàm nào trả WebElement; không trùng locator giữa các lớp;
   chuyển đổi tiền không nằm trong test; đăng nhập lặp lại đã là fixture.
3. So với B12a: lớp/hàm thiếu hoặc thừa.
Ghi HoSo_N07/nhap/CHUNG/B12d_kiem_tra_pom.md: bảng | Quy tắc | Đạt/Không đạt | Tệp:dòng vi phạm | Đề xuất sửa | + kết luận.
```

### B12c – Tổng hợp kết quả và đẩy Jira (sau khi đã chạy lặp đủ số lần)

```text
Đọc HoSo_N07/cau_hinh_nhom.md mục 7, QUY TẮC CHUNG (mục D5), HoSo_N07/nhap/CHUNG/B12a_thiet_ke.md, HoSo_N07/nhap/CHUNG/B12d_kiem_tra_pom.md,
snapshot Jira (Ca kiểm thử, Bug). Chạy trong HoSo_N07/kichban_tu_dong/selenium: ".\.venv\Scripts\python tools/tong_hop.py",
".\.venv\Scripts\python --version", ".\.venv\Scripts\pip show selenium pytest".
Viết HoSo_N07/nhap/CHUNG/B12_kba.md (khối trạng thái buoc B12, cum CHUNG, trang_thai CHO_RA_SOAT): mỗi KBA một work item
"Kịch bản tự động" Summary "[KBA-xx] <tên>"; trường Số lần chạy, Số lần đạt, Thời gian chạy giây (đúng số tong_hop.py in ra);
Ổn định = "Ổn định" nếu mọi lần cùng kết quả, "Không ổn định" nếu kết quả thay đổi giữa các lần, "Chưa đủ số lần chạy để kết luận" nếu
ít hơn số lần ở cau_hinh_nhom.md; Description = Ca phủ · Công cụ + phiên bản (Python, selenium, pytest, Chrome) · Tệp test và các lớp
Page Object dùng · Lệnh chạy · Tiền điều kiện môi trường · Nguồn dữ liệu (tệp CSV) · Điều kiện kiểm tra · Kết quả B12d · Nguyên nhân không
ổn định (chỉ ra lớp/locator liên quan); liên kết relates to TC; đính kèm bao_cao/*.xml và ảnh trong bao_cao/anh_loi/.
Ca thất bại ổn định trùng Bug đã có → liên kết; thất bại mới → mục "Cần kiểm tay trước khi báo lỗi" (không tự tạo Bug).
```

**Xong khi:** B12d kết luận Đạt; mọi KBA trên Jira có số liệu thật và kết quả JUnit XML đã được đẩy vào Cycle Automation (`OMNI-CY-5`) trên AIO Tests.

## B13. Chỉ số và cập nhật rủi ro

**Ai:** Nguyễn Phan Anh. **Khi nào:** sau B10–B12. Trước khi chạy: điền mục 8 của `cau_hinh_nhom.md` (giờ làm ngoài, hỏi cả nhóm).

```text
Chạy Prompt J-PULL. Đọc HoSo_N07/cau_hinh_nhom.md, HoSo_N07/jira/jira_config.md, QUY TẮC CHUNG (mục D5), snapshot Jira mới nhất của mọi
work type, DOC-03 mục 12.
1. Viết script HoSo_N07/jira/tools/chi_so.py (chỉ đọc snapshot JSON) tính và in: số US; số AC; số AC có ≥ 1 TC (đọc mục "AC phủ" trong Description TC) và tỷ lệ phủ AC = AC có TC ÷ tổng AC;
   số US có ≥ 1 TC Không đạt; số YC; số KB; số TC; số TC đã chạy (Lần chạy L1 khác
   "Không chạy được" và "Bỏ qua"); số Đạt; Không đạt; Bị chặn; tỷ lệ đạt = Đạt ÷ đã chạy; tỷ lệ đã chạy = đã chạy ÷ TC; tổng Bug; Bug theo
   Severity; Bug hợp lệ còn mở (trạng thái không thuộc DUPLICATE, NOT A BUG, REJECTED); mật độ lỗi = Bug hợp lệ ÷ YC; Bug/giờ (giờ = tổng
   Thời gian chạy của Lần chạy + Thời lượng phiên khám phá + giờ làm ngoài ở cau_hinh_nhom.md mục 8); số TC có KBA; tỷ lệ tự động = TC có
   KBA ÷ TC; phủ nhánh trung bình WB-F; DSI = Σ(trọng số × số Bug) ÷ tổng Bug với trọng số Nghiêm trọng 4, Cao 3, Trung bình 2, Thấp 1
   (Đề xuất cải tiến không tính). Ghi rõ "không áp dụng" cho thời gian sửa, DRE, tỷ lệ mở lại (không sửa lỗi). Chạy script.
2. Viết câu JQL cho các chỉ số đếm trực tiếp được (dùng khoá space trong jira_config.md; không dùng resolution).
3. Bảng Bug hợp lệ theo cụm × Severity (+ mật độ/YC của cụm) và theo kỹ thuật của KB phát hiện.
4. Tính lại Điểm rủi ro mọi RR; đề xuất cập nhật trạng thái RR kèm căn cứ.
Viết HoSo_N07/nhap/CHUNG/B13_chi_so.md (khối trạng thái buoc B13, cum CHUNG, trang_thai CHO_RA_SOAT): Tài liệu "[DOC-05] Chỉ số kiểm thử"
với bảng | Chỉ số | Công thức/JQL | Giá trị | So với DOC-03 mục 12 | Nhận xét (nguyên nhân, không chỉ lặp số) |; các bảng phân bố; cập nhật RR.
```

**Bạn làm tay sau khi đẩy:** lưu các JQL thành bộ lọc và dựng dashboard theo `jira_config.md` (Filters → Save filter; Dashboards → Create dashboard → Add gadget).

## B14. Ma trận truy vết

**Ai:** Trương Nguyễn Chí Nguyên. **Khi nào:** sau B13.

```text
Chạy Prompt J-PULL. Đọc QUY TẮC CHUNG (mục D5), snapshot Jira mới nhất (Story, Yêu cầu, Kịch bản, Phân tích đầu vào, Ca kiểm thử, Lần chạy,
Bug, Kịch bản tự động) kèm liên kết.
1. Viết script HoSo_N07/jira/tools/truy_vet.py (chỉ đọc snapshot) đi theo liên kết, mỗi YC đúng một dòng:
   | US | YC | Cụm | KB | PT ("—" nếu không áp dụng) | TC | Đã chạy (Đã chạy/Chưa chạy/Bị chặn) | Kết quả L1 (Không đạt nếu ≥ 1 TC Không đạt;
   Đạt nếu mọi TC Đạt; "—" nếu chưa chạy) | Bug | Tự động (Có nếu có TC thuộc KBA) | Trạng thái truy vết |.
   Trạng thái truy vết: "Thiếu thiết kế" nếu không có KB hoặc TC; "Chưa chạy" nếu còn TC chưa có Lần chạy L1; "Đầy đủ" nếu mọi TC đã chạy.
   (YC thuộc nhiều US ghi các mã US cách nhau dấu phẩy; YC không thuộc US nào ghi "—".)
2. Bảng tóm tắt theo US, mỗi US một dòng: | US | Cụm | Vai | Số YC | Số AC | AC có TC | Số TC | Đã chạy | Kết quả L1 (Không đạt nếu
   ≥ 1 TC Không đạt) | Bug |. Bảng AC, mỗi AC một dòng: | AC | TC phủ (đọc mục "AC phủ" của TC) | Kết quả L1 |. Dòng tổng: "AC phủ x/tổng".
3. Liệt kê: YC thiếu thiết kế; YC chưa chạy; TC không truy về YC; Bug không truy về YC; US không có YC hoặc không có TC; AC không có TC.
Viết HoSo_N07/nhap/CHUNG/B14_truy_vet.md (khối trạng thái buoc B14, cum CHUNG, trang_thai CHO_RA_SOAT): Tài liệu "[DOC-06] Ma trận truy vết"
= bảng YC + bảng US + bảng AC + 6 danh sách + cách chạy lại script.
```

**Xong khi:** 6 danh sách trống hoặc mỗi dòng có lý do; AC phủ 100%.

## B15. Báo cáo tổng kết

**Ai:** Lê Quang Trường (Test Lead); cả nhóm góp mục 9 và 12. **Khi nào:** sau B14.

```text
Chạy Prompt J-PULL. Đọc HoSo_N07/cau_hinh_nhom.md, QUY TẮC CHUNG (mục D5), snapshot Jira: DOC-01, DOC-03, DOC-05, DOC-06, Bug, Kịch bản tự động,
Hàm hộp trắng, Rủi ro; slide SlideLyThuyet/TaiLieuPDF/Bai6_Tieu_chuan_hoan_thanh_Theo_doi_Bao_cao_loi_TLU_Master_v5.pdf (báo cáo tổng kết).
Viết HoSo_N07/nhap/CHUNG/B15_tong_ket.md (khối trạng thái buoc B15, cum CHUNG, trang_thai CHO_RA_SOAT): Tài liệu
"[DOC-07] Báo cáo tổng kết kiểm thử", Description gồm:
Đầu (hệ thống và commit, kỳ kiểm thử, tổng giờ công, thành viên) · 1 Tóm tắt (5–7 câu) · 2 Phạm vi đã kiểm (Cụm | Số US đã kiểm / tổng | Số YC phủ / tổng; US có lỗi – theo bảng US của DOC-06) ·
3 Phạm vi chưa kiểm và lý do (đối chiếu DOC-03 mục 3 + YC chưa chạy ở DOC-06) · 4 Số liệu (từ DOC-05, cột So với kế hoạch) ·
5 Phân bố lỗi (cụm × Severity, nhận định, theo kỹ thuật) · 6 Ba lỗi đáng chú ý – đề xuất 3 lỗi theo "mức đáng học" (kỹ thuật nào tìm ra, vì sao
dễ bỏ sót) để nhóm chốt · 7 Lỗi đang mở và rủi ro nếu phát hành (mọi Bug hợp lệ đều còn mở vì nhóm không sửa) · 8 Đánh giá tiêu chuẩn hoàn thành
(từng tiêu chí DOC-03 mục 12: Đạt/Không đạt + số liệu) · 9 Vùng nghi còn lỗi (chỗ nhiều lỗi, chỗ chưa phủ, giả thuyết D7 chưa kiểm) ·
10 Kết luận và kiến nghị – dạng "Trong phạm vi đã kiểm thử với tiêu chuẩn đã đặt, hệ thống đạt/chưa đạt…; các vùng chưa kiểm thử còn là
rủi ro chưa biết"; kiến nghị phát hành kèm điều kiện gắn với Bug còn mở theo Severity; KHÔNG viết "hệ thống không có lỗi" ·
11 Đánh giá công cụ tự động (dựa trên số lần chạy/đạt thật của KBA và số phủ thật của WB-F; kịch bản chưa ổn định) ·
12 Điều sẽ làm khác (về cách làm; để khung + gợi ý từ dữ kiện để nhóm viết) · 13 Phụ lục (bộ lọc JQL, dashboard, đường dẫn mã tự động).
Cuối tệp: bảng đối chiếu | Mục | Số liệu | Nguồn trên Jira |.
```

**Xong khi:** DOC-07 trên Jira, nhóm đã chốt mục 6, 9, 12.

## B16. Rà soát cuối

**Ai:** Đặng Hải Đăng. **Khi nào:** trước hạn nộp ít nhất 2 ngày.

```text
Chạy Prompt J-PULL. Đọc mục D9 và D5 của testing-deliverables-workflow-v2.md, HoSo_N07/cau_hinh_nhom.md, HoSo_N07/jira/jira_config.md,
snapshot Jira mới nhất, thư mục HoSo_N07/kichban_tu_dong/selenium/ và OmniMart_BTL-main/MobileApp/backend/tests/.
1. Kiểm từng dòng D9 bằng số đếm thật; ghi Đạt/Không đạt + bằng chứng (JQL, mã work item, đường dẫn tệp).
2. Kiểm thêm: mọi Summary có mã nghiệp vụ; không trùng mã; không work item nào về Mobile App; không có .env, token, MSSV, điện thoại trên Jira
   hay trong git (tìm trong git ls-files); mọi Bug có YC + TC + tệp đính kèm; mọi bản nháp trong HoSo_N07/nhap/ ở trạng thái DA_DAY_JIRA.
3. Nếu jira_config.md ghi giảng viên yêu cầu xuất tệp: liệt kê định dạng và đề xuất script xuất (chưa viết khi chưa được yêu cầu).
Viết HoSo_N07/nhap/CHUNG/B16_danh_muc.md (khối trạng thái buoc B16, cum CHUNG, trang_thai CHO_RA_SOAT): Tài liệu
"[DOC-08] Danh mục kiểm tra hồ sơ" = bảng | Sản phẩm | Work item/bằng chứng | Mục tiêu | Tự đánh giá (Đã đủ/Còn thiếu/Chưa làm) | Ghi chú |
+ danh sách việc phải làm trước khi nộp (ai làm).
```

**Xong khi:** D9 đạt hết.

---

# PHẦN D – THAM CHIẾU

## D1. Quyết định đã chốt và căn cứ

| # | Quyết định (2026-12-19) | Căn cứ kiểm tra | Áp dụng |
|---|---|---|---|
| Q1 | Không kiểm thử Mobile App | Backend ở `MobileApp/backend` được WebClient/WebAdmin gọi → backend vẫn trong phạm vi. Endpoint chỉ mobile gọi (đã quét lời gọi API của 2 web): `/cart/*` (giỏ web lưu localStorage `omnimart_cart` – `WebClient/src/context/CartContext.jsx:14-19`), `/seller/*`, `/admin/shops*`, `POST /orders/:id/complete`, `POST /auth/forgot-password`, `/admin/password-requests/*` (WebAdmin không gọi), `POST /favorites/toggle` (web chỉ xem yêu thích), `POST /upload`, chat theo sản phẩm, nhánh checkout lấy giỏ từ CSDL (`checkout.js:25-27`) | Đưa vào "Phạm vi không kiểm" (B3) |
| Q2 | Selenium bằng Python, mẫu Page Object | Nhóm loại `web_selenium` (bộ mẫu, sheet "Chọn nhóm") | B12 |
| Q3 | Mẫu biểu chỉ để tham khảo; làm theo mã nguồn (không C++) | Dự án JavaScript; có Jest 30 + supertest, `tests/vouchers.apply.test.js` | B7 dùng Jest + coverage |
| Q4 | Chỉ phát hiện và ghi lỗi; không sửa, không chạy lại sau sửa | — | Một lượt L1; workflow Bug rút gọn; chỉ số sửa lỗi không áp dụng |
| Q5 | Ghi toàn bộ đầu ra vào Jira | Khả thi với điều kiện ở D4 | Mô hình D3 |
| Q6 | Thêm User Story (yêu cầu của giảng viên): Epic = cụm, Story = mục tiêu của một vai, backlog 28 Story rút từ mã nguồn (`cau_hinh_nhom.md` mục 9.2); không làm Story "Admin"/"Bảo mật" riêng | Danh sách tham khảo M1–M12 chỉ để đối chiếu; route và phân quyền thật đọc từ `App.jsx`, `Sidebar.jsx`, `authMiddleware`; tiêu chí chấp nhận chỉ viết lại từ YC/LN | B2c (viết), B2d (kiểm toàn nhóm), B4 (KB bám US), B14 (truy vết US) |

Điểm còn mở: hình thức nộp cho giảng viên (sheet 16 của bộ mẫu yêu cầu `.xlsx`/`.docx`) – ghi ở `jira_config.md` mục C; sheet 16 yêu cầu ≥ 2 lượt chạy – khác Q4, đã ghi trong DOC-03 mục 3.

## D2. Hệ thống OmniMart: phạm vi, endpoint, luật nghiệp vụ

| Thành phần | Thư mục | Công nghệ | Cổng | Phạm vi |
|---|---|---|---|---|
| Backend API | `OmniMart_BTL-main/MobileApp/backend` | Node.js, Express 5, Supabase PostgreSQL, JWT 7 ngày, bcryptjs | 3000 | Có (trừ endpoint chỉ mobile) |
| Web khách hàng | `OmniMart_BTL-main/WebClient` | React 19 + Vite 8 | 5174 | Có |
| Web quản trị + cổng shipper | `OmniMart_BTL-main/WebAdmin` | React 19 + Vite 8 | 5173 | Có |
| Ứng dụng di động | `OmniMart_BTL-main/MobileApp/OmniMart` | React Native / Expo | — | Không |

**Endpoint web gọi** – WebClient: `/auth/login`, `/auth/register`, `/home`, `/products`, `/products/:id`, `/favorites`, `/addresses`, `/checkout`, `/orders`, `/orders/:id`, `/orders/:id/status`, `/reviews`, `/reviews/:id`, `/user/profile`, `/user/upload-avatar`, `/user/upgrade-vip`, `/vouchers/list`, `/vouchers/apply`, `/chat/support/messages/:id`, `/chat/support/send`. WebAdmin: `/auth/login`, `/admin/dashboard`, `/admin/users` (+ `/:id/role`, `/:id/toggle-active`), `/admin/products` (+ `/:id`, `/:id/variants`), `/admin/variants/:id`, `/admin/categories`, `/admin/orders`, `/admin/orders/:id/status`, `/admin/vouchers` (+ `/:id`), `/chat/support/sessions`, `/chat/support/messages/:id`, `/chat/support/send`, `/shipper/orders/pending`, `/shipper/orders/my-deliveries`, `/shipper/orders/:id/claim`, `/shipper/orders/:id/complete`.

**Tài khoản seed** (mật khẩu `123456`): `dang@gmail.com` (admin), `cskh@gmail.com`, `shipper@gmail.com`, `shipper2@gmail.com`, `thukho@gmail.com`, `customer@gmail.com`, `vip@gmail.com` (VIP còn 30 ngày), `vipexpired@gmail.com` (VIP hết hạn), `locked@gmail.com` (bị khoá), `noaddress@gmail.com` (không có địa chỉ). Sản phẩm `[QA]` biên phí ship và biên giá VIP, biến thể tồn kho 0/1/100; voucher `VALID10`, `MIN300`, `CAP50`, `EXPIRED`, `TODAY`, `PCT100`; đơn mẫu 1 pending (customer), 2 shipped, 3 completed, 4 cancelled, 5 pending (vip). WebAdmin chỉ cho admin/cskh/shipper/thukho vào.

**Trạng thái đơn** (CHECK trong schema): pending, paid, shipped, completed, cancelled; thanh toán: pending, completed, cancelled, refunded. CNPM mô tả Pending → Shipped → Completed.

**Luật nghiệp vụ đọc từ mã** (mức tin cậy ban đầu: Phỏng đoán):

| Luật | Vị trí |
|---|---|
| Miễn phí ship khi tổng sau VIP ≥ 500.000, ngược lại 30.000 – chỉ tính ở giao diện | `WebClient/src/pages/Checkout.jsx:85` |
| Giỏ web ở localStorage, gửi `items` khi đặt hàng | `CartContext.jsx:14-19`, `checkout.js:16-18` |
| Tổng tiền = max(0, tiền hàng + phí ship − giảm giá); phí ship, giảm giá lấy từ request; giá lấy từ CSDL | `checkout.js:13-14, 137` |
| Thiếu địa chỉ → 400 "Missing address"; giỏ rỗng → 400 "Cart is empty" | `checkout.js:19, 59` |
| Voucher: thiếu code/subtotal → 400; không tồn tại → 404; hết hạn → 400; dưới min_order → 400; giảm = subtotal × %, chặn bởi max_discount, làm tròn xuống | `vouchers.js:130-164` |
| `/admin/vouchers` do `admin.js` xử lý trước (`server.js:41-42`), không kiểm hợp lệ như `vouchers.js` | `admin.js:689-711`, `vouchers.js:48-75` |
| Admin/cskh/thukho đổi trạng thái đơn sang pending/shipped/completed/cancelled, không ràng buộc trạng thái nguồn | `admin.js:645-651` |
| Customer chỉ huỷ đơn của mình khi pending/paid | `orders.js:243+` |
| Shipper nhận đơn: không tồn tại → 442; đã có shipper → 400; không kiểm trạng thái | `shipper.js:77-100` |
| Shipper hoàn tất: không phải người nhận và không phải admin → 403; không kiểm trạng thái | `shipper.js:123-138` |
| Nâng VIP không qua thanh toán, hạn = hôm nay + 30 ngày | `user.js:101-109` |
| Đăng ký: kiểm trùng email bằng chuỗi gốc, lưu chữ thường | `auth.js:76-94` |
| Đánh giá bắt buộc product_id, order_id, rating, comment; CSDL ràng buộc rating 1–5, duy nhất (user, product, order) | `reviews.js:34-36`, schema |
| Nút "Quên mật khẩu?" trên web không gắn xử lý | `WebClient/src/pages/Login.jsx:78` |

## D3. Mô hình dữ liệu Jira

Nguyên tắc: trường riêng chỉ cho giá trị cần lọc/đếm; nội dung dài trong Description theo khuôn của từng bước.

| Work type | Thay cho (bộ mẫu) | Parent | Trường riêng | Liên kết | Tạo ở |
|---|---|---|---|---|---|
| Epic (có sẵn) | Cụm | — | Assignee, Labels | — | B1 |
| Tài liệu | 02, Mẫu 1, 04/Mẫu 2, 09, 12B, 14, 15/Mẫu 3, 16 | — | Loại tài liệu (Dropdown: Thông tin hệ thống, Nhật ký quyết định, Đặc tả, Kế hoạch, Thủ tục, Chỉ số, Truy vết, Tổng kết, Danh mục kiểm tra) | relates to | B1–B16 |
| Phiên khám phá | Mẫu 1 mục 1.2.1 | Epic | Ngày (Date); Thời lượng phút (Number) | relates to YC, NV | B2 |
| Story (có sẵn ở mẫu Scrum) – User Story | — (yêu cầu thêm của GV) | Epic | Ưu tiên kiểm thử (Dropdown); Assignee; Labels. AC nằm trong Description, mã `US-xxx-ACn` | relates to YC, P, KB, TC | B2c |
| Yêu cầu | 03 | Epic | Loại YC; Mức tin cậy; Ưu tiên kiểm thử (Dropdown) | relates to US, P, LN, NV, KB, PT, TC, Bug | B2 |
| Luật nghiệp vụ | Mẫu 1 mục 1.6 | Epic | Số lần thử lại (Number) | relates to YC | B2 |
| Nghi vấn | Mẫu 1 mục 1.7 | Epic | — | relates to YC | B2, B5 |
| Kịch bản | 05 | Epic | Kỹ thuật (Checkbox nhiều giá trị); Số ca dự kiến (Number); Ưu tiên kiểm thử | relates to US, YC, TC | B4 |
| Phân tích đầu vào | 06 | Epic | — | relates to YC, TC | B5 |
| Ca kiểm thử | 07A | Epic | Loại ca; Ưu tiên kiểm thử; Tự động hoá được (Dropdown) | relates to Story, KB, YC, PT, DL, KBA, Bug | B6 |
| Lần chạy (Subtask) | 10 | Ca kiểm thử | Kết quả chạy (Dropdown); Thời gian chạy phút (Number); Environment | relates to Bug | B10 |
| Bộ dữ liệu | 08 | — | Phải dọn; Riêng tư (Dropdown) | relates to TC | B8 |
| Hàm hộp trắng | 07B | — | N, E, V(G), Số đường cơ bản, % câu lệnh, % nhánh (Number) | relates to YC | B7 |
| Kịch bản tự động | 13B | — | Số lần chạy, Số lần đạt, Thời gian chạy giây (Number); Ổn định (Dropdown) | relates to TC | B12 |
| Rủi ro | 12A | — | Loại rủi ro (Dropdown); Khả năng, Ảnh hưởng, Điểm rủi ro (Number) | — | B3, B13 |
| Bug (có sẵn) | 11 | — | Severity, Tần suất tái hiện (Dropdown); Environment; Labels; Priority | relates to TC, YC, Lần chạy; blocks TC; duplicates | B11 |

## D4. Khó khăn khi dùng Jira

| Mã | Khó khăn | Cách xử lý trong sổ tay |
|---|---|---|
| K-01 | AI chưa nối Jira | G0.7 |
| K-02 | AI không nhập mật khẩu/token, không vượt xác thực 2 lớp | Bạn tự đăng nhập connector hoặc tự đặt biến môi trường |
| K-03 | Work type, trường, workflow, board phải tạo trên giao diện | G0.6 Bước 2–4 |
| K-04 | Không có trường công thức | Script ở B13, B14 |
| K-05 | Jira Free không có ma trận truy vết/quản lý kiểm thử | Script `truy_vet.py` (B14) |
| K-06 | Loại liên kết riêng cần quyền quản trị site | Dùng relates to / blocks / duplicates |
| K-07 | Description qua API dùng định dạng ADF; bảng lớn có thể hiển thị sai | J-PUSH kiểm, không được thì dùng danh sách |
| K-08 | Gói Free: tối đa 10 người dùng; dung lượng đính kèm và lượt Automation có giới hạn (xem trang gói của site) | Video lớn để link Drive; không dựa vào Automation |
| K-09 | Team-managed không có Resolution | Chỉ số theo Status |
| K-10 | Workflow 15 trạng thái của bài thực hành có nhánh sửa lỗi | Workflow rút gọn (G0.6 Bước 3) |
| K-11 | Có thể có nhiều trường tên Severity trên site | JQL dùng `Severity[Dropdown]` nếu bị trùng tên |
| K-12 | Ghi hàng loạt có thể bị giới hạn tốc độ (429) | J-PUSH dừng và báo; đẩy theo từng bản nháp |
| K-13 | Dữ liệu cá nhân | Không đưa MSSV, email, điện thoại lên Jira |
| K-14 | Sheet 16 của môn yêu cầu nộp `.xlsx/.docx` | Hỏi GV, ghi vào `jira_config.md` |

## D5. Quy tắc chung cho AI (QUY TẮC CHUNG)

```text
QUY TẮC CHUNG (bắt buộc):
1. Căn cứ hợp lệ: mã nguồn OmniMart_BTL-main/ (README.md, BaoCao_OmniMart_CNPM.docx, MobileApp/backend/supabase/seed_qa.sql);
   slide SlideLyThuyet/TaiLieuPDF/*; dữ liệu Jira trong HoSo_N07/jira/snapshot/latest/; bản nháp đã DAT/DA_DAY_JIRA trong HoSo_N07/nhap/;
   HoSo_N07/cau_hinh_nhom.md; HoSo_N07/jira/jira_config.md. Bộ mẫu trong input-materials/ chỉ để tham khảo khung nội dung.
2. Phạm vi: WebClient, WebAdmin và endpoint backend mà web gọi (mục D2). KHÔNG kiểm Mobile App và endpoint chỉ mobile dùng.
3. Mỗi khẳng định về hệ thống kèm nguồn: "file:dòng", "README mục …", "CNPM mục …", "Quan sát P-xx-n". Không có nguồn ghi
   "CHƯA CÓ CĂN CỨ" – không bịa.
4. Mức tin cậy theo HoSo_N07/cau_hinh_nhom.md mục 4. YC Phỏng đoán không được làm căn cứ kết luận lỗi.
5. Không sửa mã sản phẩm, không sửa lỗi, không đề xuất chạy lại sau sửa.
6. Mã nghiệp vụ theo dải của cụm (mục A3); Summary bắt đầu bằng [mã]; giá trị chọn theo D6; tên work type/trường theo D3 và jira_config.md.
7. Bản nháp đặt ở HoSo_N07/nhap/<cụm hoặc CHUNG>/ và có khối trạng thái đầu tệp (mục A3).
8. Gặp điểm chưa rõ/mâu thuẫn: dừng phần đó, ghi mục "Câu hỏi cần chốt". Không tự quyết thay nhóm.
9. Không đọc, không in tệp .env; không ghi token, mật khẩu thật (mật khẩu seed 123456 được phép).
10. Không ghi kết quả thực thi khi không có người chạy thật và bằng chứng.
11. Prompt soạn KHÔNG ghi gì lên Jira. Chỉ Prompt J-PUSH ghi, sau khi người dùng đồng ý trong khung chat.
12. Tiếng Việt có dấu, câu ngắn. Cuối mỗi bản nháp: bảng tự kiểm theo mục "Xong khi" của bước + nguồn đã đọc + câu hỏi cần chốt.
```

## D6. Danh sách giá trị chọn

| Trường | Giá trị |
|---|---|
| Loại YC | Chức năng · Luật nghiệp vụ · Phi chức năng · Giao diện · Bảo mật và phân quyền |
| Mức tin cậy | Có tài liệu · Đã kiểm chứng · Suy ra từ hành vi · Phỏng đoán |
| Ưu tiên kiểm thử | Cao · Trung bình · Thấp |
| Kỹ thuật (KB) | Lớp tương đương · Giá trị biên · Lớp tương đương và giá trị biên · Bảng quyết định · Chuyển trạng thái · Đoán lỗi · Kiểm thử khám phá |
| Loại ca | Luồng chính · Luồng thay thế · Ngoại lệ · Biên · Lớp tương đương không hợp lệ · Bảng quyết định · Chuyển trạng thái · Phi chức năng · Hồi quy |
| Tự động hoá được | Có · Không · Chưa xét |
| Phải dọn | Có · Không |
| Riêng tư | Không · Có – đã ẩn danh · Có – chưa xử lý |
| Kết quả chạy | Đạt · Không đạt · Bị chặn · Không chạy được · Bỏ qua |
| Severity | theo `jira_config.md` (đề xuất: Nghiêm trọng · Cao · Trung bình · Thấp · Đề xuất cải tiến) |
| Tần suất tái hiện | Luôn tái hiện · Thường xuyên · Thỉnh thoảng · Chỉ một lần |
| Loại rủi ro | Môi trường · Dữ liệu · Nhân sự · Phạm vi và yêu cầu · Công cụ · Thời gian |
| Ổn định (KBA) | Ổn định · Không ổn định · Chưa đủ số lần chạy để kết luận |
| Loại tài liệu | Thông tin hệ thống · Nhật ký quyết định · Đặc tả · Kế hoạch · Thủ tục · Chỉ số · Truy vết · Tổng kết · Danh mục kiểm tra |

## D7. Giả thuyết kiểm thử rút ra từ mã nguồn

Tất cả ở mức **Phỏng đoán** – chỉ để định hướng khám phá và đoán lỗi. Muốn báo lỗi phải có YC không ở mức Phỏng đoán, chạy thật, có bằng chứng.

| Mã | Giả thuyết | Căn cứ | Cụm | Cách quan sát |
|---|---|---|---|---|
| H-01 | Tổng tiền sai nếu request gửi phí ship/giảm giá tuỳ ý | `checkout.js:13-14, 137` | C3 | Gọi `POST /checkout` (token customer) với `discount_amount` lớn bằng Invoke-RestMethod; xem đơn trên WebAdmin |
| H-02 | Voucher không được kiểm lại ở server khi đặt hàng | `checkout.js`; `vouchers.js:130-164` chỉ ở `/apply` | C3, C4 | Áp voucher TODAY, đặt sau thời điểm hết hạn |
| H-03 | Đặt hàng không kiểm/không trừ tồn kho | `checkout.js` không có `stock` | C3 | Đặt biến thể tồn kho 0 hoặc 1 với số lượng 2 |
| H-04 | Phí ship 500.000 chỉ tính ở giao diện | `Checkout.jsx:85` | C3 | So tổng hiển thị với đơn lưu quanh 499.999/500.000/500.001 |
| H-05 | Shipper nhận được đơn đã huỷ/hoàn tất nếu chưa có shipper | `shipper.js:77-100` | C5 | Nhận đơn mẫu 4 |
| H-06 | Shipper hoàn tất được đơn còn pending | `shipper.js:123-138` | C5 | Nhận rồi hoàn tất ngay |
| H-07 | Hai shipper nhận cùng lúc cùng thành công; CNPM ghi "mỗi đơn chỉ một shipper" | `shipper.js:84-100`, CNPM | C5 | Hai request gần đồng thời (shipper, shipper2) |
| H-08 | Mã 442 không chuẩn khi đơn không tồn tại | `shipper.js:89, 135` | C5 | Nhận đơn id 9999 |
| H-09 | Admin/cskh/thukho chuyển trạng thái đơn tuỳ ý | `admin.js:645-651` | C5 | Đổi đơn mẫu 3 về pending |
| H-10 | Tạo voucher trên WebAdmin không kiểm % (0, 150), mã trùng | `admin.js:698`, `server.js:41-42` | C4 | Tạo voucher 150% |
| H-11 | Nâng VIP không cần thanh toán; nâng lại mất số ngày còn lại | `user.js:101-109` | C6 | vip nâng lại, so ngày hết hạn |
| H-12 | Đăng ký email chữ hoa trùng email cũ có thể vượt kiểm trùng | `auth.js:76-94` | C1 | Đăng ký `CUSTOMER@gmail.com` |
| H-13 | Không kiểm độ dài mật khẩu | `auth.js`, `SignUp.jsx` | C1 | Đăng ký mật khẩu 1 ký tự |
| H-14 | Đánh giá được sản phẩm khi đơn chưa hoàn tất | `reviews.js:34-36` | C7 | Đánh giá sản phẩm của đơn pending |
| H-15 | Chi tiết sản phẩm không giới hạn số lượng theo tồn kho | `ProductDetail.jsx` | C2 | Tăng số lượng vượt tồn kho |
| H-16 | `/vouchers/apply` chấp nhận code kiểu số, subtotal âm/chuỗi | `tests/vouchers.apply.test.js:91-101` | C4 | `npx jest` xem WB_12–WB_14 |
| H-17 | Nút "Quên mật khẩu?" không có tác dụng | `Login.jsx:78` | C1 | Bấm nút |
| H-18 | Giỏ localStorage giữ giá cũ khi giá đổi; server tính giá từ CSDL nên tổng hiển thị và tổng đơn lệch | `CartContext.jsx`, `checkout.js` | C3 | Thêm giỏ, admin đổi giá, đặt hàng, so tổng |

## D8. Xử lý sự cố thường gặp

| Hiện tượng | Nguyên nhân hay gặp | Cách xử lý |
|---|---|---|
| `npm run dev` backend báo lỗi Supabase / đăng nhập API trả 400/500 | `.env` sai URL hoặc dùng anon key | Kiểm `SUPABASE_URL`, dùng khoá service_role (G0.3 Bước 3); khởi động lại backend |
| Đăng nhập báo "User not found" | (1) Project Supabase mới không cấp quyền bảng cho API – lỗi thật là "permission denied for table users"; (2) chưa chạy `seed.sql`/`seed_qa.sql` | (1) Chạy khối SQL cấp quyền ở G0.3 Bước 2b; (2) chạy lại G0.3 Bước 2 |
| `Port 5173 is already in use` | Còn tiến trình cũ | Đóng cửa sổ cũ, hoặc `Get-NetTCPConnection -LocalPort 5173 | Select-Object OwningProcess` rồi `Stop-Process -Id <số>` |
| Web hiện nhưng không gọi được API | Backend không chạy cổng 3000 (web gọi cố định `http://localhost:3000`) | Mở lại cửa sổ backend, kiểm `Invoke-RestMethod http://localhost:3000/home` |
| Supabase báo project "paused" | Gói Free tạm dừng project lâu không dùng | Vào dashboard bấm Restore; ghi vào RR |
| `npm install` lỗi phiên bản Node | Node < 20.19 | Cài Node 22 LTS |
| Selenium không mở được trình duyệt | Thiếu Chrome hoặc mạng chặn Selenium Manager tải driver | Cài Chrome; thử `$env:BROWSER="edge"` |
| `Activate.ps1` bị chặn | ExecutionPolicy | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| `git push` bị từ chối | Người khác vừa đẩy | `git pull --rebase` rồi `git push` |
| J-PUSH báo 403 | Tài khoản chưa có quyền trong space | Đăng (chủ space) thêm quyền trong Space settings → Access |
| Agent nói không đọc được PDF | Agent không hỗ trợ PDF | Dùng Claude Code, hoặc nhờ người khác trích văn bản slide ra tệp .md đặt cạnh PDF |

## D9. Cổng rà soát cuối

| # | Kiểm tra | Cách kiểm |
|---|---|---|
| 1 | Mọi ô `CHƯA CHỐT` trong `cau_hinh_nhom.md`, `jira_config.md` đã có giá trị | Mở tệp |
| 2 | ≥ 30 YC; ≥ 3 YC Phi chức năng có ngưỡng; không Bug nào căn cứ YC Phỏng đoán | JQL + DOC-06 |
| 2b | Mọi Story backlog (cau_hinh_nhom.md mục 9.2) đã viết hoặc có lý do bỏ; mỗi Story 3–6 AC, có AC luồng chính, biên/lỗi, phân quyền; AC phủ 100% bằng TC | JQL `type = Story` + bảng AC của DOC-06 |
| 3 | DOC-03 tạo và được duyệt trước TC đầu tiên | So ngày tạo trên Jira |
| 4 | ≥ 60 TC; mỗi TC liên kết YC | DOC-06 |
| 5 | Mỗi WB-F có số phủ thật + báo cáo đính kèm | Mở work item |
| 6 | Mỗi TC có Lần chạy L1 (hoặc lý do) | DOC-06 |
| 7 | Mỗi Bug có YC, TC, ảnh, Severity; đã được Test Lead chuyển khỏi NEW | JQL `status = NEW` ra 0 |
| 8 | DOC-05: chỉ số có nhận xét, mẫu số rõ | Mở DOC-05 |
| 9 | KBA có lệnh chạy, số lần chạy/đạt thật; B12d Đạt; mã Selenium cài và chạy lại được từ thư mục sạch | Chạy lại 1 lần |
| 10 | DOC-07 có mục 3 và 10; không có "không có lỗi" | Tìm chuỗi |
| 11 | Không nội dung Mobile App; không `.env`/token/dữ liệu cá nhân trên Jira và git | B16 |
| 12 | Hình thức nộp theo yêu cầu GV | `jira_config.md` |
