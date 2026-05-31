#!/usr/bin/env python3
"""
voice_input.py — Speech-to-Text using Whisper
"""

import whisper
import sounddevice as sd
import scipy.io.wavfile as wavfile
import scipy.signal as signal
import numpy as np
import os
from persona_ai.utils.logger import logger
from persona_ai.utils.errors import VoiceError

class VoiceInput:
    """Microphone recording and speech-to-text"""
    
    def __init__(self, model_size="base"):
        """Initialize Whisper model"""
        try:
            logger.info(f"Loading Whisper model ({model_size})...")
            self.whisper_model = whisper.load_model(model_size)
            logger.info("Whisper loaded successfully")
        except Exception as e:
            logger.error(f"Whisper error: {e}")
            raise VoiceError(f"Failed to load Whisper: {e}")
    
    def record_audio(self, duration_seconds=5, rate=16000):
        """Record audio from microphone"""
        try:
            logger.info(f"Recording for {duration_seconds} seconds...")
            
            audio = sd.rec(int(rate * duration_seconds), samplerate=rate, channels=1, dtype="float32")
            sd.wait()
            
            output_file = "temp_audio.wav"
            wavfile.write(output_file, rate, (audio * 32767).astype(np.int16))
            
            logger.info(f"Recording saved to {output_file}")
            return output_file
            
        except Exception as e:
            logger.error(f"Recording error: {e}")
            raise VoiceError(f"Failed to record audio: {e}")
    
    def load_wav_to_mel(self, audio_file, n_mels=128):
        """Load WAV file and convert to mel spectrogram"""
        try:
            rate, audio_data = wavfile.read(audio_file)
            
            if audio_data.dtype == np.int16:
                audio_data = audio_data.astype(np.float32) / 32768.0
            elif audio_data.dtype != np.float32:
                audio_data = audio_data.astype(np.float32)
            
            if rate != 16000:
                num_samples = int(len(audio_data) * 16000 / rate)
                audio_data = signal.resample(audio_data, num_samples)
                rate = 16000
            
            return audio_data
            
        except Exception as e:
            logger.error(f"WAV loading error: {e}")
            raise VoiceError(f"Failed to load audio: {e}")
    
    def transcribe_audio(self, audio_file):
        """Convert audio to text using Whisper"""
        try:
            logger.info(f"Transcribing {audio_file}...")
            
            audio_data = self.load_wav_to_mel(audio_file)
            result = self.whisper_model.transcribe(audio_data, language="en")
            text = result["text"].strip()
            
            logger.info(f"Transcribed: {text}")
            return text
            
        except Exception as e:
            logger.error(f"Transcription error: {e}")
            raise VoiceError(f"Failed to transcribe: {e}")
    
    def listen_and_transcribe(self, duration_seconds=5):
        """Record and transcribe in one call"""
        audio_file = self.record_audio(duration_seconds)
        text = self.transcribe_audio(audio_file)
        
        if os.path.exists(audio_file):
            os.remove(audio_file)
        
        return text
