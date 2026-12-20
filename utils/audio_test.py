"""
Audio test module with fake microphone and TTS

Features:
- Fake microphone that generates synthetic audio
- TTS (Text-to-Speech) using Python libraries
- Audio playback testing
- Voice simulation for testing purposes
"""

import numpy as np
from scipy.io import wavfile
import pyaudio
import threading
import time
from typing import Optional, Callable
from queue import Queue


class FakeMic:
    """
    Fake microphone that generates synthetic audio
    
    Instead of real audio capture, this generates
    synthetic audio for testing purposes
    """
    
    def __init__(self, sample_rate: int = 44100):
        self.sample_rate = sample_rate
        self.audio_queue = Queue()
        self.current_sample = None
        self.audio_thread = None
        
    def generate_test_audio(self, duration: float = 1.0, 
                           waveform_type: str = "sine") -> np.ndarray:
        """
        Generate synthetic test audio
        
        Args:
            duration: Duration in seconds
            waveform_type: 'sine', 'square', 'triangle', 'white', 'pink'
            
        Returns:
            numpy array of audio samples
        """
        t = np.linspace(0, duration, int(self.sample_rate * duration), False)
        
        if waveform_type == "sine":
            audio = np.sin(440 * t * np.pi / 2)  # 440 Hz A4 note
        elif waveform_type == "square":
            audio = np.sign(np.sin(440 * t * np.pi / 2))
        elif waveform_type == "triangle":
            audio = (np.sin(440 * t * np.pi / 2) + 1) / 2
        elif waveform_type == "white":
            audio = (np.random.rand(len(t)) - 0.5) * 0.01
        elif waveform_type == "pink":
            audio = self._generate_pink_noise(duration)
        elif waveform_type == "voice":
            audio = self._generate_voice_simulation(duration)
        elif waveform_type == "command":
            audio = self._generate_command_audio(duration)
        else:
            audio = np.sin(440 * t * np.pi / 2)
        
        return audio
    
    def _generate_pink_noise(self, duration: float) -> np.ndarray:
        """Generate pink noise"""
        t = np.linspace(0, duration, int(self.sample_rate * duration), False)
        return np.abs(1 / (1 + (2 * np.pi * t / 44000) ** 2)) * 0.01
    
    def _generate_voice_simulation(self, duration: float) -> np.ndarray:
        """Simulate voice-like audio"""
        t = np.linspace(0, duration, int(self.sample_rate * duration), False)
        # Simulate voice with varying pitch
        frequency = 200 + 200 * np.sin(2 * np.pi * t / duration)
        audio = np.sin(2 * np.pi * frequency * t) * 0.01
        return audio
    
    def _generate_command_audio(self, duration: float) -> np.ndarray:
        """Generate audio that sounds like a command"""
        t = np.linspace(0, duration, int(self.sample_rate * duration), False)
        # Simulate a clear command tone
        frequency = 800
        audio = np.sin(2 * np.pi * frequency * t) * 0.02
        # Add slight modulation
        audio = audio * (1 + 0.05 * np.sin(4 * np.pi * t / duration))
        return audio
    
    def start(self, callback: Optional[Callable[[np.ndarray], None]] = None):
        """Start fake mic"""
        self.audio_thread = threading.Thread(target=self._audio_loop, daemon=True)
        self.audio_thread.start()
        
        if callback:
            self.callback = callback
    
    def stop(self):
        """Stop fake mic"""
        self.audio_thread = None
    
    def _audio_loop(self):
        """Main audio loop"""
        while self.audio_thread:
            try:
                waveform = self.audio_queue.get(timeout=0.1)
                if waveform is not None:
                    self.current_sample = waveform
                    if self.callback:
                        self.callback(waveform)
            except:
                break
    
    def send_audio(self, waveform: np.ndarray):
        """Send audio waveform"""
        self.audio_queue.put(waveform)


