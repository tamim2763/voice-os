"""Google Classroom Action — Checks for due assignments."""

import webbrowser
from actions.base import BaseAction
from utils.logger import get_logger

logger = get_logger(__name__)


class CheckClassroomAction(BaseAction):
    """Opens Google Classroom to check for due assignments."""

    action_name = "check_classroom"

    def execute(self, params: dict) -> str:
        url = "https://classroom.google.com/u/0/a/not-turned-in/all"
        
        logger.info("Opening Google Classroom to check assignments")
        webbrowser.open(url)
        return "Opening Google Classroom checking for due assignments"
