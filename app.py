from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/weather", methods=["POST"])
def weather():
    city = request.form["city"]

    # Get coordinates
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    geo_response = requests.get(geo_url).json()

    if "results" not in geo_response or len(geo_response["results"]) == 0:
        return render_template("result.html", city=city, temp="N/A", wind="N/A",
                               error="City not found.", weather_icon="")

    lat = geo_response["results"][0]["latitude"]
    lon = geo_response["results"][0]["longitude"]

    # Get current weather
    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    weather_data = requests.get(weather_url).json()

    current = weather_data.get("current_weather", {})
    temp = current.get("temperature", "N/A")
    wind = current.get("windspeed", "N/A")
    code = current.get("weathercode", -1)

    # Map weather code to tiny icons
    weather_icons = {
        0: "☀️", 1: "🌤", 2: "⛅", 3: "☁️", 45: "🌫", 48: "🌫", 51: "🌦",
        53: "🌦", 55: "🌦", 61: "🌧", 63: "🌧", 65: "🌧", 71: "❄️", 73: "❄️",
        75: "❄️", 80: "🌦", 81: "🌧", 82: "🌧", 95: "⛈", 99: "⛈"
    }
    icon = weather_icons.get(code, "❓")

    return render_template("result.html", city=city, temp=temp, wind=wind,
                           error="", weather_icon=icon)

if __name__ == "__main__":
    app.run(debug=True)

