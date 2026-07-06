"""YouTube Actions — Searches and plays videos on YouTube."""

import urllib.request
import urllib.parse
import re
from actions.base import BaseAction
from utils.browser_utils import open_in_browser
from utils.logger import get_logger

logger = get_logger(__name__)


class YouTubeSearchAction(BaseAction):
    """Opens YouTube and searches for a video."""
    
    action_name = "youtube_search"

    def execute(self, params: dict) -> str:
        query = params.get("query", "")
        if not query:
            return "No video search query provided."
        
        incognito = params.get("incognito", False)
        new_tab = params.get("new_tab", True)
        
        encoded = urllib.parse.quote_plus(query)
        url = f"https://www.youtube.com/results?search_query={encoded}"
        
        mode = " (incognito)" if incognito else ""
        logger.info(f"YouTube search{mode}: {query}")
        
        open_in_browser(url, browser="default", incognito=incognito, new_tab=new_tab)
        return f"Searching YouTube for: {query}{mode}"


class YouTubePlayAction(BaseAction):
    """Searches YouTube and plays the Nth video result directly."""
    
    action_name = "youtube_play"

    def execute(self, params: dict) -> str:
        query = params.get("query", "")
        if not query:
            return "No video search query provided."
        
        incognito = params.get("incognito", False)
        new_tab = params.get("new_tab", True)
        
        # Support "play the second song", "play the third video"
        index = params.get("index", 1)
        if index < 1:
            index = 1
            
        encoded = urllib.parse.quote_plus(query)
        search_url = f"https://www.youtube.com/results?search_query={encoded}"
        
        mode = " (incognito)" if incognito else ""
        logger.info(f"Finding YouTube video #{index} for{mode}: {query}")
        
        try:
            req = urllib.request.Request(search_url, headers={'User-Agent': 'Mozilla/5.0'})
            html = urllib.request.urlopen(req).read().decode()
            # Find all video IDs
            video_ids = re.findall(r"watch\?v=(\S{11})", html)
            
            # Filter out duplicates while preserving order
            unique_ids = []
            for vid in video_ids:
                if vid not in unique_ids:
                    unique_ids.append(vid)
                    
            if unique_ids and len(unique_ids) >= index:
                video_id = unique_ids[index - 1]
                url = f"https://www.youtube.com/watch?v={video_id}"
                logger.info(f"Playing video #{index}: {video_id}")
                result_msg = f"Playing result #{index} for: {query}{mode}"
            else:
                logger.warning(f"Could not find video #{index}, opening search results instead.")
                url = search_url
                result_msg = f"Opened search results for: {query}{mode}"
                
        except Exception as e:
            logger.error(f"Error fetching YouTube results: {e}")
            url = search_url
            result_msg = f"Opened search results for: {query}{mode} (Error)"
            
        open_in_browser(url, browser="default", incognito=incognito, new_tab=new_tab)
        return result_msg
