"""
Streaming module for remote control application

Handles video and audio capture for continuous streaming to AI
"""

import os
import subprocess
import threading
import time
from typing import Callable, Optional
from PySide6.QtCore import QObject, Signal


class VideoStream(QObject):
    """Video streaming handler"""
    
    # Signals
    frame_received = Signal(bytes)
    streaming_started = Signal(bool)
    streaming_stopped = Signal(bool)
    
    def __init__(self, backend: QObject):
        super().__init__()
        self.backend = backend
        self.is_streaming = False
        self.stream_thread = None
        self.on_frame_callback: Optional[Callable[[bytes], None]] = None
        
        # Stream type (mjpeg for X11, x86v for Wayland)
        self.stream_type = "x86v"
    
    def set_stream_type(self, stream_type: str):
        """Set streaming type"""
        self.stream_type = stream_type
    
    def start_stream(self):
        """Start video streaming"""
        if self.is_streaming:
            return
        
        self.is_streaming = True
        self.stream_thread = threading.Thread(target=self._stream_loop, daemon=True)
        self.stream_thread.start()
        
        self.streaming_started.emit(True)
    
    def stop_stream(self):
        """Stop video streaming"""
        self.is_streaming = False
        if self.stream_thread:
            self.stream_thread.join(timeout=2)
        
        self.streaming_stopped.emit(True)
    
    def _stream_loop(self):
        """Main streaming loop"""
        try:
            import mjpeg_stream
            import subprocess
            from PySide6.QtCore import QTimer
            
            # Start mjpeg-streamer for X11
            process = subprocess.Popen(
                ['mjpeg-streamer', '-display', ':0'],
                stdout=subprocess.PIPE
            )
            
            # Process frames
            frame_buffer = b''
            frame_count = 0
            last_frame_time = 0
            frame_interval = 33  # ~30 FPS
            
            while self.is_streaming:
                try:
                    frame = process.stdout.read(65536)
                    if frame:
                        frame_buffer += frame
                        
                        # Process frames at 30 FPS
                        current_time = time.time() * 1000000
                        if current_time - last_frame_time >= frame_interval:
                            if frame_buffer:
                                self.on_frame_callback(frame_buffer)
                                frame_buffer = b''
                                last_frame_time = current_time
                                frame_count += 1
                            
                            # Send frame to backend
                            if len(frame_buffer) > 0:
                                self.backend.receive_video_frame(frame_buffer)
                                frame_buffer = b''
                
                except Exception as e:
                    print(f"Video stream error: {e}")
                    break
        except Exception as e:
            print(f"Failed to start video stream: {e}")
            self.is_streaming = False
    
    def process_frame(self, frame_data: bytes):
        """Process received frame"""
        if self.on_frame_callback:
            self.on_frame_callback(frame_data)


class AudioStream(QObject):
    """Audio streaming handler"""
    
    # Signals
    audio_received = Signal(bytes)
    transcribed = Signal(str)
    
    def __init__(self, backend: QObject):
        super().__init__()
        self.backend = backend
        self.is_streaming = False
        self.stream_thread = None
        self.audio_buffer = bytearray()
        self.audio_chunk_size = 16000  # 1 second at 16kHz
        
        # Audio sample rate
        self.sample_rate = 44100
        self.chunks_per_second = self.sample_rate // self.audio_chunk_size
    
    def start_stream(self):
        """Start audio streaming"""
        if self.is_streaming:
            return
        
        self.is_streaming = True
        self.stream_thread = threading.Thread(target=self._audio_loop, daemon=True)
        self.stream_thread.start()
    
    def stop_stream(self):
        """Stop audio streaming"""
        self.is_streaming = False
        if self.stream_thread:
            self.stream_thread.join(timeout=2)
    
    def _audio_loop(self):
        """Main audio loop"""
        try:
            import pyaudio
            import numpy as np
            
            # Open audio stream
            p = pyaudio.PyAudio()
            stream = p.open(
                format=pyaudio.paInt16,
                channels=1,
                rate=self.sample_rate,
                input=True,
                frames_per_buffer=self.audio_chunk_size
            )
            
            # Buffer audio
            total_duration = 10  # Record for 10 seconds
            
            while self.is_streaming:
                try:
                    audio_data = stream.read(self.audio_chunk_size)
                    self.audio_buffer.extend(audio_data)
                    
                    # Check if we have enough audio for one chunk
                    if len(self.audio_buffer) >= self.audio_chunk_size:
                        chunk = self.audio_buffer[:self.audio_chunk_size]
                        self.audio_buffer = self.audio_buffer[self.audio_chunk_size:]
                        
                        # Transcribe audio chunk
                        self.transcribed.emit(self._transcribe_audio(chunk))
                        
                        # Send to backend
                        self.backend.transcribe_audio(chunk)
                        
                except Exception as e:
                    print(f"Audio stream error: {e}")
                    break
                
                # Stop after 10 seconds
                if total_duration <= 0:
                    break
            
            p.terminate()
            
        except Exception as e:
            print(f"Failed to start audio stream: {e}")
            self.is_streaming = False
    
    def _transcribe_audio(self, audio_data: bytes) -> str:
        """Transcribe audio using Whisper"""
        try:
            import whisper
            
            # Convert to numpy array
            audio_array = np.frombuffer(audio_data, dtype=np.int16)
            audio_normalized = audio_array.astype(np.float32) / (2**15)
            
            # Transcribe
            result = whisper.transcribe(audio_normalized)
            return result['text']
            
        except Exception as e:
            return f"Transcription error: {e}"


class ContinuousStream:
    """Unified continuous stream handler"""
    
    def __init__(self, backend):
        self.backend = backend
        self.video_stream = VideoStream(backend)
        self.audio_stream = AudioStream(backend)
    
    def start(self):
        """Start both video and audio streaming"""
        self.video_stream.start_stream()
        self.audio_stream.start_stream()
    
    def stop(self):
        """Stop both video and audio streaming"""
        self.video_stream.stop_stream()
        self.audio_stream.stop_stream()
    
    def process_frame(self, frame: bytes):
        """Process incoming video frame"""
        self.video_stream.process_frame(frame)
