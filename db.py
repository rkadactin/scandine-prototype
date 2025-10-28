import sqlite3, os

def init_db():
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect("data/menu.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS restaurants
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS tables
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, restaurant_id INTEGER, table_number INTEGER, qr_path TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS menu_items
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, restaurant_id INTEGER, name TEXT, price REAL)''')
    c.execute('''CREATE TABLE IF NOT EXISTS orders
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, restaurant_id INTEGER, table_number INTEGER, items TEXT, status TEXT)''')
    conn.commit()
    conn.close()

def get_connection():
    return sqlite3.connect("data/menu.db")
