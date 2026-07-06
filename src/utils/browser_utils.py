"""Browser Utilities — Cross-platform browser launching with incognito support."""

import subprocess
import platform
import webbrowser
from utils.logger import get_logger

logger = get_logger(__name__)

# Browser commands by OS
BROWSER_COMMANDS = {
    "chrome": {
        "Linux": ["google-chrome", "google-chrome-stable", "chromium-browser"],
        "Windows": ["chrome"],
    },
    "firefox": {
        "Linux": ["firefox"],
        "Windows": ["firefox"],
    },
}

INCOGNITO_FLAGS = {
    "chrome": "--incognito",
    "chromium": "--incognito",
    "firefox": "--private-window",
}


def open_in_browser(url: str, browser: str = "default", incognito: bool = False, new_tab: bool = True) -> bool:
    """Open a URL in the specified browser with optional incognito mode.
    
    Args:
        url: The URL to open.
        browser: Browser name ("chrome", "firefox", "default").
        incognito: If True, open in private/incognito mode.
        new_tab: If True, explicitly requests a new tab (standard OS behavior).
    
    Returns:
        True if successfully launched, False otherwise.
    """
    system = platform.system()
    
    # If no special flags needed, use default browser
    if not incognito and browser == "default":
        # webbrowser.open new=2 means new tab if possible
        new_val = 2 if new_tab else 0
        webbrowser.open(url, new=new_val)
        logger.info(f"Opened {url} in default browser")
        return True
    
    # Determine which browser to use
    if browser == "default":
        browser = "chrome"  # Default to Chrome for incognito support
    
    # Try to launch with subprocess for full flag control
    try:
        if system == "Linux":
            cmd = _build_linux_command(url, browser, incognito)
        elif system == "Windows":
            cmd = _build_windows_command(url, browser, incognito)
        else:
            webbrowser.open(url, new=2 if new_tab else 0)
            return True
        
        logger.info(f"Launching: {' '.join(cmd)}")
        subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
        
    except FileNotFoundError:
        logger.warning(f"{browser} not found, falling back to default browser")
        webbrowser.open(url, new=2 if new_tab else 0)
        return True
    except Exception as e:
        logger.error(f"Failed to open browser: {e}")
        webbrowser.open(url, new=2 if new_tab else 0)
        return True


def _build_linux_command(url: str, browser: str, incognito: bool) -> list:
    """Build the Linux command to launch a browser."""
    browser_lower = browser.lower()
    
    candidates = BROWSER_COMMANDS.get(browser_lower, {}).get("Linux", [browser_lower])
    browser_cmd = candidates[0]
    
    cmd = [browser_cmd]
    
    if incognito:
        flag = INCOGNITO_FLAGS.get(browser_lower, "--incognito")
        cmd.append(flag)
    
    cmd.append(url)
    return cmd


def _build_windows_command(url: str, browser: str, incognito: bool) -> list:
    """Build the Windows command to launch a browser."""
    browser_lower = browser.lower()
    
    if browser_lower == "chrome":
        cmd = ["cmd", "/c", "start", "chrome"]
    elif browser_lower == "firefox":
        cmd = ["cmd", "/c", "start", "firefox"]
    else:
        cmd = ["cmd", "/c", "start", browser_lower]
    
    if incognito:
        flag = INCOGNITO_FLAGS.get(browser_lower, "--incognito")
        cmd.append(flag)
    
    cmd.append(url)
    return cmd
