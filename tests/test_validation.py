from src.api_client import fetch_weather_data
from src.validators import validate_weather_data


data = fetch_weather_data("Hyderabad")

result = validate_weather_data(data)

print(result)