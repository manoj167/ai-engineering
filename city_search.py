import sqlite3

conn = sqlite3.connect("salon.db")
cur = conn.cursor()
def customers_in(city):
    cur.execute("SELECT name,visits FROM customers WHERE city = ? ORDER BY visits DESC", (city,))
    return cur.fetchall()

city = input("City : ")
customers = customers_in(city)
if customers:
    for c in customers:
        print(c)
else:
    print("No customers found")

