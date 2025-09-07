import requests

# Open-Meteo works with latitude/longitude instead of city name
CITIES = {
    "Mumbai": {"lat": 19.0760, "lon": 72.8777},
    "London": {"lat": 51.5072, "lon": -0.1276},
    "New York": {"lat": 40.7128, "lon": -74.0060},
}

def get_weather(city, lat, lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        weather = data["current_weather"]
        return {
            "city": city,
            "temp": weather["temperature"],
            "windspeed": weather["windspeed"],
            "desc": f"Code {weather['weathercode']}"  # can be mapped to text later
        }
    else:
        return {"city": city, "error": "Data not found"}

if __name__ == "__main__":
    for city, coords in CITIES.items():
        print(get_weather(city, coords["lat"], coords["lon"]))