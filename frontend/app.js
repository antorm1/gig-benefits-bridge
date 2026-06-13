const api = import.meta.env?.VITE_API_URL || "http://localhost:8000";
let token = localStorage.getItem("gbb_token") || "";

function authHeaders() {
  const h = {"Content-Type": "application/json"};
  if (token) h["Authorization"] = `Bearer ${token}`;
  return h;
}

async function request(path, options = {}) {
  const res = await fetch(`${api}${path}`, {
    headers: authHeaders(),
    ...options,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || res.statusText);
  }
  return res.json();
}

async function updateEarnings() {
  const list = document.getElementById("earningsList");
  try {
    const data = await request("/earnings");
    list.textContent = JSON.stringify(data, null, 2);
  } catch (e) {
    list.textContent = `Error: ${e.message}`;
  }
}

window.addEventListener("DOMContentLoaded", () => {
  document.getElementById("register").addEventListener("click", async () => {
    try {
      const res = await fetch(`${api}/auth/register`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
          email: document.getElementById("email").value,
          password: document.getElementById("password").value,
          full_name: "User",
        }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || res.statusText);
      token = data.access_token;
      localStorage.setItem("gbb_token", token);
      updateEarnings();
    } catch (e) {
      alert(e.message);
    }
  });

  document.getElementById("login").addEventListener("click", async () => {
    try {
      const body = new URLSearchParams();
      body.set("username", document.getElementById("email").value);
      body.set("password", document.getElementById("password").value);
      const res = await fetch(`${api}/auth/token`, {
        method: "POST",
        headers: {"Content-Type": "application/x-www-form-urlencoded"},
        body,
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || res.statusText);
      token = data.access_token;
      localStorage.setItem("gbb_token", token);
      updateEarnings();
    } catch (e) {
      alert(e.message);
    }
  });

  document.getElementById("addEarning").addEventListener("click", async () => {
    try {
      await request("/earnings", {
        method: "POST",
        body: JSON.stringify({
          source: document.getElementById("source").value,
          amount: parseFloat(document.getElementById("amount").value || "0"),
          occurred_at: new Date(document.getElementById("date").value || Date.now()).toISOString(),
        }),
      });
      updateEarnings();
    } catch (e) {
      alert(e.message);
    }
  });

  if (token) updateEarnings();
});
