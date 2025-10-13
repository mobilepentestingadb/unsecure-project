# Dockerfile
FROM python:3.11-slim

LABEL maintainer="AppSec <nigaram@bankrepublic.az>"
LABEL purpose="Custom GitLab pipeline image for testing"

# Install system packages
RUN apt-get update && apt-get install -y \
    gcc curl build-essential python3-dev libffi-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy the script into container
WORKDIR /app
COPY test.py /app/test.py

# Install Python dependencies
RUN pip install --no-cache-dir requests

# Run test script by default
ENTRYPOINT ["python", "/app/test.py"]
