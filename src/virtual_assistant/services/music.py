"""
YouTube automation module for Virtual Assistant.

This module handles automated YouTube video playback using Selenium.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException, NoSuchElementException
from typing import Optional
import time


class MusicPlayer:
    """YouTube music player using Selenium WebDriver."""
    
    def __init__(self):
        """Initialize the YouTube music player with Chrome WebDriver."""
        self.driver: Optional[webdriver.Chrome] = None
        self._initialize_driver()
    
    def _initialize_driver(self) -> bool:
        """
        Initialize Chrome WebDriver.
        
        Returns:
            bool: True if successful, False otherwise.
        """
        try:
            chrome_options = Options()
            chrome_options.add_argument("--log-level=3")  # Suppress logs
            chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])
            self.driver = webdriver.Chrome(options=chrome_options)
            return True
        except WebDriverException as e:
            print(f"❌ Error initializing Chrome driver: {e}")
            print("💡 Make sure Chrome and ChromeDriver are installed.")
            return False
    
    def play(self, query: str) -> bool:
        """
        Search and play a video on YouTube.
        
        Args:
            query: Search query for the video.
        
        Returns:
            bool: True if successful, False otherwise.
        """
        if not self.driver:
            print("❌ WebDriver not initialized.")
            return False
        
        try:
            # Navigate to YouTube search results
            search_url = f"https://www.youtube.com/results?search_query={query}"
            self.driver.get(search_url)
            time.sleep(2)  # Wait for page to load
            
            # Find and click the first video
            video = self.driver.find_element(By.XPATH, '//*[@id="video-title"]')
            video.click()
            return True
        except NoSuchElementException:
            print("❌ Could not find video element on YouTube.")
            return False
        except WebDriverException as e:
            print(f"❌ Error playing video: {e}")
            return False
    
    def close(self) -> None:
        """Close the WebDriver browser."""
        if self.driver:
            try:
                self.driver.quit()
            except WebDriverException:
                pass


