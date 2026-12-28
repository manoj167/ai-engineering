import sqlite3

conn = sqlite3.connect("salon.db")
cur = conn.cursor()

cur.execute("SELECT * FROM customers WHERE city = 'sambara'")
for row in cur.fetchall():
    print(row)

cur.execute("SELECT * FROM customers WHERE visits>3")
for row in cur.fetchall():
    print(row)

cur.execute("SELECT name,visits FROM customers ORDER BY visits DESC")
for row in cur.fetchall():
    print(row)

cur.execute("SELECT * FROM customers WHERE city = 'sambara' ORDER BY visits")
for row in cur.fetchall():
    print(row)