import sqlite3

conn = sqlite3.connect("salon.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS customers(
    id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT,
    visits INTEGER
)
""")

cur.execute("INSERT INTO customers (name,city,visits) VALUES ('manoj','sambara',5),('raj','sambara',3),('ganesh','grabham',5),('pavan','bobbili',2)")
conn.commit()
cur.execute("SELECT * FROM customers")
for row in cur.fetchall():
    print(row)


cur.execute("SELECT name,visits FROM customers")
for row in cur.fetchall():
    print(row)

conn.close()