import logging
from datetime import datetime


# Configure Logging
logging.basicConfig(
    filename="logs/pipeline.log",

    level=logging.INFO,

    format="%(asctime)s - %(levelname)s - %(message)s"
)


# Log Success
def log_success(city_name):

    logging.info(
        f"Pipeline executed successfully for {city_name}"
    )


# Log Error
def log_error(city_name, error_message):

    logging.error(
        f"Pipeline failed for {city_name} | Error: {error_message}"
    )


# Log System Start
def log_system_start():

    logging.info(
        "Weather Pipeline Scheduler Started"
    )


# Log Report Generation
def log_report_generated():

    logging.info(
        "Weather Report Generated Successfully"
    )


# Health Check
def health_check():

    status = {
        "system_time": str(datetime.now()),
        "status": "RUNNING",
        "log_file": "logs/pipeline.log"
    }

    return status