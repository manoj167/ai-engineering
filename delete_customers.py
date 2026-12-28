import sqlite3

conn = sqlite3.connect('salon.db')
cur = conn.cursor()

def delete_customer(id):
    cur.execute("DELETE FROM customers WHERE id = ?", (id,))
    conn.commit()

cur.execute("SELECT * FROM customers")
for row in cur.fetchall():
    print(row)

id = int(input("Enter the id to delete: "))
confirmation  = input("Ary you sure? yes/no: ")

if confirmation == "yes":
    delete_customer(id)
else:
    print("Cancelled")

cur.execute("SELECT * FROM customers")
for row in cur.fetchall():
    print(row)

