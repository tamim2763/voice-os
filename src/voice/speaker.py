"""Speaker — Text-to-speech output using pyttsx3 (offline)."""

import pyttsx3
import threading
from utils.logger import get_logger

logger = get_logger(__name__)


class Speaker:
    """Provides voice feedback using offline TTS.
    
    Uses pyttsx3 which works completely offline.
    No API calls, no rate limits, no internet required.
    """

    def __init__(self, rate: int = 175, volume: float = 0.9):
        """Initialize the TTS engine.
        
        Args:
            rate: Speech rate in words per minute.
            volume: Volume level from 0.0 to 1.0.
        """
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', rate)
        self.engine.setProperty('volume', volume)
        self._lock = threading.Lock()
        logger.info("TTS engine initialized")

    def say(self, text: str):
        """Speak the given text aloud.
        
        Thread-safe: uses a lock to prevent concurrent speech.
        
        Args:
            text: The text to speak aloud.
        """
        logger.info(f"Speaking: '{text}'")
        with self._lock:
            try:
                self.engine.say(text)
                self.engine.runAndWait()
            except Exception as e:
                logger.error(f"TTS error: {e}")

    def say_async(self, text: str):
        """Speak text in a background thread (non-blocking).
        
        Args:
            text: The text to speak aloud.
        """
        thread = threading.Thread(target=self.say, args=(text,), daemon=True)
        thread.start()

    def set_rate(self, rate: int):
        """Update speech rate."""
        self.engine.setProperty('rate', rate)

    def set_volume(self, volume: float):
        """Update volume (0.0 to 1.0)."""
        self.engine.setProperty('volume', max(0.0, min(1.0, volume)))
