# import requests
# from datetime import datetime


# # Get Latitude & Longitude from City Name
# def get_coordinates(city_name):

#     geo_url = "https://geocoding-api.open-meteo.com/v1/search"

#     params = {
#         "name": city_name,
#         "count": 1
#     }

#     try:
#         response = requests.get(geo_url, params=params, timeout=10)

#         response.raise_for_status()

#         data = response.json()

#         if "results" not in data:
#             print("City not found")
#             return None

#         city_data = data["results"][0]

#         return {
#             "city": city_data["name"],
#             "country": city_data["country"],
#             "latitude": city_data["latitude"],
#             "longitude": city_data["longitude"]
#         }

#     except requests.exceptions.RequestException as e:
#         print(f"Geocoding Error: {e}")
#         return None


# # Fetch Weather Data
# def fetch_weather_data(city_name):

#     location = get_coordinates(city_name)

#     if not location:
#         return None

#     weather_url = "https://api.open-meteo.com/v1/forecast"

#     params = {
#         "latitude": location["latitude"],
#         "longitude": location["longitude"],
#         "current_weather": True
#     }

#     try:
#         response = requests.get(weather_url, params=params, timeout=10)

#         response.raise_for_status()

#         data = response.json()

#         current = data["current_weather"]

#         weather_info = {
#             "city": location["city"],
#             "country": location["country"],
#             "latitude": location["latitude"],
#             "longitude": location["longitude"],
#             "timestamp": datetime.now(),

#             "temperature": current["temperature"],
#             "wind_speed": current["windspeed"],
#             "wind_direction": current["winddirection"],

#             "weather_code": current["weathercode"],
#             "time": current["time"]
#         }

#         return weather_info

#     except requests.exceptions.RequestException as e:
#         print(f"Weather API Error: {e}")
#         return None


# # Testing
# if __name__ == "__main__":

#     city = "Hyderabad"

#     weather = fetch_weather_data(city)

#     print(weather)


import requests
from datetime import datetime


WEATHER_CODES = {
    0: "Clear Sky",
    1: "Mainly Clear",
    2: "Partly Cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Rime Fog",
    51: "Light Drizzle",
    61: "Light Rain",
    71: "Light Snow",
    95: "Thunderstorm"
}


# Get Coordinates
def get_coordinates(city_name):

    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city_name,
        "count": 1
    }

    try:
        response = requests.get(geo_url, params=params, timeout=10)

        response.raise_for_status()

        data = response.json()

        if "results" not in data:
            print("City not found")
            return None

        city_data = data["results"][0]

        return {
            "city": city_data["name"],
            "country": city_data["country"],
            "latitude": city_data["latitude"],
            "longitude": city_data["longitude"]
        }

    except requests.exceptions.RequestException as e:
        print(f"Geocoding Error: {e}")
        return None


# Fetch Weather Data
def fetch_weather_data(city_name):

    location = get_coordinates(city_name)

    if not location:
        return None

    weather_url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],

        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "surface_pressure",
            "wind_speed_10m"
        ]
    }

    try:
        response = requests.get(weather_url, params=params, timeout=10)

        response.raise_for_status()

        data = response.json()

        current = data["current"]

        weather_info = {

            "city": location["city"],
            "country": location["country"],

            "latitude": location["latitude"],
            "longitude": location["longitude"],

            "timestamp": datetime.now(),

            "temperature": current["temperature_2m"],

            "humidity": current["relative_humidity_2m"],

            "pressure": current["surface_pressure"],

            "wind_speed": current["wind_speed_10m"],

            "condition": "Weather Data Available"
        }

        return weather_info

    except requests.exceptions.RequestException as e:
        print(f"Weather API Error: {e}")
        return None