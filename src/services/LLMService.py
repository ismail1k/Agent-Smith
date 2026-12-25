import os
from typing import Callable
from openai import OpenAI, OpenAIError, APIStatusError, APIConnectionError
from src.utilities.interfaces import Service
from src.utilities.exceptions import ServiceException



class LLMService(Service):
    def __init__(self) -> None:
        self.tools: list = []
        self.model: str = 'qwen2.5-coder:7b'
        try:
            self.client = OpenAI(
                base_url=f"{os.getenv('API_URL')}/v1",
                api_key=os.getenv('API_KEY'),
            )
        except OpenAIError as exception:
            raise ServiceException(exception)

    def add_tool(self, tool: Callable) -> None:
        self.tools.append(tool)

    def completion(self, completions: list) -> dict:
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=completions,
                stop=["<end_code>"],
            )
            return response.choices[0].message
        except (APIConnectionError, APIStatusError) as exception:
            raise ServiceException(exception)
