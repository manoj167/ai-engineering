import sqlite3
from datetime import date

today = str(date.today())

conn = sqlite3.connect("salon.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS bookings(
id INTEGER PRIMARY KEY,
customer_id INTEGER,
service TEXT,
date TEXT)""")

def add_customer(name,city):
    cur.execute("INSERT INTO customers (name,city,visits) VALUES (?,?,0)",(name,city))
    conn.commit()

def add_booking(customer_id, service, date):
    cur.execute("INSERT INTO bookings (customer_id,service,date) VALUES (?,?,?)",(customer_id,service,date))
    conn.commit()

def today_bookings():
    cur.execute("""SELECT customers.name,bookings.service
                   FROM bookings
                   JOIN customers ON bookings.customer_id = customers.id
                   WHERE date = ?""",(today,))
    return cur.fetchall()

def top_customers():
    cur.execute("""SELECT name,visits FROM customers ORDER BY visits DESC LIMIT 3""")
    return cur.fetchall()
#add_customer("venky","vizayanagram")
#add_booking("3","facial","2026-12-28")
#add_booking("2","haircut","2026-12-29")

cur.execute("SELECT * FROM customers")
for row in cur.fetchall():
    print(row)
cur.execute("SELECT * FROM bookings")
for row in cur.fetchall():
    print(row)

for r in today_bookings():
    print(r)

for r in top_customers():
    print(r)