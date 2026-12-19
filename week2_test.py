students = [
    {"name" : "manoj", "fee" : 15000, "paid" : True},
    {"name" : "venky", "fee" : 25000, "paid" : False},
    {"name" : "rk", "fee" : 15000, "paid" : True},
    {"name" : "deepak", "fee" : 25000, "paid" : False}
]

def unpaid_students(students):
    due_students = []
    for c in students:
        if c["paid"] == False:
            due_students.append(c["name"])
    return due_students

def total_pending(students):
    total_fees = 0
    for c in students:
        if c["paid"] == False:
            total_fees += c["fee"]
    return total_fees

due_students = unpaid_students(students)
print(f"Unpaid: {due_students}")
print(f"Pending fees: ₹{total_pending(students)}")
for i in due_students:
    print(f"Reminder sent to {i}")




