"""
Test API integration
"""
from api.weather_api import WeatherAPI, WeatherAPIError

def test_api():
    print("Testing Weather API...")
    print("-" * 50)
    
    api = WeatherAPI()
    
    # Test cities
    cities = ["London", "New York", "Tokyo", "Paris", "Sydney"]
    
    for city in cities:
        try:
            weather = api.get_current_weather(city)
            print(f"\n✓ {city}:")
            print(f"  Temperature: {weather.temperature.current}°C")
            print(f"  Condition: {weather.condition.description}")
            print(f"  Humidity: {weather.humidity}%")
            
        except WeatherAPIError as e:
            print(f"\n✗ {city}: {e}")
    
    print("\n" + "-" * 50)
    print("API testing complete!")

if __name__ == "__main__":
    test_api()
