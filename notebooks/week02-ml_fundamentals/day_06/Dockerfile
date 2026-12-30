# Week 02 — ML Fundamentals, Day 06: Logistic Regression as the Honest Baseline
# Build from the REPO ROOT so pyproject.toml / uv.lock are in the build context:
#   docker build -f notebooks/week02-ml_fundamentals/day_06/Dockerfile -t ml-advent-day06 .
#   docker run -p 8888:8888 -e JUPYTER_TOKEN=<your-token> ml-advent-day06
FROM python:3.11-slim

WORKDIR /app

# System dependencies for building native wheels
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv (pinned for reproducibility)
COPY --from=ghcr.io/astral-sh/uv:0.5 /uv /usr/local/bin/uv

# Install the locked dependency graph — versions come from uv.lock, no drift
COPY pyproject.toml uv.lock /app/
RUN uv sync --frozen --no-dev --no-install-project

# Project code + data the notebook needs (REPO detection finds /app/pyproject.toml)
COPY src /app/src
COPY datasets/processed /app/datasets/processed
COPY notebooks/week02-ml_fundamentals /app/notebooks/week02-ml_fundamentals

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV PATH="/app/.venv/bin:${PATH}"

# JUPYTER_TOKEN is supplied at runtime (docker run -e JUPYTER_TOKEN=...);
# if unset, Jupyter generates a random token and prints it in the logs.
EXPOSE 8888

CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root", \
     "--ServerApp.root_dir=/app/notebooks/week02-ml_fundamentals"]
