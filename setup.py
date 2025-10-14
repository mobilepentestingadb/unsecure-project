import os
from setuptools import setup

gitlab_base_url = os.getenv("GITLAB_BASE_URL", "https://gitlab.bankrepublic.az")
ci_project_path = os.getenv("CI_PROJECT_PATH", "your-group/pythonTest")
full_url = f"{gitlab_base_url}/{ci_project_path}"

setup(
    url=full_url
)
