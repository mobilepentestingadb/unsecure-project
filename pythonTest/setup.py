import os
from setuptools import setup

# Read GitLab CI environment variables
gitlab_base_url = os.getenv("GITLAB_BASE_URL", "https://gitlab.bankrepublic.az")
ci_project_path = os.getenv("CI_PROJECT_PATH", "your-group/pythonTest")

# Construct full project URL dynamically
full_url = f"{gitlab_base_url}/{ci_project_path}"

# Call setup() using setup.cfg, overriding the URL
setup(
    use_scm_version=False,
    setup_requires=["setuptools>=42"],
    url=full_url
)
