"""
OpenWeatherMap API client
"""
import requests
import os
from dotenv import load_dotenv
from datetime import datetime
from typing import Optional, Dict, Any, List
from models.weather import (
    CurrentWeather, Temperature, WeatherCondition, Wind
)
from models.forecast import Forecast, HourlyForecast, DailyForecast
from config.constants import (
    API_BASE_URL, CURRENT_WEATHER_ENDPOINT, FORECAST_ENDPOINT, DEFAULT_UNITS
)

load_dotenv()

class WeatherAPIError(Exception):
    """Custom exception for API errors"""
    pass

class WeatherAPI:
    def __init__(self):
        self.api_key = os.getenv('OPENWEATHER_API_KEY')
        if not self.api_key:
            raise WeatherAPIError("API key not found. Check .env file")
        
        self.base_url = API_BASE_URL
        self.session = requests.Session()
    
    def _make_request(self, endpoint: str, params: Dict[str, Any]) -> Dict:
        """Make API request with error handling"""
        params['appid'] = self.api_key
        
        try:
            response = self.session.get(
                f"{self.base_url}{endpoint}",
                params=params,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        
        except requests.exceptions.Timeout:
            raise WeatherAPIError("Request timed out")
        except requests.exceptions.ConnectionError:
            raise WeatherAPIError("Connection error. Check internet")
        except requests.exceptions.HTTPError as e:
            if response.status_code == 401:
                raise WeatherAPIError("Invalid API key")
            elif response.status_code == 404:
                raise WeatherAPIError("City not found")
            else:
                raise WeatherAPIError(f"HTTP error: {e}")
        except Exception as e:
            raise WeatherAPIError(f"Unexpected error: {e}")
    
    def get_current_weather(
        self, 
        city: str, 
        units: str = DEFAULT_UNITS
    ) -> CurrentWeather:
        """
        Get current weather for a city
        
        Args:
            city: City name (e.g., "London" or "London,GB")
            units: metric, imperial, or standard
            
        Returns:
            CurrentWeather object
        """
        params = {
            'q': city,
            'units': units
        }
        
        data = self._make_request(CURRENT_WEATHER_ENDPOINT, params)
        
        # Parse response into model
        return self._parse_current_weather(data)
    
    def get_current_weather_by_coords(
        self,
        lat: float,
        lon: float,
        units: str = DEFAULT_UNITS
    ) -> CurrentWeather:
        """Get current weather by coordinates"""
        params = {
            'lat': lat,
            'lon': lon,
            'units': units
        }
        
        data = self._make_request(CURRENT_WEATHER_ENDPOINT, params)
        return self._parse_current_weather(data)
    
    def _parse_current_weather(self, data: Dict) -> CurrentWeather:
        """Parse API response into CurrentWeather model"""
        
        # Temperature
        temp_data = data['main']
        temperature = Temperature(
            current=temp_data['temp'],
            feels_like=temp_data['feels_like'],
            min=temp_data['temp_min'],
            max=temp_data['temp_max']
        )
        
        # Weather condition
        weather_data = data['weather'][0]
        condition = WeatherCondition(
            id=weather_data['id'],
            main=weather_data['main'],
            description=weather_data['description'],
            icon=weather_data['icon']
        )
        
        # Wind
        wind_data = data['wind']
        wind = Wind(
            speed=wind_data['speed'],
            deg=wind_data['deg'],
            gust=wind_data.get('gust')
        )
        
        # Create CurrentWeather object
        return CurrentWeather(
            city_name=data['name'],
            country=data['sys']['country'],
            latitude=data['coord']['lat'],
            longitude=data['coord']['lon'],
            temperature=temperature,
            condition=condition,
            humidity=temp_data['humidity'],
            pressure=temp_data['pressure'],
            wind=wind,
            clouds=data['clouds']['all'],
            visibility=data.get('visibility', 0),
            sunrise=datetime.fromtimestamp(data['sys']['sunrise']),
            sunset=datetime.fromtimestamp(data['sys']['sunset']),
            timestamp=datetime.fromtimestamp(data['dt']),
            timezone=data['timezone']
        )
    
    def get_forecast(
        self,
        lat: float,
        lon: float,
        units: str = DEFAULT_UNITS
    ) -> Forecast:
        """
        Get 5-day/3-hour forecast
        
        Args:
            lat: Latitude
            lon: Longitude
            units: metric, imperial, or standard
            
        Returns:
            Forecast object with hourly and daily data
        """
        params = {
            'lat': lat,
            'lon': lon,
            'units': units
        }
        
        data = self._make_request(FORECAST_ENDPOINT, params)
        return self._parse_forecast(data)
    
    def _parse_forecast(self, data: Dict) -> Forecast:
        """Parse forecast API response"""
        
        city_name = data['city']['name']
        country = data['city']['country']
        
        # Parse hourly forecasts (40 items = 5 days * 8 (3-hour intervals))
        hourly_forecasts = []
        for item in data['list'][:16]:  # Get 48 hours (16 * 3-hour intervals)
            hourly = HourlyForecast(
                timestamp=datetime.fromtimestamp(item['dt']),
                temperature=item['main']['temp'],
                feels_like=item['main']['feels_like'],
                humidity=item['main']['humidity'],
                pressure=item['main']['pressure'],
                wind_speed=item['wind']['speed'],
                wind_deg=item['wind']['deg'],
                clouds=item['clouds']['all'],
                visibility=item.get('visibility', 10000),
                pop=item.get('pop', 0),
                condition_main=item['weather'][0]['main'],
                condition_description=item['weather'][0]['description'],
                condition_icon=item['weather'][0]['icon']
            )
            hourly_forecasts.append(hourly)
        
        # Parse daily forecasts (aggregate from 3-hour data)
        daily_forecasts = self._aggregate_daily_forecasts(data['list'][:40])
        
        return Forecast(
            city_name=city_name,
            country=country,
            hourly=hourly_forecasts,
            daily=daily_forecasts
        )
    
    def _aggregate_daily_forecasts(self, forecast_list: List[Dict]) -> List[DailyForecast]:
        """Aggregate 3-hour forecasts into daily forecasts"""
        
        daily_data = {}
        
        for item in forecast_list:
            dt = datetime.fromtimestamp(item['dt'])
            date_key = dt.date()
            
            if date_key not in daily_data:
                daily_data[date_key] = {
                    'temps': [],
                    'humidity': [],
                    'pressure': [],
                    'wind_speed': [],
                    'wind_deg': [],
                    'clouds': [],
                    'pop': [],
                    'conditions': [],
                    'feels_like': []
                }
            
            daily_data[date_key]['temps'].append(item['main']['temp'])
            daily_data[date_key]['feels_like'].append(item['main']['feels_like'])
            daily_data[date_key]['humidity'].append(item['main']['humidity'])
            daily_data[date_key]['pressure'].append(item['main']['pressure'])
            daily_data[date_key]['wind_speed'].append(item['wind']['speed'])
            daily_data[date_key]['wind_deg'].append(item['wind']['deg'])
            daily_data[date_key]['clouds'].append(item['clouds']['all'])
            daily_data[date_key]['pop'].append(item.get('pop', 0))
            daily_data[date_key]['conditions'].append(item['weather'][0])
        
        # Create daily forecast objects
        daily_forecasts = []
        for date_key, data in sorted(daily_data.items())[:7]:  # 7 days
            temps = data['temps']
            
            # Get most common weather condition
            conditions = data['conditions']
            condition = max(set(map(lambda x: x['main'], conditions)), 
                          key=lambda x: sum(1 for c in conditions if c['main'] == x))
            condition_obj = next(c for c in conditions if c['main'] == condition)
            
            daily = DailyForecast(
                date=datetime.combine(date_key, datetime.min.time()),
                temp_min=min(temps),
                temp_max=max(temps),
                temp_day=sum(temps) / len(temps),
                temp_night=temps[0] if temps else 0,
                feels_like_day=sum(data['feels_like']) / len(data['feels_like']),
                feels_like_night=data['feels_like'][0] if data['feels_like'] else 0,
                humidity=int(sum(data['humidity']) / len(data['humidity'])),
                pressure=int(sum(data['pressure']) / len(data['pressure'])),
                wind_speed=sum(data['wind_speed']) / len(data['wind_speed']),
                wind_deg=int(sum(data['wind_deg']) / len(data['wind_deg'])),
                clouds=int(sum(data['clouds']) / len(data['clouds'])),
                pop=max(data['pop']),
                condition_main=condition_obj['main'],
                condition_description=condition_obj['description'],
                condition_icon=condition_obj['icon']
            )
            daily_forecasts.append(daily)
        
        return daily_forecasts

# Test function
if __name__ == "__main__":
    api = WeatherAPI()
    
    try:
        weather = api.get_current_weather("London")
        print(f"City: {weather.city_name}, {weather.country}")
        print(f"Temperature: {weather.temperature.current}°C")
        print(f"Feels like: {weather.temperature.feels_like}°C")
        print(f"Condition: {weather.condition.description}")
        print(f"Humidity: {weather.humidity}%")
        print(f"Wind: {weather.wind.speed} m/s {weather.wind.direction}")
        print(f"Pressure: {weather.pressure} hPa")
        print("✓ API test successful!")
        
    except WeatherAPIError as e:
        print(f"✗ API Error: {e}")
