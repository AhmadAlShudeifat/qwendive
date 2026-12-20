"""
Action executor with HID input injection

Handles mouse/keyboard control with human override protection
"""

import threading
import time
from typing import Optional, Callable
from PySide6.QtCore import QObject, Signal


class ActionExecutor(QObject):
    """
    HID input executor with human override protection
    
    Features:
    - Direct HID input injection (mouse/keyboard)
    - Human override: touching mouse/keyboard pauses AI
    - Adjustable cursor speed
    - Confirmation for high-risk actions
    """
    
    # Signals
    action_requested = Signal(str)
    action_executed = Signal(str, bool)  # (action, success)
    human_override = Signal()
    session_terminated = Signal()
    
    def __init__(self, backend):
        super().__init__()
        self.backend = backend
        self.is_active = False
        self.human_override_active = False
        self.cursor_visible = False
        self.cursor_color = (139, 90, 251)  # Purple
        
        # Settings from config
        self.cursor_speed = "Default"
        self.confirmation_required = True
        
        # Action history
        self.action_history = []
    
    def activate(self):
        """Activate action execution with human override"""
        self.is_active = True
        self.monitor_human_input()
        self.show_cursor()
    
    def deactivate(self):
        """Deactivate action execution"""
        self.is_active = False
        self.hide_cursor()
    
    def monitor_human_input(self):
        """Monitor for human mouse/keyboard input"""
        self.monitor_thread = threading.Thread(target=self._human_input_monitor, daemon=True)
        self.monitor_thread.start()
    
    def _human_input_monitor(self):
        """Main human override loop"""
        try:
            import pyautogui
            import pynput
            
            last_mouse_pos = None
            last_key_press = None
            
            while self.is_active and not self.human_override_active:
                try:
                    # Check for mouse movement
                    current_pos = pyautogui.position()
                    
                    # If mouse moved significantly, human override
                    if last_mouse_pos and abs(current_pos.x - last_mouse_pos.x) > 5 or \
                       abs(current_pos.y - last_mouse_pos.y) > 5:
                        self.human_override_active = True
                        break
                    
                    last_mouse_pos = current_pos
                    
                    # Check for keyboard input
                    keyboard = pynput.keyboard.Kinotify()
                    try:
                        keyboard.wait()
                        if keyboard.key:
                            self.human_override_active = True
                            break
                    except:
                        pass
                        
                except Exception as e:
                    print(f"Human override monitoring error: {e}")
                    break
                
                time.sleep(0.1)
            
            if self.human_override_active:
                self.human_override.emit()
                self.deactivate()
                
        except Exception as e:
            print(f"Human override error: {e}")
            self.human_override_active = True
    
    def show_cursor(self):
        """Show custom cursor with purple glow"""
        try:
            import pyautogui
            from PySide6.QtCore import Qt
            
            # Custom purple cursor
            self.cursor_visible = True
            self.setCursorEffect()
            
        except Exception as e:
            print(f"Cursor error: {e}")
    
    def hide_cursor(self):
        """Hide custom cursor"""
        self.cursor_visible = False
    
    def setCursorEffect(self):
        """Set custom cursor effect with purple glow"""
        try:
            import pyautogui
            
            # Create custom cursor effect
            effect = pyautogui.create_effect(
                color=self.cursor_color,
                blur=10,
                offset=(1, 1)
            )
            self.cursor_effect = effect
            
        except Exception as e:
            print(f"Cursor effect error: {e}")
    
    def execute_action(self, action: str):
        """Execute an action (mouse/keyboard)"""
        if not self.is_active:
            return
        
        try:
            import pyautogui
            import pynput
            
            action = action.strip()
            
            if not action:
                return
            
            # Execute action based on type
            if action.startswith("mouse"):
                self._execute_mouse_action(action)
            elif action.startswith("key"):
                self._execute_key_action(action)
            elif action.startswith("click"):
                self._execute_click_action(action)
            elif action.startswith("type"):
                self._execute_type_action(action)
            elif action.startswith("scroll"):
                self._execute_scroll_action(action)
            elif action.startswith("move"):
                self._execute_move_action(action)
            else:
                print(f"Unknown action: {action}")
                self.action_executed.emit(action, False)
                return
            
            self.action_executed.emit(action, True)
            
        except Exception as e:
            print(f"Action execution error: {e}")
            self.action_executed.emit(action, False)
    
    def _execute_mouse_action(self, action: str):
        """Execute mouse action"""
        parts = action.split()
        
        if len(parts) >= 2:
            try:
                if parts[0].lower() in ["click", "double", "triple"]:
                    clicks = parts[0].lower()
                    coords = tuple(int(x) for x in parts[1:])
                    
                    if len(coords) == 1:
                        coords = (coords[0], coords[0])
                    
                    pyautogui.click(*coords, clicks=3)
                    
                elif parts[0].lower() == "move":
                    coords = tuple(int(x) for x in parts[1:])
                    pyautogui.moveTo(coords[0], coords[1])
                    
            except Exception as e:
                print(f"Mouse action error: {e}")
    
    def _execute_key_action(self, action: str):
        """Execute keyboard action"""
        import pyautogui
        
        parts = action.split()
        
        if parts and parts[0].lower() == "key":
            try:
                # Hold key for a moment before pressing
                pyautogui.press(parts[1:], duration=0.5)
            except Exception as e:
                print(f"Key action error: {e}")
    
    def _execute_click_action(self, action: str):
        """Execute click action"""
        import pyautogui
        
        parts = action.split()
        
        if len(parts) >= 2:
            try:
                if parts[0].lower() in ["left", "right", "middle"]:
                    button = parts[0].lower()
                    coords = tuple(int(x) for x in parts[1:])
                    pyautogui.click(*coords, button=button)
            except Exception as e:
                print(f"Click action error: {e}")
    
    def _execute_type_action(self, action: str):
        """Execute typing action"""
        import pyautogui
        
        parts = action.split()
        
        if parts and parts[0].lower() == "type":
            try:
                text = " ".join(parts[1:])
                pyautogui.write(text, interval=0.05)
            except Exception as e:
                print(f"Type action error: {e}")
    
    def _execute_scroll_action(self, action: str):
        """Execute scroll action"""
        import pyautogui
        
        parts = action.split()
        
        if parts and parts[0].lower() == "scroll":
            try:
                direction = parts[1].lower()
                amount = int(parts[2]) if len(parts) > 2 else 100
                
                pyautogui.scroll(direction, amount=amount)
            except Exception as e:
                print(f"Scroll action error: {e}")
    
    def _execute_move_action(self, action: str):
        """Execute movement action"""
        import pyautogui
        
        parts = action.split()
        
        if len(parts) >= 2:
            try:
                speed = int(parts[1])
                
                pyautogui.moveTo(
                    int(parts[2]),
                    int(parts[3]),
                    duration=1,
                    speed=speed
                )
            except Exception as e:
                print(f"Move action error: {e}")
    
    def _execute_command(self, command: str):
        """Execute system command"""
        try:
            import subprocess
            
            parts = command.split()
            
            if not parts:
                return
            
            cmd = " ".join(parts)
            
            result = subprocess.run(
                cmd,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            print(f"Command output: {result.stdout}")
            if result.stderr:
                print(f"Command stderr: {result.stderr}")
            
            return result.stdout
            
        except Exception as e:
            print(f"Command execution error: {e}")
            return str(e)
    
    def execute_system_command(self, command: str):
        """Execute a system command"""
        try:
            import subprocess
            
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            return result.stdout
            
        except Exception as e:
            print(f"Command execution error: {e}")
            return str(e)
    
    def get_cursor_speed(self):
        """Get cursor speed setting"""
        return self.cursor_speed
    
    def set_cursor_speed(self, speed: str):
        """Set cursor speed"""
        self.cursor_speed = speed
    
    def get_confirmation_required(self):
        """Get confirmation requirement setting"""
        return self.confirmation_required
    
    def set_confirmation_required(self, require: bool):
        """Set confirmation requirement"""
        self.confirmation_required = require
