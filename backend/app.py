from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
from datetime import datetime

DB = 'inventory.db'
app = Flask(__name__)
CORS(app)

# Helper: convert sqlite row -> dict (not used heavily but kept)
def row_to_dict(cursor, row):
    return {col[0]: row[idx] for idx, col in enumerate(cursor.description)}

@app.route('/api/products', methods=['GET'])
def list_products():
    """Return list of products with computed current_stock."""
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute('''
    SELECT p.id, p.sku, p.name, p.category, p.cost_price, p.selling_price, p.reorder_level,
           IFNULL(SUM(CASE WHEN sm.movement_type='IN' THEN sm.qty WHEN sm.movement_type='OUT' THEN -sm.qty END),0) as current_stock
    FROM products p
    LEFT JOIN stock_movements sm ON sm.product_id = p.id
    GROUP BY p.id
    ORDER BY p.name ASC
    ''')
    rows = cur.fetchall()
    products = []
    for row in rows:
        prod = {
            'id': row[0],
            'sku': row[1],
            'name': row[2],
            'category': row[3],
            'cost_price': row[4],
            'selling_price': row[5],
            'reorder_level': row[6],
            'current_stock': int(row[7])
        }
        products.append(prod)
    conn.close()
    return jsonify(products)

@app.route('/api/products', methods=['POST'])
def add_product():
    data = request.get_json() or {}
    required = ['sku', 'name']
    for r in required:
        if r not in data:
            return jsonify({'error': f'missing {r}'}), 400

    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    try:
        cur.execute('''INSERT INTO products (sku,name,category,cost_price,selling_price,reorder_level)
                       VALUES (?,?,?,?,?,?)''',
                    (data.get('sku'), data.get('name'), data.get('category'),
                     data.get('cost_price', 0), data.get('selling_price', 0), data.get('reorder_level', 0)))
        conn.commit()
        pid = cur.lastrowid
    except sqlite3.IntegrityError as e:
        conn.close()
        return jsonify({'error': 'SKU already exists or integrity error', 'detail': str(e)}), 400
    conn.close()
    return jsonify({'id': pid}), 201

@app.route('/api/stock_movements', methods=['POST'])
def add_stock_movement():
    data = request.get_json() or {}
    required = ['product_id', 'movement_type', 'qty']
    for r in required:
        if r not in data:
            return jsonify({'error': f'missing {r}'}), 400

    mtype = str(data['movement_type']).upper()
    if mtype not in ('IN', 'OUT'):
        return jsonify({'error': 'movement_type must be IN or OUT'}), 400

    try:
        qty = int(data['qty'])
    except:
        return jsonify({'error': 'qty must be an integer'}), 400

    if qty <= 0:
        return jsonify({'error': 'qty must be > 0'}), 400

    ts = datetime.utcnow().isoformat()
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute('SELECT id FROM products WHERE id=?', (data['product_id'],))
    if cur.fetchone() is None:
        conn.close()
        return jsonify({'error': 'product_id not found'}), 404

    cur.execute('''INSERT INTO stock_movements (product_id, movement_type, qty, timestamp, note)
                   VALUES (?, ?, ?, ?, ?)''',
                (data['product_id'], mtype, qty, ts, data.get('note')))
    conn.commit()
    mid = cur.lastrowid
    conn.close()
    return jsonify({'id': mid}), 201

@app.route('/api/summary', methods=['GET'])
def summary():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    # Total items
    cur.execute('SELECT COUNT(*) FROM products')
    total_items = cur.fetchone()[0]

    # Low stock count
    cur.execute('''
    SELECT COUNT(*) FROM (
        SELECT p.id, p.reorder_level,
               IFNULL(SUM(CASE WHEN sm.movement_type='IN' THEN sm.qty
                               WHEN sm.movement_type='OUT' THEN -sm.qty
                          END), 0) AS current_stock
        FROM products p
        LEFT JOIN stock_movements sm ON sm.product_id = p.id
        GROUP BY p.id
    ) AS t
    WHERE current_stock <= reorder_level
    ''')
    low_stock_count = cur.fetchone()[0]

    # Total inventory value
    cur.execute('''
    SELECT IFNULL(SUM(t.cost_price * t.current_stock), 0)
    FROM (
        SELECT p.id, p.cost_price,
               IFNULL(SUM(CASE WHEN sm.movement_type='IN' THEN sm.qty
                               WHEN sm.movement_type='OUT' THEN -sm.qty
                          END), 0) AS current_stock
        FROM products p
        LEFT JOIN stock_movements sm ON sm.product_id = p.id
        GROUP BY p.id
    ) AS t
    ''')
    total_value = cur.fetchone()[0]

    conn.close()
    return jsonify({
        'total_items': total_items,
        'low_stock_count': low_stock_count,
        'total_inventory_value': float(total_value)
    })

if __name__ == '__main__':
    # debug True useful during development; set False for production
    app.run(debug=True)
