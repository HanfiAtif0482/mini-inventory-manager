import React from 'react'

export default function ProductTable({products}) {
  return (
    <table className="pi-table">
      <thead>
        <tr>
          <th>SKU</th>
          <th>Name</th>
          <th>Category</th>
          <th>Current Stock</th>
          <th>Reorder Level</th>
        </tr>
      </thead>
      <tbody>
        {products.map(p => {
          const low = p.current_stock <= (p.reorder_level || 0)
          return (
            <tr key={p.id} className={low ? 'low-stock' : ''}>
              <td>{p.sku}</td>
              <td>{p.name}</td>
              <td>{p.category}</td>
              <td style={{textAlign:'center'}}>{p.current_stock}</td>
              <td style={{textAlign:'center'}}>{p.reorder_level}</td>
            </tr>
          )
        })}
      </tbody>
    </table>
  )
}
