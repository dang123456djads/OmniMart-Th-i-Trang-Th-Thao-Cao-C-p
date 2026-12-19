process.env.JWT_SECRET = 'unit-test-secret';
jest.mock('../src/config/supabase', () => ({ from: jest.fn() }));
const supabase = require('../src/config/supabase');
const express = require('express');
const jwt = require('jsonwebtoken');
const request = require('supertest');

const app = express();
app.use(express.json());
app.use('/orders', require('../src/routes/orders'));

const USER1_AUTH = 'Bearer ' + jwt.sign({ id: 'u1', role: 'customer' }, 'unit-test-secret');
const USER2_AUTH = 'Bearer ' + jwt.sign({ id: 'u2', role: 'customer' }, 'unit-test-secret');

function mockOrdersDb({
  selectResult = { data: { status: 'pending', user_id: 'u1' }, error: null },
  updateOrderResult = { error: null },
  updatePaymentResult = { error: null },
  throwOnSelect = false,
} = {}) {
  let orderCall = 0;
  supabase.from.mockImplementation((table) => {
    if (table === 'orders') {
      orderCall++;
      if (orderCall === 1) {
        if (throwOnSelect) throw new Error('db error');
        return {
          select: () => ({
            eq: () => ({
              single: async () => selectResult,
            }),
          }),
        };
      }
      return {
        update: () => ({
          eq: async () => updateOrderResult,
        }),
      };
    }
    if (table === 'payments') {
      return {
        update: () => ({
          eq: async () => updatePaymentResult,
        }),
      };
    }
    return {};
  });
}

beforeEach(() => {
  jest.clearAllMocks();
});

describe('WB-F05: PUT /orders/:id/status – Đường cơ bản & MC/DC', () => {
  test('WB-F05-01 Auth: không kèm token -> 401 (YC-505)', async () => {
    const r = await request(app).put('/orders/1/status').send({ status: 'cancelled' });
    expect(r.status).toBe(401);
  });

  test('WB-F05-02 P1 D1(T): status khác "cancelled" (VD "completed") -> 400 (YC-505)', async () => {
    const r = await request(app)
      .put('/orders/1/status')
      .set('Authorization', USER1_AUTH)
      .send({ status: 'completed' });
    expect(r.status).toBe(400);
  });

  test('WB-F05-03 P2 D2(T,T): orderError != null -> 404 (YC-504)', async () => {
    mockOrdersDb({ selectResult: { data: null, error: { code: 'PGRST116' } } });
    const r = await request(app)
      .put('/orders/9999/status')
      .set('Authorization', USER1_AUTH)
      .send({ status: 'cancelled' });
    expect(r.status).toBe(404);
  });

  test('WB-F05-04 MC/DC D2(F,T): orderError = null, order = null -> 404 (YC-504)', async () => {
    mockOrdersDb({ selectResult: { data: null, error: null } });
    const r = await request(app)
      .put('/orders/9998/status')
      .set('Authorization', USER1_AUTH)
      .send({ status: 'cancelled' });
    expect(r.status).toBe(404);
  });

  test('WB-F05-05 P3 D3(T): không phải chủ đơn (u2 hủy đơn của u1) -> 403 (YC-505)', async () => {
    mockOrdersDb({ selectResult: { data: { status: 'pending', user_id: 'u1' }, error: null } });
    const r = await request(app)
      .put('/orders/1/status')
      .set('Authorization', USER2_AUTH)
      .send({ status: 'cancelled' });
    expect(r.status).toBe(403);
  });

  test('WB-F05-06 P4 D4(T): đơn đang shipped (không thuộc pending/paid) -> 400 (YC-504)', async () => {
    mockOrdersDb({ selectResult: { data: { status: 'shipped', user_id: 'u1' }, error: null } });
    const r = await request(app)
      .put('/orders/2/status')
      .set('Authorization', USER1_AUTH)
      .send({ status: 'cancelled' });
    expect(r.status).toBe(400);
  });

  test('WB-F05-07 P5 D4(F) nhánh pending: hủy đơn pending của chính mình -> 200 (YC-504)', async () => {
    mockOrdersDb({ selectResult: { data: { status: 'pending', user_id: 'u1' }, error: null } });
    const r = await request(app)
      .put('/orders/1/status')
      .set('Authorization', USER1_AUTH)
      .send({ status: 'cancelled' });
    expect(r.status).toBe(200);
    expect(r.body.status).toBe('cancelled');
  });

  test('WB-F05-08 MC/DC D4(F) nhánh paid: hủy đơn paid của chính mình -> 200 (YC-504)', async () => {
    mockOrdersDb({ selectResult: { data: { status: 'paid', user_id: 'u1' }, error: null } });
    const r = await request(app)
      .put('/orders/5/status')
      .set('Authorization', USER1_AUTH)
      .send({ status: 'cancelled' });
    expect(r.status).toBe(200);
    expect(r.body.status).toBe('cancelled');
  });

  test('WB-F05-09 P6 D5(T): updateError != null -> throw -> 500', async () => {
    mockOrdersDb({
      selectResult: { data: { status: 'pending', user_id: 'u1' }, error: null },
      updateOrderResult: { error: { message: 'update failed' } },
    });
    const r = await request(app)
      .put('/orders/1/status')
      .set('Authorization', USER1_AUTH)
      .send({ status: 'cancelled' });
    expect(r.status).toBe(500);
  });

  test('WB-F05-10 P7 ngoại lệ DB khi truy vấn -> catch -> 500', async () => {
    mockOrdersDb({ throwOnSelect: true });
    const r = await request(app)
      .put('/orders/1/status')
      .set('Authorization', USER1_AUTH)
      .send({ status: 'cancelled' });
    expect(r.status).toBe(500);
  });
});
