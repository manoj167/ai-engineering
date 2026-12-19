contacts = {}

def add_contact(name,phone):
    if name not in contacts:
        contacts[name] = phone
        return f"{name} added successfully"
    else:
        return f"this name {name} already exist in contact list"

def find_contact(name):
    if name in contacts:
        return contacts[name]
    else:
        return f"{name} not found"
        
         

def update_contact(name,newnumber):
    if name in contacts:
        contacts[name] = newnumber
        return f"successfully updated new number for {name}"
    else:
        return f"{name} not found"

def delete_contact(name):
    if name in contacts:
        del contacts[name]
        return f"successfully deleted {name}"
    else:
        return f"{name} not found"


def show_all():
    i=1
    if len(contacts):
      for name,phoneno in contacts.items():
        print(f"{i}. {name} - {phoneno}")
        i = i+1
    else:
        print("no contact yet")

def send_offers():
    for name in contacts.keys():
        print(f"hi {name} 20% off on facials this Sunday at Lakshmi Salon! 💇")

show_all()
add_contact("manoj","8897028225")
add_contact("ranga","9704126310")
add_contact("police","9000755152")
print(add_contact("manoj","8179166310"))

print(update_contact("manoj","8179166310"))
print(delete_contact("ranga"))
print(find_contact("police"))
print(update_contact("xyz","0000000000"))
print(delete_contact("xyz"))
print(find_contact("xyz"))

show_all()
send_offers()
    




