# Lệnh ghi kết quả test vào Jira (AIO Tests – cycle OMNI-CY-3)

Mỗi người **tự đăng nhập Jira bằng tài khoản của mình**, mở Claude in Chrome, dán nguyên khối lệnh của mình. Phần của Đăng (22 ca TC_ADM) đã ghi xong, làm mẫu.

> Nếu tự làm tay: AIO Tests → Cycles → OMNI-CY-3 → tab **Execution** → chọn ca → đặt trạng thái (Passed/Failed) → ca Failed bấm biểu tượng bug → gõ mã OMNI → chọn.


---

## Nguyên – 68 ca (53 Pass, 15 Fail)

```text
Bạn đang ở Jira https://nhom6dacntt.atlassian.net, tôi đã đăng nhập bằng tài khoản Nguyên.
Việc: ghi kết quả thực thi cho 68 test case của tôi trong AIO Tests, cycle OMNI-CY-3.

Cách làm:
1. Vào project OMNI → menu trái "AIO Tests" → Cycles → mở OMNI-CY-3 → tab "Execution".
   (hoặc mở thẳng: https://nhom6dacntt.atlassian.net/jira/apps/c26d62cc-e411-43f4-b971-d9426e75eb4c/96c07964-d01a-4cc4-99c6-96ded8340f06/?ac.project.id=10036&ac.page=cycle-details&ac.params=%7B%22cycleId%22%3A%2212%22%7D&ac.tab=cycle-execution)
2. Ô tìm kiếm lọc theo tiền tố (vd TC_AUTH). Bấm vào DÒNG TIÊU ĐỀ của ca (không bấm vào mã OMNI-TC-xxx vì sẽ mở popup).
3. Ở khung bên phải, bấm biểu tượng trạng thái của lần chạy → chọn Passed hoặc Failed theo danh sách dưới.
4. Với ca Failed: bấm biểu tượng con bọ (Defects) cạnh trạng thái → gõ mã bug → chọn gợi ý → đóng khung.
5. Chỉ ghi các ca trong danh sách này, KHÔNG đụng ca của người khác. Không đổi assignee.
6. Làm xong, báo lại số Passed/Failed và ca nào không ghi được.

PASSED (53 ca):
TC_AUTH_001, TC_AUTH_002, TC_AUTH_003, TC_AUTH_005, TC_AUTH_006, TC_AUTH_008, TC_AUTH_009, TC_AUTH_010, TC_AUTH_011, TC_AUTH_012, TC_AUTH_013, TC_AUTH_014, TC_AUTH_015, TC_AUTH_016, TC_PROD_001, TC_PROD_002, TC_PROD_003, TC_PROD_004, TC_PROD_005, TC_PROD_006, TC_PROD_007, TC_PROD_008, TC_PROD_009, TC_PROD_011, TC_PROD_012, TC_PROD_013, TC_PROD_014, TC_CART_001, TC_CART_002, TC_CART_003, TC_CART_005, TC_CART_006, TC_CART_007, TC_CHAT_002, TC_CHAT_003, TC_CHAT_004, TC_CHAT_005, TC_CHAT_006, TC_CHAT_007, TC_UI_002, TC_UI_003, TC_UI_004, TC_UI_005, TC_UI_006, TC_UI_007, TC_UI_009, TC_UI_010, TC_UI_011, TC_UI_012, TC_UI_013, TC_UI_014, TC_UI_015, TC_UI_016

FAILED (15 ca) – mã ca → bug cần gắn:
TC_AUTH_004 → OMNI-29
TC_AUTH_007 → OMNI-29
TC_AUTH_017 → OMNI-29
TC_AUTH_018 → OMNI-18
TC_PROD_010 → OMNI-26
TC_CART_004 → OMNI-27
TC_CART_008 → OMNI-14
TC_CART_009 → OMNI-55
TC_CART_010 → OMNI-28
TC_CHAT_001 → OMNI-33
TC_CHAT_008 → OMNI-33
TC_UI_001 → OMNI-34
TC_UI_008 → OMNI-34
TC_UI_017 → OMNI-34
TC_UI_018 → OMNI-56
```

---

## Quân – 80 ca (59 Pass, 21 Fail)

