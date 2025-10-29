"""
Wikipedia automation module for Virtual Assistant.

This module handles automated Wikipedia searches using Selenium.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException, NoSuchElementException
from typing import Optional
import pyttsx3
import time


class WikipediaSearch:
    """Wikipedia information retrieval using Selenium WebDriver."""
    
    def __init__(self, speech_rate: int = 190):
        """
        Initialize Wikipedia search with text-to-speech.
        
        Args:
            speech_rate: Speech rate for text-to-speech (default: 190).
        """
        self.driver: Optional[webdriver.Chrome] = None
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', speech_rate)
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
    
    def speak(self, text: str) -> None:
        """
        Convert text to speech.
        
        Args:
            text: Text to speak.
        """
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"❌ Error in text-to-speech: {e}")
    
    def get_info(self, query: str) -> Optional[str]:
        """
        Search Wikipedia and read the first paragraph.
        
        Args:
            query: Search query for Wikipedia.
        
        Returns:
            str: First sentence of Wikipedia article, or None if failed.
        """
        if not self.driver:
            print("❌ WebDriver not initialized.")
            return None
        
        try:
            # Navigate to Wikipedia
            self.driver.get("https://www.wikipedia.org")
            time.sleep(1)
            
            # Find search box and enter query
            search_box = self.driver.find_element(By.XPATH, '//*[@id="searchInput"]')
            search_box.click()
            search_box.send_keys(query)
            
            # Click search button
            search_button = self.driver.find_element(By.XPATH, '//*[@id="search-form"]/fieldset/button')
            search_button.click()
            time.sleep(2)
            
            # Read first paragraph
            paragraph = self.driver.find_element(By.XPATH, '//*[@id="mw-content-text"]/div[1]/p[1]')
            text = paragraph.text
            
            # Get first sentence
            first_sentence = text.split('.')[0] + '.'
            
            # Speak the information
            self.speak(first_sentence)
            
            return first_sentence
        except NoSuchElementException:
            print("❌ Could not find element on Wikipedia page.")
            return None
        except WebDriverException as e:
            print(f"❌ Error searching Wikipedia: {e}")
            return None
        except IndexError:
            print("❌ Could not parse Wikipedia content.")
            return None
    
    def close(self) -> None:
        """Close the WebDriver browser."""
        if self.driver:
            try:
                self.driver.quit()
            except WebDriverException:
                pass


