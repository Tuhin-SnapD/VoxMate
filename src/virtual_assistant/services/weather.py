"""
Weather module for Virtual Assistant.

This module fetches weather information using OpenWeatherMap API.
"""

import requests
from typing import Optional, Tuple
from ..config import Config


class WeatherService:
    """Service class for fetching weather information."""
    
    def __init__(self, city: str = None, api_key: str = None):
        """
        Initialize weather service.
        
        Args:
            city: City name for weather lookup (defaults to Config.CITY).
            api_key: OpenWeatherMap API key (defaults to Config.WEATHER_API_KEY).
        """
        self.city = city or Config.CITY
        self.api_key = api_key or Config.WEATHER_API_KEY
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
        self._data: Optional[dict] = None
    
    def fetch_weather(self) -> bool:
        """
        Fetch weather data from API.
        
        Returns:
            bool: True if successful, False otherwise.
        """
        try:
            params = {
                'q': self.city,
                'appid': self.api_key
            }
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            self._data = response.json()
            return True
        except requests.exceptions.RequestException as e:
            print(f"❌ Error fetching weather data: {e}")
            return False
    
    def get_temperature(self) -> Optional[float]:
        """
        Get current temperature in Celsius.
        
        Returns:
            float: Temperature in Celsius, or None if data unavailable.
        """
        if not self._data and not self.fetch_weather():
            return None
        
        try:
            kelvin_temp = self._data["main"]["temp"]
            celsius_temp = round(kelvin_temp - 273.15, 1)
            return celsius_temp
        except (KeyError, TypeError) as e:
            print(f"❌ Error parsing temperature: {e}")
            return None
    
    def get_description(self) -> Optional[str]:
        """
        Get weather description.
        
        Returns:
            str: Weather description, or None if data unavailable.
        """
        if not self._data and not self.fetch_weather():
            return None
        
        try:
            return self._data["weather"][0]["description"]
        except (KeyError, TypeError, IndexError) as e:
            print(f"❌ Error parsing weather description: {e}")
            return None
    
    def get_weather_info(self) -> Tuple[Optional[float], Optional[str]]:
        """
        Get both temperature and description.
        
        Returns:
            tuple: (temperature, description) or (None, None) if unavailable.
        """
        if not self.fetch_weather():
            return None, None
        
        return self.get_temperature(), self.get_description()


