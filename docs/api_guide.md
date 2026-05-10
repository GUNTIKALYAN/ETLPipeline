# API Integration Guide

## Overview

The Weather Data Pipeline System uses the Open-Meteo API for collecting real-time weather information.

The API provides:
- Current weather data
- Geolocation services
- Real-time weather metrics
- Public API access without API key

---

# APIs Used

## Geocoding API

Used for:
- Converting city names into coordinates
- Fetching latitude and longitude

Endpoint:
```text
https://geocoding-api.open-meteo.com/v1/search
```

Example Request:
```python
params = {
    "name": "Hyderabad",
    "count": 1
}
```

---

## Weather Forecast API

Used for:
- Fetching current weather data
- Real-time weather monitoring

Endpoint:
```text
https://api.open-meteo.com/v1/forecast
```

Example Request:
```python
params = {
    "latitude": 17.38405,
    "longitude": 78.45636,

    "current": [
        "temperature_2m",
        "relative_humidity_2m",
        "surface_pressure",
        "wind_speed_10m"
    ]
}
```

---

# Sample API Response

```json
{
    "current": {
        "temperature_2m": 30.5,
        "relative_humidity_2m": 54,
        "surface_pressure": 953.5,
        "wind_speed_10m": 5.1
    }
}
```

---

# Extracted Fields

| Field | Description |
|---|---|
| temperature_2m | Current temperature |
| relative_humidity_2m | Current humidity |
| surface_pressure | Atmospheric pressure |
| wind_speed_10m | Wind speed |

---

# API Workflow

```text
City Name
    ↓
Geocoding API
    ↓
Coordinates
    ↓
Weather API
    ↓
Weather Response
    ↓
ETL Pipeline
```

---

# Advantages of Open-Meteo API

✅ No API Key Required  
✅ Free Public Access  
✅ Real-Time Weather Data  
✅ Fast API Responses  
✅ Lightweight JSON Responses  

---

# Error Handling

The project handles:
- API connection failures
- Invalid city names
- Empty API responses
- Timeout exceptions

Example:
```python
except requests.exceptions.RequestException as e:
    print(f"API Error: {e}")
```

---

# Future API Improvements

Possible enhancements:
- Historical weather APIs
- Multi-day forecasting
- Severe weather alerts
- Air quality monitoring
- Weather visualization APIs