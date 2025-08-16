"""
Configuration module for Mini Jarvis
Loads settings from environment variables with sensible defaults
"""

import os
from typing import List, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for Mini Jarvis settings"""
    
    # API Keys
    OPENAI_API_KEY: Optional[str] = os.getenv('OPENAI_API_KEY')
    HUGGINGFACE_API_KEY: Optional[str] = os.getenv('HUGGINGFACE_API_KEY')
    OPENWEATHER_API_KEY: Optional[str] = os.getenv('OPENWEATHER_API_KEY')
    YOUTUBE_API_KEY: Optional[str] = os.getenv('YOUTUBE_API_KEY')
    
    # Media Sites Configuration
    MEDIA_SITES: List[str] = os.getenv('MEDIA_SITES', 'youtube.com,allmanga.com,myanimelist.net,crunchyroll.com').split(',')
    MEDIA_DEFAULT_SITE: str = os.getenv('MEDIA_DEFAULT_SITE', '')
    AUTO_USE_LAST_SITE: bool = os.getenv('AUTO_USE_LAST_SITE', 'true').lower() == 'true'
    SITE_SELECTION_VOICE_TIMEOUT: int = int(os.getenv('SITE_SELECTION_VOICE_TIMEOUT', '7'))
    MEDIA_OPEN_COUNT_LIMIT: int = int(os.getenv('MEDIA_OPEN_COUNT_LIMIT', '1'))
    
    # Assistant Settings
    HOTWORD_ENABLED: bool = os.getenv('HOTWORD_ENABLED', 'false').lower() == 'true'
    HOTWORD_PHRASE: str = os.getenv('HOTWORD_PHRASE', 'hey_jarvis')
    HOTWORD_ALTERNATIVES: List[str] = os.getenv('HOTWORD_ALTERNATIVES', 'hey_jarvis,jarvis,computer,assistant').split(',')
    LISTENING_TIMEOUT: int = int(os.getenv('LISTENING_TIMEOUT', '5'))
    PROCESSING_TIMEOUT: int = int(os.getenv('PROCESSING_TIMEOUT', '10'))
    
    # TTS Settings
    TTS_VOICE_RATE: int = int(os.getenv('TTS_VOICE_RATE', '150'))
    TTS_VOICE_VOLUME: float = float(os.getenv('TTS_VOICE_VOLUME', '0.8'))
    
    # Offline Mode
    OFFLINE_MODE: bool = os.getenv('OFFLINE_MODE', 'false').lower() == 'true'
    
    # Site templates for search URLs
    SITE_TEMPLATES = {
        'youtube.com': 'https://www.youtube.com/results?search_query={q}',
        'allmanga.com': 'https://www.google.com/search?q=site:allmanga.com+{q}',
        'myanimelist.net': 'https://myanimelist.net/search/all?q={q}',
        'crunchyroll.com': 'https://www.crunchyroll.com/search?q={q}'
    }
    
    # Site synonyms for voice recognition
    SITE_SYNONYMS = {
        'youtube.com': ['youtube', 'yt', 'tube'],
        'allmanga.com': ['allmanga', 'manga', 'all manga'],
        'myanimelist.net': ['myanimelist', 'mal', 'anime list'],
        'crunchyroll.com': ['crunchyroll', 'crunchy', 'roll']
    }
    
    @classmethod
    def get_site_template(cls, site: str) -> str:
        """Get search template for a site, fallback to Google site search"""
        if site in cls.SITE_TEMPLATES:
            return cls.SITE_TEMPLATES[site]
        return f'https://www.google.com/search?q=site:{site}+{{q}}'
    
    @classmethod
    def normalize_site(cls, user_text: str) -> Optional[str]:
        """Map spoken site name to domain"""
        user_text = user_text.lower().strip()
        
        # Direct domain match
        if user_text in cls.MEDIA_SITES:
            return user_text
            
        # Synonym match
        for domain, synonyms in cls.SITE_SYNONYMS.items():
            if user_text in synonyms:
                return domain
                
        return None
