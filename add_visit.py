import sqlite3

conn = sqlite3.connect("salon.db")
cur = conn.cursor()

def add_visit(name):
    cur.execute("UPDATE customers SET visits = visits + 1 WHERE name = ?",(name,))
    conn.commit()


name = input("Name : ")
add_visit(name)
cur.execute("SELECT * FROM customers")
for row in cur.fetchall():
    print(row)