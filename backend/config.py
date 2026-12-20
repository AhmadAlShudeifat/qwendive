"""
Configuration file for remote control application
"""

import json
from pathlib import Path


# Model configuration
MODEL_PATH = "~/.llama-models/ggml-model.gguf"
API_ENDPOINT = "http://localhost:8080"
CONTEXT_WINDOW = 1000000  # 1 million tokens

# GUI configuration
CORSOR_SPEED = "Fast"
PANEL_X = 100
PANEL_Y = 50

# Video configuration
FRAME_RATE = 30
STREAM_TYPE = "x86v"  # x86v for Wayland, mjpeg for X11

# Audio configuration
SAMPLE_RATE = 44100

# Safety configuration
REQUIRE_CONFIRMATION = True

# Load configuration from JSON file if exists
CONFIG_FILE = Path("backend/config.json")
if CONFIG_FILE.exists():
    with open(CONFIG_FILE, 'r') as f:
        config = json.load(f)
        MODEL_PATH = config.get('model_path', MODEL_PATH)
        API_ENDPOINT = config.get('api_endpoint', API_ENDPOINT)
        CONTEXT_WINDOW = config.get('context_window', CONTEXT_WINDOW)
        CORSOR_SPEED = config.get('cursor_speed', CORSOR_SPEED)
        PANEL_X = config.get('panel_x', PANEL_X)
        PANEL_Y = config.get('panel_y', PANEL_Y)
        FRAME_RATE = config.get('framerate', FRAME_RATE)
        SAMPLE_RATE = config.get('sample_rate', SAMPLE_RATE)
        REQUIRE_CONFIRMATION = config.get('require_confirmation', REQUIRE_CONFIRMATION)
