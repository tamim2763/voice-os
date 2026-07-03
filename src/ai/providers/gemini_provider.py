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

    def parse_intent(self, user_text: str) -> dict:
        """Parse user text into action JSON using Gemini."""
        prompt = f"{get_system_prompt()}\n\nUser said: \"{user_text}\""
        response = self.model.generate_content(prompt)
        
        content = response.text.strip()
        # Clean potential markdown code fences
        if content.startswith("```"):
            content = content.split("\n", 1)[1]
            content = content.rsplit("```", 1)[0]
        
        logger.debug(f"Gemini raw response: {content}")
        return json.loads(content)
