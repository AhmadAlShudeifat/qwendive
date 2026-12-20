# qwendive - Remote Control Assistant

## Project Overview

A remote control application that streams your desktop video and audio to an AI model for real-time computer control. Inspired by OpenAI's Skydive.

## Architecture

### Components
1. **GUI Layer** (PyQt6) - Custom control panel with draggable icon and text bar
2. **Backend** (Python) - Handles AI inference through llama.cpp server
3. **Streaming** - Captures screen via mjpeg-streamer (X11) or x86v (Wayland)
4. **Transcriber** - Whisper-based speech-to-text with context awareness
5. **Action Executor** - HID input injection with human override protection

## Features

### Control Panel
- Draggable icon and text bar, always grouped together
- Purple glow effect on application edges
- Default position: top of screen
- Custom cursor that appears when controlling

### AI Integration
- Uses existing llama.cpp server running locally
- Processes video frames + audio simultaneously
- Context-aware speech transcription
- Real-time action execution with human override

### Safety Features
- Human override: Touching mouse/keyboard immediately pauses
- Double-click Escape to kill session
- Confirmation before high-risk actions (email, file deletion)

## Installation

### Prerequisites
- Python 3.10+
- PyQt6
- llama.cpp server running
- X11 or Wayland display server

### Linux Setup

#### X11
```bash
sudo apt install python3-pyqt6 mjpeg-streamer
```

#### Wayland
```bash
pip install x86v
```

### Windows Setup
See README.md for Windows installation steps.

## Usage

```bash
./remote_control
```

Or add to ~/.bashrc:
```bash
alias qwenrc="python3 gui/main.py"
```

## Development Notes

### Video/Audio Streaming
- X11: Uses mjpeg-streamer with x11vnc compatibility
- Wayland: Uses x86v for screen capture
- Windows: Uses x11vnc or similar

### AI Inference
- Connects to local llama.cpp server
- Processes frames at 30 FPS
- Sends audio samples for transcription

### Human Override
- Mouse/keyboard input is monitored
- Instant pause on human interaction
- Escape key: single click = pause, double click = terminate

## Future Improvements
- Better audio compression for lower latency
- Visual overlays for AI actions
- Custom action shortcuts
- Session history and analytics
