"""App Launcher Action — Opens desktop applications."""

import subprocess
import platform
from actions.base import BaseAction
from utils.logger import get_logger

logger = get_logger(__name__)


class AppLauncherAction(BaseAction):
    """Launches desktop applications by name.
    
    Supports incognito mode for browsers.
    """

    action_name = "open_app"

    APP_COMMANDS = {
        "chrome": {"Windows": "chrome", "Linux": "google-chrome"},
        "firefox": {"Windows": "firefox", "Linux": "firefox"},
        "file manager": {"Windows": "explorer", "Linux": "nautilus"},
        "terminal": {"Windows": "wt", "Linux": "gnome-terminal"},
        "calculator": {"Windows": "calc", "Linux": "gnome-calculator"},
        "text editor": {"Windows": "notepad", "Linux": "gedit"},
        "vs code": {"Windows": "code", "Linux": "code"},
    }

    INCOGNITO_FLAGS = {
        "chrome": "--incognito",
        "firefox": "--private-window",
    }

    def execute(self, params: dict) -> str:
        app_name = params.get("app_name", "").lower().strip()
        if not app_name:
            return "No application name provided."
        
        incognito = params.get("incognito", False)
        system = platform.system()
        app_config = self.APP_COMMANDS.get(app_name)
        
        if app_config and system in app_config:
            command = app_config[system]
        else:
            command = app_name
        
        try:
            cmd_parts = command.split() if isinstance(command, str) else [command]
            
            # Add incognito flag for browsers
            if incognito and app_name in self.INCOGNITO_FLAGS:
                cmd_parts.append(self.INCOGNITO_FLAGS[app_name])
            
            mode = " (incognito)" if incognito else ""
            logger.info(f"Launching: {' '.join(cmd_parts)}{mode}")
            
            if system == "Windows":
                subprocess.Popen(["cmd", "/c", "start"] + cmd_parts, 
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                subprocess.Popen(cmd_parts, 
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
            return f"Opened {app_name}{mode}"
        except FileNotFoundError:
            return f"Application not found: {app_name}"
        except Exception as e:
            return f"Failed to open {app_name}: {str(e)}"
