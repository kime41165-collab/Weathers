import httpx
import os
from dotenv import load_dotenv

#import geopy
from geopy.geocoders import Nominatim

load_dotenv()
url = os.getenv("API_URL")

#pet lat long
g = Nominatim(user_agent="my_app")
location = g.geocode("Battambang")
lat = location.latitude
long = location.latitude
api_url = f"{url}?latitude={lat}&longitude={long}&current_weather=true"

res = httpx.get(api_url)
if res.status_code == 200:
    data = res.json()
    temp = data['current_weather']['temperature']
    wind = data['current_weather']['windspeed']
   
    print(f"result:\n temperature: {temp},\n windspeed: {wind}")
else:
    print("Error")