import sqlite3

conn = sqlite3.connect("salon.db")

cur = conn.cursor()

cur.execute("SELECT * FROM customers")
for row in cur.fetchall():
    print(row)