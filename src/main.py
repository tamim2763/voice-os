"""VoiceOS — Main Entry Point.

Initializes all modules and launches the GUI.
Usage: python src/main.py
"""

import sys
import os

# Add src/ to Python path so imports work correctly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv
from utils.logger import get_logger

logger = get_logger("voiceos")


def main():
    """Initialize all modules and start the application."""
    load_dotenv()
    
    logger.info("=" * 50)
    logger.info("  VoiceOS — AI Voice-Controlled Desktop Agent")
    logger.info("=" * 50)
    
    # --- Initialize Voice Module (Offline) ---
    listener = None
    speaker = None
    try:
        from voice.listener import VoiceListener
        from voice.speaker import Speaker
        
        whisper_model = os.getenv("WHISPER_MODEL", "base")
        listener = VoiceListener(model_size=whisper_model)
        speaker = Speaker()
        logger.info("Voice modules ready (offline)")
    except Exception as e:
        logger.error(f"Voice module error: {e}")
        logger.info("Voice features will be disabled. Text input still works.")
    
    # --- Initialize AI Intent Parser (Multi-Provider) ---
    parser = None
    try:
        from ai.intent_parser import IntentParser
        parser = IntentParser()
        logger.info("AI Intent Parser ready")
    except Exception as e:
        logger.error(f"AI Parser error: {e}")
    
    # --- Initialize Action Executor ---
    executor = None
    try:
        from actions.executor import ActionExecutor
        executor = ActionExecutor()
        logger.info("Action Executor ready")
    except Exception as e:
        logger.error(f"Action Executor error: {e}")
    
    # --- Launch GUI ---
    logger.info("Launching GUI...")
    try:
        from gui.app import VoiceOSApp
        app = VoiceOSApp(
            voice_listener=listener,
            intent_parser=parser,
            action_executor=executor,
            speaker=speaker
        )
        
        if speaker:
            speaker.say_async("VoiceOS is ready. How can I help you?")
        
        app.mainloop()
    except Exception as e:
        logger.critical(f"Failed to launch GUI: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
