from src.api_client import fetch_weather_data

from src.validators import validate_weather_data

from src.database import (
    insert_city,
    get_city_id,
    insert_weather_data
)

from src.monitor import (
    log_success,
    log_error
)

# # ETL Pipeline
# def run_etl_pipeline(city_name):

#     print(f"\nFetching Weather Data for {city_name}")

    
#     # EXTRACT
#     weather_data = fetch_weather_data(city_name)

#     if not weather_data:
#         print("Extraction Failed")
#         return

#     print("Data Extracted")

    
#     # TRANSFORM

#     transformed_data = {
#         "city": weather_data["city"].strip(),

#         "country": weather_data["country"],

#         "latitude": float(weather_data["latitude"]),

#         "longitude": float(weather_data["longitude"]),

#         "timestamp": weather_data["timestamp"],

#         "temperature": round(weather_data["temperature"], 2),

#         "humidity": int(weather_data["humidity"]),

#         "pressure": float(weather_data["pressure"]),

#         "wind_speed": float(weather_data["wind_speed"]),

#         "condition": weather_data["condition"]
#     }

#     print("Data Transformed")


#     # VALIDATE
#     is_valid = validate_weather_data(transformed_data)

#     if not is_valid:
#         print("Validation Failed")
#         return

    
#     # LOAD
#     city_id = get_city_id(transformed_data["city"])

#     # Insert city if not exists
#     if city_id is None:

#         insert_city(
#             transformed_data["city"],
#             transformed_data["country"],
#             transformed_data["latitude"],
#             transformed_data["longitude"]
#         )

#         city_id = get_city_id(transformed_data["city"])

#     # Insert weather data
#     insert_weather_data(
#         city_id,
#         transformed_data["timestamp"],
#         transformed_data["temperature"],
#         transformed_data["humidity"],
#         transformed_data["pressure"],
#         transformed_data["wind_speed"],
#         transformed_data["condition"]
#     )

#     print("Data Loaded into Database")

def run_etl_pipeline(city_name):

    try:

        print(f"\nFetching Weather Data for {city_name}")

        # EXTRACT
        weather_data = fetch_weather_data(city_name)

        if not weather_data:
            print("Extraction Failed")
            return

        print("Data Extracted")

        # TRANSFORM
        transformed_data = {
            "city": weather_data["city"].strip(),

            "country": weather_data["country"],

            "latitude": float(weather_data["latitude"]),

            "longitude": float(weather_data["longitude"]),

            "timestamp": weather_data["timestamp"],

            "temperature": round(weather_data["temperature"], 2),

            "humidity": int(weather_data["humidity"]),

            "pressure": float(weather_data["pressure"]),

            "wind_speed": float(weather_data["wind_speed"]),

            "condition": weather_data["condition"]
        }

        print("Data Transformed")

        # VALIDATE
        is_valid = validate_weather_data(
            transformed_data
        )

        if not is_valid:
            print("Validation Failed")
            return

        # LOAD
        city_id = get_city_id(
            transformed_data["city"]
        )

        if city_id is None:

            insert_city(
                transformed_data["city"],
                transformed_data["country"],
                transformed_data["latitude"],
                transformed_data["longitude"]
            )

            city_id = get_city_id(
                transformed_data["city"]
            )

        insert_weather_data(
            city_id,
            transformed_data["timestamp"],
            transformed_data["temperature"],
            transformed_data["humidity"],
            transformed_data["pressure"],
            transformed_data["wind_speed"],
            transformed_data["condition"]
        )

        print("Data Loaded into Database")

        # SUCCESS LOG
        log_success(city_name)

    except Exception as e:

        print(f"Pipeline Error: {e}")

        # ERROR LOG
        log_error(city_name, str(e))