# 🤖 Mini Jarvis - Voice Assistant

A beginner-friendly, voice-controlled AI assistant built in Python with a retro terminal-style GUI. Mini Jarvis can open websites, tell jokes, check weather, and help you find and play media content.

## ✨ Features

### 🎵 Media & Entertainment
- **Play Media**: "Play One Piece anime" → prompts for site selection
- **Site Selection**: Choose from YouTube, AllManga, MyAnimeList, Crunchyroll
- **Smart Routing**: "Play Spirited Away on Crunchyroll" skips prompt
- **Recommendations**: Get movie and anime suggestions

### 🌤️ Information & Utilities
- **Time & Date**: "What time is it?"
- **Weather**: "What's the weather?" (with offline fallback)
- **Web Access**: Open YouTube, Google, and other sites
- **Jokes**: "Tell me a joke"

### 💬 AI Conversation
- **Multiple Backends**: OpenAI, HuggingFace, or local fallback
- **Offline Mode**: Works without internet
- **Natural Language**: Chat naturally or use commands

### 🎨 User Interface
- **Retro Terminal Style**: Matrix-inspired green-on-black theme
- **Animated Listening**: Pulsing dot indicator
- **Site Selection Modal**: Beautiful buttons for media sites
- **Status Updates**: Real-time feedback

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Microphone access
- Speakers/headphones

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd mini_jarvis
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment** (optional)
   ```bash
   cp env_example.txt .env
   # Edit .env with your API keys
   ```

4. **Run Mini Jarvis**
   ```bash
   # GUI mode (default)
   python app.py
   
   # Command-line mode
   python app.py --cli
   ```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# API Keys (optional)
OPENAI_API_KEY=your_openai_api_key_here
HUGGINGFACE_API_KEY=your_hf_api_key_here
OPENWEATHER_API_KEY=your_openweather_api_key_here
YOUTUBE_API_KEY=your_youtube_api_key_here

# Media Sites Configuration
MEDIA_SITES=youtube.com,allmanga.com,myanimelist.net,crunchyroll.com
MEDIA_DEFAULT_SITE=
AUTO_USE_LAST_SITE=true
SITE_SELECTION_VOICE_TIMEOUT=7
MEDIA_OPEN_COUNT_LIMIT=1

# Assistant Settings
HOTWORD_ENABLED=false
HOTWORD_PHRASE=hey_mini_jarvis
LISTENING_TIMEOUT=5
PROCESSING_TIMEOUT=10

# TTS Settings
TTS_VOICE_RATE=150
TTS_VOICE_VOLUME=0.8

# Offline Mode
OFFLINE_MODE=false
```

### Media Sites

Add custom media sites by editing `config.py`:

```python
SITE_TEMPLATES = {
    'your-site.com': 'https://your-site.com/search?q={q}',
    # ... existing sites
}

SITE_SYNONYMS = {
    'your-site.com': ['yoursite', 'site'],
    # ... existing synonyms
}
```

## 🎯 Usage Examples

### Basic Commands
```
"Open YouTube"           → Opens YouTube in browser
"What time is it?"       → Gets current time and date
"Tell me a joke"         → Hears a random joke
"What's the weather?"    → Checks weather (with fallback)
```

### Media Commands
```
"Play One Piece anime"   → Prompts for site selection
"Play Spirited Away on Crunchyroll" → Direct search
"What are good movies?"  → Gets recommendations
"What are good anime?"   → Gets anime suggestions
```

### Conversation
```
"Hello"                  → Greets you
"Thanks"                 → Responds politely
"Goodbye"                → Says farewell
```

## 🏗️ Architecture

```
mini_jarvis/
├── app.py                 # Main entry point
├── ui/                    # GUI components
│   ├── gui.py            # Main interface
│   └── theme.py          # Styling and colors
├── core/                  # Core functionality
│   ├── assistant.py      # Main coordinator
│   ├── speech.py         # Voice recognition
│   ├── tts.py            # Text-to-speech
│   ├── sounds.py         # Audio cues
│   ├── commands.py       # Command parsing
│   ├── actions.py        # Action execution
│   └── chatbot.py        # AI conversation
├── integrations/          # External services
│   ├── openai_adapter.py # OpenAI integration
│   ├── hf_adapter.py     # HuggingFace integration
│   ├── weather.py        # Weather service
│   └── media.py          # Media site handling
├── config.py              # Configuration
├── requirements.txt       # Dependencies
└── README.md             # This file
```

## 🔍 Troubleshooting

### Common Issues

#### PyAudio Installation
**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

**Ubuntu/Debian:**
```bash
sudo apt-get install python3-pyaudio portaudio19-dev
pip install pyaudio
```

**Windows:**
```bash
pip install pyaudio
# If that fails, try:
pip install pipwin
pipwin install pyaudio
```

#### Microphone Not Working
1. Check system microphone permissions
2. Verify microphone is set as default input
3. Test with system voice recorder
4. Check `speech_recognition` installation

#### TTS Issues
1. Install system TTS voices
2. Check `pyttsx3` installation
3. Verify audio output is working

#### GUI Not Starting
1. Install tkinter: `sudo apt-get install python3-tk` (Ubuntu)
2. Check Python version compatibility
3. Try command-line mode: `python app.py --cli`

### Debug Mode

Run with verbose logging:
```bash
python -u app.py --cli 2>&1 | tee jarvis.log
```

## 🎨 Customization

### Themes
Edit `ui/theme.py` to change colors and fonts:

```python
COLORS = {
    'bg_primary': '#your_color',    # Background
    'text_primary': '#your_color',  # Text color
    # ... more colors
}
```

### Commands
Add new commands in `core/commands.py`:

```python
# Add to command_patterns
(r'\bnew\s+command\b', self.action_manager.new_action),
```

### Actions
Implement new actions in `core/actions.py`:

```python
def new_action(self) -> str:
    """New custom action"""
    return "Action completed!"
```

## 🚀 Advanced Features

### Hotword Activation
Enable in `.env`:
```env
HOTWORD_ENABLED=true
HOTWORD_PHRASE=hey_mini_jarvis
```

### Offline Mode
Force offline operation:
```env
OFFLINE_MODE=true
```

### Custom Media Sites
Add new sites with search templates and synonyms.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is open source. Feel free to use, modify, and distribute.

## 🙏 Acknowledgments

- **Speech Recognition**: Google Speech Recognition API
- **TTS**: pyttsx3 for offline text-to-speech
- **GUI**: tkinter for cross-platform interface
- **Audio**: simpleaudio for sound effects

## 📞 Support

- **Issues**: Create a GitHub issue
- **Questions**: Check the troubleshooting section
- **Features**: Submit enhancement requests

---

**Mini Jarvis** - Your personal voice assistant, ready to help! 🚀
