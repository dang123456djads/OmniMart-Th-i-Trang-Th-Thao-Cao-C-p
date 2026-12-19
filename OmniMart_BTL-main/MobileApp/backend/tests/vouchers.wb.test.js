process.env.JWT_SECRET = 'unit-test-secret';
jest.mock('../src/config/supabase', () => ({ from: jest.fn() }));
const supabase = require('../src/config/supabase');
const express = require('express');
const jwt = require('jsonwebtoken');
const request = require('supertest');

const app = express();
app.use(express.json());
app.use('/vouchers', require('../src/routes/vouchers'));

const AUTH = 'Bearer ' + jwt.sign({ id: 'u1', role: 'customer' }, 'unit-test-secret');

const future = new Date(Date.now() + 864e5).toISOString();
const past = new Date(Date.now() - 864e5).toISOString();
const V = {
  VALID10: { code: 'VALID10', discount_percent: 10, max_discount: null, min_order: null, expired_at: future },
  MIN300: { code: 'MIN300', discount_percent: 10, max_discount: null, min_order: 300000, expired_at: future },
  CAP50: { code: 'CAP50', discount_percent: 20, max_discount: 50000, min_order: null, expired_at: future },
  EXPIRED: { code: 'EXPIRED', discount_percent: 10, max_discount: null, min_order: null, expired_at: past },
};

const mockDb = (data, error = null) =>
  supabase.from.mockReturnValue({
    select: () => ({ eq: () => ({ single: async () => ({ data, error }) }) }),
  });

const apply = (body, auth = AUTH) => {
  const req = request(app).post('/vouchers/apply');
  if (auth) req.set('Authorization', auth);
  return req.send(body);
};

beforeEach(() => {
  jest.clearAllMocks();
});

describe('WB-F01: POST /vouchers/apply – Đường cơ bản & MC/DC', () => {
  test('WB-F01-01 Auth: không kèm token -> 401 (YC-402)', async () => {
    const r = await apply({ code: 'VALID10', subtotal: 100000 }, null);
    expect(r.status).toBe(401);
  });

  test('WB-F01-02 P1 D1(T,F): thiếu code -> 400 (YC-404)', async () => {
    const r = await apply({ subtotal: 100000 });
    expect(r.status).toBe(400);
  });

  test('WB-F01-03 MC/DC D1(F,T): thiếu subtotal (null/undefined) -> 400 (YC-404)', async () => {
    const r = await apply({ code: 'VALID10' });
    expect(r.status).toBe(400);
  });

  test('WB-F01-04 P2 D2(T,T): mã không tồn tại (error != null) -> 404 (YC-404)', async () => {
    mockDb(null, { code: 'PGRST116' });
    const r = await apply({ code: 'KHONGCO', subtotal: 100000 });
    expect(r.status).toBe(404);
  });

  test('WB-F01-05 MC/DC D2(F,T): error = null, voucher = null -> 404 (YC-404)', async () => {
    mockDb(null, null);
    const r = await apply({ code: 'KHONGCO2', subtotal: 100000 });
    expect(r.status).toBe(404);
  });

  test('WB-F01-06 P3 D3(T): voucher đã hết hạn -> 400 (YC-404)', async () => {
    mockDb(V.EXPIRED);
    const r = await apply({ code: 'EXPIRED', subtotal: 100000 });
    expect(r.status).toBe(400);
  });

  test('WB-F01-07 P4 D4(T,T): MIN300 với subtotal 299.999 < 300.000 -> 400 (YC-404)', async () => {
    mockDb(V.MIN300);
    const r = await apply({ code: 'MIN300', subtotal: 299999 });
    expect(r.status).toBe(400);
  });

  test('WB-F01-08 MC/DC D4(T,F): MIN300 với subtotal 300.000 == min_order -> 200 giảm 30.000 (YC-403)', async () => {
    mockDb(V.MIN300);
    const r = await apply({ code: 'MIN300', subtotal: 300000 });
    expect(r.status).toBe(200);
    expect(r.body.discount_amount).toBe(30000);
  });

  test('WB-F01-09 P5 D5(T,T): CAP50 với subtotal 1.000.000 (vượt trần) -> 200 giảm tối đa 50.000 (YC-403)', async () => {
    mockDb(V.CAP50);
    const r = await apply({ code: 'CAP50', subtotal: 1000000 });
    expect(r.status).toBe(200);
    expect(r.body.discount_amount).toBe(50000);
  });

  test('WB-F01-10 MC/DC D5(T,F): CAP50 với subtotal 200.000 (chưa vượt trần) -> 200 giảm 40.000 (YC-403)', async () => {
    mockDb(V.CAP50);
    const r = await apply({ code: 'CAP50', subtotal: 200000 });
    expect(r.status).toBe(200);
    expect(r.body.discount_amount).toBe(40000);
  });

  test('WB-F01-11 P6 mọi quyết định F: valid10 (chữ thường), 200.000 -> 200 giảm 20.000 (YC-403)', async () => {
    mockDb(V.VALID10);
    const r = await apply({ code: 'valid10', subtotal: 200000 });
    expect(r.status).toBe(200);
    expect(r.body.discount_amount).toBe(20000);
  });

  test('WB-F01-12 P7 ngoại lệ DB: supabase.from ném lỗi -> 500', async () => {
    supabase.from.mockImplementation(() => {
      throw new Error('db down');
    });
    const r = await apply({ code: 'VALID10', subtotal: 100000 });
    expect(r.status).toBe(500);
  });
});

describe('WB-F01: Ca phát hiện lỗi theo đặc tả YC-405 (H-16)', () => {
  test('WB-F01-13 code là số 123 -> mong đợi 400 (YC-405)', async () => {
    mockDb(null, { code: 'PGRST116' });
    const r = await apply({ code: 123, subtotal: 100000 });
    expect(r.status).toBe(400);
  });

  test('WB-F01-14 subtotal âm -100000 -> mong đợi 400 (YC-405)', async () => {
    mockDb(V.VALID10);
    const r = await apply({ code: 'VALID10', subtotal: -100000 });
    expect(r.status).toBe(400);
  });

  test('WB-F01-15 subtotal chuỗi "abc" -> mong đợi 400 (YC-405)', async () => {
    mockDb(V.VALID10);
    const r = await apply({ code: 'VALID10', subtotal: 'abc' });
    expect(r.status).toBe(400);
  });
});
