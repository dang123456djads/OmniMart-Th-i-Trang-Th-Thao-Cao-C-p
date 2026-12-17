const express = require("express");
const router = express.Router();
const supabase = require("../config/supabase");
const authMiddleware = require("../middlewares/auth");
const { mapProductImage } = require("../helpers/imageMapper");

// GET /cart
router.get("/", authMiddleware(), async (req, res) => {
  const { data, error } = await supabase
    .from("cart")
    .select(`
      id,
      quantity,
      product_variants (
        id,
        price,
        size,
        color,
        products (
          id,
          name,
          image
        )
      )
    `)
    .eq("user_id", req.user.id);

  if (error) return res.status(400).json({ message: error.message });

  const result = data.map((item) => ({
    ...item,
    product_variants: {
      ...item.product_variants,
      products: mapProductImage(item.product_variants.products),
    },
  }));

  res.json(result);
});

// POST /cart
router.post("/", authMiddleware(), async (req, res) => {
  try {
    const { variant_id, quantity } = req.body;

    if (variant_id === undefined || variant_id === null || quantity === undefined || quantity === null) {
      return res.status(400).json({ message: "Missing fields" });
    }

    if (typeof quantity !== "number" || !Number.isInteger(quantity) || quantity <= 0) {
      return res.status(400).json({ message: "Invalid quantity: must be a positive integer" });
    }

    const q = Number(quantity);

    // Nếu đã có thì update số lượng
    const { data: existed } = await supabase
      .from("cart")
      .select("id, quantity")
      .eq("user_id", req.user.id)
      .eq("variant_id", variant_id)
      .single();

    if (existed) {
      const { error: updateErr } = await supabase
        .from("cart")
        .update({ quantity: Number(existed.quantity) + q })
        .eq("id", existed.id);

      if (updateErr) return res.status(400).json({ message: updateErr.message });
      return res.json({ message: "Cart updated" });
    }

    const { error: insertErr } = await supabase.from("cart").insert({
      user_id: req.user.id,
      variant_id,
      quantity: q,
    });

    if (insertErr) return res.status(400).json({ message: insertErr.message });
    return res.json({ message: "Added to cart" });
  } catch (err) {
    return res.status(500).json({ message: err.message || "Internal server error" });
  }
});

// PUT /cart/:id
router.put("/:id", authMiddleware(), async (req, res) => {
  const { quantity } = req.body;

  if (!quantity || quantity <= 0) {
    return res.status(400).json({ message: "Invalid quantity" });
  }

  await supabase
    .from("cart")
    .update({ quantity })
    .eq("id", req.params.id)
    .eq("user_id", req.user.id);

  res.json({ message: "Cart updated" });
});

// DELETE /cart/:id
router.delete("/:id", authMiddleware(), async (req, res) => {
  await supabase
    .from("cart")
    .delete()
    .eq("id", req.params.id)
    .eq("user_id", req.user.id);

  res.json({ message: "Removed from cart" });
});

module.exports = router;
