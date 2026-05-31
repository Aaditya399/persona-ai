#!/usr/bin/env python3
"""
settings.py — Configuration Management
"""

import json
import os

class ConfigManager:
    """Manages application configuration"""
    
    DEFAULT_CONFIG = {
        "app": {
            "name": "Persona AI",
            "version": "1.0.0",
            "title": "Persona AI - Personal Assistant",
            "theme": "colorful",
            "window_width": 1200,
            "window_height": 900
        },
        "ai": {
            "name": "Persona",
            "personality": "helpful, creative, and empathetic",
            "model": "mistral"
        },
        "voice": {
            "record_duration": 5,
            "playback_speed": 1.0,
            "text_to_speech_enabled": True
        },
        "colors": {
            "primary": "#6366f1",
            "secondary": "#8b5cf6",
            "accent": "#ec4899",
            "background": "#0f172a",
            "text_primary": "#ffffff",
            "text_secondary": "#cbd5e1",
            "success": "#10b981",
            "error": "#ef4444",
            "warning": "#f59e0b"
        },
        "features": {
            "memory_enabled": True,
            "reminders_enabled": False,
            "wake_word_enabled": False,
            "auto_start_enabled": False
        },
        "database": {
            "type": "sqlite",
            "path": "data/databases/persona_ai.db"
        },
        "memory": {
            "max_memories": 100,
            "auto_save": True
        }
    }
    
    def __init__(self, config_file="config.json"):
        self.config_file = config_file
        self.config = self.load_config()
    
    def load_config(self):
        if os.path.exists(self.config_file):
            with open(self.config_file, "r") as f:
                return json.load(f)
        else:
            self.save_config(self.DEFAULT_CONFIG)
            return self.DEFAULT_CONFIG
    
    def save_config(self, config=None):
        if config is None:
            config = self.config
        with open(self.config_file, "w") as f:
            json.dump(config, f, indent=2)
    
    def get(self, key, default=None):
        keys = key.split(".")
        value = self.config
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k, default)
            else:
                return default
        return value
    
    def set(self, key, value):
        keys = key.split(".")
        config = self.config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
        self.save_config()
    
    def reset_to_default(self):
        self.config = self.DEFAULT_CONFIG.copy()
        self.save_config()

config = ConfigManager()
