"""
HuggingFace integration adapter for Mini Jarvis
Provides AI conversation capabilities using HuggingFace models
"""

from typing import Optional, Dict, Any
from config import Config

class HuggingFaceAdapter:
    """HuggingFace API adapter for Mini Jarvis"""
    
    def __init__(self):
        self.api_key = Config.HUGGINGFACE_API_KEY
        self.model = None
        self.tokenizer = None
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize HuggingFace model"""
        if not self.api_key:
            print("HuggingFace API key not configured")
            return
        
        try:
            # Try to import transformers
            from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
            
            # Initialize text generation pipeline
            self.model = pipeline(
                "text-generation",
                model="microsoft/DialoGPT-medium",
                token=self.api_key,
                device=-1  # Use CPU for compatibility
            )
            
            print("HuggingFace model initialized successfully")
            
        except ImportError:
            print("Transformers library not available. Install with: pip install transformers torch")
            self.model = None
        except Exception as e:
            print(f"Failed to initialize HuggingFace model: {e}")
            self.model = None
    
    def get_response(self, message: str, context: str = None) -> Optional[str]:
        """Get AI response from HuggingFace model"""
        if not self.model:
            return None
        
        try:
            # Prepare input text
            if context:
                input_text = f"{context} User: {message}"
            else:
                input_text = f"User: {message}"
            
            # Generate response
            response = self.model(
                input_text,
                max_length=100,
                pad_token_id=self.model.tokenizer.eos_token_id,
                do_sample=True,
                temperature=0.7,
                top_p=0.9,
                repetition_penalty=1.2
            )
            
            # Extract generated text
            generated_text = response[0]['generated_text']
            
            # Clean up the response
            # Remove the input text and clean up formatting
            response_text = generated_text.replace(input_text, '').strip()
            
            # Clean up common artifacts
            response_text = response_text.replace('Assistant:', '').strip()
            response_text = response_text.replace('User:', '').strip()
            
            # Limit response length
            if len(response_text) > 150:
                response_text = response_text[:150].rsplit(' ', 1)[0] + '...'
            
            return response_text if response_text else "I'm not sure how to respond to that."
            
        except Exception as e:
            print(f"HuggingFace response error: {e}")
            return None
    
    def get_chat_response(self, conversation_history: list) -> Optional[str]:
        """Get response based on conversation history"""
        if not self.model:
            return None
        
        try:
            # Build conversation context
            context = ""
            for turn in conversation_history[-3:]:  # Last 3 turns
                context += f"{turn['role']}: {turn['content']}\n"
            
            # Get user's last message
            if conversation_history:
                last_message = conversation_history[-1]['content']
            else:
                return "Hello! How can I help you today?"
            
            # Generate response
            response = self.get_response(last_message, context)
            return response
            
        except Exception as e:
            print(f"HuggingFace chat response error: {e}")
            return None
    
    def get_weather_response(self, weather_data: str) -> Optional[str]:
        """Get AI-enhanced weather response"""
        if not self.model:
            return None
        
        try:
            system_prompt = "You are Mini Jarvis, a helpful weather assistant. Provide friendly weather information."
            context = f"{system_prompt}\nWeather data: {weather_data}\nAssistant:"
            
            response = self.model(
                context,
                max_length=80,
                pad_token_id=self.model.tokenizer.eos_token_id,
                do_sample=True,
                temperature=0.6
            )
            
            generated_text = response[0]['generated_text']
            response_text = generated_text.replace(context, '').strip()
            
            return response_text if response_text else "Here's the weather information for you!"
            
        except Exception as e:
            print(f"HuggingFace weather response error: {e}")
            return None
    
    def get_media_recommendation(self, media_type: str, genre: str = None) -> Optional[str]:
        """Get AI-generated media recommendations"""
        if not self.model:
            return None
        
        try:
            prompt = f"Recommend 3 {media_type}"
            if genre:
                prompt += f" in the {genre} genre"
            prompt += " with brief descriptions:"
            
            response = self.model(
                prompt,
                max_length=150,
                pad_token_id=self.model.tokenizer.eos_token_id,
                do_sample=True,
                temperature=0.8
            )
            
            generated_text = response[0]['generated_text']
            response_text = generated_text.replace(prompt, '').strip()
            
            return response_text if response_text else f"Here are some great {media_type} recommendations!"
            
        except Exception as e:
            print(f"HuggingFace media recommendation error: {e}")
            return None
    
    def is_available(self) -> bool:
        """Check if HuggingFace service is available"""
        return self.model is not None and self.api_key is not None
    
    def get_model_info(self) -> Dict[str, Any]:
        """Get model information"""
        if not self.model:
            return {"error": "Model not initialized"}
        
        try:
            return {
                "service": "HuggingFace",
                "model": "microsoft/DialoGPT-medium",
                "status": "available",
                "type": "text-generation"
            }
        except Exception as e:
            return {"error": str(e)}
    
    def cleanup(self):
        """Clean up resources"""
        if self.model:
            try:
                del self.model
                self.model = None
            except Exception as e:
                print(f"Error cleaning up HuggingFace model: {e}")