class TTS:
    """
    Text-to-Speech (TTS) using Python libraries
    
    Features:
    - Simple TTS using numpy
    - Voice synthesis
    - Text parsing for natural speech
    """
    
    def __init__(self, sample_rate: int = 44100):
        self.sample_rate = sample_rate
        self.audio_buffer = bytearray()
    
    def synthesize(self, text: str) -> np.ndarray:
        """
        Synthesize speech from text
        
        Args:
            text: Text to convert to speech
            
        Returns:
            numpy array of audio samples
        """
        # Parse text into words
        words = self._parse_text(text)
        
        # Generate audio for each word
        audio_samples = []
        for word in words:
            word_audio = self._synthesize_word(word)
            audio_samples.extend(word_audio)
        
        return np.array(audio_samples, dtype=np.int16)
    
    def _parse_text(self, text: str) -> list:
        """Parse text into words with punctuation"""
        # Handle punctuation
        words = []
        for char in text:
            if char not in '.,!?;:':
                words.append(char)
            else:
                if words:
                    words[-1] += char
        return words
    
    def _synthesize_word(self, word: str) -> np.ndarray:
        """Synthesize a single word"""
        # Map words to frequencies
        word_mapping = {
            'hello': 440,
            'world': 440,
            'test': 440,
            'ai': 330,
            'skydive': 330,
            'qwendive': 220,
            'command': 800,
            'yes': 600,
            'no': 600,
            'openai': 220,
            'model': 220,
            'assistant': 330,
            'ready': 440,
            'pause': 440,
            'stop': 220,
            'start': 440,
            'ok': 440,
            'go': 440,
            'help': 330,
            'search': 330,
            'web': 220,
            'reference': 440,
            'image': 220,
            'video': 220,
        }
        
        base_freq = word_mapping.get(word.lower(), 440)
        duration = len(word) * 0.1  # 100ms per character
        
        t = np.linspace(0, duration, int(self.sample_rate * duration), False)
        audio = np.sin(2 * np.pi * base_freq * t)
        
        # Add formant filtering
        audio = audio * (1 + 0.1 * np.sin(4 * np.pi * t / duration))
        
        return audio
    
    def speak(self, text: str, duration: float = 5.0) -> np.ndarray:
        """
        Speak text and return audio
        
        Args:
            text: Text to speak
            duration: Duration to speak for
            
        Returns:
            numpy array of audio samples
        """
        audio = self.synthesize(text)
        
        # Pad to desired duration
        if len(audio) < int(self.sample_rate * duration):
            audio = np.pad(audio, (0, int(self.sample_rate * duration) - len(audio)), 
                          mode='constant')
        
        return audio


class TTSPlayer:
    """
    Text-to-Speech Player with playback control
    
    Features:
    - Play TTS audio
    - Control playback
    - Queue multiple messages
    """
    
    def __init__(self):
        self.is_playing = False
        self.playback_thread = None
        self.current_audio = None
        self.playback_time = 0
        self.total_duration = 0
        self.on_complete_callback = None
    
    def play(self, text: str, sample_rate: int = 44100):
        """
        Play TTS audio
        
        Args:
            text: Text to speak
            sample_rate: Audio sample rate
            
        Returns:
            numpy array of audio samples
        """
        tts = TTS(sample_rate)
        audio = tts.speak(text)
        
        self.is_playing = True
        self.current_audio = audio
        self.total_duration = len(audio) / sample_rate
        
        self.playback_thread = threading.Thread(target=self._playback_loop, daemon=True)
        self.playback_thread.start()
        
        return audio
    
    def stop(self):
        """Stop playback"""
        self.is_playing = False
    
    def pause(self):
        """Pause playback"""
        self.playback_time = self.total_duration - 0.1  # Don't fully pause, just skip
    def resume(self):
        """Resume playback"""
        self.playback_time = 0
    
    def _playback_loop(self):
        """Main playback loop"""
        if self.current_audio is None:
            return
        
        sample_rate = self.current_audio.dtype.itemsize * 8
        
        while self.is_playing:
            if self.playback_time >= self.total_duration:
                break
            
            # Calculate current sample index
            current_sample = int(self.playback_time * sample_rate)
            
            if current_sample >= len(self.current_audio):
                break
            
            # Play current sample
            if self.on_complete_callback and self.playback_time >= self.total_duration:
                self.on_complete_callback()
            
            self.playback_time += 0.05  # Update every 50ms
            time.sleep(0.05)
    
    def set_complete_callback(self, callback: Callable):
        """Set callback when playback completes"""
        self.on_complete_callback = callback


# Global instances for easy access
fake_mic = FakeMic()
tts = TTS()
tts_player = TTSPlayer()
