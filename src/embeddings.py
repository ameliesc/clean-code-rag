import getpass
import os
from langchain_openai import OpenAIEmbeddings
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import OllamaEmbeddings
from typing import Literal


class Embeddings:
    def __init__(
        self, model_name: Literal["openai", "gemini", "huggingface", "ollama"]
    ):
        self.model_name = model_name
        self.model = {
            "openai": self._openai,
            "gemini": self._googlegemini,
            "huggingface": self._huggingface,
            "ollama": self._ollama,
        }[model_name]

    def _getpass(self, client_name: str):
        if not os.environ.get(f"{client_name}_API_KEY"):
            os.environ[f"{client_name}_API_KEY"] = getpass.getpass(
                f"Enter API key for {client_name}: "
            )

    def _openai(self):
        self._getpass("OPENAI")
        return OpenAIEmbeddings(model="text-embedding-3-large")

    def _googlegemini(self):
        self._getpass("GOOGLE")
        return GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

    def _huggingface(self):
        return HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-mpnet-base-v2"
        )

    def _ollama(self):
        return OllamaEmbeddings(model="llama3")

    def __call__(self):
        return self.model()
