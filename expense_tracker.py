import csv 
import datetime

def add_expense():
    item = input("enter the item name: ")
    while True:
        try:
            amount = float(input("enter the cost of the item: "))
            break
        except ValueError:
           print("Please enter a number.")
    with open("expenses.csv","a",newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.date.today(), item, amount])
        print(f"Saved: {item} - {amount}")

def show_expenses():
    try:
        with open("expenses.csv","r",newline="") as f:
            reader = csv.reader(f)
            for num,row in enumerate(reader, start=1):
                print(f"{num}. {row[0]} | {row[1]} | Rs {row[2]}")
    except FileNotFoundError:
        print("No expenses yet.")

def total_expenses():
    try:
        with open("expenses.csv","r",newline="") as f:
            reader = csv.reader(f)
            total = 0
            for row in reader:
                total += float(row[2])
            print(f"Total spent: Rs {total}")
    except FileNotFoundError:
        print("No expenses yet.")

            


while True:
    print("1.Add expense ")
    print("2.Show expenses")
    print("3.Total spent")
    print("4.exit")
    try:
        option = int(input("enter your option: "))
    except ValueError:
        print("Please enter a number.")
        continue
    if option == 1:
        add_expense()
    elif option == 2:
        show_expenses()
    elif option == 3:
        total_expenses()
    elif option == 4:
        print("Bye!")
        break
    else:
        print("please enter options only from given ones")
     

    