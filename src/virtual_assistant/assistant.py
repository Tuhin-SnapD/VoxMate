"""
Virtual Assistant - Main Application

A voice-activated virtual assistant that can play music, fetch news,
tell jokes, provide weather updates, and search Wikipedia.

Author: Virtual Assistant Team
"""

import pyttsx3
import speech_recognition as sr
import randfacts
import datetime
from typing import Optional

# Import custom modules
from .services import WikipediaSearch, MusicPlayer, NewsService, JokeService, WeatherService
from .config import Config


class VirtualAssistant:
    """Main Virtual Assistant class."""
    
    def __init__(self):
        """Initialize the Virtual Assistant."""
        # Load API keys from legacy file if exists
        Config.load_from_file()
        
        # Initialize text-to-speech engine
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', Config.SPEECH_RATE)
        voices = self.engine.getProperty('voices')
        
        # Set voice (0 = male, 1 = female)
        if len(voices) > Config.VOICE_INDEX:
            self.engine.setProperty('voice', voices[Config.VOICE_INDEX].id)
        
        # Initialize speech recognizer
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = Config.ENERGY_THRESHOLD
    
    def speak(self, text: str) -> None:
        """
        Convert text to speech.
        
        Args:
            text: Text to speak.
        """
        try:
            print(f"🤖 {text}")
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"❌ Speech error: {e}")
    
    def listen(self) -> Optional[str]:
        """
        Listen to microphone input and convert to text.
        
        Returns:
            str: Recognized text, or None if recognition failed.
        """
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(
                    source, 
                    duration=Config.AMBIENT_NOISE_DURATION
                )
                print("🎤 Listening...")
                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=10)
                
                print("🔄 Recognizing...")
                text = self.recognizer.recognize_google(audio)
                print(f"👤 You said: {text}")
                return text.lower()
        except sr.WaitTimeoutError:
            print("⏱️  No speech detected within timeout.")
            return None
        except sr.UnknownValueError:
            print("❌ Could not understand audio.")
            self.speak("Sorry, I didn't catch that. Could you please repeat?")
            return None
        except sr.RequestError as e:
            print(f"❌ Speech recognition service error: {e}")
            self.speak("Sorry, there's an issue with the speech recognition service.")
            return None
        except Exception as e:
            print(f"❌ Unexpected error in listen: {e}")
            return None
    
    def greet_user(self) -> None:
        """Greet the user based on time of day and provide weather info."""
        hour = datetime.datetime.now().hour
        
        # Determine greeting based on time
        if 0 < hour < 12:
            greeting = "Good Morning"
        elif 12 <= hour < 16:
            greeting = "Good Afternoon"
        else:
            greeting = "Good Evening"
        
        # Initial greeting
        self.speak(f"Hi sir. I am your virtual assistant. {greeting}.")
        
        # Provide date and time
        now = datetime.datetime.now()
        date_str = now.strftime("%d of %B")
        time_str = now.strftime("%I:%M %p")
        self.speak(f"Today is {date_str}, and it's currently {time_str}.")
        
        # Provide weather information
        weather_service = WeatherService()
        temperature, description = weather_service.get_weather_info()
        
        if temperature and description:
            self.speak(
                f"The temperature in {Config.CITY} is {temperature} degree celsius "
                f"with {description}. How are you doing today?"
            )
        else:
            self.speak("How are you doing today?")
    
    def handle_music_request(self) -> None:
        """Handle music playback request."""
        self.speak("Sure. Which song do you want me to play?")
        
        song_name = self.listen()
        if not song_name:
            self.speak("I didn't hear a song name.")
            return
        
        self.speak(f"Playing {song_name} on YouTube.")
        
        player = MusicPlayer()
        success = player.play(song_name)
        
        if not success:
            self.speak("Sorry, I couldn't play that song.")
    
    def handle_information_request(self) -> None:
        """Handle Wikipedia information request."""
        self.speak("Sure. You need information related to which topic?")
        
        topic = self.listen()
        if not topic:
            self.speak("I didn't hear a topic.")
            return
        
        self.speak(f"Searching {topic} in Wikipedia.")
        
        wiki_search = WikipediaSearch()
        info = wiki_search.get_info(topic)
        
        if not info:
            self.speak("Sorry, I couldn't find information on that topic.")
        
        wiki_search.close()
    
    def handle_news_request(self) -> None:
        """Handle news headlines request."""
        self.speak("Sure sir. Now I will read the news for you.")
        
        news_service = NewsService()
        headlines = news_service.get_headlines()
        
        if headlines:
            for headline in headlines:
                self.speak(headline)
        else:
            self.speak("Sorry, I couldn't fetch the news at the moment.")
    
    def handle_fact_request(self) -> None:
        """Handle random fact request."""
        self.speak("Sure sir.")
        
        try:
            fact = randfacts.get_fact()
            self.speak(f"Did you know that, {fact}")
        except Exception as e:
            print(f"❌ Error getting fact: {e}")
            self.speak("Sorry, I couldn't retrieve a fact right now.")
    
    def handle_joke_request(self) -> None:
        """Handle joke request."""
        self.speak("Sure sir. Get ready for some chuckles.")
        
        joke_data = JokeService.get_joke()
        
        if joke_data and len(joke_data) == 2:
            self.speak(joke_data[0])  # Setup
            self.speak(joke_data[1])  # Punchline
        else:
            self.speak("Sorry, I couldn't fetch a joke right now.")
    
    def process_command(self, command: str) -> bool:
        """
        Process user command.
        
        Args:
            command: User's voice command.
        
        Returns:
            bool: True to continue, False to exit.
        """
        if not command:
            return True
        
        # Check for exit commands
        if any(word in command for word in ["exit", "quit", "bye", "goodbye"]):
            self.speak("Goodbye! Have a great day!")
            return False
        
        # Process different types of requests
        if "play" in command and "song" in command:
            self.handle_music_request()
        elif "information" in command:
            self.handle_information_request()
        elif "news" in command:
            self.handle_news_request()
        elif "fact" in command:
            self.handle_fact_request()
        elif "joke" in command:
            self.handle_joke_request()
        else:
            self.speak("Sorry, I am not programmed to do that yet.")
        
        return True
    
    def run(self) -> None:
        """Main run loop for the virtual assistant."""
        print("\n" + "="*60)
        print("🤖 Virtual Assistant Started")
        print("="*60 + "\n")
        
        # Greet user
        self.greet_user()
        
        # Listen to user's initial response
        response = self.listen()
        if response and any(word in response for word in ["good", "fine", "great", "well"]):
            self.speak("I am also having a good day sir.")
        
        # Main command loop
        self.speak("What can I do for you?")
        
        while True:
            command = self.listen()
            
            # Process the command
            if not self.process_command(command):
                break
            
            # Ask for next command
            self.speak("Is there anything else I can help you with?")


def main():
    """Main entry point for the application."""
    try:
        assistant = VirtualAssistant()
        assistant.run()
    except KeyboardInterrupt:
        print("\n\n👋 Assistant stopped by user.")
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        print("Please check your configuration and try again.")


if __name__ == "__main__":
    main()


