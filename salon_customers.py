customers = [                                   
  {"name": "Priya", "service": "facial",  "bill": 400},   
  {"name": "Ravi",  "service": "haircut", "bill": 150},    
  {"name": "Anu",   "service": "facial",  "bill": 400}, 
  {"name": "balu",  "service": "shaving",  "bill": 300},  
  {"name": "deepak",  "service": "shaving",  "bill": 300}
]

def total_sales():
    total = 0
    for c in customers:
        total += c["bill"]
    return total

def count_service(service):
    count = 0 
    for c in customers:
        if c["service"] == service : 
            count += 1
    return count

def find_customer(name):
    for c in customers:
        if c["name"] == name:
            return c
    return "not found"

print(total_sales())
print(count_service("facial"))
print(find_customer("Ravi"))
print(find_customer("manoj"))
print(count_service("message"))