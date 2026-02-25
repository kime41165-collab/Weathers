import requests
from rich import print
print("Welcome to my weather app")

city=input("input your city: ")
url = f'https://wttr.in/{city}?format=j1'
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    # print(data['current_condition'])
    temp_C = data['current_condition'][0]['temp_C']
    humidity = data['current_condition'][0]['humidity']

    print("[blue underline] Current Temparature is [/blue underline]:" , temp_C)
    print("Current Humidity is: ", humidity)
else:
    print("Something went wrong")