"""
Control Panel - Draggable HUD with icon and text bar
"""

from PySide6.QtCore import (
    QPoint, QRect, QSize, Qt,
    Signal, Slot,
    QPropertyAnimation,
    QEasingCurve
)
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QFrame, QLineEdit,
    QSystemTrayIcon, QMenu, QGraphicsDropShadowEffect
)


class ControlPanel(QWidget):
    """
    Draggable control panel with icon and text bar that always stay grouped together.
    Icon on left, text on right.
    """
    
    # Signals
    action_requested = Signal(str)
    terminal_command = Signal(str)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.is_activated = False
        self.is_terminal = False
        self.dragging = False
        self.drag_start = QPoint()
        self.cursor_visible = False
        self.cursor_color = QColor(139, 90, 251)  # Purple
        
        self.setup_ui()
        self.apply_style()
        
        # Initialize cursor effect
        self.cursor_effect = QGraphicsDropShadowEffect(self)
        
        # Custom cursor animation
        self.cursor_animation = QPropertyAnimation(self.cursor_effect, b"position")
        self.cursor_animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self.cursor_animation.setDuration(150)
    
    def setup_ui(self):
        """Setup UI components"""
        self.setMinimumWidth(300)
        self.setMinimumHeight(80)
        self.setMaximumHeight(120)
        
        # Main container (holds both icon and text)
        self.main_container = QFrame()
        self.main_container.setFixedHeight(80)
        self.main_container.setStyleSheet(
            "background: rgba(20, 20, 40, 0.95);"
            "border-radius: 12px;"
            "box-shadow: 0 4px 20px rgba(139, 90, 251, 0.3);"
            "border: 1px solid rgba(139, 90, 251, 0.5);"
        )
        
        # Icon section (left side)
        self.icon_frame = QFrame()
        self.icon_frame.setFixedHeight(50)
        self.icon_frame.setStyleSheet(
            "background: linear-gradient(135deg, rgba(80, 50, 160, 0.8), rgba(139, 90, 251, 0.8));"
            "border-radius: 8px;"
            "border: 1px solid rgba(139, 90, 251, 0.7);"
        )
        
        self.status_icon = QLabel("🤖")
        self.status_icon.setFixedSize(32, 32)
        self.status_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_icon.setStyleSheet(
            "font-size: 20px; "
            "text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);"
        )
        
        # Status label under icon
        self.status_label = QLabel("AI Assistant Ready")
        self.status_label.setFixedHeight(20)
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet(
            "color: white; "
            "font-size: 10px; "
            "text-shadow: 0 1px 2px rgba(0, 0, 0, 0.5);"
        )
        
        self.icon_frame.setLayout(QVBoxLayout())
        self.icon_frame.layout().setContentsMargins(0, 0, 0, 0)
        self.icon_frame.layout().addWidget(self.status_icon)
        self.icon_frame.layout().addStretch()
        self.icon_frame.layout().addWidget(self.status_label)
        
        # Text bar (right side)
        self.text_bar = QFrame()
        self.text_bar.setFixedHeight(30)
        self.text_bar.setStyleSheet(
            "background: rgba(30, 30, 60, 0.95);"
            "border-radius: 6px;"
            "border: 1px solid rgba(139, 90, 251, 0.4);"
        )
        
        # Chat message display
        self.message_label = QLabel("Ask me to do something...")
        self.message_label.setFixedHeight(22)
        self.message_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.message_label.setStyleSheet(
            "color: #d8b4fe; "
            "font-size: 11px; "
            "text-shadow: 0 1px 2px rgba(0, 0, 0, 0.3);"
        )
        
        # Input field (hidden by default)
        self.input_field = QLineEdit()
        self.input_field.setFixedHeight(28)
        self.input_field.setStyleSheet(
            "background: rgba(50, 50, 80, 0.8);"
            "border: 1px solid rgba(139, 90, 251, 0.5);"
            "border-radius: 3px;"
            "color: white; "
            "font-size: 11px;"
        )
        self.input_field.returnPressed.connect(self.handle_input)
        self.input_field.setPlaceholderText("Type command or speak...")
        
        # Enter button
        self.enter_button = QPushButton("⏻")
        self.enter_button.setFixedSize(28, 28)
        self.enter_button.setStyleSheet(
            "background: linear-gradient(135deg, rgba(139, 90, 251, 0.8), rgba(80, 50, 160, 0.8));"
            "border: none;"
            "border-radius: 3px;"
            "color: white;"
        )
        self.enter_button.clicked.connect(self.handle_input)
        
        self.text_bar.setLayout(QHBoxLayout())
        self.text_bar.layout().addWidget(self.message_label, 1)
        self.text_bar.layout().addWidget(self.input_field, 1)
        self.text_bar.layout().addWidget(self.enter_button)
        
        # Combine icon and text
        self.main_container.setLayout(QHBoxLayout())
        self.main_container.layout().addWidget(self.icon_frame, 1)
        self.main_container.layout().addWidget(self.text_bar, 1)
        
        # Purple glow effect on edges
        self.apply_purple_glow()
    
    def apply_purple_glow(self):
        """Apply purple glow effect to the panel"""
        # Add glow effect using QGraphicsDropShadowEffect
        self.purple_glow = QGraphicsDropShadowEffect(self)
        self.purple_glow.setBlurRadius(25)
        self.purple_glow.setColor(QColor(139, 90, 251))
        self.purple_glow.setOffset(0, 2)
        
        self.setGraphicsEffect(self.purple_glow)
    
    def apply_style(self):
        """Apply main style"""
        self.setStyleSheet(
            "background: rgba(10, 10, 30, 0.95);"
            "border-radius: 15px;"
            "border: 1px solid rgba(139, 90, 251, 0.6);"
            "box-shadow: 0 4px 25px rgba(139, 90, 251, 0.4);"
        )
    
    def show(self):
        """Show the panel at default position (top of screen)"""
        super().show()
        
        # Position at top of screen
        self.move(100, 10)
    
    def set_position(self, x, y):
        """Set panel position"""
        self.move(x, y)
    
    def dragStart(self, pos):
        """Handle drag start"""
        self.dragging = True
        self.drag_start = pos
    
    def dragMove(self, pos):
        """Handle drag movement"""
        if self.dragging:
            # Calculate new position (maintain group)
            delta = pos - self.drag_start
            self.set_position(
                self.mapToGlobal(self.pos()).x() - self.drag_start.x() + pos.x(),
                self.mapToGlobal(self.pos()).y() - self.drag_start.y() + pos.y()
            )
            self.drag_start = pos
            self.update()
    
    def dragEnd(self, pos):
        """Handle drag end"""
        self.dragging = False
    
    def handle_escape(self):
        """Handle Escape key press"""
        self.toggle_terminal()
    
    def toggle_terminal(self):
        """Toggle between chat mode and terminal mode"""
        if self.is_terminal:
            self.is_terminal = True
            self.message_label.setText("Terminal Active - Type command...")
            self.input_field.setText(" ")
            self.status_icon.setText("💻")
            self.status_label.setText("Terminal Mode")
        else:
            self.is_terminal = False
            self.is_terminal = False
            self.message_label.setText("Ask me to do something...")
            self.input_field.clear()
            self.status_icon.setText("🤖")
            self.status_label.setText("AI Assistant Ready")
    
    def handle_input(self):
        """Handle input from text field"""
        text = self.input_field.text().strip()
        if text:
            self.action_requested.emit(text)
            self.input_field.clear()
    
    def process_command(self):
        """Process a command from terminal"""
        if self.is_terminal:
            self.terminal_command.emit(self.input_field.text().strip())
    
    def is_terminal(self):
        """Check if in terminal mode"""
        return self.is_terminal
    
    def set_cursor_visible(self, visible):
        """Show/hide custom cursor"""
        self.cursor_visible = visible
        if visible:
            self.setCursor(
                Qt.CursorShape.PointingHandCursor,
                QPoint(15, 20)
            )
        else:
            self.setCursor(
                Qt.CursorShape.NoCursor,
                QPoint(0, 0)
            )
    
    def set_cursor_effect(self, effect):
        """Set custom cursor effect with purple glow"""
        self.cursor_effect = effect
        effect.setBlurRadius(10)
        effect.setColor(self.cursor_color)
        effect.setOffset(1, 1)
        self.setCursor(effect)
    
    def animate_cursor(self, x, y, duration=150):
        """Animate cursor to new position"""
        self.cursor_animation.setPosition(QPoint(0, 0))
        self.cursor_animation.setStartValue(QPoint(0, 0))
        self.cursor_animation.setEndValue(QPoint(x, y))
        self.cursor_animation.setDuration(duration)
        self.cursor_animation.start()
