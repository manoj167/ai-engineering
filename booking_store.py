import json

def load_bookings():
    try:
        with open("bookings.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_booking(name, time):
    bookings = load_bookings()
    bookings.append({"name" : name, "time" : time})

    with open("bookings.json","w") as f:
        json.dump(bookings, f, indent=4)
    # move your 3 steps in here (load, append, dump)
    # in append, use name and time instead of "Kiran" and "7 PM"

save_booking("Anu", "8 PM")
save_booking("Raj", "9 PM")

def show_all_bookings(file):
    with open(file, "r") as f:
        all_bookings = json.load(f)
    for booking in all_bookings:
        print(f"{booking["name"]} : {booking["time"]}")

show_all_bookings("bookings.json")