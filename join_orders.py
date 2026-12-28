import sqlite3

conn = sqlite3.connect('salon.db')
cur = conn.cursor()

cur.execute("""SELECT customers.name,orders.service,orders.price FROM orders JOIN customers ON orders.customer_id = customers.id """)
for row in cur.fetchall():
    print(row)

# cur.execute("""SELECT customers.name,orders.service,orders.price FROM orders JOIN customers ON orders.customer_id = customers.id WHERE price >= 200 price DESC""")
# for row in cur.fetchall():
#     print(row)

cur.execute("""SELECT customers.name,orders.service,orders.price 
FROM orders
JOIN customers ON orders.customer_id = customers.id
WHERE price >= 200 ORDER BY price DESC """)
for row in cur.fetchall():
    print(row)