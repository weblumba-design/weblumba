from flask import Flask, render_template, request, redirect
import sqlite3
from scraper import get_price_trendyol
from datetime import datetime

app = Flask(__name__)
DB = 'ecommerce.db'

@app.route('/')
def index():
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, url, current_price FROM products")
    products = cursor.fetchall()
    conn.close()
    return render_template('index.html', products=products)

@app.route('/add', methods=['GET','POST'])
def add_product():
    if request.method == 'POST':
        name = request.form['name']
        url = request.form['url']
        conn = sqlite3.connect(DB)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO products (name, url, current_price, previous_price) VALUES (?, ?, 0, 0)",
                       (name, url))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('add_product.html')

@app.route('/update/<int:product_id>')
def update_price(product_id):
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute("SELECT url, current_price FROM products WHERE id=?", (product_id,))
    product = cursor.fetchone()
    if product:
        url, old_price = product
        new_price = get_price_trendyol(url)
        if new_price and new_price != old_price:
            cursor.execute("UPDATE products SET previous_price=?, current_price=? WHERE id=?",
                           (old_price, new_price, product_id))
            cursor.execute("INSERT INTO price_history (product_id, date, old_price, new_price) VALUES (?, ?, ?, ?)",
                           (product_id, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), old_price, new_price))
            conn.commit()
    conn.close()
    return redirect('/')

@app.route('/report')
def report():
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute("""
    SELECT p.name, h.old_price, h.new_price, h.date
    FROM price_history h
    JOIN products p ON h.product_id = p.id
    ORDER BY h.date DESC
    """)
    history = cursor.fetchall()
    conn.close()
    return render_template('report.html', history=history)

if __name__ == "__main__":
    app.run(debug=True)
