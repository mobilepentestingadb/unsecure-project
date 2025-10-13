FROM python:3.11-slim

WORKDIR /app

# Copy test script
COPY test.py .

# Upgrade pip
RUN pip install --upgrade pip

# Accept CI build args
ARG CI_JOB_TOKEN
ARG GITLAB_BASE_URL
ARG CI_PROJECT_ID

ENV PYTHONUNBUFFERED=1

# Install your secure package from GitLab Package Registry API
RUN if [ -n "$CI_JOB_TOKEN" ] && [ -n "$CI_PROJECT_ID" ]; then \
        pip install --index-url "${GITLAB_BASE_URL}/api/v4/projects/${CI_PROJECT_ID}/packages/pypi/simple" \
                    --trusted-host "$(echo $GITLAB_BASE_URL | awk -F/ '{print $3}')" \
                    secure-packages-dump; \
    else \
        echo "⚠️ CI_JOB_TOKEN or CI_PROJECT_ID not set, skipping package install"; \
    fi

CMD ["python", "test.py"]
