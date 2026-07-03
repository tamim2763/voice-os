"""Web Search Action — Opens browser and searches Google."""

import webbrowser
import urllib.parse
from actions.base import BaseAction
from utils.logger import get_logger

logger = get_logger(__name__)


class WebSearchAction(BaseAction):
    """Opens the default browser and performs a Google search."""

    action_name = "web_search"

    def execute(self, params: dict) -> str:
        query = params.get("query", "")
        if not query:
            return "No search query provided."
        
        encoded = urllib.parse.quote_plus(query)
        url = f"https://www.google.com/search?q={encoded}"
        
        logger.info(f"Web search: {query}")
        webbrowser.open(url)
        return f"Searching Google for: {query}"
