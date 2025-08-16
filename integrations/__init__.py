"""
External service integrations for Mini Jarvis
"""

from .weather import WeatherManager
from .media import MediaManager
from .openai_adapter import OpenAIAdapter
from .hf_adapter import HuggingFaceAdapter

__all__ = [
    'WeatherManager',
    'MediaManager', 
    'OpenAIAdapter',
    'HuggingFaceAdapter'
]
