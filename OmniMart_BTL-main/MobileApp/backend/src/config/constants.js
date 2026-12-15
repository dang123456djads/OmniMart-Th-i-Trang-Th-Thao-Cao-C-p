const BUCKET = "products";

// URL public của bucket ảnh sản phẩm, lấy theo project Supabase trong .env
const SUPABASE_IMAGE_BASE = `${(process.env.SUPABASE_URL || "").replace(/\/+$/, "")}/storage/v1/object/public/${BUCKET}/`;

const JWT_SECRET = process.env.JWT_SECRET;

const PLATFORM_SHOP_ID = 1; // Shop "Platform" dùng để tích lũy phí sàn

const PLATFORM_FEE_PERCENT = 0.05; // 5% phí sàn

module.exports = {
  SUPABASE_IMAGE_BASE,
  BUCKET,
  JWT_SECRET,
  PLATFORM_SHOP_ID,
  PLATFORM_FEE_PERCENT,
};
