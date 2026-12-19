process.env.JWT_SECRET = 'unit-test-secret';
jest.mock('../src/config/supabase', () => ({ from: jest.fn() }));
const supabase = require('../src/config/supabase');
const express = require('express');
const jwt = require('jsonwebtoken');
const request = require('supertest');

const app = express();
app.use(express.json());
app.use('/shipper', require('../src/routes/shipper'));

const SHIPPER_AUTH = 'Bearer ' + jwt.sign({ id: 'sh1', role: 'shipper' }, 'unit-test-secret');
const SHIPPER2_AUTH = 'Bearer ' + jwt.sign({ id: 'sh2', role: 'shipper' }, 'unit-test-secret');
const ADMIN_AUTH = 'Bearer ' + jwt.sign({ id: 'ad1', role: 'admin' }, 'unit-test-secret');
const CSKH_AUTH = 'Bearer ' + jwt.sign({ id: 'cs1', role: 'cskh' }, 'unit-test-secret');

function mockShipperDb({
  selectResult = { data: null, error: null },
  updateOrderResult = { data: { id: 1, status: 'shipped', shipper_id: 'sh1' }, error: null },
  paymentUpdateResult = { error: null },
  throwOnSelect = false,
} = {}) {
  let orderCall = 0;
  supabase.from.mockImplementation((table) => {
    if (table === 'orders') {
      orderCall++;
      if (orderCall === 1) {
        if (throwOnSelect) throw new Error('db crash');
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
          eq: () => ({
            select: () => ({
              single: async () => updateOrderResult,
            }),
          }),
        }),
      };
    }
    if (table === 'payments') {
      return {
        update: () => ({
          eq: async () => paymentUpdateResult,
        }),
      };
    }
    return {};
  });
}

beforeEach(() => {
  jest.clearAllMocks();
});

/* ======================== WB-F03: PUT /shipper/orders/:id/claim ======================== */
describe('WB-F03: PUT /shipper/orders/:id/claim – Đường cơ bản & MC/DC', () => {
  test('WB-F03-01 Auth: vai cskh không được phép -> 403 (YC-515)', async () => {
    const r = await request(app).put('/shipper/orders/1/claim').set('Authorization', CSKH_AUTH);
    expect(r.status).toBe(403);
  });

  test('WB-F03-02 P1 D1(T,T): lỗi truy vấn đơn (checkErr != null) -> hiện trả 442', async () => {
    mockShipperDb({ selectResult: { data: null, error: { code: 'PGRST116' } } });
    const r = await request(app).put('/shipper/orders/9999/claim').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(442);
  });

  test('WB-F03-03 MC/DC D1(F,T): checkErr = null, currentOrder = null -> hiện trả 442', async () => {
    mockShipperDb({ selectResult: { data: null, error: null } });
    const r = await request(app).put('/shipper/orders/9998/claim').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(442);
  });

  test('WB-F03-04 P2 D2(T): đơn đã có shipper khác nhận -> 400 (YC-511)', async () => {
    mockShipperDb({ selectResult: { data: { shipper_id: 'sh2', status: 'shipped' }, error: null } });
    const r = await request(app).put('/shipper/orders/2/claim').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(400);
  });

  test('WB-F03-05 P3 Luồng chính: đơn pending chưa có shipper -> 200 nhận đơn thành công (YC-511)', async () => {
    mockShipperDb({
      selectResult: { data: { shipper_id: null, status: 'pending' }, error: null },
      updateOrderResult: { data: { id: 1, shipper_id: 'sh1', status: 'shipped' }, error: null },
    });
    const r = await request(app).put('/shipper/orders/1/claim').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(200);
    expect(r.body.order.status).toBe('shipped');
  });

  test('WB-F03-06 P4 D3(T): updateErr != null -> throw -> 500', async () => {
    mockShipperDb({
      selectResult: { data: { shipper_id: null, status: 'pending' }, error: null },
      updateOrderResult: { data: null, error: { message: 'update failed' } },
    });
    const r = await request(app).put('/shipper/orders/1/claim').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(500);
  });

  test('WB-F03-07 P5 ngoại lệ DB khi truy vấn -> catch -> 500', async () => {
    mockShipperDb({ throwOnSelect: true });
    const r = await request(app).put('/shipper/orders/1/claim').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(500);
  });
});

describe('WB-F03: Ca phát hiện lỗi theo đặc tả YC-512 (H-05, H-08)', () => {
  test('WB-F03-08 Đơn không tồn tại -> đặc tả yêu cầu HTTP 404 chuẩn (YC-512, H-08)', async () => {
    mockShipperDb({ selectResult: { data: null, error: { code: 'PGRST116' } } });
    const r = await request(app).put('/shipper/orders/9999/claim').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(404);
  });

  test('WB-F03-09 Đơn đã hủy (status=cancelled, shipper_id=null) -> đặc tả yêu cầu từ chối 400 (YC-512, H-05)', async () => {
    mockShipperDb({
      selectResult: { data: { shipper_id: null, status: 'cancelled' }, error: null },
      updateOrderResult: { data: { id: 4, shipper_id: 'sh1', status: 'shipped' }, error: null },
    });
    const r = await request(app).put('/shipper/orders/4/claim').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(400);
  });
});

