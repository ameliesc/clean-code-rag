#!/usr/bin/env python3
from app.utils import get_project_root

from app.documentloader import load_document
from app.filesystems import gather_files
from pathlib import Path

project_root = get_project_root()
data_path = project_root / Path("tests/fixtures/raw")


def test_load_pdf():
    document_path = gather_files(data_path, ".pdf")[0]
    documents = load_document(document_path, ".pdf")
    assert len(documents) != 0


def test_load_md():
    document_path = gather_files(data_path / Path("python"), ".md")[0]
    documents = load_document(document_path, ".md")
    assert len(documents) != 0
