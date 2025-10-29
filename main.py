#!/usr/bin/env python3
"""
Main entry point for Virtual Assistant.

This is a convenience wrapper that allows running the assistant
from the project root directory.
"""

import sys
import os

# Add the src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from virtual_assistant.assistant import main

if __name__ == "__main__":
    main()
