process.env.JWT_SECRET = 'unit-test-secret';
jest.mock('../src/config/supabase', () => ({ from: jest.fn() }));
const supabase = require('../src/config/supabase');
const express = require('express');
const jwt = require('jsonwebtoken');
const request = require('supertest');

const app = express();
app.use(express.json());
app.use('/checkout', require('../src/routes/checkout'));

const AUTH = 'Bearer ' + jwt.sign({ id: 'u1', role: 'customer' }, 'unit-test-secret');
const future = new Date(Date.now() + 864e5 * 10).toISOString();
const past = new Date(Date.now() - 864e5).toISOString();

/**
 * Helper tạo mock cho chuỗi truy vấn nhiều bảng của POST /checkout
 */
function setupCheckoutMock({
  userProfile = { membership_type: 'normal', vip_expire_at: null },
  dbCartItems = [],
  dbProducts = [{ id: 1, price: 200000, vip_price: 160000 }],
  dbVariants = [{ id: 10, price: 200000, product_id: 1 }],
  orderResult = { data: { id: 101 }, error: null },
  throwOnTable = null,
} = {}) {
  let capturedOrderInsert = null;
  let capturedOrderItemsInsert = null;
  let capturedPaymentInsert = null;

  supabase.from.mockImplementation((table) => {
    if (throwOnTable === table) {
      throw new Error(`DB error on ${table}`);
    }
    if (table === 'users') {
      return {
        select: () => ({
          eq: () => ({
            single: async () => ({ data: userProfile, error: null }),
          }),
        }),
      };
    }
    if (table === 'cart') {
      return {
        select: () => ({
          eq: async () => ({ data: dbCartItems, error: null }),
        }),
        delete: () => ({
          eq: async () => ({ error: null }),
        }),
      };
    }
    if (table === 'products') {
      return {
        select: () => ({
          in: async () => ({ data: dbProducts, error: null }),
        }),
      };
    }
    if (table === 'product_variants') {
      return {
        select: () => ({
          in: async () => ({ data: dbVariants, error: null }),
        }),
      };
    }
    if (table === 'orders') {
      return {
        insert: (payload) => {
          capturedOrderInsert = payload;
          return {
            select: () => ({
              single: async () => orderResult,
            }),
          };
        },
      };
    }
    if (table === 'order_items') {
      return {
        insert: async (payload) => {
          capturedOrderItemsInsert = payload;
          return { error: null };
        },
      };
    }
    if (table === 'payments') {
      return {
        insert: async (payload) => {
          capturedPaymentInsert = payload;
          return { error: null };
        },
      };
    }
    return {};
  });

  return {
    getOrderInsert: () => capturedOrderInsert,
    getOrderItemsInsert: () => capturedOrderItemsInsert,
    getPaymentInsert: () => capturedPaymentInsert,
  };
}

const doCheckout = (body, auth = AUTH) => {
  const req = request(app).post('/checkout');
  if (auth) req.set('Authorization', auth);
  return req.send(body);
};

beforeEach(() => {
  jest.clearAllMocks();
});

