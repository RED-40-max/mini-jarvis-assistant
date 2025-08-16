"""
Speech recognition module for Mini Jarvis
Handles voice input and command recognition
"""

import speech_recognition as sr
import threading
import time
from typing import Optional, Callable
from config import Config

class SpeechRecognizer:
    """Handles speech recognition and voice input"""
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = None
        self.is_listening = False
        self.listen_thread = None
        self.callback = None
        self._initialize_microphone()
    
    def _initialize_microphone(self):
        """Initialize microphone for speech recognition"""
        try:
            self.microphone = sr.Microphone()
            
            # Adjust for ambient noise
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                
            print("Microphone initialized successfully")
        except Exception as e:
            print(f"Failed to initialize microphone: {e}")
            self.microphone = None
    
    def listen_once(self, timeout: int = None) -> Optional[str]:
        """Listen for a single voice command"""
        if not self.microphone:
            print("Microphone not available")
            return None
        
        timeout = timeout or Config.LISTENING_TIMEOUT
        
        try:
            with self.microphone as source:
                print("Listening...")
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=10)
                
            print("Processing speech...")
            text = self.recognizer.recognize_google(audio)
            print(f"Recognized: {text}")
            return text.lower()
            
        except sr.WaitTimeoutError:
            print("No speech detected within timeout")
            return None
        except sr.UnknownValueError:
            print("Could not understand speech")
            return None
        except sr.RequestError as e:
            print(f"Speech recognition service error: {e}")
            return None
        except Exception as e:
            print(f"Speech recognition error: {e}")
            return None
    
    def start_listening(self, callback: Callable[[str], None]):
        """Start continuous listening for voice commands"""
        if self.is_listening:
            return
        
        self.callback = callback
        self.is_listening = True
        self.listen_thread = threading.Thread(target=self._listen_loop, daemon=True)
        self.listen_thread.start()
    
    def stop_listening(self):
        """Stop continuous listening"""
        self.is_listening = False
        if self.listen_thread:
            self.listen_thread.join(timeout=1)
    
    def _listen_loop(self):
        """Continuous listening loop"""
        while self.is_listening:
            try:
                text = self.listen_once()
                if text and self.callback:
                    self.callback(text)
                time.sleep(0.1)  # Small delay to prevent CPU spinning
            except Exception as e:
                print(f"Error in listen loop: {e}")
                time.sleep(1)
    
    def listen_for_site_selection(self, timeout: int = None) -> Optional[str]:
        """Listen specifically for site selection with shorter timeout"""
        timeout = timeout or Config.SITE_SELECTION_VOICE_TIMEOUT
        
        if not self.microphone:
            return None
        
        try:
            with self.microphone as source:
                print("Listening for site selection...")
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=5)
                
            print("Processing site selection...")
            text = self.recognizer.recognize_google(audio)
            print(f"Site selection: {text}")
            return text.lower()
            
        except sr.WaitTimeoutError:
            print("No site selection within timeout")
            return None
        except sr.UnknownValueError:
            print("Could not understand site selection")
            return None
        except Exception as e:
            print(f"Site selection error: {e}")
            return None
    
    def detect_hotword(self, text: str) -> bool:
        """Check if the given text contains a hotword"""
        if not Config.HOTWORD_ENABLED:
            return False
        
        text_lower = text.lower().strip()
        
        # Check primary hotword phrase
        if Config.HOTWORD_PHRASE.lower() in text_lower:
            return True
        
        # Check alternative hotwords
        for hotword in Config.HOTWORD_ALTERNATIVES:
            if hotword.lower() in text_lower:
                return True
        
        return False
    
    def listen_for_hotword(self, timeout: int = None) -> Optional[str]:
        """Listen specifically for hotword activation"""
        if not Config.HOTWORD_ENABLED:
            return None
        
        timeout = timeout or Config.LISTENING_TIMEOUT
        
        if not self.microphone:
            return None
        
        try:
            with self.microphone as source:
                print("Listening for hotword...")
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=3)
                
            print("Processing hotword...")
            text = self.recognizer.recognize_google(audio)
            print(f"Hotword detected: {text}")
            return text.lower()
            
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return None
        except Exception as e:
            print(f"Hotword detection error: {e}")
            return None
    
    def is_available(self) -> bool:
        """Check if speech recognition is available"""
        return self.microphone is not None
    
    def get_microphone_info(self) -> dict:
        """Get information about available microphones"""
        try:
            mic_list = sr.Microphone.list_microphone_names()
            return {
                'available_mics': mic_list,
                'current_mic': self.microphone.device_index if self.microphone else None,
                'is_available': self.is_available()
            }
        except Exception as e:
            return {
                'error': str(e),
                'is_available': False
            }
