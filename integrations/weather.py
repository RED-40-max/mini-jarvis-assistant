"""
Weather integration module for Mini Jarvis
Provides weather information with online API and offline fallback
"""

import requests
import random
from typing import Optional, Dict, Any
from config import Config

class WeatherManager:
    """Manages weather information and API calls"""
    
    def __init__(self):
        self.api_key = Config.OPENWEATHER_API_KEY
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
        self.offline_responses = [
            "I can't check the weather right now, but I hope it's nice where you are!",
            "Weather service is offline. Maybe step outside and take a look?",
            "I can't access weather data, but I'm sure it's perfect for whatever you're doing!",
            "Weather unavailable. It's always a good day for coding though!",
            "I can't check the weather, but I bet it's beautiful outside!"
        ]
    
    def get_weather(self, city: str = "London") -> str:
        """Get current weather for a city"""
        if not self.api_key or Config.OFFLINE_MODE:
            return self._get_offline_weather()
        
        try:
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric'  # Use Celsius
            }
            
            response = requests.get(self.base_url, params=params, timeout=5)
            response.raise_for_status()
            
            data = response.json()
            return self._format_weather_data(data)
            
        except requests.exceptions.RequestException as e:
            print(f"Weather API error: {e}")
            return self._get_offline_weather()
        except Exception as e:
            print(f"Weather parsing error: {e}")
            return self._get_offline_weather()
    
    def _format_weather_data(self, data: Dict[str, Any]) -> str:
        """Format weather data into a readable string"""
        try:
            city_name = data.get('name', 'Unknown city')
            weather_desc = data.get('weather', [{}])[0].get('description', 'unknown')
            temp = data.get('main', {}).get('temp', 0)
            humidity = data.get('main', {}).get('humidity', 0)
            wind_speed = data.get('wind', {}).get('speed', 0)
            
            # Convert temperature to readable format
            temp_rounded = round(temp)
            temp_unit = "°C"
            
            # Convert wind speed to readable format
            wind_rounded = round(wind_speed * 3.6, 1)  # Convert m/s to km/h
            wind_unit = "km/h"
            
            weather_text = f"Current weather in {city_name}: {weather_desc.capitalize()}, "
            weather_text += f"{temp_rounded}{temp_unit}, {humidity}% humidity, "
            weather_text += f"wind {wind_rounded} {wind_unit}."
            
            return weather_text
            
        except Exception as e:
            print(f"Error formatting weather data: {e}")
            return "I got the weather data but had trouble reading it. Sorry!"
    
    def _get_offline_weather(self) -> str:
        """Get offline weather response"""
        return random.choice(self.offline_responses)
    
    def get_weather_by_coordinates(self, lat: float, lon: float) -> str:
        """Get weather by coordinates instead of city name"""
        if not self.api_key or Config.OFFLINE_MODE:
            return self._get_offline_weather()
        
        try:
            params = {
                'lat': lat,
                'lon': lon,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            response = requests.get(self.base_url, params=params, timeout=5)
            response.raise_for_status()
            
            data = response.json()
            return self._format_weather_data(data)
            
        except requests.exceptions.RequestException as e:
            print(f"Weather API error: {e}")
            return self._get_offline_weather()
        except Exception as e:
            print(f"Weather parsing error: {e}")
            return self._get_offline_weather()
    
    def is_available(self) -> bool:
        """Check if weather service is available"""
        return bool(self.api_key) and not Config.OFFLINE_MODE
    
    def get_weather_tips(self) -> str:
        """Get weather-related tips"""
        tips = [
            "Remember to check the weather before heading out!",
            "A sunny day is perfect for outdoor activities.",
            "Rainy days are great for staying in and coding.",
            "Don't forget your umbrella on cloudy days!",
            "Clear skies are perfect for stargazing tonight."
        ]
        return random.choice(tips)
