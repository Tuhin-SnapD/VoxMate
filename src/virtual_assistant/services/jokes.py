"""
Jokes module for Virtual Assistant.

This module fetches random jokes from the Official Joke API.
"""

import requests
from typing import List, Optional


class JokeService:
    """Service class for fetching jokes."""
    
    API_URL = "https://official-joke-api.appspot.com/random_joke"
    
    @staticmethod
    def get_joke() -> Optional[List[str]]:
        """
        Fetch a random joke from the API.
        
        Returns:
            list: [setup, punchline] or None if request fails.
        """
        try:
            response = requests.get(JokeService.API_URL, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            setup = data.get("setup", "")
            punchline = data.get("punchline", "")
            
            return [setup, punchline]
        except requests.exceptions.RequestException as e:
            print(f"❌ Error fetching joke: {e}")
            return None
        except (KeyError, ValueError) as e:
            print(f"❌ Error parsing joke data: {e}")
            return None


