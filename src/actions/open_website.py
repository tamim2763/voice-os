"""Open Website Action — Opens a URL in the browser with optional incognito mode."""

from actions.base import BaseAction
from utils.browser_utils import open_in_browser
from utils.logger import get_logger

logger = get_logger(__name__)


class OpenWebsiteAction(BaseAction):
    """Opens a website URL with support for incognito mode and browser choice."""

    action_name = "open_website"

    def execute(self, params: dict) -> str:
        url = params.get("url", "")
        if not url:
            return "No URL provided."
        
        incognito = params.get("incognito", False)
        browser = params.get("browser", "default")
        
        mode = " (incognito)" if incognito else ""
        browser_name = f" in {browser}" if browser != "default" else ""
        
        logger.info(f"Opening website: {url}{mode}{browser_name}")
        open_in_browser(url, browser=browser, incognito=incognito)
        
        return f"Opening website{mode}: {url}"
