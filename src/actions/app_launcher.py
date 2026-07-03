"""App Launcher Action — Opens desktop applications."""

import subprocess
import platform
from actions.base import BaseAction
from utils.logger import get_logger

logger = get_logger(__name__)


class AppLauncherAction(BaseAction):
    """Launches desktop applications by name."""

    action_name = "open_app"

    APP_COMMANDS = {
        "chrome": {"Windows": r'start chrome', "Linux": "google-chrome"},
        "firefox": {"Windows": r'start firefox', "Linux": "firefox"},
        "file manager": {"Windows": "explorer", "Linux": "nautilus"},
        "terminal": {"Windows": "wt", "Linux": "gnome-terminal"},
        "calculator": {"Windows": "calc", "Linux": "gnome-calculator"},
        "text editor": {"Windows": "notepad", "Linux": "gedit"},
        "vs code": {"Windows": "code", "Linux": "code"},
    }

    def execute(self, params: dict) -> str:
        app_name = params.get("app_name", "").lower().strip()
        if not app_name:
            return "No application name provided."
        
        system = platform.system()
        app_config = self.APP_COMMANDS.get(app_name)
        
        if app_config and system in app_config:
            command = app_config[system]
        else:
            command = app_name
        
        try:
            logger.info(f"Launching: {command}")
            if system == "Windows":
                subprocess.Popen(command, shell=True)
            else:
                subprocess.Popen(command.split())
            return f"Opened {app_name}"
        except FileNotFoundError:
            return f"Application not found: {app_name}"
        except Exception as e:
            return f"Failed to open {app_name}: {str(e)}"
