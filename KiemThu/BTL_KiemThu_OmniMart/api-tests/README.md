# OmniMart API Tests (Postman / Newman)

Bo kiem thu API muc tich hop (hop xam) cho **OmniMart Backend** (`http://localhost:3000`).

## Thanh phan
- `omnimart.postman_collection.json`: Collection gom `00_Login`, `01_Smoke_And_Catalog`, `02_Auth_And_Security`, `03_Checkout_Fault_Attacks`, `04_State_Transitions_And_IDOR`, `05_RBAC_DataDriven`.
- `qa.postman_environment.json`: Bien moi truong QA (khong chua `SUPABASE_KEY` hay secret).
- `rbac.csv`: 58 dong kiem thu ma tran phan quyen RBAC (6 vai tro x cac endpoint chinh).

## Cach chay bang Newman

```powershell
# Cai newman (neu chua co)
npm install -g newman newman-reporter-htmlextra

cd KiemThu\BTL_KiemThu_OmniMart\api-tests

# 1. Chay toan bo collection chinh (tru folder RBAC data-driven)
newman run omnimart.postman_collection.json -e qa.postman_environment.json -r cli,htmlextra

# 2. Chay ma tran RBAC data-driven (chay 00_Login truoc hoac chay ca collection voi -d rbac.csv)
newman run omnimart.postman_collection.json -e qa.postman_environment.json --folder 00_Login --export-environment qa_tokens.json
newman run omnimart.postman_collection.json -e qa_tokens.json --folder 05_RBAC_DataDriven -d rbac.csv -r cli,htmlextra
```

> Khong commit file `qa_tokens.json` sau khi chay vi no chua JWT tam thoi.
