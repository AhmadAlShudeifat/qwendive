# Qwendive Remote Control Assistant

A desktop control application that streams your screen and audio to an AI model for real-time computer automation. Inspired by OpenAI's Skydive.

## Features

- **Real-time control**: Stream video/audio continuously to AI (not screenshots)
- **Human override**: Touching mouse/keyboard immediately pauses AI
- **Safety**: Double-click Escape kills session, confirmation for risky actions
- **Custom UI**: Draggable icon + text bar, purple glow effect
- **Cross-platform**: Windows, Fedora, Arch, Ubuntu, Linux Mint

## Prerequisites

### Linux (Fedora/Ubuntu/Debian/Arch)

```bash
# X11 support
sudo apt install python3-pyqt6 mjpeg-streamer x11vnc  # Ubuntu/Debian
sudo dnf install python3-pyqt6 mjpeg-streamer x11vnc  # Fedora

# Wayland support
sudo dnf install python3-pyqt6 x86v  # Fedora
sudo apt install python3-pyqt6 x86v  # Ubuntu/Debian
sudo pacman -S python pyqt6 x86v  # Arch

# llama.cpp (for AI inference)
# Follow llama.cpp installation guide
# Models should be in ~/.llama-models
```

### Windows

```bash
# Install Python 3.10+
# Install required packages
pip install -r requirements.txt

# Install x11vnc for screen capture
choco install x11vnc -y

# Download and run llama.cpp
# Models should be in ~/.llama-models
```

## Quick Start

1. **Start llama.cpp server** (run once):
```bash
./bin/llama-server -m your-model.gguf
```

2. **Start remote control**:
```bash
python3 gui/main.py
```

3. **Or add to bashrc for quick access**:
```bash
echo 'export QWENRC="python3 gui/main.py"' >> ~/.bashrc
source ~/.bashrc
```

## How It Works

### 1. Continuous Video/Audio Stream
- **X11**: Uses mjpeg-streamer to stream screen as video
- **Wayland**: Uses x86v for screen capture
- **Windows**: Uses x11vnc for screen streaming

### 2. AI Inference
- Connects to your local llama.cpp server
- Processes video frames + audio simultaneously
- No model download needed - uses your existing models in ~/.llama-models

### 3. Human Override
- Monitors mouse/keyboard input
- Instant pause on any human interaction
- Double-click Escape terminates session
- Confirmation before risky actions

## Configuration

### Positioning

The control panel can be positioned anywhere on screen. To customize:

1. Click and drag the icon to move it
2. The text bar always moves with the icon
3. Default: Top of screen

### Settings

Edit `gui/settings.py` or `backend/config.py` for:
- Cursor speed (Default/Fastest)
- Frame rate (30 FPS recommended)
- Audio sample rate (44100 Hz)
- Confirmation delay for risky actions

## Troubleshooting

### Wayland not working
- Ensure compositor supports x86v (KDE Plasma, GNOME with xwayland)
- Try: `x86v -i your-compositor --config ~/.x86v.conf`

### X11 permission errors
- Run as: `xhost +local:root` (only for development)
- Or use: `x11vnc -forever -loop -display :1 -savedir ~/.x11vnc`

### llama.cpp connection fails
- Check server is running: `./bin/llama-server -m your-model.gguf`
- Verify port (default: 8080)
- Check models in `~/.llama-models`

## Security

- **High-risk actions** (email, file deletion, payments) require confirmation
- **Human override** - touching mouse/keyboard immediately pauses AI
- **Double-click Escape** terminates session
- AI cannot act without explicit confirmation

## Credits

Inspired by: OpenAI Skydive

## License

MIT License - See LICENSE file for details
