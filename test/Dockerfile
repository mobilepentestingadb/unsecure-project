FROM python:3.11-slim

WORKDIR /app

# Copy test script
COPY test.py .

# Upgrade pip
RUN pip install --upgrade pip

# Install your secure package from GitLab Package Registry
# Uses environment variables set in CI (GITLAB_BASE_URL, CI_JOB_TOKEN)
ARG CI_JOB_TOKEN
ARG GITLAB_BASE_URL

RUN if [ -n "$CI_JOB_TOKEN" ]; then \
        pip install --index-url "${GITLAB_BASE_URL}/root/django.nv/-/packages/3/simple" \
                    --trusted-host "$(echo $GITLAB_BASE_URL | awk -F/ '{print $3}')" \
                    secure-packages-dump; \
    else \
        echo "⚠️ CI_JOB_TOKEN not set, skipping package install"; \
    fi

CMD ["python", "test.py"]
