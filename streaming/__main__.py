"""
Streaming module entry point
"""

from streaming import RemoteControl


def main():
    """Main entry point for streaming module"""
    # Initialize remote control
    rc = RemoteControl()
    
    print("Remote Control Application Started")
    print("===================================")
    print("Video/Audio streaming active")
    print("AI inference: llama.cpp")
    print("Human override: enabled")
    print("===================================")
    
    # Run main loop
    try:
        while True:
            import time
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down...")
        rc.stop()


if __name__ == "__main__":
    main()
