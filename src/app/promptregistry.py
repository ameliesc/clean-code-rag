#!/usr/bin/env python3
from langchain_core.prompts import ChatPromptTemplate
from pathlib import Path
from typing import Optional, Literal
from mlflow.entities.model_registry import PromptVersion
from mlflow.exceptions import MlflowException
import mlflow


class PromptRegistry:
    def __init__(
        self,
        prompt_path: Path | str,
        dev_env: Optional[Literal["production", "dev", "test"]] = None,
    ):
        self.prompt_path = Path(prompt_path)
        self.prompt_name = self.prompt_path.parts[-1].split(".")[0]
        self.prompt_version = None
        self.alias = dev_env

    def read_prompt_from_file(self) -> str:
        """reads prompt text from file

        Returns:
            str: returns file content as a string"""
        # TODO check filetype egligibility atm assuming .txt file
        # TODO for quick fix check filetyp is correct throw error otherwise
        return self.prompt_path.read_text(encoding="utf-8")

    def create_system_prompt_with_context(
        self, prompt: str, *, context_key: str = "context"
    ) -> str:
        """Creates the system prompt, ie. the istructions for the LLM on how to interact with the user

        Args:
            prompt ([str]): system prompt as string
            context_key ([str]): varible name for representing the context in the prompt

        Returns:
            str: system prompt with added context key
        """
        # Two newlines between prompt body and context placeholder
        return f"{prompt.rstrip()}\n\n{{{context_key}}}"

    def create_chat_prompt_template(
        self, system_prompt: str, *, input_key: str = "user_input"
    ) -> ChatPromptTemplate:
        """Build a ChatPromptTemplate with configurable input variable."""
        return ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                ("human", f"{{{input_key}}}"),
            ]
        )

    def check_exists(
        self, prompt_name: str, initial_prompt: ChatPromptTemplate, version: int
    ) -> PromptVersion | None:
        while version > 1:
            try:
                prompt = mlflow.genai.load_prompt(f"prompts:/{prompt_name}/{version-1}")
                if prompt.template == str(initial_prompt):
                    return prompt
                else:
                    version -= 1
            except MlflowException as e:
                if "not found" in str(e):
                    version -= 1
                else:
                    raise e

        return None

    def _load_latest(self):
        return mlflow.genai.load_prompt(f"prompts:/{self.prompt_name}@latest")

    def _register_new(self, initial_template: ChatPromptTemplate, commit_message: str):
        print(
            f"Creating new version for prompt '{self.prompt_name}' in prompt registry"
        )
        self.prompt = mlflow.genai.register_prompt(
            name=self.prompt_name,
            template=initial_template,
            # Optional: Provide Response Format to get structured output
            # response_format=ResponseFormat, -> need to get that from schemas.py
            # Optional: Provide a commit message to describe the changes
            commit_message=commit_message,
            # Optional: Set tags applies to the prompt (across versions)
            tags={"author": "", "task": "", "language": ""},
        )
        print(f"Created prompt '{self.prompt.name}' (version {self.prompt.version})")

    def register_prompt(
        self, initial_template, version=None, alias="", commit_message=""
    ) -> PromptVersion:
        alias = self.alias or alias
        # Use prompt registry
        if not version:
            try:  # loading latest prompt with prompt name
                prompt_latest = self._load_latest()

                if prompt_latest.template == str(initial_template):
                    print(f"{self.prompt_name} already exists, loading latest version")
                    self.prompt = prompt_latest
                    print(
                        f"Successfully lodaded {prompt_latest.name} version {prompt_latest.version}"
                    )
                else:
                    prompt = self.check_exists(
                        self.prompt_name, initial_template, prompt_latest.version
                    )

                    if prompt is not None:
                        print(
                            f"{self.prompt_name} already exists, loading previous version"
                        )
                        self.prompt = prompt
                        print(
                            f"Successfully lodaded  prompt '{self.prompt.name}' version {self.prompt.version}"
                        )

                    else:
                        self._register_new(initial_template, commit_message)

            except MlflowException as e:
                if "not found" in str(e):
                    self._register_new(initial_template, commit_message)
                else:
                    raise e

        else:
            self.prompt = mlflow.genai.load_prompt(
                f"prompts:/{self.prompt_name}/{version}"
            )
        if alias != "":
            mlflow.genai.set_prompt_alias(
                self.prompt.name, alias=alias, version=self.prompt.version
            )
        return self.prompt

    def delete(self, prompt_name: str):
        """deletes specified prompt from the mlflow registry, including all versions, use with caution!

        Args:
            prompt_name ([str]): Name of the prompt to be deleted of the mlflow registry
        """
        # TODO double check if user wants to delete prompt with -> input()
        client = mlflow.MlflowClient()
        client.delete_prompt(prompt_name)
        print(f"Deleting prompt '{prompt_name}'")

    def __call__(
        self,
        *,
        context_key: str = "context",
        input_key: str = "user_input",
        version: Optional[int] = None,
    ) -> PromptVersion:
        """One-shot builder: load → system → template."""
        self.context_key = context_key
        self.input_key = input_key
        base = self.read_prompt_from_file()
        system_prompt = self.create_system_prompt_with_context(
            base, context_key=context_key
        )
        self._initial_template = self.create_chat_prompt_template(
            system_prompt, input_key=input_key
        )
        self.register_prompt(self._initial_template, version)
        return self.prompt
