import os
import sqlite3

# Proje klasörüne göre tam yol
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE_DIR, 'ecommerce.db')

conn = sqlite3.connect(DB)
cursor = conn.cursor()

# Tabloları oluştur
cursor.execute('''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    url TEXT,
    current_price REAL,
    previous_price REAL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS price_history (
    id INTEGER PRIMARY KEY,
    product_id INTEGER,
    date TEXT,
    old_price REAL,
    new_price REAL
)
''')

conn.commit()
conn.close()
print("Veritabanı ve tablolar oluşturuldu:", DB)
