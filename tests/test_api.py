from src.api_client import fetch_weather_data


city = "Hyderabad"

data = fetch_weather_data(city)

print(data)