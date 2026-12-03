# Base Python 3.10 slim image
FROM python:3.11-slim

# Set working directory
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

# Copy requirements and install Python packages
COPY notebooks/week01-data_foundations/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Optional GPU support (for deep learning)
# Uncomment the following lines if using NVIDIA Docker and GPU-enabled base
# FROM nvidia/cuda:12.2.1-cudnn8-runtime-ubuntu22.04
# RUN pip install --no-cache-dir torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu122

# Environment variables for Jupyter
ENV JUPYTER_TOKEN=mladvent
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Expose port for JupyterLab
EXPOSE 8888

# Default command to start JupyterLab in /workspace/notebooks
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--allow-root", "--NotebookApp.token=mladvent", "--NotebookApp.notebook_dir=/workspace/notebooks"]
