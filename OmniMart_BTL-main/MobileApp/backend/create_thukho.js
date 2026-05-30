const supabase = require("./src/config/supabase");
const bcrypt = require("bcryptjs");

async function createThukho() {
  const email = "thukho@gmail.com";
  const password = "123456";
  const name = "Thủ Kho Demo";

  // Check if exists
  const { data: existedUser } = await supabase
    .from("users")
    .select("id")
    .eq("email", email)
    .single();

  if (existedUser) {
    console.log(`User ${email} already exists. Updating role to thukho and password...`);
    const hash = await bcrypt.hash(password, 10);
    const { data: updatedUser, error: updateError } = await supabase
      .from("users")
      .update({
        role: "thukho",
        password: hash,
        name: name,
        is_active: true
      })
      .eq("id", existedUser.id)
      .select("id, email, name, role")
      .single();
    
    if (updateError) {
      console.error("Error updating user:", updateError);
    } else {
      console.log("Thủ kho User Updated Successfully:");
      console.table([updatedUser]);
    }
    return;
  }

  const hash = await bcrypt.hash(password, 10);

  const { data: user, error } = await supabase
    .from("users")
    .insert({
      email: email,
      password: hash,
      name: name,
      role: "thukho",
      is_active: true,
    })
    .select("id, email, name, role")
    .single();

  if (error) {
    console.error("Error creating user:", error);
  } else {
    console.log("Thủ kho User Created Successfully:");
    console.table([user]);
    console.log(`Password: ${password}`);
  }
}

createThukho();
