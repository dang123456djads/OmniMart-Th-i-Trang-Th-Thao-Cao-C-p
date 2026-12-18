# Sản phẩm theo từng thành viên – Nhóm 7

| Thư mục | Thành viên | Vai trò |
| --- | --- | --- |
| [1_HaiDang_Leader_PO_Admin](1_HaiDang_Leader_PO_Admin/) | Đặng Hải Đăng | Leader / PO – phân hệ Admin (TC_ADM) |
| [2_ChiNguyen_Tester_KhachHang](2_ChiNguyen_Tester_KhachHang/) | Chí Nguyên | Tester – phía khách hàng (TC_AUTH, TC_PROD, TC_CART, TC_CHAT, TC_UI) |
| [3_DoanQuan_Tester_NghiepVu](3_DoanQuan_Tester_NghiepVu/) | Hà Doãn Quân | Tester – nghiệp vụ (TC_CHK, TC_VOU, TC_ORD, TC_SHP) |
| [4_LeQuangTruong_Dev_Automation](4_LeQuangTruong_Dev_Automation/) | Trường Lê Quang | Dev / Automation – khung POM, smoke, hộp trắng (TC_SMOKE, TC_WHITEBOX) |
| [5_PhanAnhNguyen_Dev_BaoMat](5_PhanAnhNguyen_Dev_BaoMat/) | Phan Anh Nguyễn | Dev – bảo mật, phân quyền, CSDL, phi chức năng (TC_SEC, TC_RBAC, TC_DB, TC_NFR) |

## Tài liệu làm chung (không chia theo người)

| File | Nội dung |
| --- | --- |
| `BTL_KiemThu_OmniMart/02_ReviewLog.xlsx` | Nhật ký review đặc tả |
| `BTL_KiemThu_OmniMart/03_MoiTruong.md` | Môi trường kiểm thử |
| `BTL_KiemThu_OmniMart/04_MasterTestSuite.xlsx` | Bộ 280 test case và kết quả |
| `BTL_KiemThu_OmniMart/05_PhanTichKyThuat.docx` | Phân tích kỹ thuật thiết kế test |
| `BTL_KiemThu_OmniMart/testdata/seed_qa.sql` | Dữ liệu seed môi trường QA |
| `BTL_KiemThu_OmniMart/autotest/` | Bộ autotest đầy đủ (pytest + Selenium POM) – chạy từ đây |

Ghi chú: các thư mục thành viên là bản sao để xem nhanh; khi chạy test hãy dùng `BTL_KiemThu_OmniMart/autotest/` theo README trong đó.
