import React, {useState, useEffect} from 'react'

export default function MovementForm({products = [], onSaved}) {
  const [productId, setProductId] = useState('')
  const [movementType, setMovementType] = useState('IN')
  const [qty, setQty] = useState(1)
  const [note, setNote] = useState('')

  useEffect(()=> {
    if(products.length && !productId) setProductId(products[0].id)
  }, [products, productId])

  const handleSubmit = async (e) => {
    e.preventDefault()
    if(!productId) return alert('Pick a product')
    const payload = {product_id: Number(productId), movement_type: movementType, qty: Number(qty), note}
    const res = await fetch('/api/stock_movements', {
      method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify(payload)
    })
    if(res.ok){
      setNote('')
      onSaved && onSaved()
    } else {
      const err = await res.json()
      alert('Error: ' + (err.error || JSON.stringify(err)))
    }
  }

  return (
    <form onSubmit={handleSubmit} className="mf-form">
      <label>
        Product:
        <select value={productId} onChange={e=>setProductId(e.target.value)}>
          <option value=''>-- choose --</option>
          {products.map(p => <option key={p.id} value={p.id}>{p.sku} • {p.name}</option>)}
        </select>
      </label>

      <label>
        Type:
        <select value={movementType} onChange={e=>setMovementType(e.target.value)}>
          <option>IN</option>
          <option>OUT</option>
        </select>
      </label>

      <label>
        Qty:
        <input type="number" min="1" value={qty} onChange={e=>setQty(e.target.value)} />
      </label>

      <label>
        Note:
        <input value={note} onChange={e=>setNote(e.target.value)} />
      </label>

      <button type="submit">Save Movement</button>
    </form>
  )
}
