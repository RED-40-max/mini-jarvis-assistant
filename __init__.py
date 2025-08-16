"""
Mini Jarvis - Voice Assistant Package
"""

__version__ = "1.0.0"
__author__ = "Mini Jarvis Team"
__description__ = "A beginner-friendly voice-controlled AI assistant"

from .core.assistant import MiniJarvis
from .ui.gui import MiniJarvisGUI

__all__ = ['MiniJarvis', 'MiniJarvisGUI']
