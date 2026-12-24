import requests

# Restaurant bot: showing the menu is ____, placing an order is ____, because ____

url = "https://jsonplaceholder.typicode.com/posts"

def send_booking(name, service, time):
    booking = {"name" : name, 
               "service" : service,
               "time" : time,}          # 3 keys: name, service, time
    try:
        response = requests.post(url, json=booking, timeout=10)
        if response.status_code != 201:    # which code means "created"?
            print("Booking failed:", response.status_code)
            return None
        data = response.json()
        return data         # the reply as a dictionary
    except requests.exceptions.RequestException:              # same as in weather.py
        print("Could not reach the booking service")
        return None

result = send_booking("Ravi", "Haircut", "5 PM")
if result != None:
    print(f"Booking saved for {result["name"]} at {result["time"]}, id {result["id"]}")
else:
    print("Please try again.")