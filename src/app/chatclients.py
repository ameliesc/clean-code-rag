#!/usr/bin/env python3
from app.utils import getAPIpass
from langchain.chat_models import init_chat_model
from typing import Literal, Any


class ChatClient:
    def __init__(
        self, client_name: Literal["OPENAI", "GOOGLE", "ANTHROPIC"], model_name: str
    ):
        getAPIpass(client_name)
        self.model_name = model_name
        self.client_name = client_name
        self.client = {
            "OPENAI": self._openai,
            "GOOGLE": self._google,
            "ANTHROPIC": self._anthropic,
        }[client_name]

    def _google(self):
        return init_chat_model("gemini-2.5-flash", model_provider="google_genai")

    def _anthropic(self):
        return init_chat_model("claude-3-7-sonnet-20250219", model_provider="anthropic")

    def _openai(self):
        return init_chat_model("gpt-4o-mini", model_provider="openai")

    def chat(
        self,
        query: Any,  # TODO need to identify input values we encounter for different use cases
    ):
        return self.client().invoke(query)
