# Week 02 — ML Fundamentals — Day 08: Hyperparameter Optimization with Optuna
# Build from the REPO ROOT so pyproject.toml + uv.lock are in the build context:
#   docker build -f notebooks/week02-ml_fundamentals/day_08/Dockerfile -t mlac-day08 .
#   docker run -p 8888:8888 -e JUPYTER_TOKEN=<token> -v "$PWD":/workspace mlac-day08
FROM python:3.11-slim

WORKDIR /app

# System dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    && rm -rf /var/lib/apt/lists/*

# Install uv (pinned for reproducibility)
COPY --from=ghcr.io/astral-sh/uv:0.5 /uv /usr/local/bin/uv

# Install the locked dependency set from the repo-root manifest
COPY pyproject.toml uv.lock /app/
RUN uv sync --frozen --no-dev --no-install-project --no-cache
ENV PATH="/app/.venv/bin:$PATH"

# JUPYTER_TOKEN is supplied at runtime (docker run -e JUPYTER_TOKEN=...);
# if unset, Jupyter generates a random token and prints it in the logs.
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Expose port for JupyterLab
EXPOSE 8888

CMD ["jupyter", "lab", "--ip=0.0.0.0", "--allow-root", \
     "--NotebookApp.notebook_dir=/workspace/notebooks"]
