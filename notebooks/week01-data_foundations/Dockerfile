# Week 01 — Data Foundations
# Uses uv for fast, reproducible installs from the week01 requirements subset.
FROM python:3.11-slim

WORKDIR /app

# System dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    curl \
    wget \
    unzip \
    default-jdk \
    && rm -rf /var/lib/apt/lists/*

# Install uv (pinned for reproducibility)
COPY --from=ghcr.io/astral-sh/uv:0.5 /uv /usr/local/bin/uv

# Copy the lockfile + project manifest so uv can resolve the full graph,
# then copy the lean week01 requirements to constrain what gets installed.
COPY pyproject.toml uv.lock /app/
COPY notebooks/week01-data_foundations/requirements.txt /app/requirements.txt

# uv pip install --system reads requirements.txt against the already-downloaded
# cache derived from uv.lock, so versions stay locked without installing the
# full heavy-ML dependency set (torch, transformers, triton, etc.).
RUN uv pip install --system --no-cache -r requirements.txt

# Environment variables for Jupyter
# JUPYTER_TOKEN is supplied at runtime (docker run -e JUPYTER_TOKEN=...);
# if unset, Jupyter generates a random token and prints it in the logs.
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Expose port for JupyterLab
EXPOSE 8888

CMD ["jupyter", "lab", "--ip=0.0.0.0", "--allow-root", \
     "--NotebookApp.notebook_dir=/workspace/notebooks"]
