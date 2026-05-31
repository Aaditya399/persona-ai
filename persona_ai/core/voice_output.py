#!/usr/bin/env python3
"""
voice_output.py — Text-to-Speech using gTTS
"""

from gtts import gTTS
import os
import sys
import subprocess
from persona_ai.utils.logger import logger
from persona_ai.utils.errors import VoiceError

class VoiceOutput:
    """Text-to-speech and speaker output"""
    
    def __init__(self):
        """Initialize voice output"""
        logger.info("VoiceOutput initialized")
    
    def speak(self, text, output_file="output.mp3", play=True):
        """Convert text to speech using gTTS"""
        try:
            logger.info(f"Generating speech: {text[:50]}...")
            
            tts = gTTS(text=text, lang="en", slow=False)
            tts.save(output_file)
            
            logger.info(f"Audio saved to {output_file}")
            
            if play:
                self._play_audio(output_file)
            
            return output_file
            
        except Exception as e:
            logger.error(f"TTS error: {e}")
            raise VoiceError(f"Failed to generate speech: {e}")
    
    def _play_audio(self, audio_file):
        """Play audio file through speakers"""
        try:
            logger.info(f"Playing audio...")
            
            if sys.platform == "win32":
                os.startfile(audio_file)
            elif sys.platform == "darwin":
                subprocess.run(["open", audio_file], check=False)
            else:
                subprocess.run(["xdg-open", audio_file], check=False)
        
        except Exception as e:
            logger.warning(f"Could not play audio: {e}")
