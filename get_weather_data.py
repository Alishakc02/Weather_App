import requests

# Your API key
API_KEY = "49b004b4a789b9ee3db753880f5d285c"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city_name):
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if response.status_code == 200:
        temp = data['main']['temp']
        weather = data['weather'][0]['description']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        print(f"📍 Weather in {city_name}:\n")
        print(f"🌡️ Temperature: {temp}°C")
        print(f"🌥️ Condition: {weather.title()}")
        print(f"💧 Humidity: {humidity}%")
        print(f"🌬️ Wind Speed: {wind_speed} m/s")
    else:
        print("❌ City not found. Please try again.")
        print("Details:", data)  # Optional: See the error details for debugging

# Example usage
city = input("Enter city name: ")
get_weather(city)
