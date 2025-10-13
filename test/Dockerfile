FROM python:3.11-slim

WORKDIR /app

# Copy scripts and requirements
COPY test.py .
COPY requirements.txt .

# Upgrade pip
RUN pip install --upgrade pip

# Accept CI build args
ARG CI_JOB_TOKEN
ARG GITLAB_BASE_URL
ENV CI_JOB_TOKEN=${CI_JOB_TOKEN}

# Install all dependencies (including private packages)
RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "test.py"]
