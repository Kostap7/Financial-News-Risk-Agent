from __future__ import annotations

import os
from typing import List, Dict, Any

from openai import OpenAI

from .config import DEFAULT_LLM_MODEL


class LLMClient:
    """Thin wrapper around the OpenAI chat completion API."""

    def __init__(self, model: str = DEFAULT_LLM_MODEL):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY environment variable is not set.")
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def chat(self, messages: List[Dict[str, str]]) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
        )
        return response.choices[0].message.content or ""

    def chat_json(self, messages: List[Dict[str, str]]) -> Any:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            response_format={"type": "json_object"},
        )
        content = response.choices[0].message.content or "{}"
        import json
        return json.loads(content)
