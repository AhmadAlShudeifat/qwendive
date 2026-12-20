"""
Main entry point for Qwendive Remote Control Application

Usage:
    python3 gui/main.py
    qwenrc  # Add to ~/.bashrc for quick access
"""

import sys
import os
import signal

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication, QMainWindow
from gui.control_panel import ControlPanel
from gui.settings_dialog import SettingsDialog


class RemoteControlApp(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Qwendive Remote Control")
        self.resize(1200, 800)
        self.setWindowFlags(
            self.windowFlags() | Qt.WindowType.WindowStaysOnTopHint
        )
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout
        layout = QVBoxLayout(central_widget)
        
        # Control panel (draggable HUD)
        self.control_panel = ControlPanel()
        layout.addWidget(self.control_panel)
        
        # Main content area (placeholder for future features)
        self.main_content = QWidget()
        self.main_content.setWindowTitle("Qwendive AI Assistant")
        main_layout = QVBoxLayout(self.main_content)
        
        info_label = QLabel("🤖 AI is ready. Start speaking to control your computer.")
        info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        info_label.setStyleSheet(
            "font-size: 24px; "
            "font-family: 'Segoe UI', sans-serif; "
            "padding: 40px; "
            "color: #888888; "
            "text-shadow: 0 0 10px rgba(136, 136, 136, 0.3);"
        )
        main_layout.addWidget(info_label)
        
        self.main_content.setMinimumHeight(300)
        layout.addWidget(self.main_content)
        
        # Set window flags for control panel (HUD)
        self.control_panel.setWindowFlags(
            self.control_panel.windowFlags() |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.Tool |
            Qt.WindowType.CustomizeWindowHint
        )
        
        self.control_panel.show()
        
        # Start application
        self.process_events()
    
    def process_events(self):
        """Process events and check for terminal"""
        super().processEvents()
        
        if self.control_panel.is_terminal():
            self.control_panel.process_command()
    
    def keyPressEvent(self, event):
        """Handle keyboard events"""
        if event.key() in (Qt.KeyboardKey.Escape, Qt.KeyboardKey.KeyE):
            # Escape key - pause or terminate
            self.control_panel.handle_escape()
        super().keyPressEvent(event)
    
    def mousePressEvent(self, event):
        """Handle mouse events for human override"""
        super().mousePressEvent(event)


def main():
    """Main entry point"""
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle("Fusion")
    app.setStyle(
        "Fusion"
    )
    
    # Set application metadata
    app.setApplicationName("Qwendive Remote Control")
    app.setApplicationVersion("1.0.0")
    
    # Create and show main window
    window = RemoteControlApp()
    window.show()
    
    # Run application
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
