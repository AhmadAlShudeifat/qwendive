# qwen.md - Qwendide Remote Control Assistant

**Status**: Development branch - Search API and qwendide command added
**Git Status**: Development branch created
**Branch**: development
**Linked to**: https://github.com/AhmadAlShudeifat/qwendive

## New Features Added

### Search API (api/search.py)
- Flexible web search for any topic
- `search_skydive()` - Search OpenAI Skydive with reference images/videos
- `search_reference()` - Search reference materials for any topic
- Search history tracking
- Filter by images/videos
- Context-aware search results

### qwendide Command
- Bash launcher script with full options
- Options: `-h`, `-v`, `-s`, `-p`, `-k`, `--version`
- Auto-detects dependencies
- Checks llama.cpp server status
- Verifies X11 permissions
- Verbose output mode
- Settings dialog option
- Auto-kill after 5 minutes
- Pauses after startup

### Search Usage Examples

```bash
# Search OpenAI Skydive
python3 api/__main__.py

# Or use SearchAPI directly
python3 -c "from api.search import search_api; search_api.search_skydive(max_results=10)"

# Search any topic
python3 -c "from api.search import search_api; search_api.search('machine learning', max_results=5)"

# Search references
python3 -c "from api.search import search_api; search_api.search_reference('remote control')"
```

## Configuration

Add your Google Custom Search API key to `api/search.py`:
```python
# Add your key here
"key": "YOUR_API_KEY_HERE"
"cx": "custom:your_search_engine_id"
```

## Testing Search API

```bash
# Install dependencies
pip install requests httpx

# Test search
python3 api/__main__.py

# Search OpenAI Skydive
python3 -c "
from api.search import search_api
results = search_api.search_skydive(max_results=10)
print(f'Found {results.get(\"total_results\", 0)} results')
"
```

## Git Status

### Branches
- `main` - Stable release (pushed to GitHub)
- `development` - Active development with new features

### New Files
- `api/__init__.py`
- `api/search.py` - Search API implementation
- `api/__main__.py` - Search API CLI
- `qwendide` - Bash launcher script (executable)

### Modified Files
- `requirements.txt` - Added requests>=2.31.0

## How to Use

### 1. Launch Qwendide
```bash
qwendide
qwendide -v        # Verbose mode
qwendide -s        # Open settings
qwendide -p        # Pause after startup
qwendide -k        # Auto-kill after 5 minutes
qwendide --version # Version info
```

### 2. Add to ~/.bashrc
```bash
echo 'export QWENDIDE="./qwendide"' >> ~/.bashrc
echo 'alias qwenrc="qwendide"' >> ~/.bashrc
source ~/.bashrc
# Now run: qwenrc or qwendide
```

### 3. Search Web for Research
```bash
# OpenAI Skydive research
python3 api/__main__.py

# Or custom search
python3 -c "from api.search import search_api; search_api.search('your query', max_results=10)"
```

## Architecture Summary

### Components
1. **GUI Layer** (PyQt6) - Custom control panel with draggable icon and text bar
2. **Backend** (Python) - Handles AI inference through llama.cpp server
3. **Streaming** (Python) - Captures screen via mjpeg-streamer (X11) or x86v (Wayland)
4. **Transcriber** - Whisper-based speech-to-text with context awareness
5. **Action Executor** - HID input injection with human override protection
6. **Utils** - Helper classes for human override, cursor management, and confirmation
7. **API** - Search API for web research and Skydive reference gathering
8. **Launcher** - qwendide bash script for easy command-line access

## Files Created

### Core Files
- `qwen.md` - Documentation and workflow log
- `.gitignore` - Git ignore configuration
- `README.md` - Installation and usage guide
- `requirements.txt` - Python dependencies
- `qwendide` - Bash launcher script (executable)

### GUI Module
- `gui/main.py` - Main application entry point
- `gui/__init__.py` - GUI module
- `gui/control_panel.py` - Draggable control panel (icon + text bar, grouped)
- `gui/settings_dialog.py` - Settings configuration dialog

### Backend Module
- `backend/__init__.py` - Backend implementation with llama.cpp integration
- `backend/config.py` - Configuration management (loads from JSON)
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

### API Module
- `api/__init__.py` - API module
- `api/search.py` - Search API for web research
- `api/__main__.py` - Search API CLI

## Git Setup

- Repository linked to: https://github.com/AhmadAlShudeifat/qwendive
- Git remote: `git@github.com:AhmadAlShudeifat/qwendive.git`
- Current branch: development
- Git initialized: Yes
- Git configured: Yes
- Pushed to GitHub (main branch): Yes
- Development branch: Created for active development

## Quick Start

1. **Clone repository**
```bash
git clone git@github.com:AhmadAlShudeifat/qwendive.git
cd qwendive
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Start llama.cpp server**
```bash
./bin/llama-server -m your-model.gguf
```

4. **Launch Qwendide**
```bash
qwendide
# or add to ~/.bashrc: alias qwenrc="qwendide"
```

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
- Search API improvements with image/video results
- Context-aware search for Skydive reference materials
