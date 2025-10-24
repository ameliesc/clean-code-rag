#!/usr/bin/env python3
from pathlib import Path


def gather_files(path: Path, suffix: str) -> list[Path]:
    "Gathers all files with a given suffix in specified folder"
    return list(path.glob(f"**/*{suffix}"))
