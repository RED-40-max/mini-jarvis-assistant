"""
Actions module for Mini Jarvis
Handles all command actions and operations
"""

import webbrowser
import datetime
import re
from typing import Optional, Tuple
from integrations.weather import WeatherManager
from integrations.media import MediaManager
from core.chatbot import ChatbotManager

class ActionManager:
    """Manages all command actions and operations"""
    
    def __init__(self):
        self.weather_manager = WeatherManager()
        self.media_manager = MediaManager()
        self.chatbot_manager = ChatbotManager()
    
    def open_youtube(self) -> str:
        """Open YouTube in browser"""
        try:
            webbrowser.open('https://www.youtube.com')
            return "Opening YouTube for you!"
        except Exception as e:
            print(f"Error opening YouTube: {e}")
            return "Sorry, I couldn't open YouTube right now."
    
    def open_google(self) -> str:
        """Open Google in browser"""
        try:
            webbrowser.open('https://www.google.com')
            return "Opening Google for you!"
        except Exception as e:
            print(f"Error opening Google: {e}")
            return "Sorry, I couldn't open Google right now."
    
    def get_current_time(self) -> str:
        """Get current time and date"""
        now = datetime.datetime.now()
        time_str = now.strftime("%I:%M %p")
        date_str = now.strftime("%A, %B %d, %Y")
        return f"The current time is {time_str} on {date_str}."
    
    def get_weather(self, city: str = "London") -> str:
        """Get weather information"""
        return self.weather_manager.get_weather(city)
    
    def tell_joke(self) -> str:
        """Tell a random joke"""
        return self.chatbot_manager.get_joke()
    
    def get_movie_recommendations(self) -> str:
        """Get movie recommendations"""
        recommendations = self.media_manager.get_recommendations('movie')
        response = "Here are some great movies I recommend:\n"
        for i, rec in enumerate(recommendations[:3], 1):
            response += f"{i}. {rec}\n"
        response += "Would you like me to open a movie recommendation site?"
        return response
    
    def get_anime_recommendations(self) -> str:
        """Get anime recommendations"""
        recommendations = self.media_manager.get_recommendations('anime')
        response = "Here are some amazing anime I recommend:\n"
        for i, rec in enumerate(recommendations[:3], 1):
            response += f"{i}. {rec}\n"
        response += "Would you like me to open an anime recommendation site?"
        return response
    
    def open_recommendation_site(self, media_type: str) -> str:
        """Open recommendation site for movies or anime"""
        try:
            self.media_manager.open_recommendation_site(media_type)
            return f"Opening {media_type} recommendations for you!"
        except Exception as e:
            print(f"Error opening recommendation site: {e}")
            return f"Sorry, I couldn't open the {media_type} recommendation site."
    
    def play_media(self, title: str, media_type: str = None, site: str = None) -> str:
        """Handle play media command with site selection"""
        # Check if site is already specified
        if site:
            return self._play_on_specific_site(title, site)
        
        # Check if we should skip site prompt
        if self.media_manager.should_skip_site_prompt(title):
            site = self.media_manager.last_used_site
            return self._play_on_specific_site(title, site)
        
        # Return special response indicating site selection needed
        return f"Which site would you like me to search for '{title}'? I can use YouTube, AllManga, MyAnimeList, or Crunchyroll."
    
    def _play_on_specific_site(self, title: str, site: str) -> str:
        """Play media on a specific site"""
        if not self.media_manager.is_site_available(site):
            return f"Sorry, I don't know how to search on {site}."
        
        # Special handling for YouTube
        if site == 'youtube.com':
            success = self.media_manager.open_youtube_video(title)
        else:
            success = self.media_manager.open_site_result(site, title)
        
        if success:
            site_name = self.media_manager.get_site_display_name(site)
            return f"Searching for '{title}' on {site_name} and opening the results!"
        else:
            return f"Sorry, I couldn't open {site} right now."
    
    def handle_play_command(self, command: str) -> Tuple[str, bool]:
        """Parse and handle play command with site selection"""
        # Pattern: "play <title> (movie|anime)" or "play <title> on <site>"
        play_pattern = r'play\s+(?P<title>.+?)(?:\s+(movie|anime))?(?:\s+on\s+(?P<site>[\w\.\-]+))?$'
        
        match = re.match(play_pattern, command, re.IGNORECASE)
        if not match:
            return "I didn't understand the play command. Try saying 'play [title]' or 'play [title] on [site]'.", False
        
        title = match.group('title').strip()
        media_type = match.group(2) if match.group(2) else None
        site = match.group('site') if match.group('site') else None
        
        # Normalize site if provided
        if site:
            normalized_site = self.media_manager.normalize_site(site)
            if not normalized_site:
                return f"Sorry, I don't recognize '{site}' as a valid site.", False
            site = normalized_site
        
        # Handle the play command
        if site:
            response = self._play_on_specific_site(title, site)
            return response, False
        else:
            response = self.play_media(title, media_type)
            return response, True  # Indicates site selection needed
    
    def get_chatbot_response(self, message: str) -> str:
        """Get response from chatbot"""
        return self.chatbot_manager.get_response(message)
    
    def reset_media_count(self):
        """Reset media open count"""
        self.media_manager.reset_open_count()
    
    def get_system_status(self) -> str:
        """Get system status information"""
        status = []
        
        # Check weather service
        if self.weather_manager.is_available():
            status.append("Weather service: Available")
        else:
            status.append("Weather service: Offline")
        
        # Check chatbot service
        if self.chatbot_manager.is_online_available():
            status.append("AI chatbot: Online")
        else:
            status.append("AI chatbot: Offline (local only)")
        
        # Check media sites
        available_sites = len(self.media_manager.media_sites)
        status.append(f"Media sites: {available_sites} available")
        
        return "\n".join(status)
