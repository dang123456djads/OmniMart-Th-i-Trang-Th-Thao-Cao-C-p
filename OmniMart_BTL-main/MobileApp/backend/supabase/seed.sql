-- =====================================================================
-- OmniMart - Dữ liệu mẫu (chạy SAU migrations/20261215000000_init_schema.sql)
-- Mật khẩu của mọi tài khoản test: 123456
-- =====================================================================

-- ---------------------------------------------------------------------
-- Tài khoản test (bcrypt qua pgcrypto, tương thích bcryptjs ở backend)
-- ---------------------------------------------------------------------
insert into public.users (email, password, name, phone, role, membership_type, vip_expire_at)
values
  ('dang@gmail.com',     extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Admin OmniMart',   '0900000001', 'admin',    'normal', null),
  ('cskh@gmail.com',     extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'CSKH Demo',        '0900000002', 'cskh',     'normal', null),
  ('shipper@gmail.com',  extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Shipper Demo',     '0900000003', 'shipper',  'normal', null),
  ('thukho@gmail.com',   extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Thủ Kho Demo',     '0900000004', 'thukho',   'normal', null),
  ('customer@gmail.com', extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Customer Demo',    '0900000005', 'customer', 'normal', null),
  ('vip@gmail.com',      extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Khách VIP Demo',   '0900000006', 'customer', 'vip',    now() + interval '30 days')
on conflict (email) do nothing;

-- ---------------------------------------------------------------------
-- Shop hệ thống (single-vendor) – id = 1 (PLATFORM_SHOP_ID)
-- ---------------------------------------------------------------------
insert into public.shops (id, owner_id, name, description, logo)
values (1, (select id from public.users where email = 'dang@gmail.com'),
        'OmniMart', 'Cửa hàng thời trang thể thao cao cấp OmniMart', null)
on conflict (id) do nothing;

-- ---------------------------------------------------------------------
-- Danh mục: giữ đúng id mà các script seed cũ đang dùng (6 → 18)
-- ---------------------------------------------------------------------
insert into public.categories (id, name, parent_id, icon, description) values
  (1,  'Giày',              null, 'footprints', 'Giày thể thao các loại'),
  (2,  'Quần áo',           null, 'shirt',      'Quần áo thể thao & thời trang'),
  (3,  'Phụ kiện',          null, 'backpack',   'Balo, túi, nón, vớ'),
  (6,  'Giày Sneaker',      1,    null, null),
  (7,  'Giày chạy bộ',      1,    null, null),
  (8,  'Giày bóng đá',      1,    null, null),
  (9,  'Giày tập gym',      1,    null, null),
  (10, 'Áo thun',           2,    null, null),
  (11, 'Áo khoác',          2,    null, null),
  (12, 'Quần short',        2,    null, null),
  (13, 'Quần thể thao',     2,    null, null),
  (14, 'Bộ đồ tập gym',     2,    null, null),
  (15, 'Balo',              3,    null, null),
  (16, 'Túi tập gym',       3,    null, null),
  (17, 'Nón',               3,    null, null),
  (18, 'Vớ',                3,    null, null)
on conflict (id) do nothing;

-- ---------------------------------------------------------------------
-- Sản phẩm + biến thể (lấy từ standardize_store.js & seed_products_final.js)
-- Chỉ chèn khi bảng products còn trống (chạy lại seed không bị trùng)
-- ---------------------------------------------------------------------
with p as (
  insert into public.products (shop_id, category_id, name, description, price, image, rating, rating_count)
  select * from (values
    (1, 8,  'Nike Mercurial Superfly 9',            'Giày bóng đá cao cấp cho tốc độ vượt trội. Thiết kế ôm chân, hỗ trợ bứt tốc.',                3200000, 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&q=80', 0, 0),
    (1, 8,  'Adidas Predator Precision',            'Dòng giày kiểm soát bóng huyền thoại. Bề mặt nhám tăng độ xoáy cho cú sút.',                  2850000, 'https://images.unsplash.com/photo-1510566339491-164c037da255?w=600&q=80', 0, 0),
    (1, 9,  'Nike Metcon 8 Training',               'Vua của các loại giày tập gym. Đế phẳng hỗ trợ nâng tạ, thân giày thoáng khí.',               3450000, 'https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?w=600&q=80', 0, 0),
    (1, 7,  'Nike Air Zoom Pegasus 39',             'Giày chạy bộ quốc dân. Đệm Zoom Air êm ái, phù hợp chạy hằng ngày.',                          2150000, 'https://images.unsplash.com/photo-1606107557195-0e29a4b5b4aa?w=600&q=80', 0, 0),
    (1, 8,  'Giày Đá Bóng Puma Future',             'Linh hoạt và sáng tạo. Phù hợp cho những cầu thủ có lối chơi kỹ thuật.',                      1950000, 'https://images.unsplash.com/photo-1600185365483-26d7a4cc7519?w=600&q=80', 0, 0),
    (1, 10, 'Áo Thun Thể Thao Nike Dri-FIT',        'Công nghệ Dri-FIT thấm hút mồ hôi vượt trội, giúp bạn luôn khô thoáng.',                      450000,  'https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?w=600&q=80', 0, 0),
    (1, 11, 'Áo Khoác Gió Thể Thao Tech Fleece',    'Chất liệu nỉ tech fleece giữ ấm cực tốt mà không gây nặng nề.',                                1250000, 'https://images.unsplash.com/photo-1551028719-00167b16eac5?w=600&q=80', 0, 0),
    (1, 14, 'Bộ Đồ Tập Gym Nữ Activewear',          'Thiết kế thời trang, chất liệu co giãn 4 chiều hỗ trợ mọi bài tập.',                           580000,  'https://images.unsplash.com/photo-1576566588028-4147f3842f27?w=600&q=80', 0, 0),
    (1, 13, 'Quần Jogger Nike Sportswear',          'Dáng slim-fit hiện đại, túi khóa kéo an toàn. Phù hợp cả đi chơi và tập luyện.',               850000,  'https://images.unsplash.com/photo-1580087442629-123069c36d52?w=600&q=80', 0, 0),
    (1, 10, 'Áo Thi Đấu Cristiano Ronaldo',         'Áo đấu chính thức với số 7 huyền thoại. Chất liệu cao cấp chuẩn thi đấu.',                     2000000, 'https://images.unsplash.com/photo-1517466787929-bc90951d0974?w=600&q=80', 0, 0),
    (1, 15, 'Balo Du Lịch Đa Năng 40L',             'Chống nước, nhiều ngăn chứa phụ kiện. Phù hợp cho những chuyến đi dài.',                       750000,  'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600&q=80', 0, 0),
    (1, 17, 'Mũ Lưỡi Trai Adidas Originals',        'Thiết kế cổ điển với logo cỏ 3 lá đặc trưng. Chất liệu cotton thoáng mát.',                    450000,  'https://images.unsplash.com/photo-1588850561407-ed78c282e89b?w=600&q=80', 0, 0),
    (1, 18, 'Tất Thể Thao Nike Cushion',            'Đệm dày ở các điểm chịu lực, hỗ trợ tối đa cho đôi chân khi vận động.',                        150000,  'https://images.unsplash.com/photo-1586350977771-b3b0abd50c82?w=600&q=80', 0, 0),
    (1, 16, 'Túi Trống Adidas Duffel Bag',          'Túi đựng đồ tập gym chuyên dụng. Có ngăn riêng biệt để đựng giày.',                             950000,  'https://images.unsplash.com/photo-1544816155-12df9643f363?w=600&q=80', 0, 0),
    (1, 8,  'Giày Bóng Đá Nike Mercurial Zoom',     'Dòng giày siêu tốc độ dành cho các tiền đạo. Công nghệ Zoom Air mang lại độ bật nảy cực tốt.', 2450000, 'https://images.unsplash.com/photo-1543353071-873f17a7a088?w=600&q=80', 4.8, 92),
    (1, 10, 'Áo Thun Thể Thao Training Tee',        'Chất liệu thun lạnh, thoáng khí, phù hợp cho mọi hoạt động thể thao.',                          280000,  'https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=600&q=80', 4.4, 45),
    (1, 18, 'Tất Thể Thao Nike Cushion (3 Cặp)',    'Đệm dày ở gót và mũi chân giúp giảm chấn thương khi vận động mạnh. Set 3 cặp tiện lợi.',       195000,  'https://images.unsplash.com/photo-1582966772680-860e372bb558?w=600&q=80', 4.9, 120),
    (1, 11, 'Áo Khoác Nỉ Thể Thao Hoodie',          'Chất nỉ chân cua cao cấp, giữ ấm tốt, phong cách năng động trẻ trung.',                        490000,  'https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=600&q=80', 4.6, 34),
    (1, 9,  'Giày Tập Gym Nữ Nike Free Metcon',     'Sự kết hợp hoàn hảo giữa độ linh hoạt của Nike Free và độ ổn định của Metcon.',                2950000, 'https://images.unsplash.com/photo-1595341888016-a392ef81b7de?w=600&q=80', 4.7, 58),
    (1, 6,  'Giày Sneaker Cổ Điển Classic Comfort', 'Thiết kế vintage không bao giờ lỗi thời. Chất liệu da PU cao cấp dễ dàng vệ sinh.',           850000,  'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&q=80', 4.5, 89),
    (1, 12, 'Quần Short Chạy Bộ Cao Cấp',           'Trọng lượng cực nhẹ, có lớp lót trong và túi zip hai bên.',                                    350000,  'https://images.unsplash.com/photo-1591561954557-26941169b49e?w=600&q=80', 4.4, 56)
  ) as t (shop_id, category_id, name, description, price, image, rating, rating_count)
  where not exists (select 1 from public.products)
  returning id, name, price, image
),
v (name, size, color, stock) as (
  values
    ('Nike Mercurial Superfly 9',            '40', 'Đỏ Trắng', 10), ('Nike Mercurial Superfly 9',            '41', 'Đỏ Trắng', 8),
    ('Adidas Predator Precision',            '41', 'Xanh Neon', 15), ('Adidas Predator Precision',           '42', 'Xanh Neon', 10),
    ('Nike Metcon 8 Training',               '42', 'Xám Đen', 20),
    ('Nike Air Zoom Pegasus 39',             '40', 'Xanh Lá', 30),   ('Nike Air Zoom Pegasus 39',             '41', 'Xanh Lá', 25),
    ('Giày Đá Bóng Puma Future',             '41', 'Trắng Cam', 12),
    ('Áo Thun Thể Thao Nike Dri-FIT',        'M',  'Trắng', 40),     ('Áo Thun Thể Thao Nike Dri-FIT',        'L',  'Trắng', 50),
    ('Áo Khoác Gió Thể Thao Tech Fleece',    'L',  'Xám', 15),       ('Áo Khoác Gió Thể Thao Tech Fleece',    'XL', 'Xám', 20),
    ('Bộ Đồ Tập Gym Nữ Activewear',          'S',  'Vàng Chanh', 10),('Bộ Đồ Tập Gym Nữ Activewear',          'M',  'Vàng Chanh', 15),
    ('Quần Jogger Nike Sportswear',          'M',  'Đen', 20),       ('Quần Jogger Nike Sportswear',          'L',  'Đen', 25),
    ('Áo Thi Đấu Cristiano Ronaldo',         'L',  'Xanh Trắng', 10),
    ('Balo Du Lịch Đa Năng 40L',             '40L','Đen nhám', 12),
    ('Mũ Lưỡi Trai Adidas Originals',        'Freesize', 'Xanh Navy', 40),
    ('Tất Thể Thao Nike Cushion',            'M',  'Trắng', 100),
    ('Túi Trống Adidas Duffel Bag',          'M',  'Đen Trắng', 15),
    ('Giày Bóng Đá Nike Mercurial Zoom',     '42', 'Hồng/Vàng', 10),
    ('Áo Thun Thể Thao Training Tee',        'M',  'Xanh Dương', 40),
    ('Tất Thể Thao Nike Cushion (3 Cặp)',    'Freesize', 'Trắng', 100),
    ('Áo Khoác Nỉ Thể Thao Hoodie',          'XL', 'Đen nhám', 15),
    ('Giày Tập Gym Nữ Nike Free Metcon',     '37', 'Xám Trắng', 12),
    ('Giày Sneaker Cổ Điển Classic Comfort', '39', 'Đỏ', 20),        ('Giày Sneaker Cổ Điển Classic Comfort', '40', 'Đỏ', 25),
    ('Quần Short Chạy Bộ Cao Cấp',           'S',  'Xám', 15),       ('Quần Short Chạy Bộ Cao Cấp',           'M',  'Xám', 25)
)
insert into public.product_variants (product_id, size, color, price, stock, image)
select p.id, v.size, v.color, p.price, v.stock, p.image
from v join p on p.name = v.name;

-- ---------------------------------------------------------------------
-- Voucher mẫu
-- ---------------------------------------------------------------------
insert into public.vouchers (code, discount_percent, max_discount, min_order, expired_at) values
  ('WELCOME10', 10, 100000, 300000,  now() + interval '1 year'),
  ('SALE20',    20, 200000, 1000000, now() + interval '6 months'),
  ('FREESHIP',  5,  30000,  null,    now() + interval '6 months')
on conflict (code) do nothing;

-- ---------------------------------------------------------------------
-- Địa chỉ mẫu cho khách hàng test
-- ---------------------------------------------------------------------
insert into public.addresses (user_id, full_name, phone, address, is_default)
select u.id, u.name, u.phone, '123 Nguyễn Trãi, Thanh Xuân, Hà Nội', true
from public.users u
where u.email in ('customer@gmail.com', 'vip@gmail.com')
  and not exists (select 1 from public.addresses a where a.user_id = u.id);

-- ---------------------------------------------------------------------
-- Đồng bộ sequence sau khi chèn id thủ công
-- ---------------------------------------------------------------------
select setval(pg_get_serial_sequence('public.shops', 'id'),      (select max(id) from public.shops));
select setval(pg_get_serial_sequence('public.categories', 'id'), (select max(id) from public.categories));
