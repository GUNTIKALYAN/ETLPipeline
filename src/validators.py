# Validate Weather Data


def validate_weather_data(data):

    if not data:
        print("❌ No Data Found")
        return False

    # Required Fields
    required_fields = [
        "city",
        "country",
        "temperature",
        "humidity",
        "pressure",
        "wind_speed"
    ]

    # Check Missing Fields
    for field in required_fields:

        if field not in data:
            print(f"❌ Missing Field: {field}")
            return False

        if data[field] is None:
            print(f"❌ Null Value in: {field}")
            return False

    # Temperature Validation
    temp = data["temperature"]

    if temp < -50 or temp > 60:
        print("❌ Invalid Temperature")
        return False

    # Humidity Validation
    humidity = data["humidity"]

    if humidity < 0 or humidity > 100:
        print("❌ Invalid Humidity")
        return False

    # Pressure Validation
    pressure = data["pressure"]

    if pressure < 800 or pressure > 1200:
        print("❌ Invalid Pressure")
        return False

    # Wind Speed Validation
    wind_speed = data["wind_speed"]

    if wind_speed < 0:
        print("❌ Invalid Wind Speed")
        return False

    print("✅ Data Validation Successful")

    return True