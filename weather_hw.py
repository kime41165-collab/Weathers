import requests
from rich import print

print("[bold magenta]Welcome to my weather app[/bold magenta]")
city = input("[yellow]Input your city: [/yellow]")

url = f'https://wttr.in/{city}?format=j1'
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    current = data['current_condition'][0]
    
    # ទាញយកព័ត៌មាន
    temp_C = current['temp_C']
    humidity = current['humidity']
    wind_speed = current['windspeedKmph']
    wind_dir = current['winddir16Point']
    pressure = current['pressure']
    uv_index = current['uvIndex']
    visibility = current['visibility']
    
    # បង្ហាញព័ត៌មាន
    print("\n[bold cyan]Weather Information:[/bold cyan]")
    print(f"[blue]Temperature:[/blue] {temp_C}°C")
    print(f"[blue]Humidity:[/blue] {humidity}%")
    print(f"[blue]Wind Speed:[/blue] {wind_speed} km/h ({wind_dir})")
    print(f"[blue]Pressure:[/blue] {pressure} hPa")
    print(f"[blue]UV Index:[/blue] {uv_index}")
    print(f"[blue]Visibility:[/blue] {visibility} km")
else:
    print("[red]Something went wrong[/red]")



    