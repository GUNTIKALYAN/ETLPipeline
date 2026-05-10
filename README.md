# Weather Data Pipeline System

## Project Overview

The Weather Data Pipeline System is an end-to-end ETL (Extract, Transform, Load) data engineering project developed using Python, SQLite, and Open-Meteo APIs.

This project fetches real-time weather data for multiple cities, validates and transforms the data, stores it in a relational SQLite database, and generates automated analytical reports.

The system also includes:
- Automated scheduling
- Data validation
- Logging and monitoring
- Report generation
- Historical weather data storage

---

# Features

- Real-time Weather Data Collection  
- ETL Pipeline Architecture  
- SQLite Database Integration  
- Data Validation and Cleaning  
- Automated Scheduling  
- Logging and Monitoring  
- Weather Analytics Reporting  
- Historical Data Storage  
- Modular Python Project Structure  

---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core Development |
| SQLite | Database Storage |
| Pandas | Data Analysis |
| Requests | API Communication |
| Schedule | Task Scheduling |
| Logging | Monitoring and Logs |

---

# Project Structure

```bash
Task_3/
│
├── main.py
├── requirements.txt
├── README.md
│
├── database/
│   ├── weather.db
│   └── schema.sql
│
├── logs/
│   └── pipeline.log
│
├── reports/
│   ├── daily_report.txt
│   └── weather_summary.csv
│
├── src/
│   ├── api_client.py
│   ├── database.py
│   ├── etl_pipeline.py
│   ├── validators.py
│   ├── reporter.py
│   ├── scheduler.py
│   └── monitor.py
│
├── scripts/
│   └── create_table.py
│
└── tests/
    ├── test_api.py
    ├── test_validation.py
    ├── test_pipeline.py
    └── test_report.py
```

---

# ETL Workflow

```text
Extract
   ↓
Transform
   ↓
Validate
   ↓
Load
   ↓
Reporting
```

---

# API Used

## Open-Meteo Weather API

The project uses the Open-Meteo API for fetching real-time weather information.

API Features:
- No API key required
- Real-time weather data
- Geolocation support
- Free public access

---

# Database Schema

## Cities Table

| Column | Type |
|---|---|
| city_id | INTEGER |
| city_name | TEXT |
| country | TEXT |
| latitude | REAL |
| longitude | REAL |

---

## Weather Data Table

| Column | Type |
|---|---|
| record_id | INTEGER |
| city_id | INTEGER |
| timestamp | TIMESTAMP |
| temperature | REAL |
| humidity | INTEGER |
| pressure | REAL |
| wind_speed | REAL |
| weather_condition | TEXT |

---

# Sample Output

```bash
Fetching Weather Data for Hyderabad

- Data Extracted
- Data Transformed
- Data Validation Successful
- Weather Data Inserted
- Data Loaded into Database
```

---

# Generated Reports

The system automatically generates:

- Daily Weather Reports
- CSV Weather Summaries
- Historical Weather Records
- Monitoring Logs

---

# Testing

Test files are available inside:

```bash
tests/
```

Run tests using:

```bash
python -m tests.test_api
python -m tests.test_validation
python -m tests.test_pipeline
python -m tests.test_report
```

---

# How to Run the Project

## Step 1 — Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 2 — Create Database Tables

```bash
python -m scripts.create_table
```

---

## Step 3 — Run the Project

```bash
python main.py
```

---

# Future Improvements

- Streamlit Dashboard
- Cloud Deployment
- Advanced Weather Analytics
- Real-time Alert System
- API-Based Report Sharing

---



# License

This project is developed for educational and learning purposes.