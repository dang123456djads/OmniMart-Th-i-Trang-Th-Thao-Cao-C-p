---
buoc: B2b
cum: C3
ban_nhap: HoSo_N07/nhap/C3/B2b_yeu_cau.md
nguoi_viet: Trương Nguyễn Chí Nguyên
nguoi_ra_soat: Nguyễn Phan Anh (lần 2; lần 1: Hà Doãn Quân)
ngay: 19/12/2026
ket_luan: DAT (lần rà 2)
---

# Rà soát bản nháp B2b cụm C3

## Cách rà soát

Tôi đối chiếu bản nháp `HoSo_N07/nhap/C3/B2b_yeu_cau.md` với khuôn Prompt B2b và các mục A3, D2, D3, D5, D6 của `testing-deliverables-workflow-v2.md`, cùng `HoSo_N07/cau_hinh_nhom.md` (mục 4, 9) và `HoSo_N07/jira/jira_config.md`.

Tôi đã mở lại các nguồn được trích để kiểm chứng:
- Ghi chép phiên `B2a_ghi_chep_P-C3-1.md`, `B2a_ghi_chep_P-C3-2.md`, hiến chương `B2a_hien_chuong.md` và danh sách 16 ảnh trong `HoSo_N07/bang_chung/` (`P-C3-1_01.png`–`07.png`, `P-C3-2_01.png`–`09.png`).
- Mã nguồn: `CartContext.jsx`, `Cart.jsx`, `Checkout.jsx`, `ProductDetail.jsx`, `OrderDetail.jsx`, `addresses.js`, `checkout.js`, `seed_qa.sql`.
- Tài liệu: `OmniMart_BTL-main/README.md`, `OmniMart_BTL-main/BaoCao_OmniMart_CNPM.docx`, và `HoSo_N07/jira/id_map.json`.

**Điểm tốt:**
- Hệ mã cụm C3 (`YC-301`–`YC-313`, `LN-301`–`LN-304`, `NV-301`–`NV-309`, `P-C3-1`, `P-C3-2`) đúng A3, không trùng với Jira (`id_map.json`).
- Giá trị chọn (`Loại YC`, `Mức tin cậy`, `Ưu tiên kiểm thử`), `Assignee = Chí Nguyên`, `Parent = [C3] Giỏ hàng & đặt hàng`, `Labels = c3` khớp D6 và `jira_config.md`.
- Cả 4 Story (`US-301`–`US-304`) đều có YC `Bảo mật và phân quyền`; phủ tốt các biên, ngoại lệ và giả thuyết `H-01`, `H-02`, `H-03`, `H-04`, `H-18`.
- Không có nội dung Mobile App và đã loại đúng chức năng ngoài phạm vi mục 9.3 (`/cart/*`, nhánh DB cart, sửa/xoá địa chỉ).
- Thống kê (13 YC, 4 LN, 9 NV, 2 phiên) và bảng liên kết mục 5 khớp nội dung; 16 ảnh trích dẫn đều tồn tại trong `HoSo_N07/bang_chung/`; câu hỏi về YC Phi chức năng và `YC-312` (`Phỏng đoán`) đặt đúng quy tắc D5.

## Bảng góp ý

