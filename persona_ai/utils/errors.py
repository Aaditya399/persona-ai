#!/usr/bin/env python3
"""
errors.py — Custom Error Classes
"""

class PersonaAIError(Exception):
    """Base exception for Persona AI"""
    pass

class AIConnectionError(PersonaAIError):
    """AI connection failed"""
    pass

class VoiceError(PersonaAIError):
    """Voice recording/playback error"""
    pass

class MemoryError(PersonaAIError):
    """Memory system error"""
    pass

class ConfigError(PersonaAIError):
    """Configuration error"""
    pass

class DatabaseError(PersonaAIError):
    """Database error"""
    pass
