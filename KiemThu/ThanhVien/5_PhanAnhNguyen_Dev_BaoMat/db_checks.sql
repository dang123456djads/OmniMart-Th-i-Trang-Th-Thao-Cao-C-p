-- =====================================================================
-- OmniMart - CAC TRUY VAN KIEM TRA CSDL (TC_DB) - Phu luc D
-- Chay trong Supabase SQL Editor sau cac thao tac ghi du lieu (UI/API)
-- =====================================================================

-- D1. Don moi nhat: tong luu trong DB co khop cong thuc khong? (bang QD 4.3b)
select o.id, u.email, o.status, o.total_price, o.shipping_fee, o.discount_amount, o.voucher_code,
       coalesce(sum(oi.price * oi.quantity), 0)                                     as tam_tinh_db,
       coalesce(sum(oi.price * oi.quantity), 0) + o.shipping_fee - o.discount_amount as tong_tinh_lai,
       count(oi.id)                                                                 as so_dong_hang
from orders o
join users u on u.id = o.user_id
left join order_items oi on oi.order_id = o.id
group by o.id, u.email
order by o.id desc limit 5;
-- Mong doi: total_price = tong_tinh_lai va so_dong_hang > 0 (kiem A1, A19, A20)

-- D2. Don khong co dong hang (A19)
select o.* from orders o
where not exists (select 1 from order_items oi where oi.order_id = o.id);

-- D3. Ton kho sau khi dat (A2)
select p.name, pv.size, pv.stock
from product_variants pv
join products p on p.id = pv.product_id
where p.name = '[QA] Tồn kho & biến thể'
order by pv.size;

-- D4. Trang thai + shipper cua don mau (bang trang thai 4.4)
select id, status, payment_status, shipper_id is not null as co_shipper
from orders
where id <= 5
order by id;

-- D5. Doanh thu shop sau khi hoan thanh don (A30)
select id, name, balance
from shops
where id = 1;

-- D6. Mat khau dang ro sau khi Admin xu ly yeu cau reset (A18)
select id, email, status, new_password_plain
from password_reset_requests
order by id desc;

-- D7. Lich su don sau khi xoa san pham (A14)
select oi.order_id, oi.variant_id, oi.price, oi.quantity
from order_items oi
where oi.order_id = 3;

-- D8. Voucher tao tu form Admin: gio het han thuc te theo gio VN (A16)
select code, expired_at, expired_at at time zone 'Asia/Ho_Chi_Minh' as het_han_gio_vn
from vouchers
order by id desc;
