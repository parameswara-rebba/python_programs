# Lesson: SQLite database
# Run it from the repo root:  python 3_advanced/10_automation/lessons/10_sqlite_database.py

"""sqlite3 gives you a real SQL database in a single file (or in memory), built into Python."""

import sqlite3

conn = sqlite3.connect(":memory:")          # use a file name like "shop.db" to keep the data
conn.row_factory = sqlite3.Row              # rows can be read like dicts
cur = conn.cursor()

cur.execute("""
    CREATE TABLE products (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        price REAL,
        stock INTEGER DEFAULT 0
    )
""")
items = [("Pen", 1.5, 100), ("Notebook", 3.0, 40), ("Bag", 25.0, 5)]
cur.executemany("INSERT INTO products (name, price, stock) VALUES (?, ?, ?)", items)
conn.commit()                               # save the changes

# Always use ? placeholders for values, never f-strings: that prevents SQL injection.
for row in cur.execute("SELECT name, price FROM products WHERE price < ? ORDER BY price", (10,)):
    print(f"  {row['name']}: {row['price']}")

cur.execute("UPDATE products SET stock = stock - 1 WHERE name = ?", ("Bag",))
print("Bag stock:", cur.execute("SELECT stock FROM products WHERE name = 'Bag'").fetchone()[0])
print("Total value:", cur.execute("SELECT SUM(price * stock) FROM products").fetchone()[0])
cur.execute("DELETE FROM products WHERE stock < 10")
print("Rows left:", cur.execute("SELECT COUNT(*) FROM products").fetchone()[0])
conn.close()
