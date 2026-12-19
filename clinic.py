appointments = ["manoj","ram","chandu"]
max_slots = 5

def make_reminder(name):
    return f"Hi {name}, your appointment at Dr. Rao's clinic is tomorrow at 10 AM."

def slots_left():
    return int(max_slots - len(appointments))

def book(name):
    if name not in appointments:
        if slots_left()>=1:
            appointments.append(name)
            return f"{name} appointment booked for you"
        else:
            return "sorry fully booked"
    else:
        return "your name alredy in the list"

def cancel(name):
    if name in appointments:
        appointments.remove(name)
        return f"{name} your appointment is cancelled"
    else:
        return f"no booking found for {name}"


print(f"before slots left : {slots_left()}")
tt = cancel("manoj")
print(f"after slots left : {slots_left()}")
print(cancel("dheeru"))
print(tt)



# booking = book("santhu")
# booking1 = book("dhanu")
# booking2 = book("manoj")
# booking4 = book("ganesh")
# print(booking)
# print(appointments)
# print(booking2)
# print(booking4)
# print(slots_left())

# print("\n\n")

# for name in appointments:
#     print(make_reminder(name))
         
    

    
