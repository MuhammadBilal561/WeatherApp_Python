"""
Data manager for saving/loading cities and settings
"""
import json
from pathlib import Path
from typing import List
from models.city import City

class DataManager:
    def __init__(self):
        self.data_dir = Path("data")
        self.cities_file = self.data_dir / "cities.json"
        self.data_dir.mkdir(exist_ok=True)
    
    def save_cities(self, cities: List[City]):
        """Save cities to file"""
        data = [city.to_dict() for city in cities]
        with open(self.cities_file, 'w') as f:
            json.dump(data, f, indent=4)
    
    def load_cities(self) -> List[City]:
        """Load cities from file"""
        if not self.cities_file.exists():
            return []
        
        try:
            with open(self.cities_file, 'r') as f:
                data = json.load(f)
                return [City.from_dict(city_data) for city_data in data]
        except:
            return []
    
    def add_city(self, city: City):
        """Add a city to saved cities"""
        cities = self.load_cities()
        
        # Check if city already exists
        for existing_city in cities:
            if (existing_city.name == city.name and 
                existing_city.country == city.country):
                return False
        
        cities.append(city)
        self.save_cities(cities)
        return True
    
    def remove_city(self, city_name: str, country: str):
        """Remove a city from saved cities"""
        cities = self.load_cities()
        cities = [c for c in cities if not (c.name == city_name and c.country == country)]
        self.save_cities(cities)
    
    def set_default_city(self, city_name: str, country: str):
        """Set a city as default"""
        cities = self.load_cities()
        
        for city in cities:
            city.is_default = (city.name == city_name and city.country == country)
        
        self.save_cities(cities)
