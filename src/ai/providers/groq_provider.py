"""Groq AI Provider — Primary provider (fastest, generous free tier).

Free tier: 30 RPM, ~1000 requests/day.
No credit card required.
Sign up: https://console.groq.com
"""

import json
from groq import Groq
from ai.prompts import get_system_prompt
from utils.logger import get_logger

logger = get_logger(__name__)


class GroqProvider:
    """Groq API provider using Llama models."""
    
    name = "Groq"

    def __init__(self, api_key: str):
        self.client = Groq(api_key=api_key)

    def parse_intent(self, user_text: str, history: list = None) -> dict:
        """Parse user text into action JSON using Groq.
        
        Args:
            user_text: The current user command.
            history: List of previous conversation messages.
        """
        messages = [{"role": "system", "content": get_system_prompt()}]
        
        if history:
            messages.extend(history)
        
        messages.append({"role": "user", "content": user_text})
        
        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.1,
            max_tokens=1024,
            response_format={"type": "json_object"}
        )
        
        content = response.choices[0].message.content
        logger.debug(f"Groq raw response: {content}")
        return json.loads(content)
