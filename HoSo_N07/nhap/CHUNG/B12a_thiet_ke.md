---
buoc: B12a
cum: CHUNG
nguoi_viet: Hà Doãn Quân
trang_thai: DAT
nguoi_ra_soat: Hà Doãn Quân (tự rà theo quyết định nhóm)
---

# B12a – Thiết kế kiểm thử tự động Selenium (Python, Page Object Model)

## 1. Bảng chọn / loại ca kiểm thử cho bộ tự động hoá

Tiêu chí chọn: `Tự động hoá được = Có` trên Jira `OMNI`, luồng nghiệp vụ quan trọng của 5 cụm (`C1`, `C2`, `C3`, `C4`, `C5`), kết quả quan sát rõ trên giao diện, không phá vỡ dữ liệu CSDL khi chạy lặp 5 lần.

| KBA | Tệp test | Mã TC (Jira) | Cụm | Lý do chọn |
|---|---|---|---|---|
| `KBA-01` | `tests/test_kba01_dang_nhap_phan_quyen.py` | `TC-109` (`OMNI-513`), `TC-111` (`OMNI-515`), `TC-136` (`OMNI-540`) | C1 | Luồng đăng nhập WebClient đúng/sai mật khẩu và chặn `customer` vào WebAdmin; chạy nhanh, ổn định |
| `KBA-02` | `tests/test_kba02_tim_kiem_danh_muc.py` | `TC-201` (`OMNI-412`), `TC-203` (`OMNI-426`) | C2 | Tìm kiếm `[QA]` ra 8 SP trên `/` và bật/tắt lọc `[QA] Danh mục rỗng` trên `/categories` |
| `KBA-03` | `tests/test_kba03_bien_phi_ship.py` | `TC-311` (`OMNI-484`), `TC-312` (`OMNI-485`), `TC-313` (`OMNI-486`) | C3 | Biên phí ship `499.999` / `500.000` / `500.001`₫ trên `/checkout`; tham số hoá từ `data/bien_phi_ship.csv` |
| `KBA-04` | `tests/test_kba04_ap_dung_voucher.py` | `TC-401` (`OMNI-454`), `TC-403` (`OMNI-456`), `TC-404` (`OMNI-457`), `TC-409` (`OMNI-462`) | C4 | Danh sách `/vouchers` ẩn `EXPIRED` và áp mã `valid10`, `MIN300` (dưới biên), `EXPIRED` trên `/checkout`; tham số hoá từ `data/voucher.csv` |
| `KBA-05` | `tests/test_kba05_webadmin_sidebar_shipper.py` | `TC-134` (`OMNI-538`), `TC-519` (`OMNI-399`) | C1, C5 | Phân quyền Sidebar của `shipper` và hiển thị tab chờ giao / đang đi giao trên Shipper Portal |

- **Tổng cộng:** **5 KBA**, phủ **14 TC** trên Jira (`OMNI`).
- **Các ca loại trừ:** Các ca gọi API trực tiếp (`Tự động hoá được = Không`), các ca tạo/huỷ đơn làm thay đổi bảng `orders` giữa các lần chạy lặp (để đảm bảo 5 lần chạy lặp liên tiếp không bị sai lệch dữ liệu nếu không reset giữa mỗi lượt).

---

## 2. Thiết kế các lớp Page Object (tuân thủ P1–P10, không sửa mã OmniMart)

