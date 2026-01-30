"""
Weather data models
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class WeatherCondition:
    """Weather condition details"""
    id: int
    main: str  # Group (Rain, Snow, Clear, etc.)
    description: str  # Detailed description
    icon: str  # Icon code
    
@dataclass
class Temperature:
    """Temperature data"""
    current: float
    feels_like: float
    min: float
    max: float
    
@dataclass
class Wind:
    """Wind data"""
    speed: float
    deg: int  # Direction in degrees
    gust: Optional[float] = None
    
    @property
    def direction(self):
        """Convert degrees to cardinal direction"""
        directions = ['N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE',
                     'S', 'SSW', 'SW', 'WSW', 'W', 'WNW', 'NW', 'NNW']
        index = round(self.deg / 22.5) % 16
        return directions[index]

@dataclass
class CurrentWeather:
    """Current weather data"""
    city_name: str
    country: str
    latitude: float
    longitude: float
    temperature: Temperature
    condition: WeatherCondition
    humidity: int  # Percentage
    pressure: int  # hPa
    wind: Wind
    clouds: int  # Cloudiness percentage
    visibility: int  # Meters
    sunrise: datetime
    sunset: datetime
    timestamp: datetime
    timezone: int  # Shift in seconds from UTC
    
    @property
    def is_day(self):
        """Check if it's daytime"""
        return self.sunrise <= self.timestamp <= self.sunset
