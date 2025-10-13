FROM python:3.11-slim

WORKDIR /app

# Copy test script and requirements
COPY test.py .
COPY requirements.txt .

# Upgrade pip
RUN pip install --upgrade pip

# Accept CI build args
ARG CI_JOB_TOKEN
ARG GITLAB_BASE_URL
ARG CI_PROJECT_ID

ENV PYTHONUNBUFFERED=1

# Install curl and ca-certificates
RUN apt-get update && apt-get install -y curl ca-certificates && rm -rf /var/lib/apt/lists/*

# Install secure package from GitLab API via curl
RUN if [ -n "$CI_JOB_TOKEN" ] && [ -n "$CI_PROJECT_ID" ]; then \
        echo "Downloading secure-packages-dump from GitLab Package Registry..."; \
        curl --fail --silent --show-error --location \
             --header "JOB-TOKEN: ${CI_JOB_TOKEN}" \
             --output secure-packages-dump.tar.gz \
             "${GITLAB_BASE_URL}/api/v4/projects/${CI_PROJECT_ID}/packages/pypi/secure-packages-dump/latest/download"; \
        echo "Installing secure-packages-dump..."; \
        pip install secure-packages-dump.tar.gz; \
        rm secure-packages-dump.tar.gz; \
    else \
        echo "⚠️ CI_JOB_TOKEN or CI_PROJECT_ID not set, skipping package download"; \
    fi

# Install additional dependencies from requirements.txt
RUN if [ -f "requirements.txt" ]; then \
        echo "Installing additional dependencies from requirements.txt..."; \
        pip install -r requirements.txt; \
    else \
        echo "No requirements.txt found, skipping"; \
    fi

CMD ["python", "test.py"]
