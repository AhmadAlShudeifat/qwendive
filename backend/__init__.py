"""
Backend module for remote control application

Handles:
- llama.cpp server integration
- video/audio streaming
- AI inference
- action execution
"""

import os
import sys
import json
import subprocess
import threading
import time
import queue
import socket
import struct
import numpy as np
from PySide6.QtCore import QObject, Signal, Slot, QTimer
from typing import Optional, Callable


class Backend(QObject):
    """Backend class for llama.cpp integration and AI control"""
    
    # Signals
    action_available = Signal(str)
    transcribed_text = Signal(str)
    error_occurred = Signal(str)
    
    def __init__(self):
        super().__init__()
        self.is_running = False
        self.server_process = None
        self.model_path = ""
        self.api_endpoint = ""
        self.response_queue = queue.Queue()
        self.transcription_history = []
        self.context_window = 1000000  # 1 million tokens
        
        # Audio buffer for continuous streaming
        self.audio_buffer = bytearray()
        self.audio_chunk_size = 16000  # 1 second of audio at 16kHz
        
        # Video frame buffer
        self.frame_buffer = bytearray()
        self.last_frame_time = 0
        
        # Initialize from config
        self.load_config()
    
    def load_config(self):
        """Load configuration from backend/config.py"""
        try:
            import json
            from pathlib import Path
            
            config_path = Path("backend/config.py")
            if config_path.exists():
                with open(config_path, 'r') as f:
                    config = json.load(f)
                    
                    self.model_path = config.get('model_path', '~/.llama-models/ggml-model.gguf')
                    self.api_endpoint = config.get('api_endpoint', 'http://localhost:8080')
                    self.context_window = config.get('context_window', 1000000)
        except Exception as e:
            print(f"Error loading config: {e}")
    
    def start_llama_server(self):
        """Start llama.cpp server if not running"""
        if self.is_running:
            return True
        
        try:
            model_path = os.path.expanduser(self.model_path)
            
            # Check if model exists
            if not os.path.exists(model_path):
                # Try to find models in ~/.llama-models
                models_dir = os.path.expanduser("~/.llama-models")
                if os.path.exists(models_dir):
                    # List available models
                    models = [f for f in os.listdir(models_dir) if f.endswith('.gguf')]
                    if models:
                        self.model_path = os.path.join(models_dir, models[0])
                        model_path = self.model_path
                    
                    with open(model_path, 'r') as f:
                        config = json.load(f)
                        self.model_path = config.get('model_path', self.model_path)
            
            # Start server
            self.server_process = subprocess.Popen(
                ['./bin/llama-server', '-m', self.model_path],
                start_new_session=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            
            self.is_running = True
            return True
            
        except Exception as e:
            print(f"Error starting server: {e}")
            self.error_occurred.emit(str(e))
            return False
    
    def connect_to_server(self):
        """Connect to llama.cpp API"""
        if not self.is_running:
            return False
        
        try:
            import requests
            import httpx
            
            # Connect to API endpoint
            response = httpx.post(
                f"{self.api_endpoint}/v1/generate",
                json={
                    "model": self.model_path,
                    "prompt": "hello",
                    "max_tokens": 64,
                    "temperature": 0.7
                },
                timeout=10.0
            )
            
            if response.status_code == 200:
                return True
            else:
                print(f"API error: {response.status_code}")
                self.error_occurred.emit(f"API error: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"Connection error: {e}")
            self.error_occurred.emit(str(e))
            return False
    
    @Slot(str)
    def process_action(self, action_text: str):
        """Process an action request"""
        action_text = action_text.strip()
        
        if not action_text:
            return
        
        # Send to llama.cpp for processing
        self.action_available.emit(action_text)
    
    @Slot(str)
    def execute_command(self, command: str):
        """Execute a command (after AI approval)"""
        command = command.strip()
        
        if not command:
            return
        
        try:
            # Execute the command
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            print(f"Command output: {result.stdout}")
            if result.stderr:
                print(f"Command stderr: {result.stderr}")
            
            # Return result
            self.response_queue.put(result.stdout)
            
        except Exception as e:
            print(f"Command execution error: {e}")
            self.response_queue.put(str(e))
    
    @Slot(str)
    def transcribe_audio(self, audio_data: bytes):
        """Transcribe audio using Whisper API"""
        audio_data = audio_data[:self.audio_chunk_size]
        
        try:
            # Use Whisper API for transcription
            # This requires Whisper model to be loaded
            import whisper
            
            # Transcribe audio chunk
            result = whisper.transcribe(audio_data)
            
            self.transcribed_text.emit(result['text'])
            
        except Exception as e:
            print(f"Transcription error: {e}")
            self.error_occurred.emit(str(e))
    
    @Slot(bytes)
    def receive_video_frame(self, frame_data: bytes):
        """Receive video frame from streaming"""
        # Store frame for AI processing
        self.frame_buffer.extend(frame_data)
        
        # Process frame at regular intervals
        if len(self.frame_buffer) > 0:
            self.process_video_frame()
    
    def process_video_frame(self):
        """Process video frame for AI"""
        # Use frame data for AI inference
        # This is where we send frames to llama.cpp
        pass


class VideoStream:
    """Video/Audio stream handler"""
    
    def __init__(self, backend: Backend):
        self.backend = backend
        self.is_streaming = False
        self.stream_thread = None
    
    def start_stream(self, stream_type: str = "mjpeg"):
        """Start video/audio streaming"""
        if self.is_streaming:
            return
        
        self.is_streaming = True
        self.stream_thread = threading.Thread(
            target=self._stream_loop,
            daemon=True
        )
        self.stream_thread.start()
    
    def _stream_loop(self):
        """Main streaming loop"""
        try:
            import subprocess
            import mjpeg_stream
            
            if stream_type == "mjpeg":
                # Start mjpeg-streamer for X11
                process = subprocess.Popen(
                    ['mjpeg-streamer', '-display', ':0'],
                    stdout=subprocess.PIPE
                )
            elif stream_type == "x86v":
                # Start x86v for Wayland
                process = subprocess.Popen(
                    ['x86v', '-i', 'kwin_wayland'],
                    stdout=subprocess.PIPE
                )
            
            # Send frames to backend
            for frame in iter(process.stdout.readline, b''):
                self.backend.receive_video_frame(frame)
                
        except Exception as e:
            print(f"Streaming error: {e}")
            self.is_streaming = False
    
    def stop_stream(self):
        """Stop streaming"""
        self.is_streaming = False
        if self.stream_thread:
            self.stream_thread.join(timeout=2)


class AudioStream:
    """Audio stream handler"""
    
    def __init__(self, backend: Backend):
        self.backend = backend
        self.is_streaming = False
        self.stream_thread = None
    
    def start_stream(self):
        """Start audio streaming"""
        if self.is_streaming:
            return
        
        self.is_streaming = True
        self.stream_thread = threading.Thread(
            target=self._audio_loop,
            daemon=True
        )
        self.stream_thread.start()
    
    def _audio_loop(self):
        """Main audio loop"""
        try:
            import pyaudio
            import numpy as np
            
            # Open audio stream
            p = pyaudio.PyAudio()
            stream = p.open(
                format=pyaudio.format_type.packed,
                channels=1,
                rate=44100,
                input=True,
                frames_per_buffer=1024
            )
            
            # Read audio chunks
            for _ in range(10):  # Read for 10 seconds
                audio_data = stream.read(1024)
                self.backend.transcribe_audio(audio_data)
                
        except Exception as e:
            print(f"Audio stream error: {e}")
            self.is_streaming = False


class ActionExecutor:
    """HID input executor with human override"""
    
    def __init__(self):
        self.is_active = False
        self.human_override = False
    
    def activate(self):
        """Activate action execution with human override"""
        self.is_active = True
        
        # Monitor for human override
        self.monitor_human_input()
    
    def deactivate(self):
        """Deactivate action execution"""
        self.is_active = False
    
    def monitor_human_input(self):
        """Monitor for mouse/keyboard input"""
        try:
            import pyautogui
            
            # Monitor mouse movement
            import time
            
            while self.is_active:
                try:
                    # Check for mouse movement
                    if pyautogui.position() != pyautogui.position():
                        self.human_override = True
                        break
                except:
                    break
                
                time.sleep(0.1)
            
            if self.human_override:
                self.deactivate()
                
        except Exception as e:
            print(f"HID monitoring error: {e}")
            self.human_override = True
    
    def execute_action(self, action: str):
        """Execute an action (mouse/keyboard)"""
        if not self.is_active:
            return
        
        try:
            import pyautogui
            
            # Execute action based on type
            if action.startswith("mouse"):
                # Mouse action
                parts = action.split()
                if len(parts) >= 2:
                    pyautogui.click(*parts[1:])
                    
            elif action.startswith("key"):
                # Keyboard action
                import time
                pyautogui.press(parts[1:])
                
        except Exception as e:
            print(f"Action execution error: {e}")
