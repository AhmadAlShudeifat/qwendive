"""
Settings dialog for remote control application
"""

from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QSpinBox,
    QDoubleSpinBox, QPushButton,
    QFrame, QGroupBox
)
from PySide6.QtCore import Qt


class SettingsDialog(QDialog):
    """Settings dialog for configuring remote control"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Qwendive Settings")
        self.setMinimumSize(500, 400)
        
        self.setup_ui()
        self.load_settings()
    
    def setup_ui(self):
        """Setup UI"""
        layout = QVBoxLayout(self)
        
        # Header
        title_label = QLabel("Qwendive Remote Control Settings")
        title_label.setStyleSheet(
            "font-size: 18px; "
            "font-weight: bold; "
            "color: #8b5cf6;"
        )
        layout.addWidget(title_label)
        layout.addSpacing(20)
        
        # Cursor Speed Section
        cursor_group = QGroupBox("Cursor Speed")
        cursor_layout = QVBoxLayout(cursor_group)
        
        cursor_speed_label = QLabel("Cursor Speed:")
        cursor_layout.addWidget(cursor_speed_label)
        
        self.cursor_speed_combo = QComboBox()
        self.cursor_speed_combo.addItems([
            "Default",
            "Fast",
            "Fastest"
        ])
        self.cursor_speed_combo.setCurrentIndex(1)  # Fast
        cursor_layout.addWidget(self.cursor_speed_combo)
        
        cursor_layout.addStretch()
        layout.addWidget(cursor_group)
        
        # Position Section
        position_group = QGroupBox("Panel Position")
        position_layout = QHBoxLayout(position_group)
        
        self.position_x_spin = QSpinBox()
        self.position_x_spin.setRange(0, 10000)
        self.position_x_spin.setValue(100)
        position_layout.addWidget(QLabel("X:"))
        position_layout.addWidget(self.position_x_spin)
        
        self.position_y_spin = QSpinBox()
        self.position_y_spin.setRange(0, 10000)
        self.position_y_spin.setValue(50)
        position_layout.addWidget(QLabel("Y:"))
        position_layout.addWidget(self.position_y_spin)
        
        layout.addWidget(position_group)
        
        # Frame Rate Section
        framerate_group = QGroupBox("Video Frame Rate")
        framerate_layout = QVBoxLayout(framerate_group)
        
        self.framerate_spin = QSpinBox()
        self.framerate_spin.setRange(30, 60)
        self.framerate_spin.setValue(30)
        framerate_layout.addWidget(QLabel("Frame Rate:"))
        framerate_layout.addWidget(self.framerate_spin)
        
        framerate_layout.addStretch()
        layout.addWidget(framerate_group)
        
        # Audio Section
        audio_group = QGroupBox("Audio Settings")
        audio_layout = QVBoxLayout(audio_group)
        
        audio_rate_label = QLabel("Sample Rate:")
        audio_layout.addWidget(audio_rate_label)
        
        self.audio_rate_spin = QSpinBox()
        self.audio_rate_spin.setRange(44100, 48000)
        self.audio_rate_spin.setValue(44100)
        audio_layout.addWidget(self.audio_rate_spin)
        
        audio_layout.addStretch()
        layout.addWidget(audio_group)
        
        # Confirmation Section
        confirmation_group = QGroupBox("Confirmation Settings")
        confirmation_layout = QVBoxLayout(confirmation_group)
        
        confirmation_label = QLabel("Require Confirmation for:")
        confirmation_layout.addWidget(confirmation_label)
        
        self.confirmation_check = QCheckBox()
        self.confirmation_check.setChecked(True)
        self.confirmation_check.setText("High-risk actions (email, file deletion)")
        confirmation_layout.addWidget(self.confirmation_check)
        
        confirmation_layout.addStretch()
        layout.addWidget(confirmation_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.apply_button = QPushButton("Apply")
        self.apply_button.setStyleSheet(
            "background: linear-gradient(135deg, #8b5cf6, #6d28d9);"
            "color: white; "
            "border: none; "
            "border-radius: 6px; "
            "padding: 8px 20px; "
            "font-size: 12px;"
        )
        self.apply_button.clicked.connect(self.apply_settings)
        button_layout.addWidget(self.apply_button)
        
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.setStyleSheet(
            "background: #6b7280; "
            "color: white; "
            "border: none; "
            "border-radius: 6px; "
            "padding: 8px 20px; "
            "font-size: 12px;"
        )
        self.cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(self.cancel_button)
        
        layout.addLayout(button_layout)
    
    def load_settings(self):
        """Load settings from config"""
        try:
            import json
            from pathlib import Path
            
            config_path = Path("backend/config.py")
            if config_path.exists():
                with open(config_path, 'r') as f:
                    config = json.load(f)
                
                self.cursor_speed_combo.setCurrentIndex(config.get('cursor_speed', 1))
                self.position_x_spin.setValue(config.get('panel_x', 100))
                self.position_y_spin.setValue(config.get('panel_y', 50))
                self.framerate_spin.setValue(config.get('framerate', 30))
                self.audio_rate_spin.setValue(config.get('sample_rate', 44100))
                self.confirmation_check.setChecked(config.get('require_confirmation', True))
        except Exception as e:
            print(f"Error loading settings: {e}")
    
    def apply_settings(self):
        """Apply settings to config"""
        try:
            import json
            from pathlib import Path
            
            config_path = Path("backend/config.py")
            config = {
                'cursor_speed': self.cursor_speed_combo.currentText(),
                'panel_x': self.position_x_spin.value(),
                'panel_y': self.position_y_spin.value(),
                'framerate': self.framerate_spin.value(),
                'sample_rate': self.audio_rate_spin.value(),
                'require_confirmation': self.confirmation_check.isChecked()
            }
            
            with open(config_path, 'w') as f:
                json.dump(config, f, indent=2)
            
            self.accept()
        except Exception as e:
            print(f"Error saving settings: {e}")
            self.reject()
