import sqlite3
import pandas as pd
from datetime import datetime


DATABASE_NAME = "database/weather.db"


# Database Connection
def connect_db():
    return sqlite3.connect(DATABASE_NAME)


# Generate Weather Report
def generate_weather_report():

    conn = connect_db()

    query = """
    SELECT
        c.city_name,
        w.timestamp,
        w.temperature,
        w.humidity,
        w.pressure,
        w.wind_speed,
        w.weather_condition

    FROM weather_data w

    JOIN cities c
    ON w.city_id = c.city_id
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    if df.empty:
        print("No Weather Data Found")
        return

    
    # Analytics
    avg_temp = df["temperature"].mean()

    max_temp = df["temperature"].max()

    hottest_city = df.loc[
        df["temperature"].idxmax(),
        "city_name"
    ]

    avg_humidity = df["humidity"].mean()

    
    # Generate Report Text
    report = f"""
=============================
WEATHER ANALYTICS REPORT
=============================

Generated At:
{datetime.now()}

Total Records:
{len(df)}

Average Temperature:
{avg_temp:.2f} °C

Maximum Temperature:
{max_temp:.2f} °C

Hottest City:
{hottest_city}

Average Humidity:
{avg_humidity:.2f} %

=============================
"""

    print(report)

    
    # Save TXT Report
    with open("reports/daily_report.txt", "w") as file:
        file.write(report)

    
    # Save CSV Summary
    df.to_csv(
        "reports/weather_summary.csv",
        index=False
    )

    print("Reports Generated Successfully")