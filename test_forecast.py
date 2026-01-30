"""
Test forecast API
"""
from api.weather_api import WeatherAPI, WeatherAPIError

def test_forecast():
    print("Testing Forecast API...")
    print("-" * 50)
    
    api = WeatherAPI()
    
    try:
        # Get current weather first to get coordinates
        weather = api.get_current_weather("London")
        print(f"City: {weather.city_name}, {weather.country}")
        print(f"Coordinates: {weather.latitude}, {weather.longitude}")
        print()
        
        # Get forecast
        forecast = api.get_forecast(weather.latitude, weather.longitude)
        
        print(f"Forecast for: {forecast.city_name}, {forecast.country}")
        print()
        
        # Display hourly forecast
        print("HOURLY FORECAST (Next 48 hours):")
        print("-" * 50)
        for hour in forecast.hourly[:8]:  # Show first 8 (24 hours)
            print(f"{hour.timestamp.strftime('%a %H:%M')} - "
                  f"{round(hour.temperature)}° - "
                  f"{hour.condition_description} - "
                  f"Rain: {hour.precipitation_percent}%")
        
        print()
        
        # Display daily forecast
        print("DAILY FORECAST (Next 7 days):")
        print("-" * 50)
        for day in forecast.daily:
            print(f"{day.date.strftime('%A, %b %d')} - "
                  f"High: {round(day.temp_max)}° / Low: {round(day.temp_min)}° - "
                  f"{day.condition_description} - "
                  f"Rain: {day.precipitation_percent}%")
        
        print()
        print("✓ Forecast API test successful!")
        
    except WeatherAPIError as e:
        print(f"✗ API Error: {e}")
    except Exception as e:
        print(f"✗ Unexpected Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_forecast()
