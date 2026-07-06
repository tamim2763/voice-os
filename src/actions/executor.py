"""Action Executor — Routes parsed intents to the correct action handler."""

import time
from actions.web_search import WebSearchAction
from actions.youtube import YouTubeSearchAction, YouTubePlayAction
from actions.whatsapp import WhatsAppSendFileAction, WhatsAppSendMessageAction
from actions.pdf_reader import PDFReaderAction
from actions.app_launcher import AppLauncherAction
from actions.email_handler import CheckEmailAction
from actions.classroom import CheckClassroomAction
from actions.open_website import OpenWebsiteAction
from utils.logger import get_logger

logger = get_logger(__name__)


class ActionExecutor:
    """Routes action dicts to the appropriate executor.
    
    Supports sequential multi-step execution with result aggregation.
    """

    def __init__(self):
        self._actions = {}
        action_classes = [
            WebSearchAction,
            YouTubeSearchAction,
            YouTubePlayAction,
            WhatsAppSendFileAction,
            WhatsAppSendMessageAction,
            PDFReaderAction,
            AppLauncherAction,
            CheckEmailAction,
            CheckClassroomAction,
            OpenWebsiteAction,
        ]
        
        for cls in action_classes:
            action = cls()
            self._actions[action.action_name] = action
            logger.debug(f"Registered action: {action.action_name}")
        
        logger.info(f"ActionExecutor ready with {len(self._actions)} actions")

    def execute(self, action_dict: dict) -> str:
        """Execute a single action from a parsed intent dictionary."""
        action_name = action_dict.get("action", "unknown")
        
        if action_name == "empty":
            return "I didn't hear anything. Could you repeat that?"
        if action_name == "error":
            return action_dict.get("message", "An error occurred.")
        if action_name == "clarify":
            return action_dict.get("message", "Could you be more specific?")
        
        handler = self._actions.get(action_name)
        if handler:
            logger.info(f"Executing action: {action_name}")
            return handler.execute(action_dict)
        
        logger.warning(f"Unknown action: {action_name}")
        return f"I don't know how to do that yet: {action_name}"

    def execute_pipeline(self, action_list: list, progress_callback=None) -> list:
        """Execute a sequence of actions, returning all results.
        
        Args:
            action_list: List of action dicts to execute in order.
            progress_callback: Optional function(step, total, action_name) for UI updates.
            
        Returns:
            List of result strings, one per action.
        """
        results = []
        total = len(action_list)
        
        for i, action in enumerate(action_list):
            action_name = action.get("action", "unknown")
            
            if progress_callback:
                progress_callback(i + 1, total, action_name)
            
            logger.info(f"Pipeline step {i+1}/{total}: {action_name}")
            result = self.execute(action)
            results.append(result)
            logger.info(f"Step {i+1} result: {result}")
            
            # Brief pause between steps to let the previous action settle
            if i < total - 1:
                time.sleep(1.5)
        
        return results
