import React, {useEffect, useState} from 'react'
import ProductTable from './components/ProductTable'
import MovementForm from './components/MovementForm'

function App(){
  const [products, setProducts] = useState([])
  const [summary, setSummary] = useState(null)

  const load = async () => {
    const p = await fetch('/api/products').then(r=>r.json())
    setProducts(p)
    const s = await fetch('/api/summary').then(r=>r.json())
    setSummary(s)
  }

  useEffect(() => { load() }, [])

  return (
    <div className="container">
      <h1>Mini Inventory Manager</h1>

      <section style={{display:'flex', gap:20}}>
        <div style={{flex:1}}>
          <h2>Products</h2>
          <ProductTable products={products} />
        </div>

        <div style={{width:320}}>
          <h2>Add Movement</h2>
          <MovementForm products={products} onSaved={load} />

          <h3 style={{marginTop:20}}>Summary</h3>
          {summary ? (
            <div>
              <div>Total items: {summary.total_items}</div>
              <div>Low stock count: {summary.low_stock_count}</div>
              <div>Total inventory value: {Number(summary.total_inventory_value).toFixed(2)}</div>
            </div>
          ) : 'Loading...'}
        </div>
      </section>
    </div>
  )
}

export default App
