"""
Configuration module for Virtual Assistant.

This module handles all configuration settings including API keys,
speech settings, and location preferences.
"""

import os
from typing import Optional
from pathlib import Path

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    # Load from project root
    env_path = Path(__file__).parent.parent.parent / '.env'
    load_dotenv(dotenv_path=env_path)
except ImportError:
    # python-dotenv not installed, fall back to system environment variables
    pass


class Config:
    """Configuration class for Virtual Assistant settings."""
    
    # API Keys - Load from environment variables for security
    NEWS_API_KEY: str = os.getenv("NEWS_API_KEY", "")
    WEATHER_API_KEY: str = os.getenv("WEATHER_API_KEY", "")
    
    # Location Settings
    CITY: str = os.getenv("CITY", "Vellore")
    COUNTRY: str = os.getenv("COUNTRY", "us")
    
    # Speech Settings
    SPEECH_RATE: int = int(os.getenv("SPEECH_RATE", "190"))
    VOICE_INDEX: int = 1  # 0 for male, 1 for female
    
    # News Settings
    NEWS_COUNT: int = 3  # Number of news articles to read
    
    # Recognition Settings
    ENERGY_THRESHOLD: int = 10000
    AMBIENT_NOISE_DURATION: float = 1.0
    
    @classmethod
    def validate(cls) -> bool:
        """
        Validate that required API keys are present.
        
        Returns:
            bool: True if all required keys are present, False otherwise.
        """
        if not cls.NEWS_API_KEY or cls.NEWS_API_KEY == "your_news_api_key_here":
            print("⚠️  Warning: NEWS_API_KEY not set. News feature will not work.")
            return False
        
        if not cls.WEATHER_API_KEY or cls.WEATHER_API_KEY == "your_weather_api_key_here":
            print("⚠️  Warning: WEATHER_API_KEY not set. Weather feature will not work.")
            return False
        
        return True
    
    @classmethod
    def load_from_file(cls, filename: str = "S_API.py") -> None:
        """
        Load API keys from legacy S_API.py file for backward compatibility.
        
        Args:
            filename: Path to the API file.
        """
        try:
            with open(filename, 'r') as f:
                content = f.read()
                # Parse the file for key and key2
                for line in content.split('\n'):
                    if line.startswith('key='):
                        cls.NEWS_API_KEY = line.split('=')[1].strip('"\'')
                    elif line.startswith('key2='):
                        cls.WEATHER_API_KEY = line.split('=')[1].strip('"\'')
        except FileNotFoundError:
            pass  # File doesn't exist, use environment variables

