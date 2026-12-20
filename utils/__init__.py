"""
Utility functions for remote control application
"""

from utils.human_override import HumanOverrideMonitor
from utils.cursor_manager import CursorManager
from utils.confirmation import ActionConfirmation


def get_human_override_monitor() -> HumanOverrideMonitor:
    """Get human override monitor instance"""
    return HumanOverrideMonitor()


def get_cursor_manager() -> CursorManager:
    """Get cursor manager instance"""
    return CursorManager()


def get_confirmation_manager() -> ActionConfirmation:
    """Get confirmation manager instance"""
    return ActionConfirmation()
