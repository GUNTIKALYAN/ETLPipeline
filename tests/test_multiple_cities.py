from src.etl_pipeline import run_etl_pipeline


cities = [
    "Hyderabad",
    "Delhi",
    "Mumbai",
    "Chennai",
    "Bangalore"
]

for city in cities:
    run_etl_pipeline(city)