| Mã | Tiêu chí | Vấn đề | Đề xuất sửa | Phải sửa/Nên sửa |
|---|---|---|---|---|
| `P-C3-1`, `P-C3-2` | (1) Đúng căn cứ | Trong `B2b_yeu_cau.md`, `P-C3-1` ghi `17:08 – 17:20` (`12 phút`) nhưng dòng cuối trong `B2a_ghi_chep_P-C3-1.md` là `17:18` (10 phút, không có thao tác lúc `17:20`). `P-C3-2` ghi `17:18 – 17:34` (`16 phút`) nhưng dòng cuối trong `B2a_ghi_chep_P-C3-2.md` là `17:32`, đồng thời 3 dòng API (Ý tưởng 9, 10, 11) đều ghi `17:18`, nằm sau dòng `17:32` và chồng giờ với `P-C3-1` (`17:18`). | Giữ nguyên giờ thực tế đã quan sát (không sửa bịa giờ gốc); giải thích rõ trong ghi chép nếu phần API lúc `17:18` chạy xen giữa hai phiên, và cập nhật khoảng giờ cùng trường `Thời lượng phút` của `P-C3-1`, `P-C3-2` trong `B2b_yeu_cau.md` cho khớp với mốc giờ đầu–cuối của tệp ghi chép. | Phải sửa |
| `YC-311` | (1) Đúng căn cứ | Gán `Mức tin cậy = Đã kiểm chứng` (yêu cầu thử lặp có chủ đích ≥ 2 lần), nhưng: (a) hành vi *"truy cập `/checkout` khi giỏ rỗng → chuyển về `/cart`"* chỉ đọc từ `Checkout.jsx:54-58`, chưa có dòng quan sát nào trong `P-C3-1` hay `P-C3-2` (`P-C3-1` dòng 2 là chưa đăng nhập → `/login`); (b) các nhánh còn lại (UI thiếu địa chỉ, API thiếu `address_id`, API `items: []`) mỗi nhánh chỉ chạy 1 lần. | Hạ `Mức tin cậy` xuống `Suy ra từ hành vi` (hoặc chạy thử lặp ≥ 2 lần và ghi thêm dòng vào ghi chép nếu muốn giữ `Đã kiểm chứng`); đồng thời bổ sung 1 lần quan sát thật cho nhánh giỏ rỗng vào `/checkout` hoặc tách/ghi rõ phần đó chỉ đọc từ mã nguồn. | Phải sửa |
| `YC-306`, `YC-313` | (1) Đúng căn cứ | Cả hai YC gán `Mức tin cậy = Đã kiểm chứng`, nhưng trong ghi chép mỗi thao tác/endpoint chỉ thử 1 lần (`YC-306`: 1 lần `GET /addresses` + 1 lần `POST /addresses` không token; `YC-313`: 1 lần UI `/checkout` + 1 lần API `POST /checkout` không token). Thử 2 endpoint/kênh khác nhau mỗi cái 1 lần chưa đủ tiêu chí "thử lặp có chủ đích ≥ 2 lần" (`cau_hinh_nhom.md` mục 4). | Đổi `Mức tin cậy` sang `Suy ra từ hành vi` (hoặc `Có tài liệu` nếu căn cứ vào phần JWT/RBAC trong CNPM mục 2.2, 4.3 và tách rõ phần quan sát UI), hoặc thực hiện thử lặp ≥ 2 lần và bổ sung vào tệp ghi chép. | Phải sửa |
| `YC-308`, `YC-310` | (1) Đúng căn cứ | Lệch nhẹ số dòng trích dẫn mã nguồn: `Checkout.jsx:174` là dòng trống (`finalTotal` ở dòng `175`); trong `YC-310`, khối phương thức thanh toán nằm ở `Checkout.jsx:284-340` (mã `OM...` ở dòng `335`) thay vì `276-331`. | Cập nhật số dòng trích dẫn thành `Checkout.jsx:175, 403-441` (`YC-308`) và `Checkout.jsx:148-173, 284-340` (`YC-310`). | Nên sửa |
| `NV-307` | (1) Đúng căn cứ | Mục `Vì sao` nêu `OrderDetail.jsx` hiển thị dữ liệu tĩnh nhưng chưa ghi số dòng cụ thể. | Bổ sung nguồn `OrderDetail.jsx:214-216, 226` (hardcode `"Minh Tú (Demo)"` và `"Thanh toán khi nhận hàng (COD)"`). | Nên sửa |
| `LN-304` | (1) Đúng căn cứ | Trường `Số lần thử lại = 2`, nhưng hai phép thử ở `P-C3-1` dòng 9 và dòng 11 là cho 2 vế khác nhau của luật (thêm địa chỉ đầu tiên tự gắn `is_default` vs mở `/checkout` tự chọn địa chỉ mặc định), mỗi vế chỉ thử 1 lần. | Đặt `Số lần thử lại = 1` (hoặc ghi rõ mỗi vế thử 1 lần) để nhất quán cách đếm toàn nhóm. | Nên sửa |

## Kết luận (lần rà 1 – Hà Doãn Quân)

**CAN_SUA.** Bản nháp trình bày rất rõ ràng, đủ phạm vi và bằng chứng phong phú, nhưng còn **3 điểm Phải sửa** liên quan trực tiếp đến tính nhất quán dữ liệu trước khi đẩy Jira: khớp giờ/thời lượng của `P-C3-1`, `P-C3-2` với tệp ghi chép, và điều chỉnh `Mức tin cậy` của `YC-306`, `YC-311`, `YC-313` theo đúng quy định `cau_hinh_nhom.md` mục 4 (kèm căn cứ cho nhánh giỏ rỗng trên `/checkout` của `YC-311`). Sau khi sửa xong, chuyển lại `trang_thai: CHO_RA_SOAT` để tôi rà lại.

---

## Rà soát lần 2 (19/12/2026 – Nguyễn Phan Anh)

Tôi đã mở lại các nguồn để kiểm chứng độc lập toàn bộ bản nháp `HoSo_N07/nhap/C3/B2b_yeu_cau.md` sau khi tác giả sửa theo góp ý lần 1:
- Ghi chép phiên `B2a_ghi_chep_P-C3-1.md` (13 dòng, `17:08–17:18`), `B2a_ghi_chep_P-C3-2.md` (11 dòng, `17:18–17:32`), cùng 16 tệp ảnh bằng chứng trong `HoSo_N07/bang_chung/` (`P-C3-1_01.png`–`07.png`, `P-C3-2_01.png`–`09.png`).
- Mã nguồn: `Checkout.jsx` (dòng 46, 48–57, 62–73, 84–85, 119–145, 148–175, 200–241, 284–340, 403–441), `OrderDetail.jsx` (dòng 214–216, 226), `checkout.js`, `addresses.js`.
- Dữ liệu Jira trực tiếp trên space `OMNI`: mới có Epic `OMNI-62` (`[C3] Giỏ hàng & đặt hàng`), chưa có work item C3 nào trùng mã.

### Bảng góp ý (lần rà 2)

| Mã | Tiêu chí | Vấn đề | Đề xuất sửa | Phải sửa/Nên sửa |
|---|---|---|---|---|
| Toàn bộ (13 YC, 4 LN, 9 NV, 2 Phiên) | (1)–(5) & Phạm vi D2 | Cả 3 mục Phải sửa và 3 mục Nên sửa của lần rà 1 đều đã được sửa đầy đủ, khớp số dòng ghi chép, khớp số dòng mã nguồn, khớp mức tin cậy (`cau_hinh_nhom.md` mục 4), khớp thống kê và bảng liên kết mục 5; không trùng mã trên Jira; không có nội dung Mobile App hay mục 9.3. | Không phát hiện vấn đề mới. | — |

### Kết luận (lần rà 2)

**DAT.** Bản nháp `HoSo_N07/nhap/C3/B2b_yeu_cau.md` đạt đủ 5 tiêu chí rà soát và phạm vi D2, sẵn sàng để tác giả (Trương Nguyễn Chí Nguyên) chạy **Prompt J-PUSH** đẩy lên Jira.