/* ======================== WB-F04: PUT /shipper/orders/:id/complete ======================== */
describe('WB-F04: PUT /shipper/orders/:id/complete – Đường cơ bản & MC/DC', () => {
  test('WB-F04-01 Auth: vai cskh không được phép -> 403 (YC-515)', async () => {
    const r = await request(app).put('/shipper/orders/1/complete').set('Authorization', CSKH_AUTH);
    expect(r.status).toBe(403);
  });

  test('WB-F04-02 P1 D1(T,T): lỗi truy vấn đơn (checkErr != null) -> hiện trả 442', async () => {
    mockShipperDb({ selectResult: { data: null, error: { code: 'PGRST116' } } });
    const r = await request(app).put('/shipper/orders/9999/complete').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(442);
  });

  test('WB-F04-03 MC/DC D1(F,T): checkErr = null, currentOrder = null -> hiện trả 442', async () => {
    mockShipperDb({ selectResult: { data: null, error: null } });
    const r = await request(app).put('/shipper/orders/9998/complete').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(442);
  });

  test('WB-F04-04 P2 D2(T,T): shipper khác (sh2) hoàn tất đơn của sh1 -> 403 (YC-515)', async () => {
    mockShipperDb({ selectResult: { data: { shipper_id: 'sh1', status: 'shipped' }, error: null } });
    const r = await request(app).put('/shipper/orders/2/complete').set('Authorization', SHIPPER2_AUTH);
    expect(r.status).toBe(403);
  });

  test('WB-F04-05 MC/DC D2(T,F): admin hoàn tất hộ đơn của sh1 -> 200 (YC-515)', async () => {
    mockShipperDb({
      selectResult: { data: { shipper_id: 'sh1', status: 'shipped' }, error: null },
      updateOrderResult: { data: { id: 2, shipper_id: 'sh1', status: 'completed', payment_status: 'completed' }, error: null },
    });
    const r = await request(app).put('/shipper/orders/2/complete').set('Authorization', ADMIN_AUTH);
    expect(r.status).toBe(200);
    expect(r.body.order.status).toBe('completed');
  });

  test('WB-F04-06 P3 D2(F,T): đúng shipper (sh1) hoàn tất đơn đang giao -> 200 (YC-513)', async () => {
    mockShipperDb({
      selectResult: { data: { shipper_id: 'sh1', status: 'shipped' }, error: null },
      updateOrderResult: { data: { id: 2, shipper_id: 'sh1', status: 'completed', payment_status: 'completed' }, error: null },
    });
    const r = await request(app).put('/shipper/orders/2/complete').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(200);
    expect(r.body.order.status).toBe('completed');
  });

  test('WB-F04-07 P4 D3(T): updateErr != null -> throw -> 500', async () => {
    mockShipperDb({
      selectResult: { data: { shipper_id: 'sh1', status: 'shipped' }, error: null },
      updateOrderResult: { data: null, error: { message: 'update failed' } },
    });
    const r = await request(app).put('/shipper/orders/2/complete').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(500);
  });

  test('WB-F04-08 P5 ngoại lệ DB khi truy vấn -> catch -> 500', async () => {
    mockShipperDb({ throwOnSelect: true });
    const r = await request(app).put('/shipper/orders/2/complete').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(500);
  });
});

describe('WB-F04: Ca phát hiện lỗi theo đặc tả YC-514 (H-06, H-08)', () => {
  test('WB-F04-09 Đơn không tồn tại -> đặc tả yêu cầu HTTP 404 chuẩn thay vì 442 (H-08)', async () => {
    mockShipperDb({ selectResult: { data: null, error: { code: 'PGRST116' } } });
    const r = await request(app).put('/shipper/orders/9999/complete').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(404);
  });

  test('WB-F04-10 Đơn đã hủy (status=cancelled) vẫn bị shipper hoàn tất -> mong đợi 400 (YC-514, H-06)', async () => {
    mockShipperDb({
      selectResult: { data: { shipper_id: 'sh1', status: 'cancelled' }, error: null },
      updateOrderResult: { data: { id: 2, shipper_id: 'sh1', status: 'completed' }, error: null },
    });
    const r = await request(app).put('/shipper/orders/2/complete').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(400);
  });

  test('WB-F04-11 Đơn đang pending (chưa giao) bị hoàn tất -> mong đợi 400 (YC-514, H-06)', async () => {
    mockShipperDb({
      selectResult: { data: { shipper_id: 'sh1', status: 'pending' }, error: null },
      updateOrderResult: { data: { id: 3, shipper_id: 'sh1', status: 'completed' }, error: null },
    });
    const r = await request(app).put('/shipper/orders/3/complete').set('Authorization', SHIPPER_AUTH);
    expect(r.status).toBe(400);
  });
});
