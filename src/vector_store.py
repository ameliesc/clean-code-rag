from langchain_core.vectorstores import InMemoryVectorStore
from qdrant_client.models import Distance, VectorParams
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from langchain_chroma import Chroma
from typing import Literal


class VectorStore:
    def __init__(
        self,
        embeddings,
        vector_store_type: Literal["inmemory", "qdrant", "chroma"],
        collection_name: str = "",
    ):
        self.vector_store_type = vector_store_type
        self.collection_name = collection_name
        self.vector_store = {
            "qdrant": self._qdrant,
            "chroma": self._chroma,
            "inmemory": self._in_memory,
        }[vector_store_type]

    def _in_memory(self, embeddings):
        return InMemoryVectorStore(embeddings)

    def _qdrant(self, embeddings):
        client = QdrantClient(":memory:")

        vector_size = len(embeddings.embed_query("sample text"))

        if not client.collection_exists("test"):
            client.create_collection(
                collection_name="test",
                vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
            )
        vector_store = QdrantVectorStore(
            client=client,
            collection_name="test",
            embedding=embeddings,
        )

        return vector_store

    def _chroma(self, embeddings):
        vector_store = Chroma(
            collection_name=self.collection_name,
            embedding_function=embeddings,
            persist_directory="./chroma_langchain_db",  # Where to save data locally, remove if not necessary
        )
        return vector_store

    def store(self, embeddings):
        return self.vector_store(embeddings)
