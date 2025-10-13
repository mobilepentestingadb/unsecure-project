FROM python:3.11-slim

WORKDIR /app

# Copy test script
COPY test.py .

# Upgrade pip
RUN pip install --upgrade pip

# Accept CI build args
ARG CI_JOB_TOKEN
ARG GITLAB_BASE_URL

RUN if [ -n "$CI_JOB_TOKEN" ]; then \
        pip install --index-url "https://gitlab-ci-token:${CI_JOB_TOKEN}@${GITLAB_BASE_URL}/api/v4/projects/1/packages/pypi/simple" \
                    --trusted-host "$(echo $GITLAB_BASE_URL | awk -F/ '{print $3}')" \
                    secure-packages-dump; \
    else \
        echo "⚠️ CI_JOB_TOKEN not set, skipping package install"; \
    fi

CMD ["python", "test.py"]