describe('WB-F02: POST /checkout – Đường cơ bản & MC/DC', () => {
  test('WB-F02-01 Auth: không kèm token -> 401 (YC-313)', async () => {
    const r = await doCheckout({ address_id: 1, items: [{ product_id: 1, quantity: 1, price: 200000 }] }, null);
    expect(r.status).toBe(401);
  });

  test('WB-F02-02 P1 D1(T): thiếu address_id -> 400 Missing address (YC-311)', async () => {
    const r = await doCheckout({ items: [{ product_id: 1, quantity: 1, price: 200000 }] });
    expect(r.status).toBe(400);
    expect(r.body.message).toBe('Missing address');
  });

  test('WB-F02-03 P2 D3(F) + D4(T): không gửi items và DB cart rỗng -> 400 Cart is empty (YC-311)', async () => {
    setupCheckoutMock({ dbCartItems: [] });
    const r = await doCheckout({ address_id: 1 });
    expect(r.status).toBe(400);
    expect(r.body.message).toBe('Cart is empty');
  });

  test('WB-F02-04 MC/DC D3(T,T,F) + D4(T): items = [] và DB cart null -> 400 Cart is empty (YC-311)', async () => {
    setupCheckoutMock({ dbCartItems: null });
    const r = await doCheckout({ address_id: 1, items: [] });
    expect(r.status).toBe(400);
  });

  test('WB-F02-05 P3 Khách thường (isVIP=F), gửi items có variant_id -> 200, tính giá DB & tổng đúng (YC-308, YC-310)', async () => {
    const cap = setupCheckoutMock({
      userProfile: { membership_type: 'normal', vip_expire_at: null },
      dbProducts: [{ id: 1, price: 200000, vip_price: 160000 }],
      dbVariants: [{ id: 10, price: 220000, product_id: 1 }],
    });
    const r = await doCheckout({
      address_id: 1,
      payment_method: 'cod',
      shipping_fee: 30000,
      discount_amount: 20000,
      voucher_code: 'VALID10',
      items: [{ product_id: 1, variant_id: 10, price: 1, quantity: 2 }], // client cố sửa price=1
    });
    expect(r.status).toBe(200);
    expect(r.body.order_id).toBe(101);
    // Giá lấy từ DB variant = 220000 * 2 = 440000 + 30000 - 20000 = 450000
    expect(cap.getOrderInsert().total_price).toBe(450000);
    expect(cap.getOrderItemsInsert()[0].price).toBe(220000);
  });

  test('WB-F02-06 P4 Khách VIP còn hạn (isVIP=T), có variant_id & vip_price -> áp tỷ lệ giảm VIP (YC-309, YC-310)', async () => {
    const cap = setupCheckoutMock({
      userProfile: { membership_type: 'vip', vip_expire_at: future },
      dbProducts: [{ id: 1, price: 200000, vip_price: 160000 }], // ratio 0.8
      dbVariants: [{ id: 10, price: 250000, product_id: 1 }], // 250000 * 0.8 = 200000
    });
    const r = await doCheckout({
      address_id: 1,
      payment_method: 'bank',
      items: [{ original_id: 1, variantId: 10, price: 250000, quantity: 1 }],
    });
    expect(r.status).toBe(200);
    expect(cap.getOrderInsert().total_price).toBe(200000);
    expect(cap.getOrderItemsInsert()[0].price).toBe(200000);
    expect(cap.getPaymentInsert().method).toBe('bank');
  });

  test('WB-F02-07 MC/DC D2(T,T,F): Khách VIP hết hạn -> không áp giá VIP (YC-309)', async () => {
    const cap = setupCheckoutMock({
      userProfile: { membership_type: 'vip', vip_expire_at: past },
      dbProducts: [{ id: 1, price: 200000, vip_price: 160000 }],
      dbVariants: [{ id: 10, price: 200000, product_id: 1 }],
    });
    const r = await doCheckout({
      address_id: 1,
      items: [{ id: 1, variant_id: 10, price: 160000, quantity: 1 }],
    });
    expect(r.status).toBe(200);
    expect(cap.getOrderInsert().total_price).toBe(200000);
  });

  test('WB-F02-08 MC/DC D2(T,F,-): VIP nhưng vip_expire_at = null -> isVIP=F (YC-309)', async () => {
    const cap = setupCheckoutMock({
      userProfile: { membership_type: 'vip', vip_expire_at: null },
      dbProducts: [{ id: 1, price: 200000, vip_price: 160000 }],
      dbVariants: [],
    });
    const r = await doCheckout({
      address_id: 1,
      items: [{ product_id: 1, price: 160000, quantity: 1 }],
    });
    expect(r.status).toBe(200);
    expect(cap.getOrderInsert().total_price).toBe(200000);
  });

  test('WB-F02-09 P5 Khách VIP, không có variant_id (nhánh else L119) -> lấy product.vip_price (YC-309)', async () => {
    const cap = setupCheckoutMock({
      userProfile: { membership_type: 'vip', vip_expire_at: future },
      dbProducts: [{ id: 1, price: 200000, vip_price: 150000 }],
      dbVariants: [],
    });
    const r = await doCheckout({
      address_id: 1,
      items: [{ product_id: 1, price: 200000, quantity: 2 }],
    });
    expect(r.status).toBe(200);
    expect(cap.getOrderInsert().total_price).toBe(300000);
  });

  test('WB-F02-10 P6 VIP có variant, product.price = 0 -> nhánh fallback ratio 0.9 (L105)', async () => {
    const cap = setupCheckoutMock({
      userProfile: { membership_type: 'vip', vip_expire_at: future },
      dbProducts: [{ id: 1, price: 0, vip_price: 100000 }],
      dbVariants: [{ id: 10, price: 100000, product_id: 1 }],
    });
    const r = await doCheckout({
      address_id: 1,
      items: [{ product_id: 1, variant_id: 10, price: 100000, quantity: 1 }],
    });
    expect(r.status).toBe(200);
    expect(cap.getOrderInsert().total_price).toBe(90000);
  });

  test('WB-F02-11 P7 Nhánh DB cart (items không truyền) với 1 item hợp lệ và 1 item product_variants=null', async () => {
    const cap = setupCheckoutMock({
      userProfile: null,
      dbCartItems: [
        { id: 1, quantity: 1, product_variants: { id: 10, price: 200000, product_id: 1 } },
        { id: 2, quantity: 1, product_variants: null },
      ],
      dbProducts: null,
      dbVariants: null,
    });
    const r = await doCheckout({ address_id: 1 });
    expect(r.status).toBe(200);
    // dbProducts & dbVariants null -> giữ nguyên price từ cart (200000 + 0)
    expect(cap.getOrderInsert().total_price).toBe(200000);
  });

  test('WB-F02-12 P8 Lỗi khi tạo order (orderErr != null) -> throw -> 500 Checkout failed', async () => {
    setupCheckoutMock({
      orderResult: { data: null, error: { message: 'insert order failed' } },
    });
    const r = await doCheckout({
      address_id: 1,
      items: [{ product_id: 1, variant_id: 10, price: 200000, quantity: 1 }],
    });
    expect(r.status).toBe(500);
    expect(r.body.message).toBe('Checkout failed');
  });

  test('WB-F02-13 P9 Ngoại lệ DB bất ngờ -> catch -> 500 Checkout failed', async () => {
    setupCheckoutMock({ throwOnTable: 'users' });
    const r = await doCheckout({
      address_id: 1,
      items: [{ product_id: 1, price: 200000, quantity: 1 }],
    });
    expect(r.status).toBe(500);
  });
});

