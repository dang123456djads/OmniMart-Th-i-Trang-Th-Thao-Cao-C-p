---
buoc: B14
cum: CHUNG
nguoi_viet: Trương Nguyễn Chí Nguyên
trang_thai: DAT
nguoi_ra_soat:
---

# B14 – Ma trận truy vết (`[DOC-06]` v2.0)

- **Work type:** `Tài liệu`
- **Summary:** `[DOC-06] Ma trận truy vết v2.0`
- **Assignee:** `Chí Nguyên` (`712020:fa251b1c-c51d-4104-a03c-beeddeeffffc`)
- **Chuỗi truy vết chuẩn SE:** `[DOC-01]` (Phạm vi) → `[DOC-02]` (SRS độc lập v2.0: 29 US, 126 AC, 94 YC) → `[DOC-03]` (Kế hoạch kiểm thử v2.0) → `164 TC` (`aio_tests_cases_v3_verified.csv`) → `165 Lần chạy L1` → `26 Bug CONFIRMED`.
- **Nguồn dữ liệu:** Snapshot Jira `OMNI` (752+ work items: 29 Story, 126 AC, 94 YC, 71 KB, 37 PT, 164 TC, 165 Lần chạy, 26 Bug, 12 KBA).

## 1. Ma trận truy vết theo Yêu cầu (94 YC)

