"""
Geocoding API for city search
"""
import requests
import os
from dotenv import load_dotenv
from typing import List, Dict, Any
from models.city import City
from config.constants import GEO_API_URL

load_dotenv()

class GeocodingAPI:
    def __init__(self):
        self.api_key = os.getenv('OPENWEATHER_API_KEY')
        self.base_url = GEO_API_URL
        self.session = requests.Session()
    
    def search_cities(self, query: str, limit: int = 5) -> List[City]:
        """
        Search for cities by name
        
        Args:
            query: City name to search
            limit: Maximum number of results
            
        Returns:
            List of City objects
        """
        try:
            response = self.session.get(
                f"{self.base_url}/direct",
                params={
                    'q': query,
                    'limit': limit,
                    'appid': self.api_key
                },
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            
            cities = []
            for item in data:
                city = City(
                    name=item['name'],
                    country=item['country'],
                    latitude=item['lat'],
                    longitude=item['lon']
                )
                cities.append(city)
            
            return cities
            
        except Exception as e:
            print(f"Geocoding error: {e}")
            return []
