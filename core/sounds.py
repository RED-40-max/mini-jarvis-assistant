"""
Audio sounds and cues for Mini Jarvis
Generates beeps and handles audio feedback
"""

import os
import wave
import struct
import math
from typing import Optional
import simpleaudio as sa

class SoundManager:
    """Manages audio cues and sound effects"""
    
    def __init__(self, assets_dir: str = "assets"):
        self.assets_dir = assets_dir
        self.ding_sound: Optional[bytes] = None
        self.beep_sound: Optional[bytes] = None
        self._load_sounds()
    
    def _load_sounds(self):
        """Load or generate sound files"""
        # Try to load existing sounds
        ding_path = os.path.join(self.assets_dir, "ding.wav")
        beep_path = os.path.join(self.assets_dir, "beep.wav")
        
        if os.path.exists(ding_path):
            self.ding_sound = self._load_wav(ding_path)
        else:
            self.ding_sound = self._generate_ding()
            self._save_wav(self.ding_sound, ding_path)
            
        if os.path.exists(beep_path):
            self.beep_sound = self._load_wav(beep_path)
        else:
            self.beep_sound = self._generate_beep()
            self._save_wav(self.beep_sound, beep_path)
    
    def _generate_ding(self, frequency: int = 800, duration: float = 0.3) -> bytes:
        """Generate a pleasant ding sound"""
        sample_rate = 44100
        samples = int(sample_rate * duration)
        
        # Generate sine wave with fade in/out
        audio_data = []
        for i in range(samples):
            # Apply fade in/out envelope
            envelope = 1.0
            if i < sample_rate * 0.05:  # Fade in
                envelope = i / (sample_rate * 0.05)
            elif i > samples - sample_rate * 0.05:  # Fade out
                envelope = (samples - i) / (sample_rate * 0.05)
            
            # Generate sine wave
            sample = math.sin(2 * math.pi * frequency * i / sample_rate)
            sample = int(sample * 32767 * envelope * 0.3)  # Scale and apply envelope
            audio_data.append(struct.pack('<h', sample))
        
        return b''.join(audio_data)
    
    def _generate_beep(self, frequency: int = 1000, duration: float = 0.1) -> bytes:
        """Generate a short beep sound"""
        sample_rate = 44100
        samples = int(sample_rate * duration)
        
        audio_data = []
        for i in range(samples):
            sample = math.sin(2 * math.pi * frequency * i / sample_rate)
            sample = int(sample * 32767 * 0.2)  # Scale down volume
            audio_data.append(struct.pack('<h', sample))
        
        return b''.join(audio_data)
    
    def _load_wav(self, file_path: str) -> bytes:
        """Load WAV file and return raw audio data"""
        with wave.open(file_path, 'rb') as wav_file:
            frames = wav_file.readframes(wav_file.getnframes())
            return frames
    
    def _save_wav(self, audio_data: bytes, file_path: str):
        """Save raw audio data as WAV file"""
        os.makedirs(self.assets_dir, exist_ok=True)
        
        with wave.open(file_path, 'wb') as wav_file:
            wav_file.setnchannels(1)  # Mono
            wav_file.setsampwidth(2)  # 16-bit
            wav_file.setframerate(44100)  # 44.1kHz
            wav_file.writeframes(audio_data)
    
    def play_ding(self):
        """Play the ding sound"""
        if self.ding_sound:
            try:
                sa.play_buffer(self.ding_sound, 1, 2, 44100)
            except Exception as e:
                print(f"Could not play ding sound: {e}")
    
    def play_beep(self):
        """Play the beep sound"""
        if self.beep_sound:
            try:
                sa.play_buffer(self.beep_sound, 1, 2, 44100)
            except Exception as e:
                print(f"Could not play beep sound: {e}")
    
    def play_custom_tone(self, frequency: int, duration: float):
        """Play a custom tone"""
        audio_data = self._generate_beep(frequency, duration)
        try:
            sa.play_buffer(audio_data, 1, 2, 44100)
        except Exception as e:
            print(f"Could not play custom tone: {e}")
