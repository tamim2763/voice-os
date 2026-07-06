"""Conversation Memory — Maintains context across voice commands."""

from utils.logger import get_logger

logger = get_logger(__name__)


class ConversationMemory:
    """Stores conversation history for contextual AI responses.
    
    Keeps the last N exchanges (user command + AI response + action result)
    so the AI can understand follow-up commands like 'play the first one'.
    """

    def __init__(self, max_turns: int = 10):
        self.max_turns = max_turns
        self._history = []  # List of {"role": "user"|"assistant", "content": "..."}
        logger.info(f"ConversationMemory initialized (max {max_turns} turns)")

    def add_user_message(self, text: str):
        """Record a user's voice command."""
        self._history.append({"role": "user", "content": text})
        self._trim()

    def add_assistant_message(self, actions: list, results: list):
        """Record the AI's response and what actually happened.
        
        Args:
            actions: List of action dicts the AI produced.
            results: List of result strings from executing those actions.
        """
        parts = []
        for action, result in zip(actions, results):
            action_name = action.get("action", "unknown")
            parts.append(f"[{action_name}] {result}")
        
        summary = " | ".join(parts) if parts else "No action taken."
        self._history.append({"role": "assistant", "content": summary})
        self._trim()

    def get_messages(self) -> list:
        """Return conversation history formatted for LLM consumption."""
        return list(self._history)

    def _trim(self):
        """Keep only the last max_turns * 2 messages (user + assistant pairs)."""
        max_messages = self.max_turns * 2
        if len(self._history) > max_messages:
            self._history = self._history[-max_messages:]

    def clear(self):
        """Clear all conversation history."""
        self._history.clear()
        logger.info("Conversation memory cleared")
