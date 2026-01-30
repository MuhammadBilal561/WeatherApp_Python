"""
Forecast data models
"""
from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional

@dataclass
class HourlyForecast:
    """Hourly forecast data"""
    timestamp: datetime
    temperature: float
    feels_like: float
    humidity: int
    pressure: int
    wind_speed: float
    wind_deg: int
    clouds: int
    visibility: int
    pop: float  # Probability of precipitation (0-1)
    condition_main: str
    condition_description: str
    condition_icon: str
    
    @property
    def precipitation_percent(self) -> int:
        """Get precipitation probability as percentage"""
        return int(self.pop * 100)

@dataclass
class DailyForecast:
    """Daily forecast data"""
    date: datetime
    temp_min: float
    temp_max: float
    temp_day: float
    temp_night: float
    feels_like_day: float
    feels_like_night: float
    humidity: int
    pressure: int
    wind_speed: float
    wind_deg: int
    clouds: int
    pop: float  # Probability of precipitation
    condition_main: str
    condition_description: str
    condition_icon: str
    sunrise: Optional[datetime] = None
    sunset: Optional[datetime] = None
    
    @property
    def precipitation_percent(self) -> int:
        """Get precipitation probability as percentage"""
        return int(self.pop * 100)
    
    @property
    def day_name(self) -> str:
        """Get day name (Mon, Tue, etc.)"""
        return self.date.strftime('%a')

@dataclass
class Forecast:
    """Complete forecast data"""
    city_name: str
    country: str
    hourly: List[HourlyForecast]
    daily: List[DailyForecast]
