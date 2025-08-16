"""
OpenAI integration adapter for Mini Jarvis
Provides AI conversation capabilities using OpenAI's API
"""

import openai
from typing import Optional
from config import Config

class OpenAIAdapter:
    """OpenAI API adapter for Mini Jarvis"""
    
    def __init__(self):
        self.client = None
        self.api_key = Config.OPENAI_API_KEY
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize OpenAI client"""
        if not self.api_key:
            print("OpenAI API key not configured")
            return
        
        try:
            self.client = openai.OpenAI(api_key=self.api_key)
            print("OpenAI client initialized successfully")
        except Exception as e:
            print(f"Failed to initialize OpenAI client: {e}")
            self.client = None
    
    def get_response(self, message: str, system_prompt: str = None) -> Optional[str]:
        """Get AI response from OpenAI"""
        if not self.client:
            return None
        
        try:
            # Default system prompt
            if not system_prompt:
                system_prompt = """You are Mini Jarvis, a helpful and friendly AI voice assistant. 
                Keep responses concise, conversational, and helpful. You can help with tasks, answer questions, 
                and engage in friendly conversation."""
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": message}
                ],
                max_tokens=150,
                temperature=0.7,
                timeout=10
            )
            
            return response.choices[0].message.content.strip()
            
        except openai.RateLimitError:
            print("OpenAI rate limit exceeded")
            return "I'm getting too many requests right now. Please try again in a moment."
        except openai.APITimeoutError:
            print("OpenAI API timeout")
            return "I'm taking too long to respond. Please try again."
        except openai.APIError as e:
            print(f"OpenAI API error: {e}")
            return "I'm having trouble connecting to my AI brain right now."
        except Exception as e:
            print(f"OpenAI unexpected error: {e}")
            return None
    
    def get_weather_response(self, weather_data: str) -> Optional[str]:
        """Get AI-enhanced weather response"""
        if not self.client:
            return None
        
        try:
            system_prompt = """You are Mini Jarvis, a helpful weather assistant. 
            Given weather data, provide a friendly, conversational response that includes 
            the weather information and maybe a helpful tip or observation. Keep it under 100 words."""
            
            user_message = f"Here's the weather data: {weather_data}. Give me a friendly response."
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=100,
                temperature=0.6,
                timeout=8
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"OpenAI weather response error: {e}")
            return None
    
    def get_media_recommendation(self, media_type: str, genre: str = None) -> Optional[str]:
        """Get AI-generated media recommendations"""
        if not self.client:
            return None
        
        try:
            system_prompt = f"""You are Mini Jarvis, a helpful media recommendation assistant. 
            Provide 3-5 {media_type} recommendations. Include title, year, and brief description. 
            Format as a numbered list. Keep each description under 20 words."""
            
            user_message = f"Recommend some {media_type}"
            if genre:
                user_message += f" in the {genre} genre"
            user_message += "."
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.8,
                timeout=10
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"OpenAI media recommendation error: {e}")
            return None
    
    def is_available(self) -> bool:
        """Check if OpenAI service is available"""
        return self.client is not None and self.api_key is not None
    
    def get_usage_info(self) -> dict:
        """Get API usage information"""
        if not self.client:
            return {"error": "Client not initialized"}
        
        try:
            # This would require additional API calls to get usage
            # For now, return basic info
            return {
                "service": "OpenAI",
                "status": "available",
                "model": "gpt-3.5-turbo"
            }
        except Exception as e:
            return {"error": str(e)}
