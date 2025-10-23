#!/usr/bin/env python3

#!/usr/bin/env python3
from app.utils import get_project_root
from app.promptregistry import PromptRegistry
from pathlib import Path
from mlflow.entities.model_registry import PromptVersion
import pytest

root_dir = get_project_root()

# system.txt ane system3.txt are the same, system2.txt differs
prompt1_file = Path("tests/fixtures/prompts/system.txt")
prompt2_file = Path("tests/fixtures/prompts/system2.txt")
prompt3_file = Path("tests/fixtures/prompts/system3.txt")


def test_register_new_prompt_version():
    promptregistry = PromptRegistry(root_dir / prompt1_file, dev_env="test")
    prompt1 = promptregistry()
    promptregistry2 = PromptRegistry(root_dir / prompt2_file, dev_env="test")
    promptregistry2()
    assert prompt1.template


def test_delete_prompt():
    promptregistry2 = PromptRegistry(root_dir / prompt2_file, dev_env="test")
    promptregistry2.delete(promptregistry2.prompt_name)


def test_load_known_prompt_version():
    promptregistry = PromptRegistry(root_dir / prompt1_file, dev_env="test")
    prompt = promptregistry(version=1)
    assert isinstance(prompt, PromptVersion)


def test_throw_does_not_exist_error():
    with pytest.raises(Exception):
        promptregistry = PromptRegistry(root_dir / prompt1_file, dev_env="test")
        promptregistry(version=1000)


def test_check_exists_true(capsys):
    promptregistry = PromptRegistry(root_dir / prompt1_file, dev_env="test")
    promptregistry()
    promptregistry2 = PromptRegistry(root_dir / prompt2_file, dev_env="test")
    promptregistry2.prompt_name = promptregistry.prompt_name
    promptregistry2()
    PromptRegistry(root_dir / prompt1_file, dev_env="test")
    promptregistry()
    captured = capsys.readouterr()
    assert "previous version" in captured.out
