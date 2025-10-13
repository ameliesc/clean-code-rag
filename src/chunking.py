#!/usr/bin/env python3

from langchain_text_splitters import RecursiveCharacterTextSplitter


#!/usr/bin/env python3
from langchain_text_splitters import (
    CharacterTextSplitter,
    RecursiveJsonSplitter,
)
from typing import Literal


class TextSplitter:
    def __init__(
        self,
        chunk_size,
        chunk_overlap,
        split_type: Literal["length", "text_structure", "json_structure"],
    ):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = {
            "length": self._length,
            "text_structure": self._text_structure,
            "json_structure": self._json_structure,
            "markdown_structure": self._markdown_structure,
        }[split_type]

    def _length(self):
        return CharacterTextSplitter.from_tiktoken_encoder(
            encoding_name="cl100k_base",
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
        )

    def _text_structure(self):
        return RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size, chunk_overlap=self.chunk_overlap
        )

    def _json_structure(self):
        return RecursiveJsonSplitter(max_chunk_size=self.chunk_size)

    def _markdown_structure(self):
        pass

    def split_text(self, document):
        return self.text_splitter().split_text(document)

    def split_documents(self, document):
        return self.text_splitter().split_document(document)
