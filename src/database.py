import sqlite3

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_NAME = BASE_DIR / "database" / "weather.db"

# Create Database Connection
def connect_db():
    conn = sqlite3.connect(DATABASE_NAME)
    return conn


# Create Tables from schema.sql
def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    schema_path = BASE_DIR / "database" / "schema.sql"


    with open(schema_path, "r") as file:
        sql_script = file.read()

    cursor.executescript(sql_script)

    conn.commit()
    conn.close()

    print("✅ Tables Created Successfully")


# Insert City Data
def insert_city(city_name, country, latitude, longitude):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO cities(city_name, country, latitude, longitude)
        VALUES (?, ?, ?, ?)
    """, (city_name, country, latitude, longitude))

    conn.commit()
    conn.close()

    print(f"✅ City Added: {city_name}")


# Get City ID
def get_city_id(city_name):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT city_id FROM cities
        WHERE city_name = ?
    """, (city_name,))

    result = cursor.fetchone()

    conn.close()

    if result:
        return result[0]

    return None


# Insert Weather Data
def insert_weather_data(
    city_id,
    timestamp,
    temperature,
    humidity,
    pressure,
    wind_speed,
    weather_condition
):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO weather_data(
            city_id,
            timestamp,
            temperature,
            humidity,
            pressure,
            wind_speed,
            weather_condition
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        city_id,
        timestamp,
        temperature,
        humidity,
        pressure,
        wind_speed,
        weather_condition
    ))

    conn.commit()
    conn.close()

    print("✅ Weather Data Inserted")


# Fetch All Weather Records
def fetch_weather_records():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM weather_data
    """)

    data = cursor.fetchall()

    conn.close()

    return data