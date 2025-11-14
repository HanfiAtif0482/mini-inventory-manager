const API_BASE = process.env.REACT_APP_API_BASE || 'http://localhost:5000/api'

export async function fetchProducts() {
  const res = await fetch(`${API_BASE}/products`)
  return res.json()
}

export async function fetchSummary() {
  const res = await fetch(`${API_BASE}/summary`)
  return res.json()
}

export async function addProduct(payload) {
  const res = await fetch(`${API_BASE}/products`, {
    method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify(payload)
  })
  return res.json()
}

export async function addMovement(payload) {
  const res = await fetch(`${API_BASE}/stock_movements`, {
    method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify(payload)
  })
  return res.json()
}