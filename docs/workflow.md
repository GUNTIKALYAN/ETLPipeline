# ETL Workflow Documentation

## Overview

The Weather Data Pipeline System follows the ETL (Extract, Transform, Load) methodology for collecting and processing real-time weather data.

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
Analyze
   ↓
Generate Reports
```

---

# Extract Phase

## Objective
Collect real-time weather data from the Open-Meteo API.

## Process
- Fetch city coordinates
- Send weather API request
- Receive JSON response
- Extract weather fields

## Extracted Data
- Temperature
- Humidity
- Pressure
- Wind Speed
- Weather Condition
- Timestamp

---

# Transform Phase

## Objective
Convert raw API data into structured format.

## Transformations Performed
- Data type conversion
- Numerical rounding
- String cleaning
- Timestamp formatting
- Standardized field naming

Example:
```python
temperature = round(value, 2)
```

---

# Validation Phase

## Objective
Ensure data quality before database insertion.

## Validation Rules

| Field | Validation |
|---|---|
| Temperature | -50°C to 60°C |
| Humidity | 0% to 100% |
| Pressure | 800 to 1200 hPa |
| Wind Speed | Must be positive |

---

# Load Phase

## Objective
Store validated weather data into SQLite database.

## Database Operations
- Insert city metadata
- Insert weather records
- Prevent duplicate entries
- Maintain relational integrity

---

# Reporting Phase

## Objective
Generate analytical weather reports.

## Generated Reports
- Average temperature
- Maximum temperature
- Humidity analysis
- Historical weather summaries

Output Formats:
- TXT
- CSV

---

# Scheduling Workflow

The scheduler automatically:
- Runs ETL jobs
- Collects weather data
- Updates reports
- Maintains logs

Scheduling Frequency:
```python
Every 20 seconds
```

---

# Monitoring Workflow

The monitoring system:
- Tracks ETL execution
- Stores logs
- Detects pipeline failures
- Maintains system status

---

# Complete System Flow

```text
Open-Meteo API
       ↓
Data Extraction
       ↓
Data Transformation
       ↓
Validation Checks
       ↓
SQLite Database
       ↓
Analytics & Reports
       ↓
Monitoring & Logs
```

---

# Benefits of ETL Workflow

- Automated data processing
- Structured data storage
- Better data quality
- Historical data tracking
- Scalable pipeline design