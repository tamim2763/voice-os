"""Web Search Action — Opens browser and searches Google."""

import urllib.parse
from actions.base import BaseAction
from utils.browser_utils import open_in_browser
from utils.logger import get_logger

logger = get_logger(__name__)


class WebSearchAction(BaseAction):
    """Opens the browser and performs a Google search.
    
    Supports incognito mode and browser selection.
    """

    action_name = "web_search"

    def execute(self, params: dict) -> str:
        query = params.get("query", "")
        if not query:
            return "No search query provided."
        
        incognito = params.get("incognito", False)
        browser = params.get("browser", "default")
        
        encoded = urllib.parse.quote_plus(query)
        url = f"https://www.google.com/search?q={encoded}"
        
        mode = " (incognito)" if incognito else ""
        logger.info(f"Web search{mode}: {query}")
        open_in_browser(url, browser=browser, incognito=incognito)
        
        return f"Searching Google for: {query}{mode}"
