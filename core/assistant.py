"""
Main assistant module for Mini Jarvis
Coordinates all components and manages the voice assistant workflow
"""

import threading
import time
from typing import Optional, Callable
from core.speech import SpeechRecognizer
from core.tts import TTSManager
from core.commands import CommandParser
from core.sounds import SoundManager
from config import Config

class MiniJarvis:
    """Main Mini Jarvis voice assistant class"""
    
    def __init__(self):
        # Initialize core components
        self.speech_recognizer = SpeechRecognizer()
        self.tts_manager = TTSManager()
        self.command_parser = CommandParser()
        self.sound_manager = SoundManager()
        
        # State management
        self.is_running = False
        self.is_listening = False
        self.is_hotword_listening = False
        self.current_command = None
        self.needs_site_selection = False
        self.media_title = None
        
        # Callbacks for UI updates
        self.status_callback: Optional[Callable[[str], None]] = None
        self.response_callback: Optional[Callable[[str], None]] = None
        self.site_selection_callback: Optional[Callable[[str, list], None]] = None
        
        # Threading
        self.assistant_thread = None
    
    def start(self):
        """Start the Mini Jarvis assistant"""
        if self.is_running:
            return
        
        self.is_running = True
        self.assistant_thread = threading.Thread(target=self._run_assistant, daemon=True)
        self.assistant_thread.start()
        
        # Play startup sound
        self.sound_manager.play_ding()
        
        # Speak welcome message
        welcome_msg = "Hello! I'm Mini Jarvis, your personal voice assistant. How can I help you today?"
        self.tts_manager.speak(welcome_msg)
        
        if self.status_callback:
            self.status_callback("Mini Jarvis is ready!")
    
    def stop(self):
        """Stop the Mini Jarvis assistant"""
        self.is_running = False
        self.is_listening = False
        
        # Stop speech recognition
        self.speech_recognizer.stop_listening()
        
        # Stop TTS
        self.tts_manager.stop()
        
        if self.status_callback:
            self.status_callback("Mini Jarvis stopped")
    
    def start_listening(self):
        """Start listening for voice commands"""
        if not self.is_running or self.is_listening:
            return
        
        self.is_listening = True
        
        if self.status_callback:
            self.status_callback("Listening...")
        
        # Start speech recognition
        self.speech_recognizer.start_listening(self._on_voice_command)
    
    def stop_listening(self):
        """Stop listening for voice commands"""
        self.is_listening = False
        self.speech_recognizer.stop_listening()
        
        if self.status_callback:
            self.status_callback("Not listening")
    
    def _run_assistant(self):
        """Main assistant loop"""
        while self.is_running:
            try:
                # Main loop logic here
                time.sleep(0.1)
            except Exception as e:
                print(f"Assistant error: {e}")
                time.sleep(1)
    
    def _on_voice_command(self, command: str):
        """Handle incoming voice command"""
        if not self.is_running:
            return
        
        self.current_command = command
        
        if self.status_callback:
            self.status_callback("Processing...")
        
        # Play processing sound
        self.sound_manager.play_beep()
        
        # Parse and execute command
        try:
            response, needs_site_selection = self.command_parser.parse_command(command)
            
            if needs_site_selection:
                # Handle site selection flow
                self._handle_site_selection(command)
            else:
                # Normal command response
                self._handle_command_response(response)
                
        except Exception as e:
            print(f"Command processing error: {e}")
            error_msg = "Sorry, I encountered an error while processing that command."
            self._handle_command_response(error_msg)
    
    def _handle_site_selection(self, command: str):
        """Handle site selection for play commands"""
        # Extract media title
        self.media_title = self.command_parser.extract_media_title(command)
        
        if not self.media_title:
            self._handle_command_response("I didn't understand what you want to play.")
            return
        
        # Set flag for site selection
        self.needs_site_selection = True
        
        # Speak the question
        question = f"Which site would you like me to search for '{self.media_title}'? I can use YouTube, AllManga, MyAnimeList, or Crunchyroll."
        self.tts_manager.speak(question)
        
        if self.status_callback:
            self.status_callback("Awaiting site selection...")
        
        # Trigger site selection UI
        if self.site_selection_callback:
            from integrations.media import MediaManager
            media_manager = MediaManager()
            site_options = media_manager.get_site_options()
            self.site_selection_callback(self.media_title, site_options)
    
    def _handle_command_response(self, response: str):
        """Handle command response"""
        # Update UI
        if self.response_callback:
            self.response_callback(response)
        
        if self.status_callback:
            self.status_callback("Speaking response...")
        
        # Speak the response
        self.tts_manager.speak(response)
        
        # Play completion sound
        self.sound_manager.play_ding()
        
        if self.status_callback:
            self.status_callback("Ready for next command")
    
    def select_site(self, site: str):
        """Handle site selection from UI"""
        if not self.needs_site_selection or not self.media_title:
            return
        
        # Reset flags
        self.needs_site_selection = False
        
        if self.status_callback:
            self.status_callback("Searching...")
        
        # Execute the play command with selected site
        try:
            from integrations.media import MediaManager
            media_manager = MediaManager()
            
            if site == 'youtube.com':
                success = media_manager.open_youtube_video(self.media_title)
            else:
                success = media_manager.open_site_result(site, self.media_title)
            
            if success:
                site_name = media_manager.get_site_display_name(site)
                response = f"Searching for '{self.media_title}' on {site_name} and opening the results!"
            else:
                response = f"Sorry, I couldn't open {site} right now."
            
            self._handle_command_response(response)
            
        except Exception as e:
            print(f"Site selection error: {e}")
            error_msg = f"Sorry, I encountered an error while opening {site}."
            self._handle_command_response(error_msg)
        
        # Clear media title
        self.media_title = None
    
    def cancel_site_selection(self):
        """Cancel site selection"""
        if self.needs_site_selection:
            self.needs_site_selection = False
            self.media_title = None
            
            if self.status_callback:
                self.status_callback("Site selection canceled")
            
            # Speak cancellation
            self.tts_manager.speak("Site selection canceled. What else can I help you with?")
    
    def set_callbacks(self, status_callback=None, response_callback=None, site_selection_callback=None):
        """Set UI callback functions"""
        self.status_callback = status_callback
        self.response_callback = response_callback
        self.site_selection_callback = site_selection_callback
    
    def get_status(self) -> dict:
        """Get current assistant status"""
        return {
            'is_running': self.is_running,
            'is_listening': self.is_listening,
            'current_command': self.current_command,
            'needs_site_selection': self.needs_site_selection,
            'media_title': self.media_title,
            'speech_available': self.speech_recognizer.is_available(),
            'tts_available': self.tts_manager.is_available()
        }
    
    def reset_media_count(self):
        """Reset media open count"""
        self.command_parser.action_manager.reset_media_count()