```text
Bạn đang ở Jira https://nhom6dacntt.atlassian.net, tôi đã đăng nhập bằng tài khoản Hà Doãn Quân.
Việc: ghi kết quả thực thi cho 80 test case của tôi trong AIO Tests, cycle OMNI-CY-3.

Cách làm:
1. Vào project OMNI → menu trái "AIO Tests" → Cycles → mở OMNI-CY-3 → tab "Execution".
   (hoặc mở thẳng: https://nhom6dacntt.atlassian.net/jira/apps/c26d62cc-e411-43f4-b971-d9426e75eb4c/96c07964-d01a-4cc4-99c6-96ded8340f06/?ac.project.id=10036&ac.page=cycle-details&ac.params=%7B%22cycleId%22%3A%2212%22%7D&ac.tab=cycle-execution)
2. Ô tìm kiếm lọc theo tiền tố (vd TC_CHK). Bấm vào DÒNG TIÊU ĐỀ của ca (không bấm vào mã OMNI-TC-xxx vì sẽ mở popup).
3. Ở khung bên phải, bấm biểu tượng trạng thái của lần chạy → chọn Passed hoặc Failed theo danh sách dưới.
4. Với ca Failed: bấm biểu tượng con bọ (Defects) cạnh trạng thái → gõ mã bug → chọn gợi ý → đóng khung.
5. Chỉ ghi các ca trong danh sách này, KHÔNG đụng ca của người khác. Không đổi assignee.
6. Làm xong, báo lại số Passed/Failed và ca nào không ghi được.

PASSED (59 ca):
TC_CHK_001, TC_CHK_002, TC_CHK_003, TC_CHK_004, TC_CHK_005, TC_CHK_006, TC_CHK_007, TC_CHK_008, TC_CHK_009, TC_CHK_011, TC_CHK_012, TC_CHK_013, TC_CHK_014, TC_CHK_015, TC_CHK_020, TC_CHK_021, TC_CHK_023, TC_CHK_024, TC_VOU_001, TC_VOU_002, TC_VOU_003, TC_VOU_004, TC_VOU_005, TC_VOU_006, TC_VOU_007, TC_VOU_008, TC_VOU_009, TC_VOU_010, TC_VOU_011, TC_VOU_012, TC_VOU_013, TC_VOU_014, TC_VOU_016, TC_VOU_017, TC_VOU_018, TC_VOU_020, TC_VOU_021, TC_VOU_022, TC_VOU_023, TC_ORD_001, TC_ORD_002, TC_ORD_003, TC_ORD_004, TC_ORD_005, TC_ORD_006, TC_ORD_007, TC_ORD_008, TC_ORD_009, TC_ORD_013, TC_ORD_014, TC_ORD_017, TC_ORD_018, TC_SHP_001, TC_SHP_002, TC_SHP_003, TC_SHP_004, TC_SHP_005, TC_SHP_010, TC_SHP_012

FAILED (21 ca) – mã ca → bug cần gắn:
TC_CHK_010 → OMNI-26
TC_CHK_016 → OMNI-14
TC_CHK_017 → OMNI-14
TC_CHK_018 → OMNI-13
TC_CHK_019 → OMNI-13
TC_CHK_022 → OMNI-51
TC_VOU_015 → OMNI-24
TC_VOU_019 → OMNI-23
TC_VOU_024 → OMNI-23
TC_VOU_025 → OMNI-23
TC_VOU_026 → OMNI-23
TC_ORD_010 → OMNI-19
TC_ORD_011 → OMNI-19
TC_ORD_012 → OMNI-19
TC_ORD_015 → OMNI-50
TC_ORD_016 → OMNI-50
TC_SHP_006 → OMNI-20
TC_SHP_007 → OMNI-20
TC_SHP_008 → OMNI-21
TC_SHP_009 → OMNI-22
TC_SHP_011 → OMNI-21
```

---

## Phan – 88 ca (62 Pass, 26 Fail)

