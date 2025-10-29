"""
Setup script for Virtual Assistant.

This script provides an easy installation method for the virtual assistant.
"""

from setuptools import setup, find_packages
import os

# Read README
readme_path = os.path.join(os.path.dirname(__file__), "README.md")
with open(readme_path, "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements
requirements_path = os.path.join(os.path.dirname(__file__), "requirements.txt")
with open(requirements_path, "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="voice-virtual-assistant",
    version="1.0.0",
    author="Virtual Assistant Team",
    author_email="your.email@example.com",
    description="A voice-activated virtual assistant with multiple features",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/VirtualAssistant",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "virtual-assistant=virtual_assistant.assistant:main",
        ],
    },
    keywords="virtual-assistant voice-recognition speech-to-text automation",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/VirtualAssistant/issues",
        "Source": "https://github.com/yourusername/VirtualAssistant",
        "Documentation": "https://github.com/yourusername/VirtualAssistant#readme",
    },
)
