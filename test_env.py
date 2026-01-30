"""
Test environment variables
"""
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('OPENWEATHER_API_KEY')
print(f"API Key loaded: {api_key}")
print(f"API Key length: {len(api_key) if api_key else 0}")
print(f"First 8 chars: {api_key[:8] if api_key else 'None'}...")
