import csv
import datetime
import clinic_tools
from tabulate import tabulate

def add_appointment():
    patient_name = input("Enter your name: ")
    visit_type = ""
    while True:
        lc_visit_type = input("Enter your visit type new or followup: ")
        if lc_visit_type == "new" or lc_visit_type == "followup":
            visit_type = lc_visit_type
            break
        else:
            print("Type must be new or followup.")

    try:
        with open("appointments.csv","a",newline="") as f:
           writer = csv.writer(f)
           writer.writerow([datetime.date.today(),patient_name,visit_type,clinic_tools.fee(visit_type)])
           print(f"Booked: {patient_name} - Rs {clinic_tools.fee(visit_type)}")
    except FileNotFoundError:
       print("No appointments yet.")

def show_appointment():
    try:
        with open("appointments.csv","r",newline="") as f:
            reader = csv.reader(f)
            rows = []
            for row in reader:
                rows.append(row)
            print(tabulate(rows,headers=["Date","patient","Type","Fee"]))
    except FileNotFoundError:
        print("No appointments yet.")

def total_collected():
    try:
        with open("appointments.csv","r",newline="") as f:
            reader = csv.reader(f)
            rows = []
            for row in reader:
                rows.append(row)
        total = 0
        for r in rows:
            total += float(r[3])
        print(f"Total collected: Rs {total}")
    except:
        print("No fee yet.")

while True:
    print("1.Add")
    print("2.Show")
    print("3.Total")
    print("4.Exit")
    try:
        option = int(input("choose your option: "))
        if option == 1:
            add_appointment()
        elif option == 2:
            show_appointment()
        elif option == 3:
            total_collected()
        elif option == 4:
            print("Bye!")
            break
        else:
            print("Please enter the provided options")
            continue
    except:
        print("Please enter a number.")
        


