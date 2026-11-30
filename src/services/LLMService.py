import os
import json
import requests
from openai import OpenAI
from abc import ABC, abstractmethod
from src.utilities.exceptions import ServiceException
from src.utilities.interfaces import Service



class LLMService(Service):
    def __init__(self) -> None:
        self.tools: list = []
        self.model: str = 'qwen2.5-coder:7b'
        self.client = OpenAI(
            base_url=f"{os.getenv('API_URL')}/v1",
            api_key=os.getenv('API_KEY'),
        )

    def add_tool(self, tool: Callable) -> None:
        self.tools.append(tool)

    def completion(self, completions: list, tools: list = []) -> None:
        stream = self.client.chat.completions.create(model=self.model, messages=completions, stream=True, stop=["<end_code>"])
        for chunk in stream:
            if chunk.choices[0].delta.content is not None:
                yield chunk.choices[0].delta.content
