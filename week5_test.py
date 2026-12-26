import requests
import json
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("SHOP_API_KEY")


def get_customer(id):
    url = f"https://jsonplaceholder.typicode.com/users/{id}"
    try:
        response = requests.get(url,timeout=10)
        if response.status_code != 200:
            return None
        data = response.json()
        return {"name":data["name"],"city":data["address"]["city"]}
    except requests.RequestException:
        return None

def load_customers():
    try:
        with open("customers.json","r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_customer(customer):
    bookings = load_customers()
    bookings.append(customer)
    try:
        with open("customers.json","w") as f:
            json.dump(bookings,f,indent=4)
    except FileNotFoundError:
        return None


if api_key is None:
    print("key not found. check your .env file. ")
else:
    for id in [1, 2, 999]:
        customer = get_customer(id)
        if customer is None:
            print(f"Customer {id} not found")
        else:
            save_customer(customer)
            print(f"Saved: {customer["name"]} - {customer["city"]}")
        total_customers = load_customers()
        print(f"Total customers: {len(total_customers)}")

