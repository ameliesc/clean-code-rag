#!/usr/bin/env python3
from langchain_community.document_loaders import PyPDFLoader, UnstructuredMarkdownLoader
from typing import Literal
from pathlib import Path


def load_pdf(path: Path) -> PyPDFLoader:
    "return single .pdf file Loader"
    path = Path(path)
    return PyPDFLoader(path)


def load_md(path: Path):
    "returns single .md file Loader"
    return UnstructuredMarkdownLoader(path)


def load_document(path: Path | str, suffix: Literal[".pdf", ".md"]) -> list:
    "loads document in given path with specified suffix and returns list of documents"
    path = Path(path)
    loader = {".pdf": load_pdf(path), ".md": load_md(path)}[suffix]
    return loader.load()