| US | YC | Cụm | KB | PT | TC | Đã chạy | Kết quả L1 | Bug | Tự động | Trạng thái truy vết |
|---|---|---|---|---|---|---|---|---|---|---|
| US-101 | YC-101 | C1 | KB-101 | PT-101 | TC-101 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-101 | YC-102 | C1 | KB-102 | PT-102 | TC-102, TC-103, TC-104, TC-105 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-101 | YC-103 | C1 | KB-103 | PT-101 | TC-106, TC-107 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-101 | YC-104 | C1 | KB-102 | PT-102, PT-103 | TC-102, TC-103, TC-104, TC-105 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-101 | YC-105 | C1 | KB-104 | — | TC-108 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-102 | YC-106 | C1 | KB-105, KB-107 | PT-104 | TC-101, TC-109, TC-110, TC-114, TC-115 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-102 | YC-107 | C1 | KB-105, KB-106 | PT-104 | TC-109, TC-110, TC-111, TC-112, TC-113 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-102 | YC-108 | C1 | KB-107 | PT-104 | TC-114, TC-115 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-102 | YC-109 | C1 | KB-106 | PT-104 | TC-111, TC-112, TC-113 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-102 | YC-110 | C1 | KB-105 | — | TC-109, TC-110 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-102 | YC-111 | C1 | KB-108 | — | TC-116 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-103 | YC-112 | C1 | KB-112 | PT-105 | TC-123, TC-124 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-103 | YC-113 | C1 | KB-109 | PT-106 | TC-117, TC-118, TC-119 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-103 | YC-114 | C1 | KB-109 | PT-106 | TC-117, TC-118, TC-119 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-103 | YC-115 | C1 | KB-110 | PT-107 | TC-120, TC-121 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-103 | YC-116 | C1 | KB-111 | — | TC-122 | Đã chạy | Không đạt | BUG-101 | Không | Đầy đủ |
| US-104 | YC-117 | C1 | KB-113 | PT-108 | TC-125, TC-126 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-104 | YC-118 | C1 | KB-107 | PT-110 | TC-114, TC-115 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-104 | YC-119 | C1 | KB-107, KB-115 | PT-105 | TC-114, TC-115, TC-130, TC-131 | Đã chạy | Không đạt | BUG-102, BUG-103 | Không | Đầy đủ |
| US-104 | YC-120 | C1 | KB-114 | PT-109, PT-110 | TC-127, TC-128, TC-129 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-104 | YC-121 | C1 | KB-115 | PT-105 | TC-130, TC-131 | Đã chạy | Không đạt | BUG-102, BUG-103 | Không | Đầy đủ |
| US-105 | YC-122 | C1 | KB-117 | — | TC-108, TC-136, TC-137, TC-138 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-105 | YC-123 | C1 | KB-116 | — | TC-132, TC-133, TC-134, TC-135 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-104, US-105 | YC-124 | C1 | KB-117 | PT-105 | TC-136, TC-137, TC-138 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-105 | YC-125 | C1 | KB-118 | — | TC-139 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-201 | YC-201 | C2 | KB-201 | PT-201 | TC-201, TC-202, TC-203 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-201 | YC-202 | C2 | KB-201 | PT-201 | TC-201, TC-202, TC-203 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-201, US-202 | YC-203 | C2 | KB-201, KB-202 | — | TC-201, TC-202, TC-203, TC-204, TC-205, TC-206 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-202 | YC-204 | C2 | KB-202 | PT-202 | TC-204, TC-205, TC-206 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-202 | YC-205 | C2 | KB-203 | PT-202 | TC-207, TC-208 | Đã chạy | Không đạt | BUG-203 | Không | Đầy đủ |
| US-203 | YC-206 | C2 | KB-204 | — | TC-209, TC-210 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-203 | YC-207 | C2 | KB-204 | — | TC-209, TC-210 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-204 | YC-208 | C2 | KB-205 | PT-203 | TC-211, TC-212, TC-213 | Đã chạy | Không đạt | BUG-201 | Không | Đầy đủ |
| US-205 | YC-209 | C2 | KB-206 | PT-204 | TC-214, TC-215 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-204, US-205 | YC-210 | C2 | KB-207 | — | TC-216, TC-217, TC-218 | Đã chạy | Không đạt | BUG-202 | Không | Đầy đủ |
| — | YC-211 | C2 | — | — | — | Chưa chạy | — | — | Không | Thiếu thiết kế |
| US-301 | YC-301 | C3 | KB-301 | PT-301 | TC-301, TC-302 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-301 | YC-302 | C3 | KB-302 | — | TC-303, TC-304 | Đã chạy | Không đạt | BUG-301 | Không | Đầy đủ |
| US-301 | YC-303 | C3 | KB-303 | — | TC-305 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-302 | YC-304 | C3 | KB-304 | — | TC-306 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-302 | YC-305 | C3 | KB-305 | PT-302 | TC-307, TC-308, TC-309 | Đã chạy | Không đạt | BUG-302 | Không | Đầy đủ |
| US-302 | YC-306 | C3 | KB-306 | — | TC-310 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-303 | YC-307 | C3 | KB-307 | PT-303 | TC-311, TC-312, TC-313, TC-314, TC-315 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-303 | YC-308 | C3 | KB-308 | PT-304 | TC-316, TC-317 | Đã chạy | Không đạt | BUG-303 | Không | Đầy đủ |
| US-303 | YC-309 | C3 | KB-309 | PT-304 | TC-318, TC-319 | Đã chạy | Không đạt | BUG-304 | Không | Đầy đủ |
| US-304 | YC-310 | C3 | KB-310 | — | TC-320, TC-321, TC-322 | Đã chạy | Không đạt | BUG-305 | Không | Đầy đủ |
| US-304 | YC-311 | C3 | KB-310 | — | TC-320, TC-321, TC-322 | Đã chạy | Không đạt | BUG-305 | Không | Đầy đủ |
| US-304 | YC-312 | C3 | KB-311 | PT-305 | TC-323, TC-324 | Đã chạy | Không đạt | BUG-307 | Không | Đầy đủ |
| US-304 | YC-313 | C3 | KB-311 | — | TC-323, TC-324 | Đã chạy | Không đạt | BUG-307 | Không | Đầy đủ |
| — | YC-314 | C3 | KB-312 | PT-306 | TC-325 | Đã chạy | Không đạt | BUG-306 | Không | Đầy đủ |
| US-401 | YC-401 | C4 | KB-401 | — | TC-401, TC-402 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-401, US-402 | YC-402 | C4 | KB-401, KB-403 | — | TC-401, TC-402, TC-409, TC-410, TC-411, TC-412, TC-413, TC-414 | Đã chạy | Không đạt | BUG-402 | Có | Đầy đủ |
| US-402 | YC-403 | C4 | KB-402 | PT-401, PT-402 | TC-403, TC-404, TC-405, TC-406, TC-407, TC-408 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-402 | YC-404 | C4 | KB-402, KB-403 | PT-401, PT-402 | TC-403, TC-404, TC-405, TC-406, TC-407, TC-408, TC-409, TC-410, TC-411, TC-412, TC-413, TC-414 | Đã chạy | Không đạt | BUG-402 | Có | Đầy đủ |
| US-402 | YC-405 | C4 | KB-403 | PT-401, PT-402 | TC-409, TC-410, TC-411, TC-412, TC-413, TC-414 | Đã chạy | Không đạt | BUG-402 | Có | Đầy đủ |
| US-403 | YC-406 | C4 | KB-404 | PT-403 | TC-415, TC-416, TC-417, TC-418 | Đã chạy | Không đạt | BUG-401 | Không | Đầy đủ |
| US-403 | YC-407 | C4 | KB-404 | PT-403 | TC-415, TC-416, TC-417, TC-418 | Đã chạy | Không đạt | BUG-401 | Không | Đầy đủ |
| US-403 | YC-408 | C4 | KB-405 | — | TC-419, TC-420 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-501 | YC-501 | C5 | KB-501 | — | TC-501 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-501 | YC-502 | C5 | KB-502, KB-503 | PT-501 | TC-502, TC-503, TC-504, TC-505 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-501, US-502 | YC-503 | C5 | KB-503 | PT-501, PT-505 | TC-504, TC-505 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-502 | YC-504 | C5 | KB-504 | — | TC-506, TC-507, TC-509 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-502 | YC-505 | C5 | KB-505 | PT-501, PT-502, PT-505 | TC-508, TC-509 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-503 | YC-506 | C5 | KB-506 | PT-504 | TC-510, TC-511 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-503 | YC-507 | C5 | KB-507 | PT-503 | TC-512, TC-513, TC-514 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-503 | YC-508 | C5 | KB-508 | PT-501, PT-503 | TC-515, TC-516 | Đã chạy | Không đạt | BUG-501 | Không | Đầy đủ |
| US-503 | YC-509 | C5 | KB-509 | PT-505 | TC-517, TC-518 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-504 | YC-510 | C5 | KB-510 | PT-508 | TC-519 | Đã chạy | Đạt | — | Có | Đầy đủ |
| US-504 | YC-511 | C5 | KB-511 | — | TC-520, TC-521 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-504 | YC-512 | C5 | KB-512 | PT-501 | TC-522, TC-523 | Đã chạy | Không đạt | BUG-502, BUG-503 | Không | Đầy đủ |
| US-505 | YC-513 | C5 | KB-513 | — | TC-524 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-505 | YC-514 | C5 | KB-514 | PT-501 | TC-525, TC-526 | Đã chạy | Không đạt | BUG-504 | Không | Đầy đủ |
| US-504, US-505 | YC-515 | C5 | KB-515 | PT-505 | TC-527, TC-528 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-506 | YC-516 | C5 | KB-516 | PT-506, PT-507 | TC-529, TC-530 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-506 | YC-517 | C5 | KB-517 | PT-505 | TC-518, TC-531 | Đã chạy | Đạt | — | Không | Đầy đủ |
| — | YC-518 | C5 | — | — | — | Chưa chạy | — | — | Không | Thiếu thiết kế |
| US-601 | YC-601 | C6 | KB-601 | PT-602 | TC-601, TC-602 | Đã chạy | Không đạt | BUG-601 | Không | Đầy đủ |
| US-601 | YC-602 | C6 | KB-602 | — | TC-603 | Đã chạy | Không đạt | BUG-602 | Không | Đầy đủ |
| US-602 | YC-603 | C6 | KB-603 | PT-602 | TC-604, TC-605, TC-606 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-602 | YC-604 | C6 | KB-603 | PT-603 | TC-604, TC-605, TC-606 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-602, US-603 | YC-605 | C6 | KB-604 | PT-602 | TC-607, TC-608 | Đã chạy | Không đạt | BUG-603 | Không | Đầy đủ |
| US-603 | YC-606 | C6 | KB-605 | PT-601 | TC-609, TC-610, TC-611, TC-612 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-603 | YC-607 | C6 | KB-604, KB-606 | PT-603 | TC-607, TC-608, TC-613, TC-614, TC-615 | Đã chạy | Không đạt | BUG-603, BUG-604 | Không | Đầy đủ |
| US-603 | YC-608 | C6 | KB-606 | PT-603 | TC-613, TC-614, TC-615 | Đã chạy | Không đạt | BUG-604 | Không | Đầy đủ |
| US-603 | YC-609 | C6 | KB-605 | PT-601 | TC-609, TC-610, TC-611, TC-612 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-701 | YC-701 | C7 | KB-701, KB-703 | PT-701, PT-702 | TC-701, TC-706, TC-707, TC-708 | Đã chạy | Không đạt | BUG-702 | Không | Đầy đủ |
| US-701 | YC-702 | C7 | KB-702 | PT-701, PT-702 | TC-702, TC-703, TC-704, TC-705 | Đã chạy | Không đạt | BUG-701 | Không | Đầy đủ |
| US-701 | YC-703 | C7 | KB-703 | PT-702 | TC-706, TC-707, TC-708 | Đã chạy | Không đạt | BUG-702 | Không | Đầy đủ |
| US-702 | YC-704 | C7 | KB-704 | PT-703 | TC-709, TC-710, TC-711 | Đã chạy | Không đạt | BUG-703 | Không | Đầy đủ |
| US-702 | YC-705 | C7 | KB-704 | — | TC-709, TC-710, TC-711 | Đã chạy | Không đạt | BUG-703 | Không | Đầy đủ |
| US-702 | YC-706 | C7 | KB-705 | — | TC-712 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-703 | YC-707 | C7 | KB-706 | PT-703 | TC-713, TC-714, TC-715 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-703 | YC-708 | C7 | KB-706 | PT-703 | TC-713, TC-714, TC-715 | Đã chạy | Đạt | — | Không | Đầy đủ |
| US-703 | YC-709 | C7 | KB-706 | — | TC-713, TC-714, TC-715 | Đã chạy | Đạt | — | Không | Đầy đủ |

