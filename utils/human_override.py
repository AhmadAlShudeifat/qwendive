"""
Human override monitor

Monitors mouse/keyboard input and triggers pause on human interaction
"""

import threading
import time
from typing import Callable, Optional


class HumanOverrideMonitor:
    """
    Monitors for human mouse/keyboard input
    
    Features:
    - Instant pause on any mouse/keyboard interaction
    - Double-click Escape to terminate session
    - Single Escape to pause/resume
    """
    
    def __init__(self):
        self.is_monitoring = False
        self.pause_requested = False
        self.terminate_requested = False
        self.on_pause_callback: Optional[Callable] = None
        self.on_resume_callback: Optional[Callable] = None
        self.on_terminate_callback: Optional[Callable] = None
    
    def start(self):
        """Start monitoring"""
        self.is_monitoring = True
        
        # Start monitoring thread
        self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.monitor_thread.start()
    
    def stop(self):
        """Stop monitoring"""
        self.is_monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=2)
    
    def set_pause_callback(self, callback: Callable):
        """Set callback when paused due to human override"""
        self.on_pause_callback = callback
    
    def set_resume_callback(self, callback: Callable):
        """Set callback when resumed"""
        self.on_resume_callback = callback
    
    def set_terminate_callback(self, callback: Callable):
        """Set callback when session terminated"""
        self.on_terminate_callback = callback
    
    def request_pause(self):
        """Request pause due to human interaction"""
        self.pause_requested = True
    
    def request_resume(self):
        """Request resume after pause"""
        self.pause_requested = False
    
    def request_terminate(self):
        """Request session termination"""
        self.terminate_requested = True
    
    def _monitor_loop(self):
        """Main monitoring loop"""
        try:
            import pyautogui
            import pynput
            
            last_mouse_pos = None
            last_key_press = None
            last_escape_key = None
            
            while self.is_monitoring:
                try:
                    # Check for mouse movement
                    current_pos = pyautogui.position()
                    
                    # If mouse moved significantly, human override
                    if last_mouse_pos and abs(current_pos.x - last_mouse_pos.x) > 5 or \
                       abs(current_pos.y - last_mouse_pos.y) > 5:
                        self.request_pause()
                        break
                    
                    last_mouse_pos = current_pos
                    
                    # Check for keyboard input
                    keyboard = pynput.keyboard.Kinotify()
                    try:
                        keyboard.wait()
                        if keyboard.key:
                            # Check for Escape key
                            if keyboard.key == 'escape':
                                # Double-click Escape to terminate
                                if last_escape_key:
                                    self.request_terminate()
                                    break
                                else:
                                    # First Escape - pause
                                    self.request_pause()
                                    last_escape_key = time.time()
                            else:
                                # Any other key - pause
                                self.request_pause()
                                break
                    
                    except:
                        pass
                        
                except Exception as e:
                    print(f"Human override monitoring error: {e}")
                    break
                
                time.sleep(0.05)
            
        except Exception as e:
            print(f"Human override error: {e}")
    
    def is_paused(self) -> bool:
        """Check if currently paused due to human override"""
        return self.pause_requested
    
    def is_terminated(self) -> bool:
        """Check if session terminated"""
        return self.terminate_requested
