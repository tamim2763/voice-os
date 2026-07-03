"""Intent Parser — Converts natural language to structured actions.

Uses a multi-provider failover strategy:
  Groq (primary) -> Gemini (fallback) -> Azure OpenAI (emergency)

This ensures we never hit rate limits during demos.
"""

import json
import os
from dotenv import load_dotenv
from utils.logger import get_logger

logger = get_logger(__name__)


class IntentParser:
    """Parses voice commands into structured action JSON using AI.
    
    Automatically fails over between providers if one is rate-limited.
    """

    def __init__(self):
        load_dotenv()
        self.providers = []
        self._init_providers()
        logger.info(f"IntentParser initialized with {len(self.providers)} provider(s)")

    def _init_providers(self):
        """Initialize available AI providers in priority order."""
        # Priority 1: Groq (fastest, generous free tier)
        groq_key = os.getenv("GROQ_API_KEY")
        if groq_key:
            try:
                from ai.providers.groq_provider import GroqProvider
                self.providers.append(GroqProvider(groq_key))
                logger.info("Groq provider loaded")
            except ImportError:
                logger.warning("Groq SDK not installed, skipping")

        # Priority 2: Google Gemini (fallback)
        gemini_key = os.getenv("GEMINI_API_KEY")
        if gemini_key:
            try:
                from ai.providers.gemini_provider import GeminiProvider
                self.providers.append(GeminiProvider(gemini_key))
                logger.info("Gemini provider loaded")
            except ImportError:
                logger.warning("Gemini SDK not installed, skipping")

        # Priority 3: Azure OpenAI (emergency — uses student credits)
        azure_key = os.getenv("AZURE_OPENAI_KEY")
        azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        if azure_key and azure_endpoint:
            try:
                from ai.providers.azure_provider import AzureProvider
                deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o-mini")
                self.providers.append(AzureProvider(azure_endpoint, azure_key, deployment))
                logger.info("Azure OpenAI provider loaded")
            except ImportError:
                logger.warning("OpenAI SDK not installed, skipping")

        if not self.providers:
            logger.error("No AI providers configured! Add API keys to .env")

    def parse(self, user_text: str) -> dict:
        """Parse a voice command into a structured action dict.
        
        Tries each provider in order. If one fails (rate limit, error),
        automatically falls over to the next.
        
        Args:
            user_text: The transcribed voice command.
            
        Returns:
            dict with 'action' key and action-specific parameters.
        """
        if not user_text.strip():
            return {"action": "empty", "message": "No input received"}

        for i, provider in enumerate(self.providers):
            try:
                logger.info(f"Trying provider {i+1}/{len(self.providers)}: {provider.name}")
                result = provider.parse_intent(user_text)
                if result and "action" in result:
                    logger.info(f"Parsed via {provider.name}: {result}")
                    return result
            except Exception as e:
                logger.warning(f"{provider.name} failed: {e}")
                if i < len(self.providers) - 1:
                    logger.info("Falling over to next provider...")
                continue

        logger.error("All providers failed")
        return {
            "action": "error",
            "message": "Sorry, I couldn't process that command. All AI providers are unavailable."
        }
