"""
Export SQLite database to static JSON files for GitHub Pages hosting.
"""
import os, sqlite3, json, sys, io

from price_rules import is_low, summarise_rows

# Fix console encoding safely without closing underlying stream
try:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

DB_FILE = 'pickaboo_prices.db'

def dict_factory(cursor, row):
    d = {}
    for idx, col in enumerate(cursor.description):
        d[col[0]] = row[idx]
    return d

def export():
    if not os.path.exists(DB_FILE):
        print(f"Warning: Database file {DB_FILE} not found. Skipping static export.")
        return

    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = dict_factory
    cursor = conn.cursor()

    os.makedirs("data", exist_ok=True)
    os.makedirs("data/products", exist_ok=True)

    # 1. Stats
    total_products = cursor.execute("SELECT COUNT(*) AS c FROM products").fetchone()['c']
    total_cats     = cursor.execute("SELECT COUNT(*) AS c FROM categories").fetchone()['c']
    last_scraped   = cursor.execute("SELECT MAX(scraped_at) AS t FROM price_history").fetchone()['t']
    stats = {
        "total_products": total_products,
        "total_cats": total_cats,
        "last_scraped": last_scraped
    }
    with open("data/stats.json", "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2)

    # 2. Categories
    categories = cursor.execute("""
        SELECT c.id, c.name, c.slug, c.parent_id,
               COALESCE(p.cnt, 0) as prod_count
        FROM categories c
        LEFT JOIN (
            SELECT category_id, COUNT(*) as cnt
            FROM products
            GROUP BY category_id
        ) p ON c.id = p.category_id
        ORDER BY c.name
    """).fetchall()
    with open("data/categories.json", "w", encoding="utf-8") as f:
        json.dump(categories, f, indent=2)

    # 3. Products
    products = cursor.execute("""
        SELECT p.*, h.price, h.special_price, h.discount, h.stock_available
        FROM products p
        JOIN (
            SELECT product_id, price, special_price, discount, stock_available
            FROM price_history
            WHERE id IN (SELECT MAX(id) FROM price_history GROUP BY product_id)
        ) h ON p.id = h.product_id
        ORDER BY p.rowid DESC
    """).fetchall()

    raw = conn.cursor()
    raw.row_factory = None
    summary = summarise_rows(raw.execute("""
        SELECT product_id, scraped_at, COALESCE(NULLIF(special_price,0), price)
        FROM price_history ORDER BY product_id, scraped_at"""))
    for p in products:
        p.update(summary.get(p["id"], {}))
        price = p["special_price"] or p["price"]
        p["is_atl"] = int(p["stock_available"] == 1 and is_low(price, p.get("min_price"), p.get("max_price")))

    with open("data/products.json", "w", encoding="utf-8") as f:
        json.dump(products, f, separators=(",", ":"))

    # 4. Product Details / History
    for p in products:
        pid = p['id']
        history = cursor.execute("""
            SELECT price, special_price, discount, stock_available, scraped_at
            FROM price_history WHERE product_id=? ORDER BY scraped_at
        """, (pid,)).fetchall()
        
        detail = {
            "product": p,
            "history": history
        }
        with open(f"data/products/{pid}.json", "w", encoding="utf-8") as f:
            json.dump(detail, f, indent=2)

    conn.close()
    print("Static export completed successfully for GitHub Pages!")

if __name__ == "__main__":
    export()