| Lớp | Tệp | Kế thừa | Locator chính (Nguồn JSX:dòng) | Hàm nghiệp vụ (trả về) |
|---|---|---|---|---|
| `BasePage` | `pages/base_page.py` | — | — | `open(path)`, `wait_visible(loc)`, `wait_clickable(loc)`, `click(loc)`, `type(loc, text)`, `text_of(loc)`, `is_visible(loc)`, `current_path()`, `wait_url_contains(s)` |
| `Toast` | `pages/components/toast.py` | `BasePage` | `TOAST_ITEMS` (`Toast.jsx:20-40`) | `get_latest_message() -> str`, `has_message(text) -> bool` |
| `Sidebar` | `pages/components/sidebar.py` | `BasePage` | `NAV_LINKS` (`Sidebar.jsx:25-44`), `LOGOUT_BTN` | `get_menu_names() -> list[str]`, `open_shipper_portal() -> ShipperPortalPage` |
| `LoginPage` | `pages/client/login_page.py` | `BasePage` | `EMAIL` (`Login.jsx:65-66`), `PASSWORD` (`Login.jsx:83-84`), `SUBMIT` (`Login.jsx:100-107`), `ERROR_BOX` (`Login.jsx:28`) | `open_login()`, `login(email, pw) -> HomePage`, `login_expect_error(email, pw) -> str` |
| `HomePage` | `pages/client/home_page.py` | `BasePage` | `SEARCH_INPUT` (`StoreHome.jsx:118-120`), `PRODUCT_LINKS` (`StoreHome.jsx:55-71`) | `open_home()`, `search(keyword)`, `count_products() -> int`, `open_product_by_name(name) -> ProductDetailPage` |
| `CategoriesPage` | `pages/client/categories_page.py` | `BasePage` | `PARENT_BTN` (`Categories.jsx:108-119`), `EMPTY_TEXT` (`Categories.jsx`) | `open_categories()`, `select_parent(name)`, `toggle_sub(name)`, `get_empty_text() -> str`, `get_product_count_text() -> str` |
| `ProductDetailPage` | `pages/client/product_detail_page.py` | `BasePage` | `ADD_TO_CART_BTN` (`ProductDetail.jsx:292-310`) | `select_size(size)`, `add_to_cart() -> ProductDetailPage` |
| `CartPage` | `pages/client/cart_page.py` | `BasePage` | `CHECKOUT_BTN` (`Cart.jsx:108-112`) | `open_cart()`, `go_to_checkout() -> CheckoutPage` |
| `CheckoutPage` | `pages/client/checkout_page.py` | `BasePage` | `VOUCHER_INPUT` (`Checkout.jsx:374-375`), `VOUCHER_APPLY_BTN` (`Checkout.jsx:387-388`), `VOUCHER_DISCOUNT` (`Checkout.jsx:420-421`), `SHIPPING_FEE` (`Checkout.jsx:426-427`), `FINAL_TOTAL` (`Checkout.jsx:439-440`) | `apply_voucher(code)`, `get_shipping_fee() -> int`, `get_voucher_discount() -> int`, `get_final_total() -> int` |
| `VouchersPage` | `pages/client/vouchers_page.py` | `BasePage` | `VOUCHER_CODES` (`Vouchers.jsx:105`) | `open_vouchers()`, `get_visible_codes() -> list[str]` |
| `AdminLoginPage` | `pages/admin/admin_login_page.py` | `BasePage` | `EMAIL` (`WebAdmin/Login.jsx:59-60`), `PASSWORD` (`WebAdmin/Login.jsx:76-77`), `SUBMIT` (`WebAdmin/Login.jsx:93-94`) | `open_login()`, `login(email, pw) -> Sidebar` |
| `ShipperPortalPage` | `pages/admin/shipper_portal_page.py` | `BasePage` | `PENDING_TAB`, `MY_DELIVERIES_TAB` (`ShipperPortal.jsx:112-123`) | `open_portal()`, `get_tab_texts() -> list[str]` |

---

## 3. Dữ liệu CSV (`data/*.csv`)
- `data/tai_khoan.csv`: `role,email,password` (`customer`, `vip`, `admin`, `shipper`, `thukho`, `cskh`).
- `data/bien_phi_ship.csv`: `tc_id,product_name,expected_shipping_fee,expected_total` (`TC-311` 499.999 → 30000 / 529999; `TC-312` 500.000 → 0 / 500000; `TC-313` 500.001 → 0 / 500001).
- `data/voucher.csv`: `tc_id,product_name,size,voucher_code,expected_valid,expected_discount,expected_toast` (`TC-403` `valid10`; `TC-404` `MIN300` trên 200k; `TC-409` `EXPIRED`).

## 4. Tự kiểm (Prompt R)
- Mọi locator có nguồn `JSX:dòng` đã đối chiếu trực tiếp trong mã nguồn; không sửa mã sản phẩm; không có lớp thừa; sẵn sàng sinh mã B12b.
