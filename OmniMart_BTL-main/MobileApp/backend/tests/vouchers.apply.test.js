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

// Giả lập chuỗi supabase.from().select().eq().single()
const mockDb = (data, error = null) =>
  supabase.from.mockReturnValue({
    select: () => ({ eq: () => ({ single: async () => ({ data, error }) }) }),
  });

const apply = (body) => request(app).post('/vouchers/apply').set('Authorization', AUTH).send(body);

describe('POST /vouchers/apply – đường cơ sở + MC/DC', () => {
  test('WB_01 P1 D1: thiếu code -> 400', async () => {
    expect((await apply({ subtotal: 100000 })).status).toBe(400);
  });

  test('WB_02 MCDC-D1: thiếu subtotal -> 400', async () => {
    expect((await apply({ code: 'VALID10' })).status).toBe(400);
  });

  test('WB_03 P2 D2: mã không tồn tại (error) -> 404', async () => {
    mockDb(null, { code: 'PGRST116' });
    expect((await apply({ code: 'KHONGCO', subtotal: 1 })).status).toBe(404);
  });

  test('WB_04 MCDC-D2: error = null, data = null -> 404', async () => {
    mockDb(null, null);
    expect((await apply({ code: 'X', subtotal: 1 })).status).toBe(404);
  });

  test('WB_05 P3 D3: hết hạn -> 400', async () => {
    mockDb(V.EXPIRED);
    expect((await apply({ code: 'EXPIRED', subtotal: 100000 })).status).toBe(400);
  });

  test('WB_06 P4 D4: MIN300, 299.999 -> 400', async () => {
    mockDb(V.MIN300);
    expect((await apply({ code: 'MIN300', subtotal: 299999 })).status).toBe(400);
  });

  test('WB_07 MCDC-D4: MIN300, 300.000 -> giảm 30.000', async () => {
    mockDb(V.MIN300);
    expect((await apply({ code: 'MIN300', subtotal: 300000 })).body.discount_amount).toBe(30000);
  });

  test('WB_08 P5 D5: CAP50, 1.000.000 -> giảm 50.000', async () => {
    mockDb(V.CAP50);
    expect((await apply({ code: 'CAP50', subtotal: 1000000 })).body.discount_amount).toBe(50000);
  });

  test('WB_09 MCDC-D5: CAP50, 200.000 -> giảm 40.000', async () => {
    mockDb(V.CAP50);
    expect((await apply({ code: 'CAP50', subtotal: 200000 })).body.discount_amount).toBe(40000);
  });

  test('WB_10 P6 mọi quyết định F: valid10, 200.000 -> giảm 20.000', async () => {
    mockDb(V.VALID10);
    const r = await apply({ code: 'valid10', subtotal: 200000 });
    expect(r.status).toBe(200);
    expect(r.body.discount_amount).toBe(20000);
  });

  test('WB_11 P7 DB ném lỗi -> 500', async () => {
    supabase.from.mockImplementation(() => {
      throw new Error('db down');
    });
    expect((await apply({ code: 'VALID10', subtotal: 1 })).status).toBe(500);
    supabase.from.mockReset();
  });
});

describe('100% nhánh nhưng vẫn còn lỗi (kỳ vọng theo đặc tả)', () => {
  test('WB_12 code là số 123 -> mong đợi 400', async () => {
    mockDb(null, { code: 'PGRST116' });
    expect((await apply({ code: 123, subtotal: 1 })).status).toBe(400);
  });

  test('WB_13 subtotal âm -> mong đợi 400', async () => {
    mockDb(V.VALID10);
    expect((await apply({ code: 'VALID10', subtotal: -100000 })).status).toBe(400);
  });

  test('WB_14 subtotal "abc" -> mong đợi 400', async () => {
    mockDb(V.VALID10);
    expect((await apply({ code: 'VALID10', subtotal: 'abc' })).status).toBe(400);
  });
});
