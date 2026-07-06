"""Google Gemini Provider — Fallback provider.

Using Flash model to minimize rate limit consumption.
Sign up: https://aistudio.google.com
"""

import json
import google.generativeai as genai
from ai.prompts import get_system_prompt
from utils.logger import get_logger

logger = get_logger(__name__)


class GeminiProvider:
    """Google Gemini API provider."""
    
    name = "Gemini"

    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash')

    def parse_intent(self, user_text: str, history: list = None) -> dict:
        """Parse user text into action JSON using Gemini.
        
        Args:
            user_text: The current user command.
            history: List of previous conversation messages.
        """
        # Build the full prompt with history context
        parts = [get_system_prompt()]
        
        if history:
            parts.append("\n--- CONVERSATION HISTORY ---")
            for msg in history:
                role = "User" if msg["role"] == "user" else "Assistant"
                parts.append(f"{role}: {msg['content']}")
            parts.append("--- END HISTORY ---\n")
        
        parts.append(f'User said: "{user_text}"')
        
        prompt = "\n".join(parts)
        response = self.model.generate_content(prompt)
        
        content = response.text.strip()
        # Clean potential markdown code fences
        if content.startswith("```"):
            content = content.split("\n", 1)[1]
            content = content.rsplit("```", 1)[0]
        
        logger.debug(f"Gemini raw response: {content}")
        return json.loads(content)
