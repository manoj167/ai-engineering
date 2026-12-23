import requests

url = "https://api.open-meteo.com/v1/forecast"

cities = {
    "srikakulam": {"lat": 18.30, "lon": 83.90},
    "visakhapatnam": {"lat": 17.69, "lon": 83.22},
    "hyderabad": {"lat": 17.38, "lon": 78.48},
    "fake": {"lat": 500, "lon": 78.48},
}

def get_temperature(city):
    params = {}
    if city in cities:
        params["latitude"] = cities[city]["lat"]
        params["longitude"] = cities[city]["lon"]
        params["current"] = "temperature_2m"
    else:
        return None
    try:
        response = requests.get(url,params=params,timeout=10)
        print(response.url)
        if response.status_code != 200:
            print(response.status_code)
            return None
        data = response.json()
        return data["current"]["temperature_2m"]
    except requests.exceptions.RequestException:
        print("Could not reach the weather service")
        return None

for city in cities.keys():
    temperature = get_temperature(city)
    if temperature == None:
        print(f"{city} : weather not available")
    else:
        print(f"{city} : {temperature}")

print(get_temperature("delhi"))
