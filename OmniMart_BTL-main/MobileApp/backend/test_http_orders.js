const jwt = require("jsonwebtoken");
require("dotenv").config();

const JWT_SECRET = "mysecret123";
const user = {
  id: "6f672cdd-8ec2-485c-8370-d6aacaf49707",
  email: "dang@gmail.com",
  role: "admin"
};

const token = jwt.sign(user, JWT_SECRET, { expiresIn: "1h" });
console.log("Generated Token:", token);

async function test() {
  try {
    const res = await fetch("http://localhost:3000/admin/orders", {
      headers: {
        Authorization: `Bearer ${token}`
      }
    });

    console.log("=== HTTP TEST RESULT ===");
    console.log("Status:", res.status);
    const data = await res.json();
    console.log("Response data type:", typeof data);
    console.log("Response data (length):", data?.length);
    if (data && data.length > 0) {
      console.log("Sample order:", JSON.stringify(data[0], null, 2));
    } else {
      console.log("Response is empty array or other:", data);
    }
  } catch (err) {
    console.error("=== HTTP TEST FAILED ===");
    console.error("Error message:", err.message);
  }
}

test();
