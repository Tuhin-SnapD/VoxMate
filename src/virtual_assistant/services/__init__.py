"""
Service modules for Virtual Assistant.

This package contains all the service integrations for different features
like news, weather, jokes, music playback, and Wikipedia search.
"""

from .news import NewsService
from .weather import WeatherService
from .jokes import JokeService
from .music import MusicPlayer
from .wikipedia import WikipediaSearch

__all__ = [
    "NewsService",
    "WeatherService",
    "JokeService",
    "MusicPlayer",
    "WikipediaSearch",
]


