"""
Main streaming module for remote control application
"""

from streaming.video_stream import VideoStream, AudioStream, ContinuousStream
from streaming.action_executor import ActionExecutor


class RemoteControl:
    """
    Main remote control orchestrator
    
    Coordinates:
    - Video/Audio streaming
    - AI inference through llama.cpp
    - Human override monitoring
    - Action execution
    """
    
    def __init__(self):
        self.backend = None
        self.video_stream = None
        self.audio_stream = None
        self.action_executor = None
        self.is_running = False
        self.stream_thread = None
        
        # Load configuration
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
                    
                    self.video_stream = VideoStream(self)
                    self.video_stream.set_stream_type(config.get('stream_type', 'x86v'))
                    
                    self.audio_stream = AudioStream(self)
                    self.audio_stream.sample_rate = config.get('sample_rate', 44100)
                    
                    self.action_executor = ActionExecutor(self)
                    self.action_executor.cursor_speed = config.get('cursor_speed', 'Fast')
                    self.action_executor.confirmation_required = config.get('require_confirmation', True)
                    
                    # Panel position
                    self.panel_x = config.get('panel_x', 100)
                    self.panel_y = config.get('panel_y', 50)
                    
        except Exception as e:
            print(f"Error loading config: {e}")
    
    def start(self):
        """Start all components"""
        if self.is_running:
            return
        
        self.is_running = True
        
        # Start video stream
        self.video_stream.start_stream()
        
        # Start audio stream
        self.audio_stream.start_stream()
        
        # Start action executor
        self.action_executor.activate()
        
        print("Remote control started. Streaming video/audio.")
    
    def stop(self):
        """Stop all components"""
        self.is_running = False
        
        # Stop video stream
        self.video_stream.stop_stream()
        
        # Stop audio stream
        self.audio_stream.stop_stream()
        
        # Stop action executor
        self.action_executor.deactivate()
        
        print("Remote control stopped.")
    
    def process_video_frame(self, frame: bytes):
        """Process incoming video frame"""
        if self.video_stream:
            self.video_stream.process_frame(frame)
    
    def process_audio(self, audio_data: bytes):
        """Process incoming audio"""
        if self.audio_stream:
            self.audio_stream._audio_loop()
    
    def execute_action(self, action: str):
        """Execute an action"""
        if self.action_executor:
            self.action_executor.execute_action(action)


# Initialize global remote control instance
remote_control = RemoteControl()
