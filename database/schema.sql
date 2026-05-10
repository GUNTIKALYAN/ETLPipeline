DROP TABLE IF EXISTS weather_data;
DROP TABLE IF EXISTS cities;


-- Cities Table
CREATE TABLE cities (

    city_id INTEGER PRIMARY KEY AUTOINCREMENT,

    city_name TEXT NOT NULL UNIQUE,

    country TEXT,

    latitude REAL,

    longitude REAL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- Weather Data Table
CREATE TABLE weather_data (

    record_id INTEGER PRIMARY KEY AUTOINCREMENT,

    city_id INTEGER,

    timestamp TIMESTAMP,

    temperature REAL,

    humidity INTEGER,

    pressure REAL,

    wind_speed REAL,

    weather_condition TEXT,

    UNIQUE(city_id, timestamp),

    FOREIGN KEY (city_id)
    REFERENCES cities(city_id)
);