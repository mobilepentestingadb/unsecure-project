import os
from setuptools import setup

# Read GitLab environment variables
gitlab_base_url = os.getenv("GITLAB_BASE_URL", "https://gitlab-ce2.bankrepublic.az")
ci_project_path = os.getenv("CI_PROJECT_PATH", "hello")
full_url = f"{gitlab_base_url}/{ci_project_path}"

setup(
    url=full_url
)
