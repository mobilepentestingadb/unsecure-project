FROM python:3.11-slim

WORKDIR /app

# Install pip and authenticate with GitLab PyPI (using CI_JOB_TOKEN)
ARG CI_API_V4_URL
ARG CI_PROJECT_ID
ARG CI_JOB_TOKEN

ENV PACKAGE_REGISTRY_NAME==secure-packages-dump
ENV PACKAGE_REGISTRY_TAG==0.0.1

RUN pip install --upgrade pip && \
    pip install --index-url "${CI_API_V4_URL}/projects/${CI_PROJECT_ID}/packages/pypi/simple" \
    --extra-index-url "https://pypi.org/simple" \
    --trusted-host gitlab.bankrepublic.az \
    --trusted-host 10.22.255.225 \
    ${PACKAGE_REGISTRY_NAME}==${PACKAGE_REGISTRY_TAG}

COPY test.py .

CMD ["python", "test.py"]
