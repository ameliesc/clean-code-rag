#!/usr/bin/env python3
import getpass
import os
from pathlib import Path
from typing import Literal


def get_project_root() -> Path:
    return Path(__file__).parent.parent.parent


def getAPIpass(client_name: Literal["OPENAI", "GOOGLE", "ANTHROPIC", "MISTRAL"]):
    if not os.environ.get(f"{client_name}_API_KEY"):
        os.environ[f"{client_name}_API_KEY"] = getpass.getpass(
            f"Enter API key for {client_name}: "
        )
