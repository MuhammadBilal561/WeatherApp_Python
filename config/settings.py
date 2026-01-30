"""
User settings management
"""
import json
import os
from pathlib import Path

class Settings:
    def __init__(self):
        self.settings_file = Path("data/settings.json")
        self.default_settings = {
            "units": "metric",
            "temperature_unit": "celsius",
            "wind_speed_unit": "m/s",
            "pressure_unit": "hPa",
            "time_format": "24h",
            "theme": "dark",
            "auto_refresh": True,
            "refresh_interval": 600,
            "show_alerts": True,
            "default_city": "London",
            "language": "en"
        }
        self.settings = self.load_settings()
    
    def load_settings(self):
        """Load settings from file or create default"""
        if self.settings_file.exists():
            try:
                with open(self.settings_file, 'r') as f:
                    return json.load(f)
            except:
                return self.default_settings.copy()
        else:
            self.save_settings(self.default_settings)
            return self.default_settings.copy()
    
    def save_settings(self, settings=None):
        """Save settings to file"""
        if settings:
            self.settings = settings
        
        self.settings_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.settings_file, 'w') as f:
            json.dump(self.settings, f, indent=4)
    
    def get(self, key, default=None):
        """Get setting value"""
        return self.settings.get(key, default)
    
    def set(self, key, value):
        """Set setting value and save"""
        self.settings[key] = value
        self.save_settings()
    
    def reset(self):
        """Reset to default settings"""
        self.settings = self.default_settings.copy()
        self.save_settings()
