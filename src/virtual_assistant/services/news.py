"""
News module for Virtual Assistant.

This module fetches top news headlines using NewsAPI.
"""

import requests
from typing import List, Optional
from ..config import Config


class NewsService:
    """Service class for fetching news headlines."""
    
    def __init__(self, country: str = None, api_key: str = None):
        """
        Initialize news service.
        
        Args:
            country: Country code for news (defaults to Config.COUNTRY).
            api_key: NewsAPI key (defaults to Config.NEWS_API_KEY).
        """
        self.country = country or Config.COUNTRY
        self.api_key = api_key or Config.NEWS_API_KEY
        self.base_url = "https://newsapi.org/v2/top-headlines"
    
    def get_headlines(self, count: int = None) -> Optional[List[str]]:
        """
        Fetch top news headlines.
        
        Args:
            count: Number of headlines to fetch (defaults to Config.NEWS_COUNT).
        
        Returns:
            list: List of news headlines, or None if request fails.
        """
        count = count or Config.NEWS_COUNT
        
        try:
            params = {
                'country': self.country,
                'apiKey': self.api_key
            }
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            articles = data.get("articles", [])
            headlines = []
            
            for i in range(min(count, len(articles))):
                title = articles[i].get("title", "No title available")
                headlines.append(f"Number {i + 1}: {title}.")
            
            return headlines if headlines else None
        except requests.exceptions.RequestException as e:
            print(f"❌ Error fetching news: {e}")
            return None
        except (KeyError, ValueError, IndexError) as e:
            print(f"❌ Error parsing news data: {e}")
            return None


