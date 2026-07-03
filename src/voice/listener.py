"""Voice Listener — Captures microphone input and transcribes using faster-whisper (offline)."""

import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel
from utils.logger import get_logger

logger = get_logger(__name__)


class VoiceListener:
    """Captures audio from the microphone and converts to text using Whisper.
    
    Uses faster-whisper for 100% offline, free speech recognition.
    No API calls, no rate limits, no internet required.
    """

    def __init__(self, model_size: str = "base"):
        """Initialize the voice listener.
        
        Args:
            model_size: Whisper model size. Options:
                - 'tiny'   (fastest, least accurate, ~1GB RAM)
                - 'base'   (good balance, ~1GB RAM) [DEFAULT]
                - 'small'  (better accuracy, ~2GB RAM)
                - 'medium' (high accuracy, ~5GB RAM)
                - 'large'  (best accuracy, ~10GB RAM)
        """
        logger.info(f"Loading Whisper model: {model_size}")
        self.model = WhisperModel(model_size, device="cpu", compute_type="int8")
        self.sample_rate = 16000
        self.is_listening = False
        logger.info("Whisper model loaded successfully")

    def listen(self, duration: int = 8) -> str:
        """Record audio from microphone and transcribe.
        
        Args:
            duration: Maximum recording duration in seconds.
            
        Returns:
            Transcribed text string, or empty string if nothing detected.
        """
        self.is_listening = True
        logger.info(f"Recording for up to {duration} seconds...")
        
        try:
            audio = sd.rec(
                int(duration * self.sample_rate),
                samplerate=self.sample_rate,
                channels=1,
                dtype="float32"
            )
            sd.wait()  # Block until recording is complete
            
            # Transcribe locally (no internet needed)
            segments, info = self.model.transcribe(
                audio.flatten(),
                language="en",
                beam_size=5,
                vad_filter=True  # Filter out silence
            )
            
            text = " ".join([seg.text for seg in segments]).strip()
            logger.info(f"Transcribed: '{text}'")
            return text
            
        except Exception as e:
            logger.error(f"Error during voice capture: {e}")
            return ""
        finally:
            self.is_listening = False

    def get_audio_level(self) -> float:
        """Get current microphone audio level for waveform visualization.
        
        Returns:
            Float between 0.0 and 1.0 representing audio amplitude.
        """
        try:
            audio = sd.rec(
                int(0.05 * self.sample_rate),
                samplerate=self.sample_rate,
                channels=1,
                dtype="float32"
            )
            sd.wait()
            level = float(np.abs(audio).mean())
            return min(level * 50, 1.0)  # Normalize to 0-1 range
        except Exception:
            return 0.0
