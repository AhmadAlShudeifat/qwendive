"""
Cursor manager

Handles custom cursor display with purple glow effect
"""

import pyautogui
import time


class CursorManager:
    """
    Manages custom cursor display
    
    Features:
    - Purple glow effect on edges
    - Custom cursor when AI is active
    - Smooth cursor animation
    """
    
    def __init__(self):
        self.cursor_visible = False
        self.cursor_color = (139, 90, 251)  # Purple
        self.cursor_effect = None
        self.current_position = (100, 100)
        self.target_position = (100, 100)
    
    def set_cursor_visible(self, visible: bool):
        """Show/hide custom cursor"""
        self.cursor_visible = visible
        
        if visible:
            self.show_cursor()
        else:
            self.hide_cursor()
    
    def show_cursor(self):
        """Show custom cursor with purple glow"""
        try:
            # Create custom cursor effect with purple glow
            self.cursor_effect = pyautogui.create_effect(
                color=self.cursor_color,
                blur=10,
                offset=(1, 1)
            )
            self.cursor_visible = True
            self.current_position = pyautogui.position()
            self.update_cursor_position()
            
        except Exception as e:
            print(f"Cursor effect error: {e}")
    
    def hide_cursor(self):
        """Hide custom cursor"""
        try:
            if self.cursor_effect:
                pyautogui.remove_effect(self.cursor_effect)
            self.cursor_visible = False
            
        except Exception as e:
            print(f"Hide cursor error: {e}")
    
    def update_cursor_position(self):
        """Update cursor position"""
        if self.cursor_visible and self.cursor_effect:
            try:
                current_pos = pyautogui.position()
                self.current_position = current_pos
                self.cursor_effect.set_offset(self.current_position)
                
            except Exception as e:
                print(f"Update cursor position error: {e}")
    
    def animate_cursor(self, x: int, y: int, duration: int = 150):
        """Animate cursor to new position"""
        self.target_position = (x, y)
        
        start_time = time.time()
        progress = 0
        
        while progress < 1 and self.cursor_visible and self.cursor_effect:
            elapsed = time.time() - start_time
            progress = min(1, elapsed / (duration / 1000))
            
            # Calculate interpolated position
            if hasattr(self, 'current_position') and hasattr(self, 'target_position'):
                self.cursor_effect.set_offset((
                    int(self.current_position[0] + (self.target_position[0] - self.current_position[0]) * progress),
                    int(self.current_position[1] + (self.target_position[1] - self.current_position[1]) * progress)
                ))
            
            time.sleep(0.01)
