#!/usr/bin/env python3
"""
setup.py — Setup script for Persona AI
"""

from setuptools import setup, find_packages

setup(
    name="persona-ai",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Persona AI - Your Personal AI Assistant",
    long_description="A colorful, modern AI assistant that learns about you and helps with tasks",
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/persona-ai",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: Microsoft :: Windows",
    ],
    python_requires=">=3.11",
    install_requires=[
        "PySimpleGUI==4.60.5",
        "openai-whisper==20240314",
        "sounddevice==0.4.6",
        "scipy==1.13.0",
        "gtts==2.4.0",
        "requests==2.31.0",
        "python-dotenv==1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "persona-ai=persona_ai.main:main",
        ],
    },
)
