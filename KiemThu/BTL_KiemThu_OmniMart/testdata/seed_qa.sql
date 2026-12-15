-- =====================================================================
-- OmniMart – BỘ DỮ LIỆU KIỂM THỬ (QA) + RESET
-- Chạy SAU: migrations/20261215000000_init_schema.sql và seed.sql
-- Chạy lại được nhiều lần: mỗi lần chạy = đưa DB về đúng trạng thái chuẩn
-- (xóa dữ liệu giao dịch, khôi phục tài khoản / voucher / tồn kho QA).
-- Quy ước: dữ liệu do tester tạo trong lúc test phải có tiền tố "TEST_"
--          (email test_..., tên sản phẩm TEST_..., mã voucher TEST_...).
-- Mật khẩu mọi tài khoản: 123456
-- KHÔNG chạy trên database production.
-- =====================================================================

-- ---------------------------------------------------------------------
-- 1. Xóa dữ liệu giao dịch, reset id về 1
-- ---------------------------------------------------------------------
truncate table
  public.order_items, public.payments, public.reviews, public.orders,
  public.cart, public.favorites, public.chat_messages, public.messages,
  public.password_reset_requests, public.subscriptions
restart identity cascade;

-- Dữ liệu tester tạo ra trong vòng trước
delete from public.users    where email like 'test\_%' escape '\';
delete from public.products where name  like 'TEST\_%' escape '\';
delete from public.vouchers where code  like 'TEST\_%' escape '\';

