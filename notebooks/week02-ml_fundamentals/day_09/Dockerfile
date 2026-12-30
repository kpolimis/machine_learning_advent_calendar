# Week 02 — Day 09: Evaluation Beyond Accuracy
# Build from the repo root so pyproject.toml + uv.lock are in the build context:
#   docker build -f notebooks/week02-ml_fundamentals/day_09/Dockerfile -t ml-advent-day09 .
#   docker run -p 8888:8888 -e JUPYTER_TOKEN=<your-token> -v "$PWD":/workspace ml-advent-day09
FROM python:3.11-slim

WORKDIR /app

# System dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv (pinned for reproducibility)
COPY --from=ghcr.io/astral-sh/uv:0.5 /uv /usr/local/bin/uv

# Copy the lockfile + project manifest, then install the locked dependency
# graph (no dev extras, no local project build) into /app/.venv.
COPY pyproject.toml uv.lock /app/
RUN uv sync --frozen --no-dev --no-install-project --no-cache

ENV PATH="/app/.venv/bin:$PATH"

# Environment variables for Jupyter
# JUPYTER_TOKEN is supplied at runtime (docker run -e JUPYTER_TOKEN=...);
# if unset, Jupyter generates a random token and prints it in the logs.
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Expose port for JupyterLab
EXPOSE 8888

CMD ["jupyter", "lab", "--ip=0.0.0.0", "--allow-root", \
     "--NotebookApp.notebook_dir=/workspace/notebooks"]
