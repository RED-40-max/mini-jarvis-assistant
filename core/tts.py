"""
Text-to-Speech module for Mini Jarvis
Uses pyttsx3 for offline TTS capabilities
"""

import pyttsx3
from typing import Optional
from config import Config

class TTSManager:
    """Manages text-to-speech functionality"""
    
    def __init__(self):
        self.engine = None
        self._initialize_engine()
    
    def _initialize_engine(self):
        """Initialize the TTS engine"""
        try:
            self.engine = pyttsx3.init()
            
            # Configure voice properties
            self.engine.setProperty('rate', Config.TTS_VOICE_RATE)
            self.engine.setProperty('volume', Config.TTS_VOICE_VOLUME)
            
            # Try to set a good voice
            voices = self.engine.getProperty('voices')
            if voices:
                # Prefer female voices if available
                female_voice = None
                for voice in voices:
                    if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
                        female_voice = voice
                        break
                
                if female_voice:
                    self.engine.setProperty('voice', female_voice.id)
                else:
                    self.engine.setProperty('voice', voices[0].id)
                    
        except Exception as e:
            print(f"Failed to initialize TTS engine: {e}")
            self.engine = None
    
    def speak(self, text: str, block: bool = True):
        """Convert text to speech"""
        if not self.engine:
            print(f"TTS not available: {text}")
            return
        
        try:
            if block:
                self.engine.say(text)
                self.engine.runAndWait()
            else:
                self.engine.say(text)
                self.engine.startLoop(False)
        except Exception as e:
            print(f"TTS error: {e}")
    
    def stop(self):
        """Stop current speech"""
        if self.engine:
            try:
                self.engine.stop()
            except Exception as e:
                print(f"Error stopping TTS: {e}")
    
    def change_voice(self, voice_id: str):
        """Change to a different voice"""
        if self.engine:
            try:
                voices = self.engine.getProperty('voices')
                for voice in voices:
                    if voice_id in voice.id or voice_id in voice.name:
                        self.engine.setProperty('voice', voice.id)
                        return True
                return False
            except Exception as e:
                print(f"Error changing voice: {e}")
                return False
        return False
    
    def get_available_voices(self):
        """Get list of available voices"""
        if self.engine:
            try:
                voices = self.engine.getProperty('voices')
                return [(voice.id, voice.name) for voice in voices]
            except Exception as e:
                print(f"Error getting voices: {e}")
                return []
        return []
    
    def is_available(self) -> bool:
        """Check if TTS is available"""
        return self.engine is not None
