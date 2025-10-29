"""
Virtual Assistant - Voice-activated AI assistant.

A sophisticated voice-activated virtual assistant built with Python that can
understand your voice commands and perform various tasks.
"""

__version__ = "1.0.0"
__author__ = "Virtual Assistant Team"

from .assistant import VirtualAssistant
from .config import Config

__all__ = ["VirtualAssistant", "Config"]


