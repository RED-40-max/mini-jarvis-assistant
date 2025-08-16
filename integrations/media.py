"""
Media integration module for Mini Jarvis
Handles site selection, search, and opening media sites
"""

import webbrowser
import urllib.parse
import time
from typing import Optional, List, Tuple
from config import Config

class MediaManager:
    """Manages media site operations and search functionality"""
    
    def __init__(self):
        self.media_sites = Config.MEDIA_SITES
        self.site_templates = Config.SITE_TEMPLATES
        self.site_synonyms = Config.SITE_SYNONYMS
        self.last_used_site = None
        self.last_use_time = 0
        self.open_count = 0
    
    def normalize_site(self, user_text: str) -> Optional[str]:
        """Map spoken site name to domain"""
        return Config.normalize_site(user_text)
    
    def build_search_url(self, site: str, title: str) -> str:
        """Build search URL for a site and title"""
        # URL encode the search query
        encoded_title = urllib.parse.quote(title)
        
        # Get template for the site
        template = Config.get_site_template(site)
        return template.format(q=encoded_title)
    
    def open_site_result(self, site: str, title: str) -> bool:
        """Open search results for a site and title"""
        try:
            # Check if we've opened too many sites
            if self.open_count >= Config.MEDIA_OPEN_COUNT_LIMIT:
                print(f"Reached media open limit: {Config.MEDIA_OPEN_COUNT_LIMIT}")
                return False
            
            # Build search URL
            search_url = self.build_search_url(site, title)
            
            # Open in browser
            webbrowser.open(search_url)
            
            # Update tracking
            self.last_used_site = site
            self.last_use_time = time.time()
            self.open_count += 1
            
            print(f"Opened {search_url}")
            return True
            
        except Exception as e:
            print(f"Error opening site: {e}")
            return False
    
    def open_youtube_video(self, title: str) -> bool:
        """Open YouTube video directly if API key is available"""
        if not Config.YOUTUBE_API_KEY:
            # Fall back to search results
            return self.open_site_result('youtube.com', title)
        
        try:
            # This would use YouTube Data API to find top result
            # For now, fall back to search
            print("YouTube API not fully implemented, using search fallback")
            return self.open_site_result('youtube.com', title)
        except Exception as e:
            print(f"YouTube API error: {e}")
            return self.open_site_result('youtube.com', title)
    
    def should_skip_site_prompt(self, title: str, site: str = None) -> bool:
        """Check if we should skip asking for site selection"""
        # If site is already specified, skip prompt
        if site:
            return True
        
        # If auto-use last site is enabled and recent
        if (Config.AUTO_USE_LAST_SITE and 
            self.last_used_site and 
            time.time() - self.last_use_time < 120):  # 2 minutes
            return True
        
        return False
    
    def get_site_options(self) -> List[Tuple[str, str]]:
        """Get list of available sites with display names"""
        site_options = []
        for site in self.media_sites:
            # Create a nice display name
            if site == 'youtube.com':
                display_name = 'YouTube'
            elif site == 'allmanga.com':
                display_name = 'AllManga'
            elif site == 'myanimelist.net':
                display_name = 'MyAnimeList'
            elif site == 'crunchyroll.com':
                display_name = 'Crunchyroll'
            else:
                display_name = site.replace('.com', '').replace('.net', '').title()
            
            site_options.append((site, display_name))
        
        return site_options
    
    def get_site_display_name(self, site: str) -> str:
        """Get display name for a site"""
        for domain, display in self.get_site_options():
            if domain == site:
                return display
        return site
    
    def reset_open_count(self):
        """Reset the open count (call periodically)"""
        self.open_count = 0
    
    def get_recommendations(self, media_type: str) -> List[str]:
        """Get offline recommendations for movies/anime"""
        if media_type == 'movie':
            return [
                "The Matrix (1999) - Sci-fi action classic",
                "Inception (2010) - Mind-bending thriller",
                "The Shawshank Redemption (1994) - Powerful drama",
                "Pulp Fiction (1994) - Tarantino masterpiece",
                "The Dark Knight (2008) - Superhero excellence"
            ]
        elif media_type == 'anime':
            return [
                "Spirited Away (2001) - Miyazaki magic",
                "Death Note (2006) - Psychological thriller",
                "Fullmetal Alchemist: Brotherhood (2009) - Epic adventure",
                "Attack on Titan (2013) - Intense action",
                "One Piece (1999) - Long-running adventure"
            ]
        else:
            return [
                "I have lots of recommendations! What genre interests you?",
                "There are so many great options out there!",
                "I'd be happy to suggest something specific if you tell me what you like!"
            ]
    
    def open_recommendation_site(self, media_type: str):
        """Open a recommendation site for the media type"""
        if media_type == 'movie':
            webbrowser.open('https://www.imdb.com/chart/top/')
        elif media_type == 'anime':
            webbrowser.open('https://myanimelist.net/topanime.php')
        else:
            webbrowser.open('https://www.google.com/search?q=best+movies+and+anime')
    
    def is_site_available(self, site: str) -> bool:
        """Check if a site is available"""
        return site in self.media_sites
