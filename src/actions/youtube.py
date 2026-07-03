"""YouTube Action — Searches and plays videos on YouTube."""

import webbrowser
import urllib.parse
from actions.base import BaseAction
from utils.logger import get_logger

logger = get_logger(__name__)


class YouTubeAction(BaseAction):
    """Opens YouTube and searches for a video."""

    action_name = "youtube_play"

    def execute(self, params: dict) -> str:
        query = params.get("query", "")
        if not query:
            return "No video search query provided."
        
        encoded = urllib.parse.quote_plus(query)
        url = f"https://www.youtube.com/results?search_query={encoded}"
        
        logger.info(f"YouTube search: {query}")
        webbrowser.open(url)
        return f"Searching YouTube for: {query}"
