import schedule
import time

from src.etl_pipeline import run_etl_pipeline
from src.reporter import generate_weather_report

from src.monitor import (
    log_system_start,
    log_report_generated
)

# Cities List
cities = [
    "Hyderabad",
    "Delhi",
    "Mumbai",
    "Chennai",
    "Bangalore"
]


# Scheduled Job
def weather_pipeline_job():

    print("\nRunning Scheduled Weather Pipeline\n")

    for city in cities:

        run_etl_pipeline(city)

    generate_weather_report()

    log_report_generated()

    print("\nPipeline Execution Completed\n")


# Schedule Every 1 Minute
schedule.every(0.2).minutes.do(weather_pipeline_job)


print("Scheduler Started...")

def start_scheduler():

    log_system_start()

    # Run every 1 minute
    schedule.every(1).minutes.do(
        weather_pipeline_job
    )

    print("Scheduler Started...")

    # Run once immediately
    weather_pipeline_job()

    while True:

        schedule.run_pending()

        time.sleep(1)
