"""Configuration management — environment variables, OS detection, paths."""

import os
import platform
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# OS Detection
IS_WINDOWS = platform.system() == "Windows"
IS_LINUX = platform.system() == "Linux"
IS_MAC = platform.system() == "Darwin"
OS_NAME = platform.system()

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY", "")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT", "")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o-mini")

# Whisper Config
WHISPER_MODEL = os.getenv("WHISPER_MODEL", "base")

# App paths that differ by OS
APP_PATHS = {
    "chrome": {
        "Windows": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "Linux": "google-chrome",
    },
    "firefox": {
        "Windows": r"C:\Program Files\Mozilla Firefox\firefox.exe",
        "Linux": "firefox",
    },
}


def get_app_command(app_name: str) -> str:
    """Get the OS-specific command to launch an application."""
    app_config = APP_PATHS.get(app_name.lower(), {})
    return app_config.get(OS_NAME, app_name)