-- ---------------------------------------------------------------------
-- 2. Tài khoản QA (khôi phục cả vai trò, trạng thái khóa, VIP, mật khẩu)
-- ---------------------------------------------------------------------
insert into public.users (email, password, name, phone, role, is_active, membership_type, vip_expire_at)
values
  ('dang@gmail.com',        extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Admin OmniMart',     '0900000001', 'admin',    true,  'normal', null),
  ('cskh@gmail.com',        extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'CSKH Demo',          '0900000002', 'cskh',     true,  'normal', null),
  ('shipper@gmail.com',     extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Shipper Demo',       '0900000003', 'shipper',  true,  'normal', null),
  ('shipper2@gmail.com',    extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Shipper Hai',        '0900000013', 'shipper',  true,  'normal', null),
  ('thukho@gmail.com',      extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Thủ Kho Demo',       '0900000004', 'thukho',   true,  'normal', null),
  ('customer@gmail.com',    extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Customer Demo',      '0900000005', 'customer', true,  'normal', null),
  ('vip@gmail.com',         extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Khách VIP Demo',     '0900000006', 'customer', true,  'vip',    now() + interval '30 days'),
  ('vipexpired@gmail.com',  extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Khách VIP Hết Hạn',  '0900000007', 'customer', true,  'vip',    now() - interval '1 day'),
  ('locked@gmail.com',      extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Khách Bị Khóa',      '0900000008', 'customer', false, 'normal', null),
  ('noaddress@gmail.com',   extensions.crypt('123456', extensions.gen_salt('bf', 10)), 'Khách Chưa Có ĐC',   '0900000009', 'customer', true,  'normal', null)
on conflict (email) do update set
  password        = excluded.password,
  name            = excluded.name,
  phone           = excluded.phone,
  role            = excluded.role,
  is_active       = excluded.is_active,
  membership_type = excluded.membership_type,
  vip_expire_at   = excluded.vip_expire_at;

-- ---------------------------------------------------------------------
-- 3. Địa chỉ: customer có 2 (1 mặc định), vip có 1, noaddress có 0
-- ---------------------------------------------------------------------
delete from public.addresses
where user_id in (select id from public.users
                  where email in ('customer@gmail.com', 'vip@gmail.com', 'vipexpired@gmail.com', 'noaddress@gmail.com'));

insert into public.addresses (user_id, full_name, phone, address, is_default)
select u.id, a.full_name, a.phone, a.address, a.is_default
from (values
  ('customer@gmail.com',   'Customer Demo',     '0900000005', '12 Nguyễn Trãi, Thanh Xuân, Hà Nội',      true),
  ('customer@gmail.com',   'Customer Công Ty',  '0900000015', '96A Trần Phú, Hà Đông, Hà Nội',           false),
  ('vip@gmail.com',        'Khách VIP Demo',    '0900000006', '1 Lê Duẩn, Quận 1, TP. Hồ Chí Minh',      true),
  ('vipexpired@gmail.com', 'Khách VIP Hết Hạn', '0900000007', '45 Hai Bà Trưng, Hoàn Kiếm, Hà Nội',      true)
) as a (email, full_name, phone, address, is_default)
join public.users u on u.email = a.email;

-- ---------------------------------------------------------------------
-- 4. Danh mục rỗng (không có sản phẩm) để test lọc danh mục
-- ---------------------------------------------------------------------
insert into public.categories (name, parent_id, description)
select '[QA] Danh mục rỗng', 3, 'Không có sản phẩm – dùng cho TC lọc danh mục'
where not exists (select 1 from public.categories where name = '[QA] Danh mục rỗng');

-- ---------------------------------------------------------------------
-- 5. Sản phẩm QA – giá được chọn để chạm đúng các biên
--    Biên miễn phí ship (500.000đ, tính trên tạm tính SAU giảm VIP):
--      khách thường: giá 499.999 / 500.000 / 500.001
--      khách VIP   : vip_price 499.999 / 500.000 / 500.001 (giá gốc 600.000)
-- ---------------------------------------------------------------------
insert into public.products (shop_id, category_id, name, description, price, vip_price)
select 1, 10, p.name, '[QA] Sản phẩm dùng cho kiểm thử biên', p.price, p.vip_price
from (values
  ('[QA] Biên ship 499.999',      499999::numeric, 450000::numeric),
  ('[QA] Biên ship 500.000',      500000,          450000),
  ('[QA] Biên ship 500.001',      500001,          450000),
  ('[QA] Biên VIP 499.999',       600000,          499999),
  ('[QA] Biên VIP 500.000',       600000,          500000),
  ('[QA] Biên VIP 500.001',       600000,          500001),
  ('[QA] Tồn kho & biến thể',     300000,          270000),
  ('[QA] Không có giá VIP',       200000,          null)
) as p (name, price, vip_price)
where not exists (select 1 from public.products x where x.name = p.name);

-- Trigger tự gán vip_price = 90% khi insert null → đặt lại null cho SP "Không có giá VIP"
update public.products set vip_price = null
where name = '[QA] Không có giá VIP' and vip_price is not null;

-- Biến thể: mỗi SP biên có 1 biến thể cùng giá; SP "Tồn kho" có tồn 0 / 1 / 100
-- và 1 biến thể giá KHÁC giá gốc (350.000) để so giá VIP UI ↔ server.
insert into public.product_variants (product_id, size, color, price, stock)
select p.id, v.size, v.color, coalesce(v.price, p.price), v.stock
from (values
  ('[QA] Biên ship 499.999',  'M',  'Đen',   null::numeric, 100),
  ('[QA] Biên ship 500.000',  'M',  'Đen',   null,          100),
  ('[QA] Biên ship 500.001',  'M',  'Đen',   null,          100),
  ('[QA] Biên VIP 499.999',   'M',  'Trắng', null,          100),
  ('[QA] Biên VIP 500.000',   'M',  'Trắng', null,          100),
  ('[QA] Biên VIP 500.001',   'M',  'Trắng', null,          100),
  ('[QA] Tồn kho & biến thể', 'S',  'Đỏ',    null,          0),
  ('[QA] Tồn kho & biến thể', 'M',  'Đỏ',    null,          1),
  ('[QA] Tồn kho & biến thể', 'L',  'Đỏ',    null,          100),
  ('[QA] Tồn kho & biến thể', 'XL', 'Đỏ',    350000,        100),
  ('[QA] Không có giá VIP',   'M',  'Xám',   null,          100)
) as v (pname, size, color, price, stock)
join public.products p on p.name = v.pname
where not exists (
  select 1 from public.product_variants x
  where x.product_id = p.id and x.size = v.size and x.color = v.color
);

-- Khôi phục tồn kho chuẩn (nếu vòng trước có thay đổi)
update public.product_variants pv set stock = s.stock
from (values ('S', 0), ('M', 1), ('L', 100), ('XL', 100)) as s (size, stock),
     public.products p
where pv.product_id = p.id and p.name = '[QA] Tồn kho & biến thể' and pv.size = s.size;

-- Điểm đánh giá về 0 (trigger review sẽ tự tính lại khi có review mới)
update public.products set rating = 0, rating_count = 0
where name like '[QA]%' and (rating <> 0 or rating_count <> 0);

-- ---------------------------------------------------------------------
-- 6. Voucher QA (khôi phục cả khi tester đã sửa)
--    TODAY hết hạn 23:59:59 hôm nay theo giờ Việt Nam
-- ---------------------------------------------------------------------
insert into public.vouchers (code, discount_percent, max_discount, min_order, expired_at)
values
  ('VALID10', 10,  null,  null,   now() + interval '1 year'),
  ('MIN300',  10,  null,  300000, now() + interval '1 year'),
  ('CAP50',   20,  50000, null,   now() + interval '1 year'),
  ('EXPIRED', 10,  null,  null,   now() - interval '1 day'),
  ('TODAY',   10,  null,  null,
     ((date_trunc('day', now() at time zone 'Asia/Ho_Chi_Minh') + interval '1 day' - interval '1 second')
       at time zone 'Asia/Ho_Chi_Minh')),
  ('PCT100',  100, null,  null,   now() + interval '1 year')
on conflict (code) do update set
  discount_percent = excluded.discount_percent,
  max_discount     = excluded.max_discount,
  min_order        = excluded.min_order,
  expired_at       = excluded.expired_at;

-- ---------------------------------------------------------------------
-- 7. Đơn hàng mẫu – mỗi trạng thái ít nhất 1 đơn (id 1..5 sau truncate)
--    1 pending (customer) · 2 shipped (customer, shipper) · 3 completed (customer, shipper)
--    4 cancelled (customer) · 5 pending (vip) – dùng cho test IDOR
-- ---------------------------------------------------------------------
with
  cu as (select id from public.users where email = 'customer@gmail.com'),
  vi as (select id from public.users where email = 'vip@gmail.com'),
  sh as (select id from public.users where email = 'shipper@gmail.com'),
  ca as (select id from public.addresses where user_id = (select id from cu) and is_default),
  va as (select id from public.addresses where user_id = (select id from vi) and is_default)
insert into public.orders (id, user_id, shipper_id, address_id, total_price, status, payment_method, payment_status, shipping_fee)
overriding system value
values
  (1, (select id from cu), null,               (select id from ca), 330000, 'pending',   'cod',     'pending',   30000),
  (2, (select id from cu), (select id from sh), (select id from ca), 330000, 'shipped',   'cod',     'pending',   30000),
  (3, (select id from cu), (select id from sh), (select id from ca), 330000, 'completed', 'cod',     'completed', 30000),
  (4, (select id from cu), null,               (select id from ca), 330000, 'cancelled', 'banking', 'cancelled', 30000),
  (5, (select id from vi), null,               (select id from va), 300000, 'pending',   'cod',     'pending',   30000);

select setval(pg_get_serial_sequence('public.orders', 'id'), 5);

insert into public.order_items (order_id, variant_id, price, quantity)
select o.n, pv.id, case when o.n = 5 then 270000 else 300000 end, 1
from generate_series(1, 5) as o (n)
join public.products p on p.name = '[QA] Tồn kho & biến thể'
join public.product_variants pv on pv.product_id = p.id and pv.size = 'L';

insert into public.payments (order_id, method, status)
select id, payment_method,
       case status when 'completed' then 'completed' when 'cancelled' then 'cancelled' else 'pending' end
from public.orders;

-- ---------------------------------------------------------------------
-- 8. Kiểm tra nhanh – kết quả mong đợi ghi ở cột bên phải
-- ---------------------------------------------------------------------
select 'users QA'        as muc, count(*)::int as so_luong, 10 as mong_doi from public.users
  where email in ('dang@gmail.com','cskh@gmail.com','shipper@gmail.com','shipper2@gmail.com','thukho@gmail.com',
                  'customer@gmail.com','vip@gmail.com','vipexpired@gmail.com','locked@gmail.com','noaddress@gmail.com')
union all select 'san pham [QA]',   count(*)::int, 8  from public.products where name like '[QA]%'
union all select 'bien the [QA]',   count(*)::int, 11 from public.product_variants pv join public.products p on p.id = pv.product_id where p.name like '[QA]%'
union all select 'voucher QA',      count(*)::int, 6  from public.vouchers where code in ('VALID10','MIN300','CAP50','EXPIRED','TODAY','PCT100')
union all select 'don hang',        count(*)::int, 5  from public.orders
union all select 'dia chi customer',count(*)::int, 2  from public.addresses a join public.users u on u.id = a.user_id where u.email = 'customer@gmail.com'
union all select 'gio hang',        count(*)::int, 0  from public.cart;
