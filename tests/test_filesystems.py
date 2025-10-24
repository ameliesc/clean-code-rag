#!/usr/bin/env python3
from app.filesystems import gather_files
from pathlib import Path
from app.utils import get_project_root

project_root = get_project_root()
data_path = project_root / Path("tests/fixtures/raw")


def test_gather_files():
    pdf_files = gather_files(data_path, ".pdf")
    assert len(pdf_files) == 1
