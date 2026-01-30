"""
City data models
"""
from dataclasses import dataclass, asdict
from typing import List
import json

@dataclass
class City:
    """City information"""
    name: str
    country: str
    latitude: float
    longitude: float
    is_default: bool = False
    
    def to_dict(self):
        """Convert to dictionary"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create from dictionary"""
        return cls(**data)
    
    def __str__(self):
        return f"{self.name}, {self.country}"
