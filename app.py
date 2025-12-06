import requests

API_KEY = "f4f01279088db7d36ddf8204e1257483"  # Replace with your OpenWeatherMap API key
city = input("Enter city name: ")
url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)
print(response.text)
data = response.json()

if data["cod"] == 200:
    print(f"🌤 Weather in {city}: {data['weather'][0]['description']}")
    print(f"🌡 Temperature: {data['main']['temp']}°C")
    print(f"💧 Humidity: {data['main']['humidity']}%")
else:
    print("City not found!")
