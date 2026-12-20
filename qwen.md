# qwendive - Remote Control Assistant

## Project Overview

A remote control application that streams your desktop video and audio to an AI model (llama.cpp) for real-time computer control. Inspired by OpenAI's Skydive.

## Architecture

### Components
1. **GUI Layer** (PyQt6) - Custom control panel with draggable icon and text bar
2. **Backend** (Python) - Handles AI inference through llama.cpp server
3. **Streaming** (Python) - Captures screen via mjpeg-streamer (X11) or x86v (Wayland)
4. **Transcriber** - Whisper-based speech-to-text with context awareness
5. **Action Executor** - HID input injection with human override protection
6. **Utils** - Helper classes for human override, cursor management, and confirmation

## Files Created

### Core Files
- `qwen.md` - Documentation and workflow log
- `.gitignore` - Git ignore configuration
- `README.md` - Installation and usage guide
- `requirements.txt` - Python dependencies

### GUI Module
- `gui/main.py` - Main application entry point
- `gui/__init__.py` - GUI module
- `gui/control_panel.py` - Draggable control panel (icon + text bar, grouped)
- `gui/settings_dialog.py` - Settings configuration dialog

### Backend Module
- `backend/__init__.py` - Backend implementation with llama.cpp integration
- `backend/config.py` - Configuration management
- `backend/__main__.py` - Backend CLI entry point

### Streaming Module
- `streaming/__init__.py` - Main streaming orchestrator
- `streaming/__main__.py` - Streaming module entry point
- `streaming/video_stream.py` - Video/Audio streaming handler
- `streaming/action_executor.py` - HID input executor with human override

### Utils Module
- `utils/__init__.py` - Utility functions
- `utils/human_override.py` - Human input monitoring
- `utils/cursor_manager.py` - Custom cursor with purple glow
- `utils/confirmation.py` - Action confirmation for high-risk actions

## Features

### Control Panel (gui/control_panel.py)
- Draggable icon and text bar, always grouped together
- Icon on left, text on right
- Purple glow effect on edges (QGraphicsDropShadowEffect)
- Default position: top of screen (100px, 10px)
- Custom cursor with purple glow
- Toggle between chat mode and terminal mode
- Human override: touching mouse/keyboard pauses AI

### AI Integration (backend/__init__.py)
- Uses existing llama.cpp server (not downloading models)
- Models in ~/.llama-models
- Continuous video/audio streaming (not screenshots)
- Processes frames at 30 FPS
- Context-aware transcription
- Real-time action execution

### Video/Audio Streaming (streaming/video_stream.py)
- X11: mjpeg-streamer
- Wayland: x86v
- Windows: x11vnc
- Audio: PyAudio (44100 Hz)
- Continuous stream processing

### Human Override (utils/human_override.py)
- Instant pause on any mouse/keyboard input
- Double-click Escape: Terminates session
- Single Escape: Pauses AI
- Real-time monitoring thread

### Cursor Manager (utils/cursor_manager.py)
- Purple glow effect on edges
- Custom cursor when AI is active
- Smooth cursor animation
- Position tracking

### Action Confirmation (utils/confirmation.py)
- Require confirmation for dangerous actions
- Configurable delay before confirmation
- Confirmation UI
- Track confirmed/rejected actions

## Installation (README.md)

### Prerequisites
- Python 3.10+
- PyQt6
- llama.cpp server running
- X11 or Wayland display server

### Linux Installation
#### X11
```bash
sudo apt install python3-pyqt6 mjpeg-streamer x11vnc
```

#### Wayland
```bash
sudo apt install python3-pyqt6 x86v
```

### Windows Installation
```bash
pip install -r requirements.txt
choco install x11vnc -y
```

## Usage

### Start AI server (once)
```bash
./bin/llama-server -m your-model.gguf
```

### Start remote control
```bash
python3 gui/main.py
# or
qwenrc  # Add to ~/.bashrc
```

### Settings
- Click settings icon in control panel
- Configure cursor speed, panel position, frame rate, sample rate
- Enable/disable confirmation for high-risk actions

## Development Workflow

### Adding New Features
1. Update `qwen.md` with implementation details
2. Create new file in appropriate module
3. Test functionality
4. Update `qwen.md` with findings

### Documentation (qwen.md)
- Track all implementation details
- Document code snippets
- Record workflows and debugging sessions
- Log merge conflict resolutions
- Note all findings (even small ones)

## Configuration (backend/config.py)

```python
MODEL_PATH = "~/.llama-models/ggml-model.gguf"
API_ENDPOINT = "http://localhost:8080"
CONTEXT_WINDOW = 1000000  # 1 million tokens
CORSOR_SPEED = "Fast"
PANEL_X = 100
PANEL_Y = 50
FRAME_RATE = 30
SAMPLE_RATE = 44100
REQUIRE_CONFIRMATION = True
STREAM_TYPE = "x86v"  # x86v for Wayland, mjpeg for X11
```

## Troubleshooting

### Wayland not working
- Ensure compositor supports x86v
- Try: `x86v -i your-compositor`

### X11 permission errors
- Run as: `xhost +local:root`

### llama.cpp connection fails
- Check server running: `./bin/llama-server -m your-model.gguf`
- Verify port (default: 8080)
- Check models in `~/.llama-models`

### Human override not working
- Check pyautogui and pynput are installed
- Ensure mouse/keyboard access is granted

### Cursor not visible
- Check pyautogui is installed
- Verify cursor effect settings

## Future Improvements
- Better audio compression for lower latency
- Visual overlays for AI actions
- Custom action shortcuts
- Session history and analytics
- Enhanced context window management
- Better error handling and recovery
- Multi-screen support
- Voice command recognition
- Natural language action suggestions
- AI learning from user corrections