## 2. Bảng tóm tắt theo User Story (29 US)

| US | Cụm | Vai | Số YC | Số AC | AC có TC | Số TC | Đã chạy | Kết quả L1 | Bug |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| US-101 | C1 | khách chưa đăng nhập | 5 | 5 | 5/5 | 8 | 8/8 | Đạt | — |
| US-102 | C1 | người dùng đã có tài khoản | 6 | 6 | 6/6 | 9 | 9/9 | Đạt | — |
| US-103 | C1 | customer | 5 | 5 | 5/5 | 8 | 8/8 | Không đạt | BUG-101 |
| US-104 | C1 | admin | 6 | 6 | 6/6 | 12 | 12/12 | Không đạt | BUG-102, BUG-103 |
| US-105 | C1 | nhân viên nội bộ | 4 | 4 | 4/4 | 9 | 9/9 | Đạt | — |
| US-201 | C2 | khách chưa đăng nhập | 3 | 4 | 4/4 | 6 | 6/6 | Đạt | — |
| US-202 | C2 | khách chưa đăng nhập | 3 | 4 | 4/4 | 8 | 8/8 | Không đạt | BUG-203 |
| US-203 | C2 | customer | 2 | 3 | 3/3 | 2 | 2/2 | Đạt | — |
| US-204 | C2 | admin/thủ kho | 2 | 4 | 4/4 | 6 | 6/6 | Không đạt | BUG-201, BUG-202 |
| US-205 | C2 | admin/thủ kho | 2 | 4 | 4/4 | 5 | 5/5 | Không đạt | BUG-202 |
| US-301 | C3 | customer/VIP | 3 | 4 | 4/4 | 5 | 5/5 | Không đạt | BUG-301 |
| US-302 | C3 | customer/VIP | 3 | 4 | 4/4 | 5 | 5/5 | Không đạt | BUG-302 |
| US-303 | C3 | customer/VIP | 3 | 4 | 4/4 | 9 | 9/9 | Không đạt | BUG-303, BUG-304 |
| US-304 | C3 | customer/VIP | 4 | 5 | 5/5 | 6 | 6/6 | Không đạt | BUG-305, BUG-306, BUG-307 |
| US-401 | C4 | khách chưa đăng nhập | 2 | 4 | 4/4 | 8 | 8/8 | Không đạt | BUG-402 |
| US-402 | C4 | customer | 4 | 5 | 5/5 | 14 | 14/14 | Không đạt | BUG-402 |
| US-403 | C4 | admin | 3 | 4 | 4/4 | 6 | 6/6 | Không đạt | BUG-401 |
| US-501 | C5 | customer | 3 | 4 | 4/4 | 5 | 5/5 | Đạt | — |
| US-502 | C5 | customer | 3 | 4 | 4/4 | 6 | 6/6 | Đạt | — |
| US-503 | C5 | admin | 4 | 5 | 5/5 | 9 | 9/9 | Không đạt | BUG-501 |
| US-504 | C5 | shipper | 4 | 5 | 5/5 | 7 | 7/7 | Không đạt | BUG-502, BUG-503 |
| US-505 | C5 | shipper | 3 | 4 | 4/4 | 5 | 5/5 | Không đạt | BUG-504 |
| US-506 | C5 | nhân viên WebAdmin | 2 | 4 | 4/4 | 4 | 4/4 | Đạt | — |
| US-601 | C6 | customer | 2 | 3 | 3/3 | 3 | 3/3 | Không đạt | BUG-601, BUG-602 |
| US-602 | C6 | VIP | 3 | 4 | 4/4 | 5 | 5/5 | Không đạt | BUG-603 |
| US-603 | C6 | VIP | 5 | 5 | 5/5 | 9 | 9/9 | Không đạt | BUG-603, BUG-604 |
| US-701 | C7 | customer | 3 | 5 | 5/5 | 8 | 8/8 | Không đạt | BUG-701, BUG-702 |
| US-702 | C7 | customer | 3 | 4 | 4/4 | 4 | 4/4 | Không đạt | BUG-703 |
| US-703 | C7 | CSKHtrang quản trị WebAdmin | 3 | 4 | 4/4 | 3 | 3/3 | Đạt | — |

