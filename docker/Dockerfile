# 1) Base image: small and secure(ish)
FROM python:3.12-slim

# 2) Environment flags: faster, smaller images
ENV PIP_NO_CACHE_DIR=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    POETRY_VERSION=1.8.3 \
    POETRY_VIRTUALENVS_CREATE=false

# 3) Create a non-root user for security
RUN useradd -ms /bin/bash appuser

# 4) Create app directory and set as workdir
WORKDIR /app

# 5) System deps (only if needed); then install Poetry
# Avoid apt where possible; if you need it, pin versions
RUN apt-get update \
 && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
      build-essential=12.9 \
      curl=7.88.1-10+deb12u5 \
 && rm -rf /var/lib/apt/lists/*

# Pin pip + poetry versions
RUN pip install --upgrade "pip==24.2" "poetry==1.8.3"

# 6) Copy just dependency metadata first for better Docker layer caching
COPY pyproject.toml poetry.lock* /app/

# 7) Install project dependencies (no project code yet = cacheable layer)
RUN poetry install --no-interaction --no-root

# 8) Now copy the rest of your source code
COPY . /app

# 9) Switch to the safer non-root user
USER appuser

# 10) The port uvicorn will listen on
EXPOSE 8000

# 11) Start the API (adjust import path if your module differs)
CMD ["uvicorn", "src.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
