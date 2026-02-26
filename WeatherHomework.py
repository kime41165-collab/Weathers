import httpx
import os
from dotenv import load_dotenv
from geopy.geocoders import Nominatim

load_dotenv()
url = os.getenv("API_URL")

# get lat / long
g = Nominatim(user_agent="my_app")
location = g.geocode("Battambang")

lat = location.latitude
lon = location.longitude   # ✅ FIX BUG

api_url = (
    f"{url}"
    f"?latitude={lat}&longitude={lon}"
    f"&current_weather=true"
    f"&hourly=relativehumidity_2m,surface_pressure,visibility,uv_index"
)

res = httpx.get(api_url)

if res.status_code == 200:
    data = res.json()

    current = data["current_weather"]
    hourly = data["hourly"]

    temp = current["temperature"]
    wind = current["windspeed"]
    condition = current["weathercode"]

    humidity = hourly["relativehumidity_2m"][0]
    pressure = hourly["surface_pressure"][0]
    uv = hourly["uv_index"][0]
    visibility = hourly["visibility"][0] / 1000  # meters → km

    print("===== Weather Report =====")
    print(f" Temperature : {temp} °C")
    print(f" Wind Speed  : {wind} km/h")
    print(f" Condition   : {condition}")
    print(f" Humidity    : {humidity} %")
    print(f" Pressure    : {pressure} hPa")
    print(f" UV Index    : {uv}")
    print(f" Visibility  : {visibility} km")

else:
    print("Error fetching weather data")