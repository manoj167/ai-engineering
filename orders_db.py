import sqlite3

conn = sqlite3.connect("salon.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS orders(
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    service TEXT,
    price INTEGER)""")

cur.execute("""INSERT INTO orders (customer_id,service,price) VALUES
    (2,'haircut',200),
    (1,'facial',500),
    (1,'haircut',200),
    (2,'shave',100)
""")
conn.commit()

cur.execute("SELECT * FROM orders")
for row in cur.fetchall():
    print(row)
