# OmniMart Autotest (Selenium Python + pytest + POM)

Bo kiem thu giao dien tu dong cho he thong **OmniMart** (`WebClient :5174` & `WebAdmin :5173`), to chuc theo Page Object Model (POM) va cac bai hoc Selenium Python (Tuan 6 - Tuan 11).

## Cau truc thu muc
- `config/settings.py`: URL, tai khoan QA, thu muc bao cao
- `pages/locators.py`: Tap trung locator cho WebClient & WebAdmin
- `pages/base_page.py`: `BasePage` dung Explicit Wait (`WebDriverWait` + `EC`), `ActionChains`, `Keys`, kiem tra anh hong (`naturalWidth`) va log console
- `pages/client/`, `pages/admin/`: Cac Page Object theo nghiep vu
- `data/`: Du lieu tham so hoa cho `@pytest.mark.parametrize`
- `tests/`: Cac test case dat ten 1-1 theo ma `TC_*` / `SMK_*`
- `conftest.py`: Fixture `--browser` (`chrome|firefox|edge`), `--headless`, tu dong chup anh khi fail va dinh kem vao `pytest-html`

## Cach chay
Dam bao 3 server dang chay (`:3000`, `:5173`, `:5174`):

```powershell
cd KiemThu\BTL_KiemThu_OmniMart\autotest

# 1. Chay Smoke test (8 ca)
pytest -m smoke --browser=chrome --headless --html=reports/smoke_report.html --self-contained-html

# 2. Chay toan bo bo kiem thu hoi quy
pytest --browser=chrome --headless --html=reports/full_report.html --self-contained-html

# 3. Chay kiem thu tuong thich trinh duyet (TC_NFR_02)
pytest -m smoke --browser=edge --headless
pytest -m smoke --browser=firefox --headless
```

> Luu y: Cac test gan nhan `@pytest.mark.qa_data` se tu dong chay khi database da duoc nap file `testdata/seed_qa.sql`, hoac tu dong skip neu dang dung du lieu demo ban dau.