## 3. Bảng truy vết Tiêu chí chấp nhận (126 AC)

| AC | TC phủ | Kết quả L1 |
|---|---|---|
| US-101-AC1 | TC-101 | Đạt |
| US-101-AC2 | TC-102 | Đạt |
| US-101-AC3 | TC-106, TC-107 | Đạt |
| US-101-AC4 | TC-103, TC-104, TC-105 | Đạt |
| US-101-AC5 | TC-108 | Đạt |
| US-102-AC1 | TC-109 | Đạt |
| US-102-AC2 | TC-110 | Đạt |
| US-102-AC3 | TC-111, TC-112 | Đạt |
| US-102-AC4 | TC-113 | Đạt |
| US-102-AC5 | TC-114 | Đạt |
| US-102-AC6 | TC-116 | Đạt |
| US-103-AC1 | TC-117 | Đạt |
| US-103-AC2 | TC-120, TC-121 | Đạt |
| US-103-AC3 | TC-118, TC-119 | Đạt |
| US-103-AC4 | TC-122 | Không đạt |
| US-103-AC5 | TC-123, TC-124 | Đạt |
| US-104-AC1 | TC-125, TC-126 | Đạt |
| US-104-AC2 | TC-115 | Đạt |
| US-104-AC3 | TC-127, TC-128, TC-129 | Đạt |
| US-104-AC4 | TC-130 | Không đạt |
| US-104-AC5 | TC-131 | Không đạt |
| US-104-AC6 | TC-137 | Đạt |
| US-105-AC1 | TC-132, TC-133, TC-134, TC-135 | Đạt |
| US-105-AC2 | TC-136 | Đạt |
| US-105-AC3 | TC-137, TC-138 | Đạt |
| US-105-AC4 | TC-139 | Đạt |
| US-201-AC1 | TC-201, TC-202 | Đạt |
| US-201-AC2 | TC-203 | Đạt |
| US-201-AC3 | TC-203 | Đạt |
| US-201-AC4 | TC-201, TC-203 | Đạt |
| US-202-AC1 | TC-204 | Đạt |
| US-202-AC2 | TC-205 | Đạt |
| US-202-AC3 | TC-207, TC-208 | Không đạt |
| US-202-AC4 | TC-206 | Đạt |
| US-203-AC1 | TC-209 | Đạt |
| US-203-AC2 | TC-209 | Đạt |
| US-203-AC3 | TC-210 | Đạt |
| US-204-AC1 | TC-211, TC-216 | Đạt |
| US-204-AC2 | TC-213 | Đạt |
| US-204-AC3 | TC-212 | Không đạt |
| US-204-AC4 | TC-217, TC-218 | Không đạt |
| US-205-AC1 | TC-214, TC-216 | Đạt |
| US-205-AC2 | TC-214 | Đạt |
| US-205-AC3 | TC-215 | Đạt |
| US-205-AC4 | TC-217, TC-218 | Không đạt |
| US-301-AC1 | TC-301 | Đạt |
| US-301-AC2 | TC-303, TC-304 | Không đạt |
| US-301-AC3 | TC-302 | Đạt |
| US-301-AC4 | TC-305 | Đạt |
| US-302-AC1 | TC-306 | Đạt |
| US-302-AC2 | TC-307 | Đạt |
| US-302-AC3 | TC-308, TC-309 | Không đạt |
| US-302-AC4 | TC-310 | Đạt |
| US-303-AC1 | TC-316, TC-317 | Không đạt |
| US-303-AC2 | TC-311, TC-312, TC-313, TC-314, TC-315 | Đạt |
| US-303-AC3 | TC-316 | Đạt |
| US-303-AC4 | TC-318, TC-319 | Không đạt |
| US-304-AC1 | TC-320 | Đạt |
| US-304-AC2 | TC-321 | Không đạt |
| US-304-AC3 | TC-322 | Đạt |
| US-304-AC4 | TC-323 | Không đạt |
| US-304-AC5 | TC-324 | Đạt |
| US-401-AC1 | TC-401 | Đạt |
| US-401-AC2 | TC-402 | Đạt |
| US-401-AC3 | TC-401 | Đạt |
| US-401-AC4 | TC-401 | Đạt |
| US-402-AC1 | TC-403, TC-405, TC-408 | Đạt |
| US-402-AC2 | TC-406, TC-407 | Đạt |
| US-402-AC3 | TC-404, TC-409, TC-410 | Đạt |
| US-402-AC4 | TC-412, TC-413, TC-414 | Không đạt |
| US-402-AC5 | TC-411 | Đạt |
| US-403-AC1 | TC-415 | Đạt |
| US-403-AC2 | TC-415 | Đạt |
| US-403-AC3 | TC-416, TC-417, TC-418 | Không đạt |
| US-403-AC4 | TC-419, TC-420 | Đạt |
| US-501-AC1 | TC-501 | Đạt |
| US-501-AC2 | TC-502, TC-503 | Đạt |
| US-501-AC3 | TC-505 | Đạt |
| US-501-AC4 | TC-504 | Đạt |
| US-502-AC1 | TC-506 | Đạt |
| US-502-AC2 | TC-507, TC-509 | Đạt |
| US-502-AC3 | TC-508 | Đạt |
| US-502-AC4 | TC-504 | Đạt |
| US-503-AC1 | TC-510, TC-511 | Đạt |
| US-503-AC2 | TC-512, TC-513, TC-514 | Đạt |
| US-503-AC3 | TC-512 | Đạt |
| US-503-AC4 | TC-515, TC-516 | Không đạt |
| US-503-AC5 | TC-517, TC-518 | Đạt |
| US-504-AC1 | TC-519 | Đạt |
| US-504-AC2 | TC-520 | Đạt |
| US-504-AC3 | TC-521 | Đạt |
| US-504-AC4 | TC-522, TC-523 | Không đạt |
| US-504-AC5 | TC-527 | Đạt |
| US-505-AC1 | TC-524 | Đạt |
| US-505-AC2 | TC-525 | Không đạt |
| US-505-AC3 | TC-526 | Không đạt |
| US-505-AC4 | TC-527, TC-528 | Đạt |
| US-506-AC1 | TC-529 | Đạt |
| US-506-AC2 | TC-529 | Đạt |
| US-506-AC3 | TC-530 | Đạt |
| US-506-AC4 | TC-518, TC-531 | Đạt |
| US-601-AC1 | TC-601 | Đạt |
| US-601-AC2 | TC-602 | Không đạt |
| US-601-AC3 | TC-603 | Không đạt |
| US-602-AC1 | TC-604 | Đạt |
| US-602-AC2 | TC-604, TC-605 | Đạt |
| US-602-AC3 | TC-607 | Không đạt |
| US-602-AC4 | TC-606 | Đạt |
| US-603-AC1 | TC-610, TC-612 | Đạt |
| US-603-AC2 | TC-609, TC-610, TC-611 | Đạt |
| US-603-AC3 | TC-613, TC-614 | Không đạt |
| US-603-AC4 | TC-608 | Không đạt |
| US-603-AC5 | TC-615 | Đạt |
| US-701-AC1 | TC-701 | Đạt |
| US-701-AC2 | TC-702, TC-703, TC-704, TC-705 | Không đạt |
| US-701-AC3 | TC-705 | Đạt |
| US-701-AC4 | TC-706, TC-707 | Không đạt |
| US-701-AC5 | TC-708 | Không đạt |
| US-702-AC1 | TC-709 | Đạt |
| US-702-AC2 | TC-711 | Không đạt |
| US-702-AC3 | TC-710 | Đạt |
| US-702-AC4 | TC-712 | Đạt |
| US-703-AC1 | TC-713 | Đạt |
| US-703-AC2 | TC-714 | Đạt |
| US-703-AC3 | TC-713, TC-714 | Đạt |
| US-703-AC4 | TC-715 | Đạt |

**AC phủ 126/126 (100.0%)**

## 4. Kiểm tra 6 danh sách thiếu truy vết

1. **YC thiếu thiết kế (2):** YC-211, YC-518 *(Lý do: cả 2 đều là YC `Phi chức năng` về ngưỡng thời gian phản hồi dịch vụ hệ thống ≤ 2000ms bổ sung cho cổng D9 — `OMNI-367` và `OMNI-354` — để riêng ngoài phạm vi KB/TC chức năng của Story; YC phi chức năng đại diện `YC-314` đã có `KB-312` & `TC-325` đo thực tế và mở `BUG-306`)*
2. **YC chưa chạy (0):** Trống (0)
3. **TC không truy về YC (1):** TC-000 *(TC-000 là ca kiểm thử khói môi trường chung cho toàn hệ thống theo DOC-04, không gắn 1 YC cụ thể)*
4. **Bug không truy về YC (0):** Trống (0)
5. **US không có YC hoặc không có TC (0):** Trống (0)
6. **AC không có TC (0):** Trống (0)

## 5. Cách chạy lại script

```powershell
python --out HoSo_N07/nhap/CHUNG/B14_truy_vet.md
```