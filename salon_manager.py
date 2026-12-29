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

while True:
    print("""
            1. Add customer
            2. Add booking
            3. Today's bookings
            4. Top customers
            5. Exit
        """)
    try:
        option = int(input("enter your choice : "))
    except ValueError:
        print("enter valide choice in given options")
        continue
    if option == 1:
        name = input("enter name of the customer: ")
        city = input("enter city of the customer: ")
        add_customer(name,city)
    elif option == 2:
        cur.execute("SELECT id,name FROM customers")
        for row in cur.fetchall():
            print(row)
        try:
            customer_id = int(input("enter the customer id: "))
        except ValueError:
            print("enter the valid customer id")
            continue
        service = input("enter the service: ")
        add_booking(customer_id,service,today)
    elif option == 3:
        if today_bookings():
            for row in today_bookings():
                print(row)
        else:
            print("No bookings today")
    elif option == 4:
        if top_customers():
            for row in top_customers():
                print(row)
        else:
            print("NO customers found")
    elif option == 5:
        print("bye")
        break
    else:
        print("invalid choice")