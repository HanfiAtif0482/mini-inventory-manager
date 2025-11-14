# Mini Inventory Manager — Encasa Homes (Local)
Mini Inventory Manager

This is a small full-stack project.
It uses Flask + SQLite for the backend and React for the frontend.
Everything runs locally.

## Project Structure
mini-inventory/
│
├── backend/
│   ├── app.py
│   ├── db_init.py
│   ├── requirements.txt
│   └── inventory.db (created after running db_init.py)
│
└── frontend/
    ├── package.json
    ├── public/
    └── src/
        ├── App.js
        ├── api.js
        ├── components/
        └── App.css

## Quick start — backend

1. Open the mini-inventory folder in favourite code editor (I used VS code)
2. Open terminal, change directory to backend 'cd backend', go to `backend/' i.e. cd backend
3. Run the app.py file (python app.py) - This starts the backend flask

## Quick start — frontend

1. Open another terminal or command prompt
2. Change directory to backend 'cd frontend', run 'npm start' to start the react frontend
3. It will redirect to our website

## API Endpoints
GET /api/products - Returns the list of products along with computed current stock.

POST /api/products - Adds a new product.

POST /api/stock_movements - Adds a stock movement (IN or OUT).

GET /api/summary -
Returns:
total number of products,
number of low-stock products,
total inventory value

## Features Implemented

1. Product table with SKU, name, category, stock, and reorder level.
2. Low stock rows are highlighted.
3. Form to add IN/OUT stock movements.
4. Summary section showing overall inventory stats.
5. SQLite database created automatically with sample data.