"""
Backend module for remote control application
"""

from backend import Backend, VideoStream, AudioStream, ActionExecutor


def main():
    """Main entry point for backend"""
    # Initialize backend
    backend = Backend()
    
    # Start video stream
    video_stream = VideoStream(backend)
    video_stream.start_stream()
    
    # Start audio stream
    audio_stream = AudioStream(backend)
    audio_stream.start_stream()
    
    # Start action executor
    action_executor = ActionExecutor()
    action_executor.activate()
    
    print("Backend initialized. Streaming video/audio.")
    print("Press Ctrl+C to stop.")
    
    # Keep running
    try:
        while True:
            import time
            time.sleep(1)
    except KeyboardInterrupt:
        print("Shutting down...")
        video_stream.stop_stream()
        audio_stream.stop_stream()
        action_executor.deactivate()


if __name__ == "__main__":
    main()
