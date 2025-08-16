"""
Chatbot module for Mini Jarvis
Provides AI conversation capabilities with multiple backends
"""

import random
from typing import Optional, List
from config import Config

class LocalChatbot:
    """Simple local chatbot with predefined responses"""
    
    def __init__(self):
        self.responses = {
            'greeting': [
                "Hello! I'm Mini Jarvis, your personal assistant!",
                "Hi there! How can I help you today?",
                "Greetings! I'm ready to assist you!",
                "Hey! What can I do for you?"
            ],
            'farewell': [
                "Goodbye! Have a great day!",
                "See you later!",
                "Take care!",
                "Until next time!"
            ],
            'thanks': [
                "You're welcome!",
                "Glad I could help!",
                "Anytime!",
                "My pleasure!"
            ],
            'confused': [
                "I'm not sure I understood that. Could you rephrase?",
                "I didn't quite catch that. Can you say it differently?",
                "I'm still learning. Could you try again?",
                "I'm confused. What did you mean?"
            ],
            'jokes': [
                "Why don't scientists trust atoms? Because they make up everything!",
                "Why did the scarecrow win an award? He was outstanding in his field!",
                "What do you call a fake noodle? An impasta!",
                "Why did the math book look so sad? Because it had too many problems!",
                "What do you call a bear with no teeth? A gummy bear!",
                "Why don't eggs tell jokes? They'd crack each other up!",
                "What do you call a dinosaur that crashes his car? Tyrannosaurus wrecks!",
                "Why did the cookie go to the doctor? Because it was feeling crumbly!"
            ],
            'weather_fallback': [
                "I can't check the weather right now, but it's a beautiful day for coding!",
                "Weather service is offline, but I hope it's nice where you are!",
                "I can't access weather data, but maybe step outside and check?",
                "Weather unavailable, but I'm sure it's perfect for whatever you're doing!"
            ]
        }
    
    def get_response(self, message: str) -> str:
        """Get a response based on the input message"""
        message = message.lower()
        
        # Greeting patterns
        if any(word in message for word in ['hello', 'hi', 'hey', 'greetings']):
            return random.choice(self.responses['greeting'])
        
        # Farewell patterns
        if any(word in message for word in ['bye', 'goodbye', 'see you', 'farewell']):
            return random.choice(self.responses['farewell'])
        
        # Thanks patterns
        if any(word in message for word in ['thanks', 'thank you', 'appreciate']):
            return random.choice(self.responses['thanks'])
        
        # Joke patterns
        if any(word in message for word in ['joke', 'funny', 'humor', 'laugh']):
            return random.choice(self.responses['jokes'])
        
        # Weather fallback
        if 'weather' in message:
            return random.choice(self.responses['weather_fallback'])
        
        # Default response
        return random.choice(self.responses['confused'])

class OpenAIChatbot:
    """OpenAI-powered chatbot"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize OpenAI client"""
        try:
            import openai
            self.client = openai.OpenAI(api_key=self.api_key)
        except ImportError:
            print("OpenAI library not available")
            self.client = None
        except Exception as e:
            print(f"Failed to initialize OpenAI: {e}")
            self.client = None
    
    def get_response(self, message: str) -> str:
        """Get response from OpenAI"""
        if not self.client:
            return "OpenAI service not available"
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are Mini Jarvis, a helpful and friendly AI assistant. Keep responses concise and friendly."},
                    {"role": "user", "content": message}
                ],
                max_tokens=100,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"OpenAI error: {e}")
            return "Sorry, I'm having trouble connecting to my AI brain right now."

class HuggingFaceChatbot:
    """HuggingFace-powered chatbot"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.model = None
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize HuggingFace model"""
        try:
            from transformers import pipeline
            self.model = pipeline(
                "text-generation",
                model="microsoft/DialoGPT-medium",
                token=api_key
            )
        except ImportError:
            print("Transformers library not available")
            self.model = None
        except Exception as e:
            print(f"Failed to initialize HuggingFace: {e}")
            self.model = None
    
    def get_response(self, message: str) -> str:
        """Get response from HuggingFace"""
        if not self.model:
            return "HuggingFace service not available"
        
        try:
            response = self.model(message, max_length=100, pad_token_id=self.model.tokenizer.eos_token_id)
            return response[0]['generated_text'].replace(message, '').strip()
        except Exception as e:
            print(f"HuggingFace error: {e}")
            return "Sorry, my AI model is having issues right now."

class ChatbotManager:
    """Manages multiple chatbot backends"""
    
    def __init__(self):
        self.local_bot = LocalChatbot()
        self.openai_bot = None
        self.hf_bot = None
        self._initialize_backends()
    
    def _initialize_backends(self):
        """Initialize available chatbot backends"""
        # Initialize OpenAI if API key is available
        if Config.OPENAI_API_KEY:
            self.openai_bot = OpenAIChatbot(Config.OPENAI_API_KEY)
        
        # Initialize HuggingFace if API key is available
        if Config.HUGGINGFACE_API_KEY:
            self.hf_bot = HuggingFaceChatbot(Config.HUGGINGFACE_API_KEY)
    
    def get_response(self, message: str, prefer_online: bool = True) -> str:
        """Get response from best available chatbot"""
        # Try online backends first if preferred
        if prefer_online and not Config.OFFLINE_MODE:
            if self.openai_bot:
                try:
                    return self.openai_bot.get_response(message)
                except Exception as e:
                    print(f"OpenAI failed, falling back: {e}")
            
            if self.hf_bot:
                try:
                    return self.hf_bot.get_response(message)
                except Exception as e:
                    print(f"HuggingFace failed, falling back: {e}")
        
        # Fall back to local chatbot
        return self.local_bot.get_response(message)
    
    def get_joke(self) -> str:
        """Get a random joke"""
        return self.local_bot.get_response("tell me a joke")
    
    def is_online_available(self) -> bool:
        """Check if online chatbots are available"""
        return (self.openai_bot is not None or self.hf_bot is not None) and not Config.OFFLINE_MODE
