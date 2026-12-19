import csv
from tabulate import tabulate
try:
    with open("expenses.csv","r",newline="") as f:
        reader = csv.reader(f)
        rows = []
        for row in reader:
            rows.append(row)
        print(tabulate(rows, headers=["Date", "Item", "Amount"]))
except FileNotFoundError:
    print("No expenses yet.")

