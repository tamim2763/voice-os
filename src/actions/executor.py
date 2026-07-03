"""Action Executor — Routes parsed intents to the correct action handler."""

from actions.web_search import WebSearchAction
from actions.youtube import YouTubeAction
from actions.whatsapp import WhatsAppSendFileAction, WhatsAppSendMessageAction
from actions.pdf_reader import PDFReaderAction
from actions.app_launcher import AppLauncherAction
from actions.email_handler import CheckEmailAction
from actions.classroom import CheckClassroomAction
from utils.logger import get_logger

logger = get_logger(__name__)


class ActionExecutor:
    """Routes action dicts to the appropriate executor.
    
    New actions can be added by creating a new BaseAction subclass
    and registering it here.
    """

    def __init__(self):
        self._actions = {}
        action_classes = [
            WebSearchAction,
            YouTubeAction,
            WhatsAppSendFileAction,
            WhatsAppSendMessageAction,
            PDFReaderAction,
            AppLauncherAction,
            CheckEmailAction,
            CheckClassroomAction,
        ]
        
        for cls in action_classes:
            action = cls()
            self._actions[action.action_name] = action
            logger.debug(f"Registered action: {action.action_name}")
        
        logger.info(f"ActionExecutor ready with {len(self._actions)} actions")

    def execute(self, action_dict: dict) -> str:
        """Execute an action from a parsed intent dictionary."""
        action_name = action_dict.get("action", "unknown")
        
        if action_name == "empty":
            return "I didn't hear anything. Could you repeat that?"
        if action_name == "error":
            return action_dict.get("message", "An error occurred.")
        if action_name == "clarify":
            return action_dict.get("message", "Could you be more specific?")
        if action_name == "open_website":
            import webbrowser
            url = action_dict.get("url", "")
            if url:
                webbrowser.open(url)
                return f"Opening website: {url}"
            return "No URL provided."
        
        handler = self._actions.get(action_name)
        if handler:
            logger.info(f"Executing action: {action_name}")
            return handler.execute(action_dict)
        
        logger.warning(f"Unknown action: {action_name}")
        return f"I don't know how to do that yet: {action_name}"
