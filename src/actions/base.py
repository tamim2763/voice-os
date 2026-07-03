"""Base class for all action executors."""

from abc import ABC, abstractmethod


class BaseAction(ABC):
    """Abstract base class for action executors.
    
    Every action must implement the execute() method.
    """

    @property
    @abstractmethod
    def action_name(self) -> str:
        """The action identifier (must match the AI parser output)."""
        pass

    @abstractmethod
    def execute(self, params: dict) -> str:
        """Execute the action.
        
        Args:
            params: Action parameters from the AI parser.
            
        Returns:
            Human-readable result message (will be spoken aloud).
        """
        pass
