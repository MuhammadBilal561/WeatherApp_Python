"""
Application constants
"""

# API Configuration
API_BASE_URL = "https://api.openweathermap.org/data/2.5"
GEO_API_URL = "http://api.openweathermap.org/geo/1.0"

# API Endpoints
CURRENT_WEATHER_ENDPOINT = "/weather"
FORECAST_ENDPOINT = "/forecast"
ONE_CALL_ENDPOINT = "/onecall"
AIR_POLLUTION_ENDPOINT = "/air_pollution"

# Default Settings
DEFAULT_CITY = "London"
DEFAULT_COUNTRY = "GB"
DEFAULT_UNITS = "metric"  # metric, imperial, standard
DEFAULT_LANGUAGE = "en"

# Units
TEMP_UNITS = {
    "metric": "°C",
    "imperial": "°F",
    "standard": "K"
}

SPEED_UNITS = {
    "metric": "m/s",
    "imperial": "mph"
}

# Update Intervals (seconds)
WEATHER_UPDATE_INTERVAL = 600  # 10 minutes
FORECAST_UPDATE_INTERVAL = 1800  # 30 minutes

# Cache Settings
CACHE_DURATION = 300  # 5 minutes

# UI Constants
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
MIN_WINDOW_WIDTH = 800
MIN_WINDOW_HEIGHT = 600