```text
Bạn đang ở Jira https://nhom6dacntt.atlassian.net, tôi đã đăng nhập bằng tài khoản Phan Anh Nguyễn.
Việc: ghi kết quả thực thi cho 88 test case của tôi trong AIO Tests, cycle OMNI-CY-3.

Cách làm:
1. Vào project OMNI → menu trái "AIO Tests" → Cycles → mở OMNI-CY-3 → tab "Execution".
   (hoặc mở thẳng: https://nhom6dacntt.atlassian.net/jira/apps/c26d62cc-e411-43f4-b971-d9426e75eb4c/96c07964-d01a-4cc4-99c6-96ded8340f06/?ac.project.id=10036&ac.page=cycle-details&ac.params=%7B%22cycleId%22%3A%2212%22%7D&ac.tab=cycle-execution)
2. Ô tìm kiếm lọc theo tiền tố (vd TC_SEC). Bấm vào DÒNG TIÊU ĐỀ của ca (không bấm vào mã OMNI-TC-xxx vì sẽ mở popup).
3. Ở khung bên phải, bấm biểu tượng trạng thái của lần chạy → chọn Passed hoặc Failed theo danh sách dưới.
4. Với ca Failed: bấm biểu tượng con bọ (Defects) cạnh trạng thái → gõ mã bug → chọn gợi ý → đóng khung.
5. Chỉ ghi các ca trong danh sách này, KHÔNG đụng ca của người khác. Không đổi assignee.
6. Làm xong, báo lại số Passed/Failed và ca nào không ghi được.

PASSED (62 ca):
TC_SEC_001, TC_SEC_002, TC_SEC_010, TC_SEC_015, TC_SEC_016, TC_RBAC_001, TC_RBAC_002, TC_RBAC_006, TC_RBAC_007, TC_RBAC_008, TC_RBAC_009, TC_RBAC_010, TC_RBAC_011, TC_RBAC_012, TC_RBAC_013, TC_RBAC_014, TC_RBAC_015, TC_RBAC_016, TC_RBAC_017, TC_RBAC_018, TC_RBAC_019, TC_RBAC_020, TC_RBAC_021, TC_RBAC_022, TC_RBAC_023, TC_RBAC_024, TC_RBAC_025, TC_RBAC_026, TC_RBAC_027, TC_RBAC_028, TC_RBAC_029, TC_RBAC_030, TC_RBAC_031, TC_RBAC_032, TC_RBAC_033, TC_RBAC_034, TC_RBAC_035, TC_RBAC_036, TC_RBAC_037, TC_RBAC_038, TC_RBAC_039, TC_RBAC_040, TC_RBAC_041, TC_RBAC_042, TC_RBAC_043, TC_RBAC_044, TC_RBAC_045, TC_RBAC_046, TC_RBAC_047, TC_RBAC_048, TC_RBAC_049, TC_RBAC_050, TC_RBAC_051, TC_DB_001, TC_DB_004, TC_DB_006, TC_DB_009, TC_DB_010, TC_NFR_01, TC_NFR_02, TC_NFR_03, TC_NFR_04

FAILED (26 ca) – mã ca → bug cần gắn:
TC_SEC_003 → OMNI-11
TC_SEC_004 → OMNI-12
TC_SEC_005 → OMNI-10
TC_SEC_006 → OMNI-10
TC_SEC_007 → OMNI-13
TC_SEC_008 → OMNI-16
TC_SEC_009 → OMNI-17
TC_SEC_011 → OMNI-15
TC_SEC_012 → OMNI-15
TC_SEC_013 → OMNI-58
TC_SEC_014 → OMNI-31
TC_RBAC_003 → OMNI-16
TC_RBAC_004 → OMNI-16
TC_RBAC_005 → OMNI-16
TC_RBAC_052 → OMNI-15
TC_RBAC_053 → OMNI-15
TC_RBAC_054 → OMNI-11
TC_RBAC_055 → OMNI-17
TC_RBAC_056 → OMNI-17
TC_RBAC_057 → OMNI-17
TC_RBAC_058 → OMNI-17
TC_DB_002 → OMNI-13
TC_DB_003 → OMNI-14
TC_DB_005 → OMNI-21
TC_DB_007 → OMNI-59
TC_DB_008 → OMNI-24
```

---

## Trường – 22 ca (19 Pass, 3 Fail)

```text
Bạn đang ở Jira https://nhom6dacntt.atlassian.net, tôi đã đăng nhập bằng tài khoản Trường Lê Quang.
Việc: ghi kết quả thực thi cho 22 test case của tôi trong AIO Tests, cycle OMNI-CY-3.

Cách làm:
1. Vào project OMNI → menu trái "AIO Tests" → Cycles → mở OMNI-CY-3 → tab "Execution".
   (hoặc mở thẳng: https://nhom6dacntt.atlassian.net/jira/apps/c26d62cc-e411-43f4-b971-d9426e75eb4c/96c07964-d01a-4cc4-99c6-96ded8340f06/?ac.project.id=10036&ac.page=cycle-details&ac.params=%7B%22cycleId%22%3A%2212%22%7D&ac.tab=cycle-execution)
2. Ô tìm kiếm lọc theo tiền tố (vd SMK). Bấm vào DÒNG TIÊU ĐỀ của ca (không bấm vào mã OMNI-TC-xxx vì sẽ mở popup).
3. Ở khung bên phải, bấm biểu tượng trạng thái của lần chạy → chọn Passed hoặc Failed theo danh sách dưới.
4. Với ca Failed: bấm biểu tượng con bọ (Defects) cạnh trạng thái → gõ mã bug → chọn gợi ý → đóng khung.
5. Chỉ ghi các ca trong danh sách này, KHÔNG đụng ca của người khác. Không đổi assignee.
6. Làm xong, báo lại số Passed/Failed và ca nào không ghi được.

PASSED (19 ca):
SMK_01, SMK_02, SMK_03, SMK_04, SMK_05, SMK_06, SMK_07, SMK_08, WB_01, WB_02, WB_03, WB_04, WB_05, WB_06, WB_07, WB_08, WB_09, WB_10, WB_11

FAILED (3 ca) – mã ca → bug cần gắn:
WB_12 → OMNI-25
WB_13 → OMNI-25
WB_14 → OMNI-25
```
