"""Azure OpenAI Provider — Emergency fallback (uses student credits).

$100 free credits from Azure for Students.
Setup: https://azure.microsoft.com/free/students
"""

import json
from openai import AzureOpenAI
from ai.prompts import get_system_prompt
from utils.logger import get_logger

logger = get_logger(__name__)


class AzureProvider:
    """Azure OpenAI API provider."""
    
    name = "Azure OpenAI"

    def __init__(self, endpoint: str, api_key: str, deployment: str):
        self.client = AzureOpenAI(
            azure_endpoint=endpoint,
            api_key=api_key,
            api_version="2024-10-21"
        )
        self.deployment = deployment

    def parse_intent(self, user_text: str) -> dict:
        """Parse user text into action JSON using Azure OpenAI."""
        response = self.client.chat.completions.create(
            model=self.deployment,
            messages=[
                {"role": "system", "content": get_system_prompt()},
                {"role": "user", "content": user_text}
            ],
            temperature=0.1,
            max_tokens=300,
            response_format={"type": "json_object"}
        )
        
        content = response.choices[0].message.content
        logger.debug(f"Azure raw response: {content}")
        return json.loads(content)
