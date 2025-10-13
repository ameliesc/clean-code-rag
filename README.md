# Python Project Template

## Setup 

To clone this repo and use it for your own project:


```
git clone git@gitlab.fokus.fraunhofer.de:espri-templates/python-project.git
rm -rf .git
```


You will need poetry installed for dependency management, for more info checkout the [poetry docs](URL https://python-poetry.org/docs/)

```
pipx install poetry
```





Too install package dependency

```
poetry install
```

Whenever you want to run any code snippets make sure to use the `poetry run` prefix eg.:

```
poetry run pytest . 
```

Don't forget to update `pyproject.toml` with your project specific information
Now your repo is ready to be pushed to your own python repository.

And don't forget to install `pre-commit` in your local repo:

```
pre-commit install
```

## Bugs
Please report any bugs using `Issues`. You are welcome to contribute to this repo. 
