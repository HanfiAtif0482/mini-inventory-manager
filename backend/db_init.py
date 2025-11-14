"""
Create the SQLite database file and the two tables, plus optional sample data.
Run: python db_init.py
"""
import sqlite3
from datetime import datetime

DB = 'inventory.db'

schema_sql = '''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sku TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    category TEXT,
    cost_price REAL DEFAULT 0,
    selling_price REAL DEFAULT 0,
    reorder_level INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS stock_movements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    movement_type TEXT CHECK (movement_type IN ('IN','OUT')) NOT NULL,
    qty INTEGER NOT NULL,
    timestamp TEXT NOT NULL,
    note TEXT,
    FOREIGN KEY(product_id) REFERENCES products(id) ON DELETE CASCADE
);
'''

sample_products = [
    ('SKU-1001','Pen','Stationery',0.5,1.0,10),
    ('SKU-1002','Notebook','Stationery',1.0,2.5,5),
    ('SKU-2001','Coffee Beans 1kg','Food',5.0,8.0,3),
]

sample_movements = [
    # (product_sku, type, qty, note)
    ('SKU-1001','IN',50,'Initial stock'),
    ('SKU-1002','IN',20,'Initial stock'),
    ('SKU-2001','IN',5,'Initial stock'),
    ('SKU-1001','OUT',5,'Sold to customer'),
]


def init_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.executescript(schema_sql)
    conn.commit()

    # insert sample products if table empty
    cur.execute('SELECT COUNT(*) FROM products')
    count = cur.fetchone()[0]
    if count == 0:
        for sku, name, category, cost_price, selling_price, reorder_level in sample_products:
            cur.execute('''INSERT INTO products (sku,name,category,cost_price,selling_price,reorder_level)
                           VALUES (?, ?, ?, ?, ?, ?)''',
                        (sku, name, category, cost_price, selling_price, reorder_level))

        conn.commit()
        # map sku to id
        sku_to_id = {}
        for sku, *_ in sample_products:
            cur.execute('SELECT id FROM products WHERE sku=?', (sku,))
            sku_to_id[sku] = cur.fetchone()[0]

        for sku, mtype, qty, note in sample_movements:
            pid = sku_to_id[sku]
            ts = datetime.utcnow().isoformat()
            cur.execute('''INSERT INTO stock_movements (product_id, movement_type, qty, timestamp, note)
                           VALUES (?, ?, ?, ?, ?)''',
                        (pid, mtype, qty, ts, note))
        conn.commit()
    conn.close()


if __name__ == '__main__':
    init_db()
    print('DB initialized (inventory.db)')
