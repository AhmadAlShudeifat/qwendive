"""
Action confirmation manager

Handles confirmation for high-risk actions
"""

import time
from typing import Optional


class ActionConfirmation:
    """
    Manages action confirmation for high-risk operations
    
    Features:
    - Require confirmation for dangerous actions
    - Configurable delay before confirmation
    - Confirmation UI
    """
    
    def __init__(self):
        self.confirmation_required = True
        self.confirmation_delay = 2  # seconds
        self.pending_confirmation = None
        self.confirmed_actions = []
        self.rejected_actions = []
    
    def set_confirmation_required(self, require: bool):
        """Set whether confirmation is required"""
        self.confirmation_required = require
    
    def set_confirmation_delay(self, delay: int):
        """Set confirmation delay in seconds"""
        self.confirmation_delay = delay
    
    def confirm_action(self, action: str, is_risky: bool = True) -> bool:
        """
        Confirm an action
        
        Returns:
            bool: True if action is confirmed, False if rejected
        """
        if not self.confirmation_required:
            self.confirmed_actions.append(action)
            return True
        
        # Show confirmation UI (simplified)
        print(f"\n⚠️  CONFIRM: {action}")
        print(f"This action is marked as risky and will require confirmation.")
        print(f"Press Enter to confirm, or Escape to cancel.")
        
        try:
            input("Press Enter to confirm: ")
            self.confirmed_actions.append(action)
            return True
            
        except:
            self.rejected_actions.append(action)
            return False
    
    def is_risky_action(self, action: str) -> bool:
        """Check if action is risky"""
        risky_keywords = [
            'delete', 'rm', 'send', 'email', 'submit', 'payment',
            'pay', 'transfer', 'download', 'remove', 'kill',
            'delete_file', 'delete_email', 'send_email'
        ]
        
        action_lower = action.lower()
        return any(keyword in action_lower for keyword in risky_keywords)
    
    def get_confirmed_actions(self) -> list:
        """Get list of confirmed actions"""
        return self.confirmed_actions
    
    def get_rejected_actions(self) -> list:
        """Get list of rejected actions"""
        return self.rejected_actions