describe('WB-F02: Ca phát hiện lỗi theo đặc tả YC-309 & YC-312 (H-01, H-02, H-03)', () => {
  test('WB-F02-14 Giả mạo discount_amount=999999 không kiểm voucher phía server -> mong đợi từ chối 400 hoặc không áp giảm giá giả (YC-309, H-02)', async () => {
    const cap = setupCheckoutMock({
      dbProducts: [{ id: 1, price: 300000, vip_price: null }],
      dbVariants: [{ id: 10, price: 300000, product_id: 1 }],
    });
    const r = await doCheckout({
      address_id: 1,
      voucher_code: 'EXPIRED',
      discount_amount: 999999,
      shipping_fee: 0,
      items: [{ product_id: 1, variant_id: 10, price: 300000, quantity: 1 }],
    });
    // Đặc tả YC-309 yêu cầu server từ chối 400 hoặc tự tính lại tổng = 330000 (không thể bằng 0)
    expect(r.status === 400 || (cap.getOrderInsert() && cap.getOrderInsert().total_price === 330000)).toBe(true);
  });

  test('WB-F02-15 Đặt số lượng vượt tồn kho (quantity=999) -> mong đợi từ chối 400 (YC-312, H-03)', async () => {
    setupCheckoutMock({
      dbProducts: [{ id: 1, price: 200000, vip_price: null }],
      dbVariants: [{ id: 10, price: 200000, product_id: 1, stock: 5 }],
    });
    const r = await doCheckout({
      address_id: 1,
      items: [{ product_id: 1, variant_id: 10, price: 200000, quantity: 999 }],
    });
    expect(r.status).toBe(400);
  });
});
