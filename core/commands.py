"""
Commands module for Mini Jarvis
Parses voice commands and routes them to appropriate actions
"""

import re
from typing import Optional, Tuple, Callable
from core.actions import ActionManager

class CommandParser:
    """Parses voice commands and routes them to actions"""
    
    def __init__(self):
        self.action_manager = ActionManager()
        self.command_patterns = self._build_command_patterns()
    
    def _build_command_patterns(self):
        """Build regex patterns for command recognition"""
        return [
            # Basic commands
            (r'\b(?:open|go to|launch)\s+(?:youtube|yt|tube)\b', self.action_manager.open_youtube),
            (r'\b(?:open|go to|launch)\s+(?:google|search)\b', self.action_manager.open_google),
            (r'\b(?:what\s+)?time\s+(?:is\s+)?it\b', self.action_manager.get_current_time),
            (r'\b(?:tell\s+me\s+)?(?:a\s+)?joke\b', self.action_manager.tell_joke),
            
            # Weather commands
            (r'\b(?:what\s+)?(?:is\s+)?(?:the\s+)?weather\b', lambda: self.action_manager.get_weather()),
            (r'\bweather\s+(?:in\s+)?(.+?)\b', lambda match: self.action_manager.get_weather(match.group(1))),
            
            # Media recommendations
            (r'\b(?:what\s+are\s+)?(?:good\s+)?movies\b', self.action_manager.get_movie_recommendations),
            (r'\b(?:what\s+are\s+)?(?:good\s+)?anime\b', self.action_manager.get_anime_recommendations),
            
            # Play commands (handled specially)
            (r'\bplay\s+(.+?)(?:\s+(?:movie|anime))?(?:\s+on\s+[\w\.\-]+)?$', self._handle_play_command),
            
            # Greeting and conversation
            (r'\b(?:hello|hi|hey|greetings)\b', lambda: self.action_manager.get_chatbot_response("hello")),
            (r'\b(?:bye|goodbye|see\s+you|farewell)\b', lambda: self.action_manager.get_chatbot_response("goodbye")),
            (r'\b(?:thanks?|thank\s+you|appreciate)\b', lambda: self.action_manager.get_chatbot_response("thanks")),
            
            # System commands
            (r'\b(?:system\s+)?status\b', self.action_manager.get_system_status),
            (r'\b(?:help|commands|what\s+can\s+you\s+do)\b', self._get_help_text),
        ]
    
    def parse_command(self, command: str) -> Tuple[str, bool]:
        """
        Parse a voice command and return response and whether site selection is needed
        
        Returns:
            Tuple[str, bool]: (response_text, needs_site_selection)
        """
        command = command.lower().strip()
        
        # Check for play command first (special handling)
        if command.startswith('play '):
            return self.action_manager.handle_play_command(command)
        
        # Check other command patterns
        for pattern, action in self.command_patterns:
            match = re.search(pattern, command, re.IGNORECASE)
            if match:
                try:
                    if callable(action):
                        if match.groups():
                            response = action(match)
                        else:
                            response = action()
                    else:
                        response = action
                    
                    return response, False
                except Exception as e:
                    print(f"Error executing command action: {e}")
                    return "Sorry, I encountered an error while processing that command.", False
        
        # No pattern matched, try chatbot
        try:
            response = self.action_manager.get_chatbot_response(command)
            return response, False
        except Exception as e:
            print(f"Chatbot error: {e}")
            return "I didn't understand that command. Try saying 'help' to see what I can do.", False
    
    def _handle_play_command(self, match) -> Tuple[str, bool]:
        """Handle play command with site selection"""
        title = match.group(1).strip()
        return self.action_manager.handle_play_command(f"play {title}")
    
    def _get_help_text(self) -> str:
        """Get help text with available commands"""
        help_text = """Here are the commands I understand:

🎵 Media & Entertainment:
• "Play [title]" - Search and play media
• "What are good movies?" - Get movie recommendations  
• "What are good anime?" - Get anime recommendations
• "Open YouTube" - Launch YouTube
• "Open Google" - Launch Google

🌤️ Information:
• "What time is it?" - Get current time
• "What's the weather?" - Check weather
• "Tell me a joke" - Hear a random joke

💬 Conversation:
• "Hello" / "Hi" - Greet me
• "Thanks" - Say thank you
• "Goodbye" - Say farewell

🔧 System:
• "Status" - Check system status
• "Help" - Show this help

You can also just chat with me naturally!"""
        
        return help_text
    
    def get_command_suggestions(self, partial_command: str) -> list:
        """Get command suggestions based on partial input"""
        suggestions = []
        partial = partial_command.lower()
        
        command_keywords = [
            "play", "open", "what", "time", "weather", "joke",
            "movies", "anime", "youtube", "google", "hello", "help"
        ]
        
        for keyword in command_keywords:
            if keyword.startswith(partial) or partial in keyword:
                suggestions.append(keyword)
        
        return suggestions[:5]  # Limit to 5 suggestions
    
    def is_play_command(self, command: str) -> bool:
        """Check if command is a play command"""
        return command.lower().strip().startswith('play ')
    
    def extract_media_title(self, command: str) -> Optional[str]:
        """Extract media title from play command"""
        if not self.is_play_command(command):
            return None
        
        # Remove "play" and clean up
        title = command.lower().replace('play', '').strip()
        
        # Remove common suffixes
        title = re.sub(r'\s+(?:movie|anime|on\s+[\w\.\-]+)$', '', title)
        
        return title.strip() if title else None
